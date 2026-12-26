# AS-IS / TO-BE and Gap Analysis
## AS-IS
1. Download an exchange report manually.
2. Inspect raw rows and columns.
3. Calculate returns/volatility/drawdown separately in spreadsheets.
4. Risk interpretation and source provenance may be inconsistent.
## TO-BE
1. Download real official market data and log its provenance.
2. Run a repeatable validation and analysis script.
3. Review quality checks and metrics.
4. Inspect flags with thresholds and explanations.
5. Import CSV into Power BI.
6. Display source period, window, threshold, and limitations.
## Gaps addressed
Manual calculations→repeatable pipeline; raw rows→risk metrics; opaque alert→rule+reason; unclear quality→validation; missing provenance→source log.
## Remaining gaps
Public data lacks client holdings/leverage/margin balances. Actual broker margin logic, live feeds, portfolio concentration, and production alerting remain out of scope.
