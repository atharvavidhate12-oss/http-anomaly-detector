import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from flask import Flask, request, abort
from detectors.sql_xss_detector import detect_attack
from collections import defaultdict
import time

app = Flask(__name__)

REQUEST_LIMIT = 20
WINDOW = 60

ip_requests = defaultdict(list)

@app.before_request
def waf_filter():
    ip = request.remote_addr
    url = request.full_path.lower()
    now = time.time()

    # Frequency check
    ip_requests[ip] = [t for t in ip_requests[ip] if now - t < WINDOW]
    ip_requests[ip].append(now)

    if len(ip_requests[ip]) > REQUEST_LIMIT:
        abort(429)

    # SQLi / XSS check
    attack = detect_attack(url)
    if attack:
        abort(403)

@app.route("/")
def home():
    return "Request Allowed ✔"

if __name__ == "__main__":
    app.run(debug=True)
