import re

SQLI_PATTERNS = [
    r"(\%27)|(\')|(\-\-)|(\%23)|(#)",
    r"(?i)(union|select|insert|delete|update|drop)",
    r"(?i)(or|and)\s+\d=\d"
]

XSS_PATTERNS = [
    r"<script.*?>.*?</script>",
    r"javascript:",
    r"onerror\s*=",
    r"onload\s*="
]

def detect_attack(url):
    sqli = any(re.search(p, url) for p in SQLI_PATTERNS)
    xss = any(re.search(p, url) for p in XSS_PATTERNS)

    if sqli:
        return "SQL Injection"
    if xss:
        return "XSS"
    return None
