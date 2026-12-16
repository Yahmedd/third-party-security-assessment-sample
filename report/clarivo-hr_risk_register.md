# Supplier risk register: Clarivo HR

> Fictional companies and data, created for portfolio purposes only.

Risks built from the assessment findings and analysed with the ISO/IEC 27005:2022 process: identification, analysis (likelihood × impact on a 1 to 4 scale), evaluation against the risk criteria, then treatment and acceptance.

**Risk criteria:** Low (1-3) is accepted. Medium (4-6) is accepted only with the risk owner's signed acceptance and a review date. High (8-9) and Critical (12-16) must be treated before signature.

## Register

| ID | Scenario | Findings | Initial | Treatment | Residual | Owner | Acceptance |
|---|---|---|---|---|---|---|---|
| R-01 | An attacker breaches the payroll module and steals employee records including bank details. The module sits outside Clarivo's certified ISMS and support staff are not background checked. | GOV-01; GOV-04; HR-01 | High (2×4) | Modification; Sharing: Contract commitment to bring the payroll module into the ISO 27001 scope at the next surveillance audit and to extend background checks; liability and breach cost clause in the contract | Medium (1×4) | HR Director | Accepted |
| R-02 | Clarivo detects a breach of Velmora data but warns Velmora after 72 hours. | INC-01 | High (3×3) | Modification: Contract clause requiring notification within 24 hours of detection with a named contact on each side | Low (1×3) | CISO | Not needed |
| R-03 | A disaster at Clarivo stops payroll for longer than planned because the recovery plan was never tested. | BCM-02; BCM-03 | Medium (2×3) | Modification; Retention: Contract commitment to a DR test within 90 days of signature; Velmora keeps a manual payroll fallback based on the last pay file | Low (1×3) | HR Director | Not needed |
| R-04 | A Clarivo account of a former Velmora employee stays active because accounts are managed outside Velmora's identity provider. | IAM-01; IAM-03 | High (3×3) | Modification: Enterprise plan with SAML SSO written into the contract so leavers lose access when their Velmora account is disabled | Low (1×3) | CISO | Not needed |
| R-05 | An attacker exploits a critical vulnerability in the Clarivo platform during the 30 days allowed by its policy. | DEV-03; DEV-01 | High (2×4) | Modification: Contract clause requiring critical vulnerabilities to be fixed within 15 days and the scanning results to be shared yearly | Medium (1×4) | CISO | Accepted |
| R-06 | Velmora data remains in Clarivo backups long after the contract ends. | DATA-05 | Medium (2×2) | Modification: Contract clause with a maximum backup retention and a written deletion certificate | Low (1×2) | HR Director | Not needed |
| R-07 | Velmora cannot check Clarivo's controls or its subprocessors because on-site audits are refused. | CON-01; SUP-01 | Medium (2×2) | Retention: Accept certificates and test summaries for now; negotiate an audit right after a major incident or a regulator's request | Medium (2×2) | CISO | Accepted |

## Before treatment

| Impact \ Likelihood | 1 Unlikely | 2 Possible | 3 Likely | 4 Almost certain |
|---|---|---|---|---|
| 4 Critical |   | R-01, R-05 |   |   |
| 3 Serious |   | R-03 | R-02, R-04 |   |
| 2 Significant |   | R-06, R-07 |   |   |
| 1 Minor |   |   |   |   |

## After treatment

| Impact \ Likelihood | 1 Unlikely | 2 Possible | 3 Likely | 4 Almost certain |
|---|---|---|---|---|
| 4 Critical | R-01, R-05 |   |   |   |
| 3 Serious | R-02, R-03, R-04 |   |   |   |
| 2 Significant | R-06 | R-07 |   |   |
| 1 Minor |   |   |   |   |

## Coverage

Every high and medium finding is linked to a risk.
