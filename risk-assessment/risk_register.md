# Sample Risk Register (NIST CSF Aligned)

Fictional small business. Scale: Likelihood and Severity 1 (low) to 3 (high). Score = L x S.

| Asset | Threat | Vulnerability | L | S | Score | NIST CSF Function | Mitigation |
|---|---|---|---|---|---|---|---|
| Customer database | Data theft | No encryption at rest | 2 | 3 | 6 | Protect | Enable encryption, restrict access |
| Employee laptops | Malware | Outdated OS patches | 3 | 2 | 6 | Protect | Automated patching |
| Public web server | DoS attack | No rate limiting | 2 | 2 | 4 | Protect / Detect | Firewall rules, monitoring |
| Admin accounts | Credential theft | No MFA | 3 | 3 | 9 | Protect | Enforce MFA |
| Backups | Ransomware | Not tested or offline | 2 | 3 | 6 | Recover | Offline backups, restore tests |

**Highest priority:** Admin accounts without MFA (score 9).
