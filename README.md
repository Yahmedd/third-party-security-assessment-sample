# Third-party security assessment: sample (fictional companies)

[![Tests](https://github.com/Yahmedd/third-party-security-assessment-sample/actions/workflows/tests.yml/badge.svg)](https://github.com/Yahmedd/third-party-security-assessment-sample/actions/workflows/tests.yml)

A complete example of third-party risk management (TPRM): tiering the supplier inventory, a security questionnaire with evidence review, an ISO 27005 risk register, a PCI DSS service provider check and the findings report with its action plan. It is the work a GRC consultant does before a company signs with a new provider, and again at each review.

Velmora Payments, Clarivo HR and the other suppliers are fictional. All answers, evidence and findings are invented for this portfolio and do not describe any real organisation.

## Scenario

Velmora Payments, the fictional payment fintech from [iso27001-maturity-assessment-sample](https://github.com/Yahmedd/iso27001-maturity-assessment-sample), wants to move its HR and payroll to Clarivo HR, a SaaS provider. Clarivo would hold employee personal data, including bank details, and connect to Velmora's identity provider. Before signing, the security team assesses Clarivo and tells the HR Director whether to sign, and on which conditions.

Velmora also runs its payment platform on Nimbus Hosting, a cloud provider. Card data sits on that platform, so Nimbus is checked as a service provider under PCI DSS.

## What's inside

| File | Content |
|---|---|
| [`suppliers.csv`](suppliers.csv) | Supplier inventory with tiering criteria: data sensitivity, access level, business impact, support of a critical or important function (DORA), access to card data (PCI DSS 12.8.1) |
| [`questionnaire.csv`](questionnaire.csv) | 31 questions in 10 domains, each with its ISO 27001:2022 control, its NIS2 / DORA / GDPR reference, a weight (1 to 3) and the evidence expected |
| [`responses/clarivo-hr.csv`](responses/clarivo-hr.csv) | Clarivo's answers, whether each one was verified or only declared, the evidence reviewed, the assessor's comment and the required action |
| [`risks/clarivo-hr.csv`](risks/clarivo-hr.csv) | ISO 27005 risk register: 7 risk scenarios built from the findings, with likelihood, impact, treatment option, residual risk, owner and acceptance |
| [`pci/`](pci/) | PCI DSS v4.0.1 checks of Nimbus Hosting (requirements 12.8 and 12.9, AOC validity and scope) and the responsibility matrix for the 12 requirements |
| [`assess.py`](assess.py) | Python script (standard library only) that tiers the suppliers, scores the answers, rates the findings, checks the risk register against the risk criteria and writes the reports |
| [`report/supplier_tiering.md`](report/supplier_tiering.md) | Tier of each supplier and the assessment depth that goes with it |
| [`report/clarivo-hr_assessment.md`](report/clarivo-hr_assessment.md) | Generated report: decision, score by domain, findings with action plan and deadlines, all answers |
| [`report/clarivo-hr_assessment.html`](report/clarivo-hr_assessment.html) | Same report as a one-page HTML dashboard |
| [`report/clarivo-hr_risk_register.md`](report/clarivo-hr_risk_register.md) | Risk register with heat maps before and after treatment |
| [`report/nimbus-hosting_pci.md`](report/nimbus-hosting_pci.md) | PCI DSS service provider check and responsibility matrix |
| [`restitution-fr.md`](restitution-fr.md) | Note de restitution in French for the HR Director and the CISO |
| [`test_assess.py`](test_assess.py) | Unit tests for the tiering, scoring, decision and risk rules |

## Method

1. Score data sensitivity, access level and business impact from 0 to 3 to set the supplier's tier. A supplier that supports a critical or important function, or scores 7 or more, is Tier 1. Tier 1 gets the full questionnaire and an evidence review session; Tier 2 a short questionnaire; Tier 3 standard contract clauses only.
2. Send the questionnaire and collect evidence: certificates and their scope, audit report extracts, policies, contract clauses, product demos.
3. Mark each answer *Verified* (evidence seen) or *Declared* (the supplier's word only). A "Yes" without evidence earns 60% of the points.
4. Compute the weighted score per domain and overall. Risk per question = weight × missing points: High from 1.5, Medium from 0.6, Low below.
5. A weight-3 question answered No, or a score under 60%, blocks approval. High findings must be fixed or written into the contract before signature; Medium findings go into a dated remediation plan.
6. Turn the high and medium findings into risk scenarios and analyse them with ISO 27005: likelihood and impact from 1 to 4, evaluation against the risk criteria, a treatment option (modification, retention, avoidance or sharing) and the residual risk. A medium residual risk needs the risk owner's acceptance; a high one is not allowed.
7. For a provider that can affect card data, check PCI DSS requirement 12.8: the provider list, the written acknowledgement, due diligence, a yearly review of the Attestation of Compliance (AOC), and a responsibility matrix saying who owns each requirement.
8. Present the result to the business owner in plain language and schedule the next review according to the tier.

Each question carries its ISO 27001 control and, where one applies, the NIS2, DORA or GDPR article it answers to. The sources are listed below.

## Result for Clarivo HR

Clarivo is Tier 1, scores 75% and is approved with conditions. The three high findings are an ISO 27001 certificate whose scope leaves out the payroll module, a 72-hour incident notification where Velmora needs 24 hours, and a disaster recovery plan not tested since 2024. Seven answers rest on the supplier's word only.

The risk register turns the findings into 7 risks: 4 high and 3 medium before treatment. The contract clauses bring 4 of them down to low; the other 3 stay medium and the risk owners accept them.

## Result for Nimbus Hosting (PCI DSS)

5 checks met, 2 partial and 1 not met. Nimbus's AOC is valid but does not cover the managed database where Velmora keeps transaction data. Velmora must also plan the yearly AOC review and map its own share of the responsibility matrix.

## Next step: the DORA register

Once suppliers are assessed, DORA asks Velmora to keep a register of its ICT contracts. [dora-register-of-information](https://github.com/Yahmedd/dora-register-of-information) fills the official templates for the same company. It shows that all 4 critical functions depend on Nimbus Hosting once subcontractors are included.

## Sources

The questions and their references come from these texts.

Standards and regulation:

- ISO/IEC 27001:2022, Annex A controls 5.19 to 5.23 (supplier relationships, supplier agreements, ICT supply chain, monitoring of supplier services, cloud services), with the implementation guidance in ISO/IEC 27002:2022.
- ISO/IEC 27036 series, information security for supplier relationships.
- ISO/IEC 27005:2022, information security risk management: risk criteria, analysis, evaluation and the four treatment options.
- PCI DSS v4.0.1, requirement 12.8 (managing third-party service providers) and 12.9 (what service providers owe their customers), with the Attestation of Compliance for service providers.
- DORA, Regulation (EU) 2022/2554, Articles 28 to 30: ICT third-party risk, register of information, assessment before contracting and the clauses a contract must contain. Article 30(3) adds clauses for services that support critical or important functions, such as audit rights and exit strategies.
- NIS2, Directive (EU) 2022/2555, Article 21(2)(d) and 21(3): supply chain security and the assessment of each direct supplier's security practices.
- GDPR, Regulation (EU) 2016/679, Article 28 (processors) and Article 33(2) (a processor must notify the controller of a personal data breach without undue delay).

Guidance and industry practice:

- EBA Guidelines on outsourcing arrangements (EBA/GL/2019/02), for due diligence before signing and for identifying critical or important functions.
- ENISA, Good Practices for Supply Chain Cybersecurity.
- CNIL, Guide du sous-traitant, for the GDPR processor questions.
- Shared Assessments SIG and the Cloud Security Alliance CAIQ, the questionnaires most used in industry. This questionnaire is a much shorter one built on the same domains.

Client requirements used as the yardstick for Clarivo:

| Requirement | Where it comes from |
|---|---|
| Incident notification within 24 hours | Velmora is a financial entity under DORA and has its own short deadline to report major ICT incidents, so it needs its suppliers to warn it fast |
| Data in the EU/EEA | Velmora's data protection policy, to avoid transfers under GDPR Chapter V |
| Critical vulnerabilities fixed within 15 days | Velmora's own vulnerability management policy, applied to its suppliers |
| RTO 24 h and RPO 4 h for payroll | Agreed with the HR team. Payroll runs monthly, so a one-day outage is acceptable; payroll is not one of the vital activities in the [BIA](https://github.com/Yahmedd/iso27001-maturity-assessment-sample/tree/main/continuity) |
| Log retention of 12 months | Velmora's logging standard, so supplier logs can support an investigation |

## Design choices

- A questionnaire records what the supplier says, so each answer is marked verified or declared and a declared "Yes" scores 60%. The report counts the declared answers so the reader sees how much of the score rests on trust.
- Weight 3 goes to the requirements that would make the contract unacceptable on their own for this kind of data: certification scope, admin MFA, encryption, data location, the DPA, penetration testing and incident notification.
- High findings must be fixed or written into the contract before signature, because the client has little leverage once the contract is signed. Medium findings get 90 days and low findings wait for the next review.
- Assessment depth follows the tier. A full assessment of a marketing agency that holds no data would waste everyone's time, so Tier 3 suppliers only get standard clauses.
- Only one rule blocks approval outright: a weight-3 question answered No. The business owner decides the rest with the security team.

## Limits

- Companies, answers and evidence are invented. The thresholds (60% and 80%, the severity bands, the 60% for declared answers) are starting values that a real client would set from its risk appetite.
- 31 questions fit a mid-size SaaS supplier. A cloud host or a payment processor would need a longer questionnaire and, under DORA, an exit plan tested in practice.
- The PCI DSS part covers the customer's duties toward a service provider. It is not a full PCI DSS assessment of Velmora.
- The assessment is a point-in-time review. It does not cover continuous monitoring (security ratings, breach news) or the supplier's financial health. Concentration risk across suppliers (DORA Article 29) is covered in the DORA register above.

## Run it

```bash
python assess.py            # writes the reports in report/
python -m unittest          # runs the tests
```

To assess another supplier, copy `responses/clarivo-hr.csv`, fill it in and run `python assess.py responses/<supplier>.csv --supplier "<Supplier name>"`. The script stops with a clear message if an answer, an evidence status or a question id is invalid.

Author: Ahmed Mejbri, Security Engineer (ISO 27001 GRC + infrastructure security).
