# SQL Injection Scanner

**Legal & Ethical Disclaimer**

This tool is developed strictly for educational and authorized security testing purposes.

- Only test systems you own or have explicit permission to test
- Recommended targets: DVWA, local test applications, intentionally vulnerable labs
- Unauthorized scanning of websites is illegal and unethical

The author is not responsible for misuse of this tool.

- Scans **GET parameters** for SQL injection vulnerabilities
- Uses **error-based SQL injection payloads**
- Detects database error messages in responses
- Logs findings with timestamps
- Implements **rate limiting** for ethical scanning
- Uses **basic concurrency (threading)** for efficiency
- Scans only **authorized targets listed by the user**