A web server access log is located at `/app/access.log` (or `access.log` in your working directory). Analyze this traffic and write a summary report formatted as a JSON file to `/app/report.json` containing specific traffic statistics.

Success Criteria:
1. The output file `/app/report.json` exists and is valid JSON format.
2. The JSON contains the key `"total_requests"` mapping to the correct integer value: 6.
3. The JSON contains the key `"unique_ips"` mapping to the correct integer value: 3.
4. The JSON contains the key `"top_path"` mapping to the correct string value: "/index.html".

