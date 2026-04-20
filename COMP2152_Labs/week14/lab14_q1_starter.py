import urllib.request
import json


# TODO: Make a request and return status, headers, and body
def make_request(url):
    response = urllib.request.urlopen(url)
    body = response.read().decode()
    status = response.status
    headers = dict(response.headers)

    return {
        "status": status,
        "headers": headers,
        "body": body
    }


# TODO: Parse JSON body into Python dictionary
def parse_json(body):
    return json.loads(body)


# TODO: Check headers for security issues
def check_api_info(response):
    findings = []

    headers = response["headers"]

    # Check for exposed server version
    if "Server" in headers:
        findings.append(f"Server exposed: {headers['Server']}")

    # Check for technology leaks
    if "X-Powered-By" in headers:
        findings.append(f"Technology exposed: {headers['X-Powered-By']}")

    # Check for open CORS policy
    if "Access-Control-Allow-Origin" in headers:
        if headers["Access-Control-Allow-Origin"] == "*":
            findings.append("CORS issue: Access-Control-Allow-Origin is set to *")

    return findings


# Main Program
url = "https://jsonplaceholder.typicode.com/todos/1"

response = make_request(url)

print("=== RESPONSE STATUS ===")
print(response["status"])

print("\n=== HEADERS ===")
for key, value in response["headers"].items():
    print(f"{key}: {value}")

print("\n=== PARSED JSON ===")
data = parse_json(response["body"])
print(data)

print("\n=== SECURITY FINDINGS ===")
issues = check_api_info(response)

if len(issues) == 0:
    print("No obvious issues found.")
else:
    for issue in issues:
        print("-", issue)