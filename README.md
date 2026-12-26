# Zerodha Kite — AI Trade & Margin Risk Copilot

Business Analyst + data/AI portfolio case study using public historical market data. This is not an official Zerodha product.

## Problem
Retail traders may need clearer explanations of historical volatility and drawdown. This prototype transforms official exchange data into explainable risk indicators.

## Data scope
Uses public historical NSE market data only. It does not access private Zerodha/Kite accounts, customer holdings, live APIs, or actual customer margin balances. Public price data cannot reproduce broker-specific margin calculations.

Official source links:
- NSE raw/historical market data: https://data.nseindia.com/raw-data
- NSE reports: https://www.nseindia.com/all-reports
- SEBI equity cash market information: https://www.sebi.gov.in/curation/equity_cash_market.html

Download genuine data from the source and record its exact filename, segment, date range, download date, and terms in `data/SOURCE_LOG.md`. Put the real file in `data/raw/`. No synthetic market rows are included.

## Features
- Input checks for date, symbol, and positive close price
- Daily returns, rolling annualized volatility, running peak, and drawdown
- Configurable volatility flag with an explanation; insufficient history is labeled explicitly
- CSV output suitable for Power BI
- BA artifacts: charter, requirements, user stories, AS-IS/TO-BE, gap analysis, RTM, test cases, dashboard specification

## Test
\`\`\`bash\npython -m unittest discover -s tests -v\n\`\`\`\n\n## Run\n```bash
pip install -r requirements.txt
python src/analyze_market.py --input data/raw/YOUR_NSE_FILE.csv --output outputs/daily_risk_metrics.csv
```
Default input columns: `Date`, `Symbol`, `Close`. For alternate source headers, pass `--date-col`, `--symbol-col`, and `--close-col`.

## Limitations
Educational risk monitoring only—not investment advice, a broker margin engine, live trading, or production risk service. Thresholds are illustrative and need independent review.