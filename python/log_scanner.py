"""
Scan a log for failed logins and IP addresses using regular expressions.

Flags any IP with repeated failed logins, a simple brute-force indicator.
"""
import re
from collections import Counter

SAMPLE_LOG = """\
2026-01-10 08:01:12 sshd: Failed password for admin from 203.0.113.45 port 52211
2026-01-10 08:01:15 sshd: Failed password for admin from 203.0.113.45 port 52214
2026-01-10 08:01:19 sshd: Failed password for root from 203.0.113.45 port 52219
2026-01-10 08:02:03 sshd: Accepted password for jsmith from 198.51.100.7 port 40122
2026-01-10 08:03:44 sshd: Failed password for admin from 192.0.2.88 port 60311
2026-01-10 08:04:10 sshd: Failed password for admin from 203.0.113.45 port 52230
"""

FAILED_PATTERN = re.compile(r"Failed password for \S+ from (\d{1,3}(?:\.\d{1,3}){3})")
THRESHOLD = 3


def find_suspicious_ips(log_text, threshold=THRESHOLD):
    """Return {ip: count} for IPs with at least `threshold` failed logins."""
    counts = Counter(FAILED_PATTERN.findall(log_text))
    return {ip: n for ip, n in counts.items() if n >= threshold}


if __name__ == "__main__":
    for ip, n in find_suspicious_ips(SAMPLE_LOG).items():
        print(f"ALERT: {ip} had {n} failed logins")
