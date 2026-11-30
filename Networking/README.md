### 2. `Networking/README.md`

```markdown
# 🌐 Networking Labs

[← Back to main repository](../README.md)

From-scratch Python scripts practicing IPv4 mechanics, CIDR calculations, routing logic, and port analysis using only the Python standard library.

## ⭐ Highlighted Lab
* **[`Routing-table.py`](./Routing-table.py)** — Implements **Longest Prefix Match (LPM)** routing from scratch by converting IPv4 addresses and CIDR prefixes into 8-bit binary representations.

## 📄 Scripts

| Script | Description |
| :--- | :--- |
| [`Routing-table.py`](./Routing-table.py) | Longest Prefix Match (LPM) IPv4 routing simulator using binary prefix comparison. |
| [`Subnet-mask.py`](./Subnet-mask.py) | Converts a CIDR prefix length (e.g., `/24`) into a dotted-decimal IPv4 subnet mask. |
| [`IP-to-digit.py`](./IP-to-digit.py) | Converts an IPv4 address into its 32-bit integer representation with octet validation. |
| [`IP-Address-Filter.py`](./IP-Address-Filter.py) | Classifies IPv4 addresses into private (RFC 1918) and public ranges. |
| [`Ports-analysis.py`](./Ports-analysis.py) | Parses port scan outputs to count open/closed ports and flag high-numbered ports (`> 1024`). |
| [`Port-scanner.py`](./Port-scanner.py) | Simulates a host port scanner across user-specified ports and summarizes open services. |

## 🚀 Usage

```bash
python Routing-table.py