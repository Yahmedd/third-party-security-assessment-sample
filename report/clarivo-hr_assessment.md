# Third-party security assessment: Clarivo HR

> Fictional companies and data, created for portfolio purposes only.

**Client:** Velmora Payments · **Tier:** 1 · **Questions:** 31  
**Weighted score:** 75%  
**Findings:** 3 high, 9 medium, 3 low  
**Answers backed only by the supplier's word:** 7  
**Decision:** Approved with conditions. High findings must be fixed or written into the contract before signature. Medium findings go into a remediation plan with dated commitments.

## Score by domain

| Domain | Score | Findings |
|---|---|---|
| Governance | 59% | 2 |
| People | 55% | 2 |
| Access control | 80% | 2 |
| Data protection | 92% | 1 |
| Secure development | 74% | 2 |
| Logging and monitoring | 90% | 1 |
| Incident management | 52% | 2 |
| Continuity | 60% | 1 |
| Supply chain | 60% | 1 |
| Contract and exit | 80% | 1 |

## Findings and action plan

| # | Severity | Question | Finding | Required action | Deadline | References |
|---|---|---|---|---|---|---|
| BCM-02 | High | Do you have a disaster recovery plan tested in the last 12 months? | A DR plan exists but has not been tested since 2024. | Commit in the contract to a DR test within 90 days of signature and share the results. | Before signature (fix or contract clause) | A.5.30; NIS2 Art. 21(2)(c) |
| GOV-01 | High | Do you hold an ISO/IEC 27001 certification whose scope covers the service you provide to us? | The certificate is valid but its scope covers the core HR platform only. The payroll module Velmora would use is outside the scope. | Extend the certification scope to the payroll module at the next surveillance audit or cover it with an independent assurance report. | Before signature (fix or contract clause) | A.5.19; cl. 4.3; DORA Art. 28(4) |
| INC-01 | High | Will you notify us of a security incident affecting our data within 24 hours of detection? | The contract commits to notification within 72 hours. Velmora needs 24 hours to meet its own reporting duties. | Change the contract to notification within 24 hours of detection. | Before signature (fix or contract clause) | A.5.24; A.5.20; GDPR Art. 33(2); DORA Art. 30(2)(f) |
| GOV-04 | Medium | Do you have an independent assurance report (SOC 2 Type II or ISAE 3402) for the service? | No SOC 2 or ISAE 3402 report yet. A SOC 2 Type I is announced for Q3 2027. | Share the SOC 2 Type I report when issued and plan a Type II. | Within 90 days | A.5.22; DORA Art. 28(4) |
| HR-01 | Medium | Are background checks done for staff with access to customer data (as local law allows)? | Background checks are done for administrators only. Payroll support staff who can see employee data are not checked. | Extend background checks to all staff with access to customer payroll data. | Within 90 days | A.6.1 |
| CON-01 | Medium | Do you accept a right to audit (directly or through independent reports)? | No on-site audits. Certificates and penetration test summaries are offered instead. | Negotiate a right to audit after a major incident or when a regulator requires it. | Within 90 days | A.5.20; DORA Art. 30(3)(e) |
| DATA-05 | Medium | At contract end do you return our data and then delete it with written confirmation? | Data export is offered but deletion is not confirmed in writing and backups are kept 180 days after termination. | Add a written deletion certificate and a maximum backup retention period to the contract. | Within 90 days | A.5.20; A.8.10; GDPR Art. 28(3)(g); DORA Art. 30(2)(d) |
| DEV-03 | Medium | Are critical vulnerabilities fixed within 15 days? | The policy allows 30 days for critical vulnerabilities. Velmora expects 15 days. | Agree a 15-day fix time for critical vulnerabilities in the contract. | Within 90 days | A.8.8; NIS2 Art. 21(2)(e) |
| IAM-01 | Medium | Does the service support SSO (SAML or OIDC) for our users? | SAML SSO is available on the Enterprise plan only. Velmora's quote is for the Business plan. | Include SSO in the contract (Enterprise plan or SSO add-on). | Within 90 days | A.5.16; A.8.5 |
| DEV-01 | Medium | Do you follow a documented secure development process (code review and dependency scanning)? | Code review and dependency scanning are described but no results were shared. | Share a summary of the scanning process and its latest results at the next review. | Within 90 days | A.8.25; A.8.28; NIS2 Art. 21(2)(e) |
| IAM-03 | Medium | Are privileged access rights reviewed at least every quarter? | Quarterly reviews are claimed but no record was shared. | Share the last quarterly review record (redacted). | Within 90 days | A.5.18; A.8.2 |
| SUP-01 | Medium | Do you assess the security of your own critical suppliers (hosting and subprocessors)? | The hosting provider is reviewed through its ISO 27001 certificate. The method for other subprocessors is not described. | Describe how other subprocessors are assessed. | Within 90 days | A.5.21; NIS2 Art. 21(2)(d) |
| OPS-03 | Low | Are logs kept for at least 12 months? | Customer-visible logs are kept for 90 days. | Export the logs monthly to Velmora's SIEM or ask for 12-month retention. | At next review | A.8.15 |
| HR-02 | Low | Do all staff complete security awareness training at least yearly? | Yearly training is claimed but no completion rate was shared. | Share the yearly completion rate. | At next review | A.6.3; NIS2 Art. 21(2)(g) |
| INC-02 | Low | Is your incident response process tested at least yearly? | A tabletop exercise in 2026 is claimed. | Share the exercise summary. | At next review | A.5.24; A.5.26; NIS2 Art. 21(2)(b) |

