An Apache-style access log is at /app/access.log. Analyze it and write a JSON summary report to /app/report.json.

The report must be a single JSON object with exactly these three keys:

1. "total_requests" — the number of non-empty lines in the log, as an integer.
2. "unique_ips" — the number of distinct client IP addresses (the first field of each line), as an integer.
3. "top_path" — the request path (e.g. "/index.html") that appears most often in the quoted request field, as a string.

Do not modify /app/access.log. Do not include any other keys in /app/report.json.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
