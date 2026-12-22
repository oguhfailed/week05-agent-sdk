# Sales Report

Revenue per row = quantity x price. All amounts are in EUR (the price column is taken to be in EUR).

## 1. Total revenue per week

| Week  | Dates covered            | Units sold | Revenue (EUR) |
|-------|--------------------------|-----------:|--------------:|
| week1 | 2026-11-30 to 2026-12-04 | 22         | 555.00        |
| week2 | 2026-12-07 to 2026-12-11 | 24         | 605.00        |
| week3 | 2026-12-14 to 2026-12-18 | 5          | 115.00        |
| week4 | 2026-12-21 to 2026-12-25 | 29         | 749.00        |
| **Total** |                      | **80**     | **2,024.00**  |

## 2. Best-selling and worst-selling product (all four weeks, by revenue)

| Product     | Units sold | Revenue (EUR) |
|-------------|-----------:|--------------:|
| Wool scarf  | 28         | 980.00        |
| Wool hat    | 27         | 594.00        |
| Mittens     | 25         | 450.00        |

- **Best-selling:** Wool scarf, with 980.00 EUR.
- **Worst-selling:** Mittens, with 450.00 EUR.

## 3. Unusual week

Week3 stands out. It brought in 115.00 EUR, about 19% of week2 (605.00 EUR) and about 15% of week4 (749.00 EUR). Units fell to 5, against 22 to 29 in the other weeks. Week3 still had five sales rows, so the drop came from lower quantities, not fewer transactions. Two rows were very small: a scarf sale with quantity 1 and a 0-quantity scarf row on 2026-12-17, which may point to a sales gap or a stock problem. Possible reasons include stock shortages, a supplier delay, weather, a competitor promotion, or a recording gap. The data alone does not show the real cause; these are only possibilities that would need checking against inventory and sales records.

Note: the week4 file includes dates from 2026-12-23 to 2026-12-25, which are after today's date (2026-12-22). These rows were included as given, but they should be checked for date entry errors or pre-orders.
