import urllib.request # Built-in python, not needed to install and it keeps the image small
import urllib.error
import sys
import ssl
import time

# Check if the URL is reachable and return the expected status code
def check_url(url, expected_code, ignore_ssl=False):

    try:
        if ignore_ssl:
            # For https with self signed certificates:
            # Create the unverified context
            context = ssl._create_unverified_context()
            # Call urlopen with the context parameter
            response = urllib.request.urlopen(url, context=context)
        else:
            # For standard http or verified https:
            # Call urlopen without the context parameter
            response = urllib.request.urlopen(url)
        
        actual_code = response.getcode()
        
    except urllib.error.HTTPError as e:
        actual_code = e.code
    except Exception as e:
        print(f"Connection Error to {url}: {e}")
        return None

    print(f"URL: {url:<25} | Received: {actual_code} | Expected: {expected_code}")
    return actual_code

# Test the rate limiting functionality
def test_rate_limiting(url):

    success_count = 0
    blocked_count = 0
    
    for i in range(20):
        code = check_url(url, 200, ignore_ssl=True)
        if code == 200:
            success_count += 1
        elif code == 429:
            blocked_count += 1
        
        time.sleep(0.01) 
    
    print(f"Summary: {success_count} allowed, {blocked_count} blocked.")
    return blocked_count > 0

def main():
    # Targets configuration: (URL, Expected Status, Ignore SSL) - if True, the test will ignore SSL verification
    targets = [
        ("http://web-server:8080", 200, False),
        ("http://web-server:8081", 418, False),
        ("https://web-server:443", 200, True)
    ]

    all_passed = True

    print("[Check URL Test]")
    for url, expected, ignore_ssl in targets:
        actual = check_url(url, expected, ignore_ssl)
        if actual != expected:
            print(f"[FAIL: {url}]")
            all_passed = False
        else:
            print(f"[PASS: {url}]")

    print("[Rate Limiting Test]")
    if not test_rate_limiting("http://web-server:8080"):
        print("[FAIL: Rate limiting]")
        all_passed = False
    else:
        print("[PASS: Rate limiting]")

    if not all_passed:
        sys.exit(1)

    sys.exit(0) #All tests passed

if __name__ == "__main__":
    main()