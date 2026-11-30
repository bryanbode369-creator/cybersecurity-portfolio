# Incident Report (Sample)

**Incident ID:** IR-2026-001 | **Status:** Closed | **Severity:** High
**Analyst:** [Your Name] | **Date:** 2026-01-10

## Summary
Multiple failed SSH logins from a single external IP (203.0.113.45) against the `admin` and `root` accounts, consistent with a brute-force attempt.

## Timeline
| Time | Event |
|---|---|
| 08:01 | First failed login from 203.0.113.45 |
| 08:04 | 4 failures in 3 minutes; alert triggered |
| 08:10 | IP blocked at the firewall |
| 08:30 | Account audit completed; no successful login found |

## Indicators of Compromise (IOCs)
- Source IP: 203.0.113.45
- Targeted accounts: admin, root
- Pattern: rapid repeated authentication failures

## Lifecycle Response (NIST)
1. **Detection and analysis:** Log review confirmed repeated failures from one IP.
2. **Containment:** Blocked IP at the firewall.
3. **Eradication and recovery:** Verified no unauthorized access; reviewed credentials.
4. **Post-incident:** Recommended MFA, account lockout policy, and disabling root SSH login.

## Recommendations
- Enable multi-factor authentication
- Enforce account lockout after 5 failed attempts
- Disable direct root login over SSH
- Add an alert rule for repeated failed logins
