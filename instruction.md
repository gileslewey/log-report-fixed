Analyze the Apache-style access log at /app/access.log and create a JSON report at /app/report.json.

The report must meet these criteria:

1. /app/report.json must contain a valid JSON object.
2. The object must contain exactly these fields: total_requests, unique_ips, and top_path.
3. total_requests must be the number of non-empty log entries, unique_ips must be the number of distinct client IP addresses, and top_path must be the most frequently requested URL path.
