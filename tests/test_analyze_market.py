"""Unit tests for the historical market-risk analyzer."""
import unittest

import pandas as pd

from src.analyze_market import analyze


class AnalyzeTests(unittest.TestCase):
    def sample(self):
        return pd.DataFrame({
            "Date": ["2025-01-03", "2025-01-01", "2025-01-02", "2025-01-01"],
            "Symbol": ["ABC", "ABC", "ABC", "XYZ"],
            "Close": [110, 100, 105, 50],
        })

    def test_sorts_and_keeps_symbols_separate(self):
        result = analyze(self.sample(), window=2)
        abc = result[result.Symbol == "ABC"]
        self.assertEqual(abc.Date.tolist(), sorted(abc.Date.tolist()))
        self.assertEqual(result[result.Symbol == "XYZ"].iloc[0].running_peak, 50)

    def test_return_and_drawdown(self):
        result = analyze(self.sample(), window=2)
        abc = result[result.Symbol == "ABC"].reset_index(drop=True)
        self.assertAlmostEqual(abc.loc[1, "daily_return"], 0.05)
        self.assertAlmostEqual(abc.loc[2, "drawdown"], 0.0)

    def test_initial_history_is_unknown_not_normal(self):
        result = analyze(self.sample(), window=2)
        self.assertEqual(result.iloc[0].risk_flag, "INSUFFICIENT_HISTORY")
        self.assertTrue(result.iloc[0].rolling_volatility != result.iloc[0].rolling_volatility)

    def test_bad_rows_and_duplicate_date(self):
        data = pd.DataFrame({
            "Date": ["2025-01-01", "2025-01-01", "bad", "2025-01-02"],
            "Symbol": ["ABC", "ABC", "ABC", "ABC"],
            "Close": [100, 101, 105, -2],
        })
        result = analyze(data)
        self.assertEqual(len(result), 1)
        self.assertEqual(result.iloc[0].Close, 101)

    def test_missing_columns_raise_clear_error(self):
        with self.assertRaisesRegex(ValueError, "Missing columns"):
            analyze(pd.DataFrame({"Date": ["2025-01-01"]}))

    def test_invalid_window_and_threshold(self):
        with self.assertRaises(ValueError):
            analyze(self.sample(), window=1)
        with self.assertRaises(ValueError):
            analyze(self.sample(), vol_threshold=-0.1)


if __name__ == "__main__":
    unittest.main()
