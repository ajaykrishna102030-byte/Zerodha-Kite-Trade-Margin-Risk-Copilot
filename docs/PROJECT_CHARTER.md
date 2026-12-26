# Project Charter
**Problem:** Raw public exchange market data can be difficult for retail users to interpret for volatility and drawdown.
**Objective:** Build a reproducible, explainable historical risk indicator pipeline from official market data.
**Stakeholders:** Retail user, product owner, BA, market-data analyst, risk/compliance reviewer, developer, dashboard consumer.
**Scope:** Historical data ingestion, validation, return/volatility/drawdown metrics, transparent rule flags, CSV export, BA documentation.
**Out of scope:** Private Zerodha account data, client-specific margin balance, live trading/API, order execution, financial advice, production alerting.
**Success:** Source provenance recorded; input quality checked; calculations reproducible; flags explainable; test cases reviewed; limitations clearly disclosed.