## All answers

| # | Weight | Answer | Evidence | Evidence reviewed |
|---|---|---|---|---|
| GOV-01 | 3 | Partial | Verified | ISO 27001 certificate (valid to 2028) and scope statement |
| GOV-02 | 1 | Yes | Verified | Information security policy v4 approved March 2026 |
| GOV-03 | 1 | Yes | Verified | Security contact sheet naming the CISO |
| GOV-04 | 2 | Partial | Declared | Answer in questionnaire |
| HR-01 | 2 | Partial | Declared | Answer in questionnaire |
| HR-02 | 1 | Yes | Declared | Answer in questionnaire |
| HR-03 | 1 | Yes | Verified | NDA template |
| IAM-01 | 2 | Partial | Verified | Product documentation |
| IAM-02 | 3 | Yes | Verified | Identity provider policy shown during the review session |
| IAM-03 | 2 | Yes | Declared | Answer in questionnaire |
| IAM-04 | 2 | Yes | Verified | Leaver procedure v2 |
| DATA-01 | 3 | Yes | Verified | Architecture document and external TLS scan (TLS 1.2 and 1.3 only) |
| DATA-02 | 3 | Yes | Verified | DPA annex listing Frankfurt and Paris hosting regions |
| DATA-03 | 3 | Yes | Verified | DPA template reviewed with Velmora legal |
| DATA-04 | 2 | Yes | Verified | Public subprocessor list with 30-day notice of changes |
| DATA-05 | 2 | Partial | Verified | Contract template clause 14 |
| DEV-01 | 2 | Yes | Declared | SDLC summary in questionnaire |
| DEV-02 | 3 | Yes | Verified | Executive summary of the September 2026 penetration test by an external firm |
| DEV-03 | 2 | Partial | Verified | Vulnerability management policy v3 |
| OPS-01 | 2 | Yes | Verified | Logging architecture diagram |
| OPS-02 | 2 | Yes | Verified | Product demo |
| OPS-03 | 1 | Partial | Verified | Product documentation |
| INC-01 | 3 | Partial | Verified | Contract template clause 11 |
| INC-02 | 1 | Yes | Declared | Answer in questionnaire |
| BCM-01 | 2 | Yes | Verified | Restore test report June 2026 |
| BCM-02 | 2 | No | None | - |
| BCM-03 | 1 | Yes | Verified | SLA document (RTO 8 h and RPO 1 h) |
| SUP-01 | 2 | Yes | Declared | Answer in questionnaire |
| CON-01 | 2 | Partial | Verified | Contract template clause 16 |
| CON-02 | 2 | Yes | Verified | Export demo (CSV and API) and exit section of the contract |
| CON-03 | 1 | Yes | Verified | SLA annex (99.9% availability) |

## Scoring rules

- Yes with verified evidence = 100% of the weight; Yes declared only = 60%; Partial verified = 50%; Partial declared = 30%; No = 0.
- Risk = weight × missing points. High from 1.5, Medium from 0.6, Low below.
- A weight-3 question answered No blocks approval.
