# Security & Log Analysis Lab

Defensive Python scripts focused on intrusion detection logic, host process monitoring, log parsing, vulnerability matching, Linux permissions, and password analysis.

## Highlighted Labs
* **[`Little-IDS.py`](./Little-IDS.py)** — Multi-rule mini Intrusion Detection System flagging SSH brute-force attempts, oversized packets, port scans, and RDP traffic.
* **[`Suspicious-processes-detector.py`](./Suspicious-processes-detector.py)** — Host process monitor flagging anomalous CPU/RAM usage and matching process names against known malware keywords.
* **[`Analysis-of-password-strength-entropy.py`](./Analysis-of-password-strength-entropy.py)** — Calculates password entropy in bits ($L \cdot \log_2(R)$) based on character pool size and length, grading resistance against brute-force attacks.

## Scripts

| Script | Description |
| :--- | :--- |
| [`Little-IDS.py`](./Little-IDS.py) | Rule-based traffic analyzer detecting SSH brute-force, large packets, port scans, and RDP activity. |
| [`Suspicious-processes-detector.py`](./Suspicious-processes-detector.py) | Detects high CPU/memory consumption and suspicious process names. |
| [`Log-parsing.py`](./Log-parsing.py) | Extracts and sorts unique IP addresses from raw log entries. |
| [`Attacker-count.py`](./Attacker-count.py) | Counts login attempts per IP and raises alerts above a configurable threshold. |
| [`APT-Analysis.py`](./APT-Analysis.py) | Identifies recurring attacker IP addresses across multi-day incident sets. |
| [`Heartbleed.py`](./Heartbleed.py) | Checks host OpenSSL versions against known Heartbleed-vulnerable releases. |
| [`Privilege-chmod-analysis.py`](./Privilege-chmod-analysis.py) | Translates numeric Linux `chmod` permissions (e.g., `755`) into symbolic `rwx` notation. |
| [`Password-checker.py`](./Password-checker.py) | Evaluates password strength based on length and character-set diversity. |
| [`Analysis-of-password-strength-entropy`](./Analysis-of-password-strength-entropy.py) | Calculates password entropy in bits ($L \cdot \log_2(R)$) and grades overall strength. |

## Usage

```bash
python Little-IDS.py
