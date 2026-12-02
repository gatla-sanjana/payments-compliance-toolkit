# How the main payment pieces fit together (short note)

Written as a study note for this project. Rewrite it in your own words before you use it in an interview.

| Piece | What it is | Role in this project |
|---|---|---|
| **PSD2 / ZADiG 2018** | EU payment services law (ZADiG 2018 is the Austrian law that applies it). Covers strong customer authentication, open access for third-party providers, incident reporting and customer protection. | Checklist items R01-R10 |
| **SEPA Credit Transfer** | Standard euro bank transfer across SEPA countries. Usually settles within a business day. | `SEPA_CT` in the payment data |
| **SEPA Instant / Instant Payments Regulation** | Euro credit transfers completed within seconds, 24/7/365. The regulation requires euro-area providers to offer them, to offer verification of payee and to keep charges in line with standard transfers. | `SEPA_INSTANT`, items R11-R16, the 10-second test |
| **SWIFT** | A secure messaging network that banks use to send payment instructions. It carries messages; it does not settle the money itself. | `SWIFT` in the payment data, item R18 |
| **TARGET2 (now called T2) and T2S** | Eurosystem services for settling payments between banks in central bank money (T2) and securities (T2S). TARGET2 was replaced by T2 in March 2023, but the job market still uses the old name. | Item R19 (reconciliation) |
| **Card payments** | Payments through card schemes; the cardholder is authenticated (SCA) at checkout. | `CARD` in the payment data |
| **Request-to-pay and the digital euro** | Newer topics: a payee asks the payer to pay via their bank app, and the ECB's proposed digital form of the euro. | Not modelled; mentioned for context |

Why the project is built this way: consulting teams are often asked to (1) assess how well a client meets regulatory requirements and (2) monitor payment data for problems. Part 1 is the first task and Part 2 is the second.
