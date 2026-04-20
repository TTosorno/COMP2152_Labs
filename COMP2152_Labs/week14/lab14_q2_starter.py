import urllib.request

# Required security headers
required_headers = {
    "X-Frame-Options": "Protects against clickjacking attacks.",
    "Content-Security-Policy": "Helps prevent XSS attacks.",
    "X-Content-Type-Options": "Stops MIME-type sniffing.",
    "Strict-Transport-Security": "Forces HTTPS connections.",
    "Referrer-Policy": "Controls referrer information sharing."
}


# TODO: Check one URL for required security headers
def check_headers(url):
    results = {}

    try:
        response = urllib.request.urlopen(url)
        headers = dict(response.headers)

        for header in required_headers:
            if header in headers:
                results[header] = ("Present", headers[header])
            else:
                results[header] = ("Missing", required_headers[header])

    except Exception as e:
        print(f"Error checking {url}: {e}")

    return results


# TODO: Generate report
def generate_report(url, results):
    print(f"\nChecking: {url}")
    print("-" * 50)

    for header, result in results.items():
        status, info = result

        if status == "Present":
            print(f"✓ {header}: {info}")
        else:
            print(f"✗ {header}: Missing - {info}")


# Main Program
urls = [
    "http://example.com",
    "https://google.com",
    "https://github.com"
]

for url in urls:
    results = check_headers(url)
    generate_report(url, results)