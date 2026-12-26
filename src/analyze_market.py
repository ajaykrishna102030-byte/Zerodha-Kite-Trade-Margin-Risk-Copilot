"""Public historical market-risk metrics. Not broker margin calculation or investment advice."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd


def analyze(df, date_col="Date", symbol_col="Symbol", close_col="Close",
            window=20, vol_threshold=0.03):
    if window < 2:
        raise ValueError("window must be >= 2")
    if vol_threshold < 0:
        raise ValueError("vol_threshold must be >= 0")
    required = [date_col, symbol_col, close_col]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns {missing}; map source headers with CLI options.")

    out = df[required].copy()
    out[date_col] = pd.to_datetime(out[date_col], errors="coerce")
    out[symbol_col] = out[symbol_col].astype("string").str.strip()
    out[close_col] = pd.to_numeric(out[close_col], errors="coerce")
    # Invalid values are excluded, never imputed. Record the source file and cleaning policy.
    out = out.dropna(subset=required)
    out = out[(out[symbol_col] != "") & (out[close_col] > 0)]
    out = out.drop_duplicates([symbol_col, date_col], keep="last")
    out = out.sort_values([symbol_col, date_col]).reset_index(drop=True)

    out["daily_return"] = out.groupby(symbol_col)[close_col].pct_change()
    min_periods = max(2, window // 2)
    out["rolling_volatility"] = out.groupby(symbol_col)["daily_return"].transform(
        lambda series: series.rolling(window, min_periods=min_periods).std() * np.sqrt(252)
    )
    out["running_peak"] = out.groupby(symbol_col)[close_col].cummax()
    out["drawdown"] = out[close_col] / out["running_peak"] - 1
    out["risk_flag"] = np.where(
        out["rolling_volatility"] >= vol_threshold, "HIGH_VOLATILITY", "NORMAL"
    )
    out["risk_reason"] = np.where(
        out["risk_flag"] == "HIGH_VOLATILITY",
        f"Annualized rolling volatility >= {vol_threshold:.1%}",
        f"Volatility below {vol_threshold:.1%} or window not yet available"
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
