# Suspicious IP Extraction from Server Logs

## Problem Overview

A security analyst needs to inspect server access logs to find which unique IP addresses triggered server errors (HTTP status `500` and above) and how many errors each IP caused.

The objective is to parse the log lines, extract the unique error IPs with a **set comprehension**, and count errors per IP with a **dict comprehension**.

## Requirements

Implement the following functions:

```python
parse_line(line: str) -> tuple[str, int]
find_error_ips(logs: list[str]) -> tuple[list[str], dict[str, int]]
```

The program should:

- Split each log line (`"IP METHOD PATH STATUS"`) into its IP and integer status code.
- Keep only entries with status `>= 500`.
- Use a set comprehension to find unique IPs, then sort them for display.
- Use a dict comprehension to map each unique IP to its error count.

## Implementation

### Input

```python
[
    "10.0.0.1 GET /home 200",
    "10.0.0.2 POST /pay 500",
    "10.0.0.3 GET /cart 502",
    "10.0.0.2 GET /pay 503",
]
```

### Expected Output

```text
ips = ['10.0.0.2', '10.0.0.3']
counts = {'10.0.0.2': 2, '10.0.0.3': 1}
```

### Log Analysis Table

| Log Line | IP | Status | Server Error (>= 500)? |
| --- | --- | --- | --- |
| `10.0.0.1 GET /home 200` | `10.0.0.1` | 200 | No |
| `10.0.0.2 POST /pay 500` | `10.0.0.2` | 500 | Yes |
| `10.0.0.3 GET /cart 502` | `10.0.0.3` | 502 | Yes |
| `10.0.0.2 GET /pay 503` | `10.0.0.2` | 503 | Yes |

## Concepts Practised

- **String Parsing:** Using `.split()` and `int()` to extract fields from log text.
- **Set Comprehension:** Automatically removing duplicate IP addresses.
- **Dict Comprehension:** Building a frequency map from unique keys.
- **sorted():** Giving a set a deterministic order for display.

## Running the Program

From the repository root:

```powershell
uv run python features\t03-comprehensions\t03-p03-suspicious-ip-extraction-from-server-logs\suspicious_ips.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t03-comprehensions\t03-p03-suspicious-ip-extraction-from-server-logs
uv run mypy features\t03-comprehensions\t03-p03-suspicious-ip-extraction-from-server-logs\suspicious_ips.py
```

## Industry Relevance

Security and operations teams parse web server logs daily to detect failing endpoints, misbehaving clients or attacks. Combining set and dict comprehensions turns raw log lines into actionable summaries in just a few lines of code.
