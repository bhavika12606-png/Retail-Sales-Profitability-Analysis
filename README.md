# Retail Profitability Project

## Purpose
Simulated analysis of fictional retail data to recommend three margin improvements with quantified illustrative impacts.

## Inputs
- `data/retail-sales-raw.csv`: original 525-row dataset.
- `data/data-dictionary.csv`: supplied field definitions.

## Cleaning
- Remove repeated `order_id` rows, keeping the first copy.
- Parse dates and exclude invalid dates.
- Exclude missing `unit_price` values; do not impute.
- Standardise category and region casing.
- Keep the returned flag. Headline net sales and profit exclude returned records.

## Baseline
- Valid records: 483
- Non-returned records: 444
- Net sales: 699,180.00
- Cost: 454,517.12
- Gross profit: 244,662.88
- Gross margin: 34.99%

## Ranked recommendations and assumptions
1. Reduce/recover 20% of returned-sales exposure. Using 20% of observed gross profit on returned records: 4,113.44.
2. Improve Office category margin by 2 percentage points on current non-returned Office sales: 3,448.40.
3. Improve South region margin by 1 percentage point on current non-returned South sales: 1,424.00.

Combined illustrative impact: 8,985.84. These are scenarios, not guarantees. They assume volume and other costs remain constant and exclude implementation costs.

## Validation
See `validation/validation-template-completed.csv` for normal input, missing price and invalid date/duplicate ID cases.

## Limitations
Synthetic practice data; currency unspecified; no supplier, discount, customer or return-reason fields. Returned records are excluded from headline net sales/profit. Validate assumptions before implementing actions.

## Reproduction
Run `python analysis/profitability-analysis.py` from the project root.
