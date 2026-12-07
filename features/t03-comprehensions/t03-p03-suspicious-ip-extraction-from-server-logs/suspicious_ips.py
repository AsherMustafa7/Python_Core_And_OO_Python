# Problem 3.3 - Suspicious IP Extraction from Server Logs (Intermediate)
#
# What we have to do:
#     A security analyst wants to know which IP addresses caused server
#     errors (status code 500 or above), and how many errors each one caused.
#
#     Each log line looks like:  "IP METHOD PATH STATUS"
#     for example               "10.0.0.2 POST /pay 500"
#
#     - Parse the log lines.
#     - Use a SET comprehension to get the unique error IPs.
#     - Use a DICT comprehension to count the errors for each IP.
#
#     Sample Input : ["10.0.0.1 GET /home 200", "10.0.0.2 POST /pay 500",
#                     "10.0.0.3 GET /cart 502", "10.0.0.2 GET /pay 503"]
#     Sample Output: ips = ['10.0.0.2', '10.0.0.3']      (sorted for display)
#                    counts = {'10.0.0.2': 2, '10.0.0.3': 1}
#
# Hint:
#     - line.split() breaks a line into its 4 parts.
#     - The IP is part 0 and the status is part 3 (convert it with int()).
#     - A set comprehension uses curly braces { } and removes duplicates.
#     - list.count(ip) tells how many times an IP appears in a list.

# Any status code at or above this value is a server error
SERVER_ERROR_STATUS = 500


def parse_line(line: str) -> tuple[str, int]:
    # "10.0.0.2 POST /pay 500" -> ["10.0.0.2", "POST", "/pay", "500"]
    parts = line.split()
    ip = parts[0]
    status = int(parts[3])
    return ip, status


def find_error_ips(logs: list[str]) -> tuple[list[str], dict[str, int]]:
    # List comprehension: turn every log line into an (ip, status) tuple
    parsed = [parse_line(line) for line in logs]

    # List comprehension: the IP of every error line (duplicates kept)
    error_ips = [ip for ip, status in parsed if status >= SERVER_ERROR_STATUS]

    # Set comprehension: the same IPs, but each one only once
    unique_ips = {ip for ip, status in parsed if status >= SERVER_ERROR_STATUS}

    # Sets have no order, so we sort them for a clean display
    sorted_ips = sorted(unique_ips)

    # Dict comprehension: each unique IP -> how many errors it caused
    counts = {ip: error_ips.count(ip) for ip in sorted_ips}

    return sorted_ips, counts


# Sample run from the problem statement
logs = [
    "10.0.0.1 GET /home 200",
    "10.0.0.2 POST /pay 500",
    "10.0.0.3 GET /cart 502",
    "10.0.0.2 GET /pay 503",
]

ips, counts = find_error_ips(logs)
print(f"ips = {ips}")
print(f"counts = {counts}")
