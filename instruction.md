An Apache access log is available at /app/access.log.



Analyze the log and write a JSON report to /app/report.json.



Success criteria:



1\. Read every entry in /app/access.log.

2\. Create a valid JSON file at /app/report.json.

3\. The JSON object must contain exactly these keys:

&#x20;  - total\_requests

&#x20;  - unique\_ips

&#x20;  - top\_path

4\. total\_requests must equal the total number of log entries.

5\. unique\_ips must equal the number of distinct client IP addresses in the log.

6\. top\_path must be the most frequently requested request path.

