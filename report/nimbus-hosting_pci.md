# PCI DSS service provider check: Nimbus Hosting

> Fictional companies and data, created for portfolio purposes only.

Velmora stores and processes card data on Nimbus Hosting's platform, so Nimbus Hosting is a third-party service provider under PCI DSS v4.0.1. Velmora checks it against requirement 12.8 (managing service providers), reviews its Attestation of Compliance (AOC) and agrees who owns each PCI DSS requirement.

**Result:** 5 met, 2 partial, 1 not met.

## Checks

| # | Requirement | Check | Result | Evidence | Comment | Action | Owner |
|---|---|---|---|---|---|---|---|
| PCI-01 | 12.8.1 | Nimbus Hosting is in Velmora's list of third-party service providers that can affect the security of account data with a description of the service | Met | suppliers.csv (account_data column) | Listed with the services used: compute and storage and managed database. | - | Velmora |
| PCI-02 | 12.8.2 | The written agreement makes Nimbus acknowledge its responsibility for the security of the account data it hosts or can affect | Met | Hosting agreement section 9 (PCI DSS responsibility) | - | - | Velmora |
| PCI-03 | 12.8.3 | Due diligence was done before engagement | Met | Supplier assessment of September 2026 | - | - | Velmora |
| PCI-04 | 12.8.4 | Velmora checks Nimbus's PCI DSS compliance status at least every 12 months | Partial | AOC dated May 2026 | The current AOC was collected but no yearly check is planned and no reminder exists. | Add the AOC expiry date to the supplier register and review a new AOC every year before it expires. | Velmora |
| PCI-05 | 12.8.5 | Velmora knows which PCI DSS requirements Nimbus manages and which stay with Velmora or are shared | Partial | Nimbus generic responsibility matrix | Nimbus publishes a generic matrix but Velmora has not mapped its own share for the services it actually uses. | Complete the responsibility matrix for the services in use and have Nimbus confirm it. | Velmora |
| PCI-06 | AOC validity | The AOC is signed and less than 12 months old and states compliance with PCI DSS v4.0.1 | Met | AOC for service providers signed May 2026 | - | - | Nimbus |
| PCI-07 | AOC scope | Every Nimbus service that stores or processes Velmora account data is inside the AOC scope | Not met | AOC Part 2a (services assessed) | The AOC covers compute and storage. The managed database service Velmora uses for transaction data is not listed. | Ask Nimbus whether the managed database is covered by another AOC. If not either move the data to an assessed service or include the database in Velmora's own PCI DSS assessment. | Nimbus |
| PCI-08 | 12.9.2 | Nimbus answers Velmora's requests for PCI DSS compliance information | Met | Customer compliance portal access | - | - | Nimbus |

## Responsibility matrix (PCI DSS 12.8.5)

| Req. | Title | Nimbus Hosting | Velmora | How it is split |
|---|---|---|---|---|
| 1 | Install and maintain network security controls | Shared | Shared | Nimbus secures the physical network and hypervisor isolation; Velmora configures its security groups and firewall rules |
| 2 | Apply secure configurations to all system components | Shared | Shared | Nimbus hardens the host layer; Velmora hardens its virtual machines and containers |
| 3 | Protect stored account data | None | Owner | Velmora encrypts card data and manages its keys |
| 4 | Protect cardholder data with strong cryptography during transmission over open public networks | None | Owner | Velmora's TLS configuration |
| 5 | Protect all systems and networks from malicious software | Owner (host layer) | Owner (guest systems) | Each side for the systems it runs |
| 6 | Develop and maintain secure systems and software | Owner (platform) | Owner (payment application) | Patching of the platform by Nimbus; secure development by Velmora |
| 7 | Restrict access to system components and cardholder data by business need to know | Shared | Shared | Nimbus staff access to the platform; Velmora access to its accounts and data |
| 8 | Identify users and authenticate access to system components | Shared | Shared | Nimbus console accounts need MFA set by Velmora |
| 9 | Restrict physical access to cardholder data | Owner | None | Data centre security |
| 10 | Log and monitor all access to system components and cardholder data | Shared | Shared | Nimbus platform logs; Velmora application and system logs |
| 11 | Test security of systems and networks regularly | Shared | Shared | Nimbus tests its platform; Velmora runs scans and penetration tests on its environment |
| 12 | Support information security with organizational policies and programs | Shared | Shared | Each side for its own organisation; Velmora manages its service providers (12.8) |
