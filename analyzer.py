import re

def analyze_log(file_path):
    total_requests = 0
    error_count = 0
    ip_count = {}

    with open(file_path, 'r') as file:
        for line in file:
            total_requests += 1

            # Extract IP
            ip_match = re.match(r"(\d+\.\d+\.\d+\.\d+)", line)
            if ip_match:
                ip = ip_match.group(1)
                ip_count[ip] = ip_count.get(ip, 0) + 1

            # Extract status code
            status_match = re.search(r'" (\d+)', line)
            if status_match:
                status = int(status_match.group(1))
                if status >= 400:
                    error_count += 1

    # Find top IP
    top_ip = max(ip_count, key=ip_count.get)

    print("Total Requests:", total_requests)
    print("Error Count:", error_count)
    print("Top IP:", top_ip)

if __name__ == "__main__":
    analyze_log("sample.log")