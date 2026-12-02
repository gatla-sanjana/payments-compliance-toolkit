
# Regulatory Mapping – Payments Compliance Toolkit

## 1. Purpose

This document maps the 20 illustrative assessment requirements in the Payments Compliance Toolkit to relevant European payment regulations, Austrian legislation and industry frameworks.

The mapping explains why each control matters and how it relates to payment operations, compliance and operational risk.

This is an educational portfolio project. It is not a legal opinion or a confirmation that any real payment service provider complies with the requirements.

## 2. Regulatory and Industry Frameworks

### 2.1 PSD2 – Payment Services Directive

PSD2 (Directive (EU) 2015/2366) establishes rules for payment services in the European Union.

Relevant topics include:
- Strong Customer Authentication (SCA).
- Secure communication and open banking access.
- Payment service user protection.
- Operational and security risk management.
- Fraud reporting and incident notification.

Official reference:
https://eur-lex.europa.eu/eli/dir/2015/2366/oj

### 2.2 ZaDiG 2018 – Austrian Payment Services Act

The Zahlungsdienstegesetz 2018 (ZaDiG 2018) is Austria's national payment services legislation implementing PSD2.

It provides the Austrian legal framework for payment service providers and relevant payment services.

Official reference:
https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20010182

### 2.3 EU Instant Payments Regulation

Regulation (EU) 2024/886 introduces requirements for instant credit transfers in euro.

Important topics include:
- Sending and receiving instant euro credit transfers.
- Completion within 10 seconds.
- Charges not higher than corresponding standard credit transfers.
- Verification of Payee (VoP).
- Periodic screening of payment service users against targeted financial restrictive measures.

The regulation has different implementation deadlines depending on the type and location of the payment service provider.

Official reference:
https://eur-lex.europa.eu/eli/reg/2024/886/oj

### 2.4 DORA – Digital Operational Resilience Act

Regulation (EU) 2022/2554 establishes digital operational resilience requirements for financial entities within its scope.

Relevant topics include:
- ICT risk management.
- ICT incident management and reporting.
- Digital operational resilience testing.
- Third-party ICT risk management.
- Business continuity and recovery arrangements.

Official reference:
https://eur-lex.europa.eu/eli/reg/2022/2554/oj

### 2.5 SWIFT Customer Security Programme

SWIFT's Customer Security Programme (CSP) provides a security framework for organisations using SWIFT.

Its Customer Security Controls Framework covers areas such as:
- Securing the operating environment.
- Restricting and managing access.
- Protecting credentials.
- Detecting unusual activity.
- Incident response and security monitoring.

The applicable controls depend on the organisation's SWIFT connectivity and environment.

Official reference:
https://www.swift.com/myswift/customer-security-programme

### 2.6 Eurosystem TARGET Services

TARGET Services provide European financial market infrastructure.

Relevant services include:
- T2: Real-time gross settlement of payments and central liquidity management.
- T2S: Securities settlement.
- TIPS: Instant payment settlement.

TARGET2 was replaced by T2 in March 2023. The project therefore uses current terminology when discussing these services.

Official reference:
https://www.ecb.europa.eu/paym/target/html/index.en.html

## 3. Mapping of Project Requirements

| Requirement IDs | Assessment area | Framework | Control purpose |
|---|---|---|---|
| R01–R03 | Authentication | PSD2 / ZaDiG 2018 | Assess SCA, exemptions and dynamic linking |
| R04 | Open banking | PSD2 / ZaDiG 2018 | Assess secure access for authorised third-party providers |
| R05–R07 | Incident management, risk and reporting | PSD2 / ZaDiG 2018 | Assess operational risk processes, incident reporting and fraud statistics |
| R08–R10 | Customer protection | PSD2 / ZaDiG 2018 | Assess safeguarding, complaints and customer information |
| R11–R14 | Instant payments | Regulation (EU) 2024/886 | Assess availability, execution time, charges and Verification of Payee |
| R15 | Sanctions screening | Regulation (EU) 2024/886 | Assess periodic screening against targeted financial restrictive measures |
| R16 | Fraud monitoring | Operational risk practice | Assess real-time fraud detection and monitoring capabilities |
| R17 | Resilience | DORA | Assess business continuity and recovery testing |
| R18 | Payment infrastructure security | SWIFT CSP | Assess access controls and protection of SWIFT-related infrastructure |
| R19 | Clearing and settlement | Eurosystem TARGET Services | Assess reconciliation of relevant payment and settlement positions |
| R20 | Records and audit trails | General good practice | Assess traceability and retrieval of payment records |

## 4. Important Regulatory Interpretation Notes

### Strong Customer Authentication

PSD2 Article 97 establishes SCA requirements for relevant account access and electronic payment transactions. Remote electronic payments require dynamic linking to the specific amount and payee.

### Instant Payment Execution

The Instant Payments Regulation establishes a 10-second execution requirement for covered instant credit transfers. Monitoring should identify delays, failed transactions and cases where funds are not made available within the required period.

### Verification of Payee

Verification of Payee helps identify discrepancies between the account identifier and the intended payee name before a payment is authorised.

### Sanctions Screening

The Instant Payments Regulation includes periodic screening of payment service users against targeted financial restrictive measures, at least daily and following relevant changes to those measures. This should not be interpreted as removing other applicable sanctions or anti-money-laundering obligations.

### Digital Operational Resilience

DORA provides a framework for managing ICT-related risks and strengthening the operational resilience of financial entities within its scope.

### SWIFT Security

SWIFT CSP controls apply to relevant SWIFT users and their connected environments. They should not automatically be treated as universal requirements for every payment provider.

### TARGET Services

T2 is the Eurosystem's current real-time gross settlement service. T2S is used for securities settlement, while TIPS supports instant payment settlement.

## 5. Project Limitations

- The mapping is a simplified educational interpretation of selected frameworks.
- It is not a complete legal obligations register.
- Applicability depends on the type of institution, services offered, jurisdiction and relevant exemptions.
- Some controls are project-defined operational practices rather than direct statutory obligations.
- The project does not assess actual legal compliance.
- Regulatory references should be checked against current official legislation and guidance before real-world use.

## 6. Conclusion

This regulatory mapping connects the project's assessment checklist to relevant European and Austrian payment frameworks.

It provides a foundation for understanding how regulatory expectations can be translated into operational controls, monitoring activities and risk assessment procedures.
