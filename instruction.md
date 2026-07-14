Analyze the Apache-style access log at `/app/access.log` and write a JSON summary
report to `/app/report.json`.

The report must summarize all non-empty log entries. For the supplied log, it must
meet all of these success criteria:

1. `/app/report.json` exists and contains a valid JSON object.
2. The object contains `"total_requests"` with the value `6`.
3. The object contains `"unique_ips"` with the value `3`.
4. The object contains `"top_path"` with the value `"/index.html"`.
