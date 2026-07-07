There is an Apache-style access log at /app/access.log. Parse it and write a JSON report to /app/report.json.

Success criteria:
1. Create /app/report.json as a valid JSON object.
2. The JSON object must include total_requests with the value 6, the number of non-empty access log entries.
3. The JSON object must include unique_ips with the value 3, the number of distinct client IP addresses.
4. The JSON object must include top_path with the value "/index.html", the most frequently requested path.

Do not write the report anywhere else. The report may contain only these required fields.
