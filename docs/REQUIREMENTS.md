# Requirements
## Business
- BR1: Turn trusted public historical market data into an understandable risk overview.
- BR2: Provide explainable, configurable flags rather than black-box recommendations.
- BR3: Track source, date range, and calculation settings.
- BR4: Clearly disclose that this is not broker-specific margin advice.
## Functional
- FR1 Load exchange CSV.
- FR2 Validate date, symbol, close columns.
- FR3 Detect invalid and duplicate records.
- FR4 Sort symbol/date records.
- FR5 Calculate daily returns.
- FR6 Calculate rolling annualized volatility.
- FR7 Calculate running peak and drawdown.
- FR8 Flag configured volatility threshold and explain reason.
- FR9 Export CSV retaining symbol/date.
- FR10 Allow CLI column mapping.
## NFR
Repeatable runs, clear errors, no silent imputation, documented provenance, interpretable rules.
## Acceptance
Missing columns produce clear error; invalid/nonpositive prices are excluded not imputed; output preserves identifiers; flags match threshold; same input/settings reproduce same output.
