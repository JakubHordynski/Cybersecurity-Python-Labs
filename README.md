# Cybersecurity Python Labs

Collection of foundational, from-scratch Python scripts built to practice core cybersecurity concepts without relying on high-level external libraries. Covers networking mechanics, classical cryptography, and basic defensive/log analysis.

## Highlighted Labs (Most Advanced)

* **`Routing-table.py`** — Implements **Longest Prefix Match (LPM)** routing logic from scratch by converting IPv4 addresses and CIDR prefixes into 8-bit binary representations.
* **`Little-IDS.py`** — Rule-based mini Intrusion Detection System analyzing traffic events for SSH brute-force attempts, oversized packets, port scans, and RDP connections.
* **`Suspicious-processes-detector.py`** — Host-level process monitor flagging high CPU/memory consumption and matching process names against known malware keywords.

## Contents

### Networking
* `Routing-table.py` — Longest Prefix Match (LPM) IPv4 routing simulator using binary prefix comparison.
* `Subnet-mask.py` — Converts CIDR prefix length into a dotted-decimal IPv4 subnet mask.
* `IP-to-digit.py` — Converts an IPv4 address into its 32-bit integer representation with octet validation.
* `IP-Address-Filter.py` — Classifies IPv4 addresses into private (RFC 1918) and public ranges.
* `Ports-analysis.py` — Parses port scan outputs to count open/closed ports and flag high-numbered ports (`> 1024`).

### Security & Log Analysis
* `Little-IDS.py` — Multi-rule traffic analyzer detecting SSH brute-force, large packets, port scanning, and RDP activity.
* `Suspicious-processes-detector.py` — Flags anomalous CPU/RAM usage and suspicious process names.
* `Log-parsing.py` — Extracts and sorts unique IP addresses from raw log entries.
* `Attacker-count.py` — Counts login attempts per IP and raises alerts above a configurable threshold.
* `APT-Analysis.py` — Identifies recurring attacker IP addresses across multi-day incident sets.
* `Heartbleed.py` — Checks host OpenSSL versions against known Heartbleed-vulnerable releases.
* `Privilege-chmod-analysis.py` — Translates numeric Linux `chmod` permissions (e.g., `755`) into symbolic `rwx` notation.
* `Password-checker.py` — Evaluates password strength based on length and character-set diversity.

### Cryptography (Educational)
* `XOR-cipher.py` — Repeating-key XOR encryption and decryption with hexadecimal output/input.
* `Vigenere-cipher.py` — Classical polyalphabetic Vigenère cipher (encrypt/decrypt).
* `Cezar-cipher.py` — Classical Caesar shift cipher (encrypt/decrypt).

## Usage

All scripts use only the Python standard library (Python 3.x). Run any lab directly from the terminal:

```bash
python Routing-table.py
