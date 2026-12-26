# Dashboard Specification (Power BI-ready)
## Market Risk Overview
KPI cards: latest data date, symbols analyzed, high-volatility symbols, mean rolling volatility. Visuals: close-price trend, rolling volatility trend, table of symbol/date/return/volatility/drawdown/flag/reason. Slicers: symbol, date, flag.
## Drawdown & Risk Review
Drawdown timeline, worst historical drawdowns, volatility episodes, data quality/source metadata.
## KPI definitions
Daily return = current close / previous close − 1. Annualized rolling volatility = rolling standard deviation × sqrt(252). Drawdown = close / running peak − 1. Flag rate = high-volatility observations / valid observations.
Display data source, period, window, threshold, and public-data-only/no-broker-margin limitation prominently.
