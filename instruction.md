There is an Apache-style access log at `/app/access.log`. Parse it and write a JSON summary to `/app/report.json`.

The output must be a single JSON object with exactly these three keys:

- `total_requests` — integer, total number of log entries
- `unique_ips` — integer, number of distinct client IP addresses
- `top_path` — string, the URL path with the most requests

Success criteria:
1. `/app/report.json` exists and contains valid JSON.
2. `total_requests` is the correct integer count of all log lines.
3. `unique_ips` is the correct integer count of distinct IP addresses.
4. `top_path` is the exact URL path string that appears most often in the log.
