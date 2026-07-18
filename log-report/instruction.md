Parse the Apache-style access log at /app/access.log and write a JSON report to /app/report.json.

Success criteria:

1. /app/report.json is a valid JSON object with exactly these keys: "total_requests", "unique_ips", "top_path", "top_path_requests", "status_counts", and "method_counts".
2. "total_requests" is the total number of non-empty log entries.
3. "unique_ips" is the number of distinct client IP addresses.
4. "top_path" is the requested path with the highest request count, and "top_path_requests" is that count.
5. "status_counts" maps each HTTP status code string to its request count.
6. "method_counts" maps each HTTP method string to its request count.
7. Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
