
from urllib.parse import urlparse
import ipaddress


def analyse_url(url):

    warnings = []
    risk_score = 0

    # Check 1: Empty URL
    if not url:
        return {
            "error": "Please enter a URL."
        }

    # Add default protocol if missing
    if "://" not in url:
        url = "http://" + url

    parsed_url = urlparse(url)

    # Check 2: URL validation
    if parsed_url.scheme not in ["http", "https"] or not parsed_url.hostname:
        return {
            "error": "Invalid URL. Please enter a valid website address."
        }

    domain = parsed_url.hostname

        # Check 3: IP address instead of domain name
    is_ip = False

    try:
        ipaddress.ip_address(domain)
        is_ip = True

        warnings.append(
            "URL uses an IP address instead of a domain name"
        )
        risk_score += 20

    except ValueError:
        pass

    # Check 4: HTTP protocol
    if parsed_url.scheme == "http":
        warnings.append("Website uses HTTP instead of HTTPS")
        risk_score += 15

    # Check 5: @ symbol
    if "@" in url:
        warnings.append("URL contains an @ symbol")
        risk_score += 20

    # Check 6: URL length
    if len(url) > 75:
        warnings.append("URL is unusually long")
        risk_score += 10

    # Check 7: Suspicious keywords
    suspicious_words = [
        "login",
        "verify",
        "account",
        "password",
        "bank",
        "secure"
    ]

    for word in suspicious_words:
        if word in url.lower():
            warnings.append(
                f"URL contains suspicious keyword: {word}"
            )
            risk_score += 10

    # Check 8: Multiple subdomains
    if not is_ip:

        subdomains = domain.split(".")

        if len(subdomains) > 3:
            warnings.append("URL contains multiple subdomains")
            risk_score += 15

    # Limit score to 100
    risk_score = min(risk_score, 100)

    # Determine risk category
    if risk_score >= 60:
        risk_level = "High"
    elif risk_score >= 30:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "score": risk_score,
        "level": risk_level,
        "warnings": warnings
    }


if __name__ == "__main__":

    test_url = "https://google.com"

    result = analyse_url(test_url)

    print("URL:", test_url)

    if "error" in result:
        print("Error:", result["error"])

    else:
        print("Risk Score:", result["score"])
        print("Risk Level:", result["level"])
        print("Warnings:")

        for warning in result["warnings"]:
            print("-", warning)
