
# Methodology – Payments Compliance Assessment

## 1. Purpose

This methodology explains how the Payments Compliance Toolkit evaluates the compliance maturity of fictional payment service providers.

The assessment uses a weighted checklist covering selected requirements and operational practices related to PSD2, ZADiG 2018, SEPA Instant Payments, DORA, SWIFT security and clearing and settlement operations.

The project is designed as an educational portfolio exercise. It does not represent an actual regulatory inspection or an assessment of real financial institutions.

## 2. Assessment Scope

The checklist contains 20 requirements grouped into the following areas:

- Authentication
- Open banking
- Incident management
- Risk management
- Reporting
- Customer protection
- Instant payments
- Fraud monitoring
- Resilience
- Security
- Clearing and settlement
- Records and audit trails

Each requirement has a reference source and a weight reflecting its relative importance within this illustrative assessment.

## 3. Scoring Framework

Each provider is assigned a score for every requirement using the following scale:

| Score | Assessment |
|---|---|
| 0 | Not in place |
| 1 | Partly implemented or ad hoc |
| 2 | Largely implemented |
| 3 | Fully implemented and tested |

These scores are illustrative inputs. They are not based on verified evidence from real payment providers.

## 4. Weighting Approach

Each requirement is assigned a weight between 1 and 3:

- Weight 1: Lower relative importance
- Weight 2: Medium relative importance
- Weight 3: Higher relative importance

The weighting approach gives greater influence to requirements considered more significant within the project's assessment framework.

## 5. Maturity Calculation

The weighted maturity percentage is calculated using:

Maturity (%) = [Sum of (Requirement Score × Requirement Weight) / (3 × Sum of Requirement Weights)] × 100

The maximum possible score for each requirement is 3.

The calculation is performed separately for each provider.

## 6. Maturity Classification

The project uses the following illustrative maturity thresholds:

| Maturity Percentage | Classification |
|---|---|
| 80% or above | High |
| 60% to 79.9% | Medium |
| Below 60% | Low |

These categories are project-defined analytical classifications, not official regulatory ratings.

## 7. Gap Analysis

For each provider, the toolkit calculates the weighted gap between the assigned score and the maximum possible score.

Gap Points = (3 − Requirement Score) × Requirement Weight

Requirements with the largest gap points are prioritised for further review.

The Python script identifies the five largest gaps for each provider.

## 8. Data and Tools

The assessment uses the following project files:

- `data/requirements.csv`: Assessment requirements, reference sources and weights.
- `data/provider_assessments.csv`: Illustrative provider scores.
- `score_compliance.py`: Calculates maturity percentages, classifications and gaps.

Python and Pandas are used for data processing and calculations. Matplotlib is used to generate a maturity comparison chart.

## 9. Limitations

- All provider names and assessment scores are fictional.
- Scores are illustrative and are not supported by actual provider documentation or audit evidence.
- The checklist is a simplified selection of compliance and operational topics.
- The assessment does not establish legal compliance or regulatory approval.
- Regulatory references should be checked against the applicable legislation and official guidance before any real-world use.

## 10. Conclusion

The methodology provides a structured and repeatable approach to comparing illustrative payment provider maturity levels, identifying potential control gaps and prioritising areas for further investigation.

The results should be interpreted as analytical examples for learning and portfolio demonstration, not as conclusions about actual payment institutions.
