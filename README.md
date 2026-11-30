# 🛡️ Cybersecurity Python Labs

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library%20Only-brightgreen)
![Focus](https://img.shields.io/badge/Focus-Blue%20Team%20%26%20Fundamentals-red)

Collection of **18 foundational, from-scratch Python scripts** built to practice core cybersecurity concepts without relying on high-level external libraries. Covers networking mechanics, defensive log/host analysis, and classical cryptography.

---

## ⭐ Highlighted Labs (Most Advanced)

| Script | Concept | Why it stands out |
| :--- | :--- | :--- |
| **[`Routing-table.py`](./Routing-table.py)** | Longest Prefix Match (LPM) | Implements IPv4 routing logic from scratch using 8-bit binary prefix conversion and CIDR comparison. |
| **[`Little-IDS.py`](./Little-IDS.py)** | Mini Intrusion Detection System | Multi-rule traffic analyzer flagging SSH brute-force attempts, oversized packets, port scans, and RDP traffic. |
| **[`Suspicious-processes-detector.py`](./Suspicious-processes-detector.py)** | Host Process Monitor | Flags anomalous CPU/RAM usage and matches running process names against known malware keywords. |

---

## 📂 Lab Directory

### 🌐 Networking
| Script | Description |
| :--- | :--- |
| [`Routing-table.py`](./Routing-table.py) | Longest Prefix Match (LPM) IPv4 routing simulator using binary prefixes. |
| [`Subnet-mask.py`](./Subnet-mask.py) | Converts CIDR prefix length (e.g., `/24`) into a dotted-decimal IPv4 subnet mask. |
| [`IP-to-digit.py`](./IP-to-digit.py) | Converts an IPv4 address into its 32-bit integer representation with octet validation. |
| [`IP-Address-Filter.py`](./IP-Address-Filter.py) | Classifies IPv4 addresses into private (RFC 1918) and public ranges. |
| [`Ports-analysis.py`](./Ports-analysis.py) | Parses port scan outputs to count open/closed ports and flag high-numbered ports (`> 1024`). |
| [`Port-scanner.py`](./Port-scanner.py) | Simulates a host port scanner across user-specified ports and summarizes open services. |

### 🔍 Security & Log Analysis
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
| [`Password-entropy.py`](./Password-entropy.py) | Calculates password entropy in bits ($L \cdot \log_2(R)$) and grades overall strength. |

### 🔐 Cryptography (Educational)
| Script | Description |
| :--- | :--- |
| [`XOR-cipher.py`](./XOR-cipher.py) | Repeating-key XOR encryption and decryption with hexadecimal output/input. |
| [`Vigenere-cipher.py`](./Vigenere-cipher.py) | Classical polyalphabetic Vigenère cipher (encrypt/decrypt). |
| [`Cezar-cipher.py`](./Cezar-cipher.py) | Classical Caesar shift cipher (encrypt/decrypt). |

---

## 🚀 Usage

No external packages required — every script runs on standard **Python 3.x**:

```bash
git clone [https://github.com/JakubHordynski/Cybersecurity-Python-Labs.git](https://github.com/JakubHordynski/Cybersecurity-Python-Labs.git)
cd Cybersecurity-Python-Labs
python Routing-table.py
