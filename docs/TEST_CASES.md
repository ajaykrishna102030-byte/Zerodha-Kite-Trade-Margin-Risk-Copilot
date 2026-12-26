# Test Cases
| ID | Scenario | Expected | Status |
|---|---|---|---|
| TC01 | Run on genuine NSE CSV | Sorted output with risk metrics | Pending real data |
| TC02 | Missing required column | Clear error lists missing field | Pending execution |
| TC03 | Bad dates, missing/nonpositive closes, duplicate symbol/date | Invalids excluded and policy documented; no imputation | Pending; audit reporting can be improved |
| TC04 | Compare return against manual consecutive price calculation | Same percentage return | Pending execution |
| TC05 | Change volatility threshold | Flags and reasons update consistently | Pending execution |
| TC06 | Review provenance and scope labels | Source/date/limitations visible | Documentation prepared |
**Do not claim tests passed until run on a genuine source dataset.**
