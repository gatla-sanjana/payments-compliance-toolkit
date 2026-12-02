# Payments Compliance & Monitoring Toolkit

A small learning project in two parts, built to practise payments topics (PSD2 / ZADiG 2018, SEPA and instant payments, SWIFT, TARGET2/T2S) with Python, SQL and Excel.

> **All data is simulated or invented.** No real bank, customer or payment data is used. The provider scores in Part 1 are made up for illustration, and the checklist is my own simplified summary of public rules. **It is not legal or compliance advice.**

## Part 1 - Compliance maturity checker
- `data/requirements.csv`: 20 requirements with a source (PSD2 / ZADiG 2018, SEPA Instant, SWIFT CSP, DORA, settlement practice) and a weight from 1 to 3.
- `data/provider_assessments.csv`: invented scores (0 to 3) for three fictional providers.
- `score_compliance.py` calculates weighted maturity = sum(score x weight) / (3 x sum of weights), grades it (High 80%+, Medium 60-79.9%, Low below 60%) and lists the top gaps.

Result on the sample data:

| Provider | Maturity | Grade |
|---|---|---|
| Provider_A | 86.4% | High |
| Provider_B | 65.9% | Medium |
| Provider_C | 37.9% | Low |

The biggest gap for every provider is the 10-second target for instant payments (R12).

## Part 2 - Payment monitoring
- `generate_payments_data.py` creates about 20,000 simulated payments over 30 days (card, SEPA credit transfer, SEPA Instant, SWIFT). I added some patterns on purpose so the analysis has something to find: a slow night window for instant payments, bursts of small instant payments from four accounts, and five very large payments.
- `sql/queries.sql` holds six SQL queries (failure rate, instant-payment speed by hour, failure reasons, daily volume, largest payments, velocity flags using a window function).
- `analyse_payments.py` runs them with SQLite, writes `output/payments_compliance_report.xlsx` and `output/payments_dashboard.png`.

What the analysis finds (on the simulated data):
- Card and SEPA Instant have the highest failure rates (about 2.9% and 2.8%); SEPA credit transfers the lowest (about 1.1%).
- Instant payments meet the 10-second target about 99% of the time, but only about 53-58% of the time between 02:00 and 03:59. This is the injected maintenance window, and it would be an R12 finding.
- Four accounts made 14 instant payments within 10 minutes, a pattern worth a fraud review (R16).
- The five largest payments are all instant payments above EUR 150,000, which would be reviewed against limits and monitoring rules.

## How to run
```
pip install -r requirements.txt
python score_compliance.py
python generate_payments_data.py
python analyse_payments.py
```

## Limits
- Simulated data shows how the method works, not how real providers behave.
- The checklist is simplified. A real assessment uses the full legal texts and supervisor guidance.
- Scores are subjective judgements; in practice they come from evidence such as policies, test results and interviews.
- A Power BI dashboard is a natural next step. The CSV and Excel files in `data/` and `output/` can be loaded directly.

## Files
`docs/payments_overview.md` is a short note on how the payment pieces fit together.
