"""Public historical market-risk metrics; not broker margin calculation or investment advice."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def analyze(df, date_col="Date", symbol_col="Symbol", close_col="Close",
            window=20, vol_threshold=0.03):
    """Validate and calculate per-symbol price risk metrics.

    Invalid rows are excluded (not imputed). Volatility is annualized using
    252 trading sessions. Risk is UNKNOWN until the rolling window is available.
    """
    if not isinstance(window, int) or window < 2:
        raise ValueError("window must be an integer >= 2")
    if not np.isfinite(vol_threshold) or vol_threshold < 0:
        raise ValueError("vol_threshold must be a finite number >= 0")

    required = [date_col, symbol_col, close_col]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns {missing}; map source headers with CLI options.")
    if len(set(required)) != 3:
        raise ValueError("Date, symbol, and close columns must be distinct.")

    out = df[required].copy()
    out[date_col] = pd.to_datetime(out[date_col], errors="coerce")
    out[symbol_col] = out[symbol_col].astype("string").str.strip()
    out[close_col] = pd.to_numeric(out[close_col], errors="coerce")
    out = out.dropna(subset=required)
    out = out[(out[symbol_col] != "") & np.isfinite(out[close_col]) & (out[close_col] > 0)]
    out = out.drop_duplicates([symbol_col, date_col], keep="last")
    out = out.sort_values([symbol_col, date_col]).reset_index(drop=True)

    out["daily_return"] = out.groupby(symbol_col, sort=False)[close_col].pct_change()
    out["rolling_volatility"] = out.groupby(symbol_col, sort=False)["daily_return"].transform(
        lambda s: s.rolling(window, min_periods=window).std(ddof=1) * np.sqrt(252)
    )
    out["running_peak"] = out.groupby(symbol_col, sort=False)[close_col].cummax()
    out["drawdown"] = out[close_col] / out["running_peak"] - 1

    available = out["rolling_volatility"].notna()
    flagged = available & (out["rolling_volatility"] >= vol_threshold)
    out["risk_flag"] = np.select(
        [~available, flagged], ["INSUFFICIENT_HISTORY", "HIGH_VOLATILITY"], default="NORMAL"
    )
    out["risk_reason"] = np.select(
        [~available, flagged],
        [
            f"Requires {window} valid daily-return observations; volatility unavailable",
            f"Annualized rolling volatility >= {vol_threshold:.1%}",
        ],
        default=f"Annualized rolling volatility below {vol_threshold:.1%}",
    )
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--date-col", default="Date")
    parser.add_argument("--symbol-col", default="Symbol")
    parser.add_argument("--close-col", default="Close")
    parser.add_argument("--window", type=int, default=20)
    parser.add_argument("--vol-threshold", type=float, default=0.03)
    args = parser.parse_args()

    data = pd.read_csv(args.input)
    metrics = analyze(data, args.date_col, args.symbol_col, args.close_col,
                      args.window, args.vol_threshold)
    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    metrics.to_csv(destination, index=False)
    print(f"Exported {len(metrics):,} valid records to {destination}")


if __name__ == "__main__":
    main()
