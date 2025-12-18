🔐 HTTP Request Anomaly Detector (ML + Real-Time WAF)
An advanced cybersecurity project that combines log-based intrusion detection, signature-based attack detection, machine learning anomaly detection, and a real-time Web Application Firewall (WAF).
This project simulates the core functionality of enterprise-grade IDS/WAF systems used in SOC environments.

🚀 Key Features
🔎 Log-Based Detection

HTTP access log parsing
SQL Injection (SQLi) detection
Cross-Site Scripting (XSS) detection
IP-based abnormal request frequency analysis

🤖 Machine Learning (Advanced)
Isolation Forest–based anomaly detection

Zero-day / unknown attack behavior detection
Feature-based analysis:
Request length
Special characters
SQL keyword density

🧱 Real-Time WAF
Flask-based middleware
Live HTTP request inspection
Instant blocking of malicious requests
Rate limiting & brute-force prevention

⚠️ Risk Scoring & Alerts
Risk score generation
Centralized alert logging
Terminal + file-based alerts

🧠 System Architecture
HTTP Requests / Logs
        ↓
Log Parser
        ↓
Signature Detection (SQLi / XSS)
        ↓
Frequency Analysis
        ↓
ML Anomaly Detection (Isolation Forest)
        ↓
Risk Scoring
        ↓
Alerts / Block (WAF)

🛠️ Technology Stack
Language: Python 3
Security Concepts: IDS, WAF, Anomaly Detection

Libraries:
re
datetime
collections
Flask
scikit-learn

📁 Project Structure
http-anomaly-detector/
│
├── logs/
│   └── access.log
│
├── detectors/
│   ├── sql_xss_detector.py
│   └── frequency_detector.py
│
├── ml/
│   ├── feature_extractor.py
│   ├── train_model.py
│   └── anomaly_detector.py
│
├── waf/
│   └── realtime_waf.py
│
├── utils/
│   ├── log_parser.py
│   └── risk_scoring.py
│
├── alerts/
│   └── alerts.log
│
├── main.py
├── requirements.txt
└── README.md

📄 Supported Log Format
Apache / Nginx style access logs:

IP - - [DD/MMM/YYYY:HH:MM:SS] "METHOD URL HTTP/VERSION"

Example:
192.168.1.10 - - [12/Dec/2025:10:15:23] "GET /login.php?user=admin'-- HTTP/1.1"

⚙️ Installation
1️⃣ Clone Repository
git clone https://github.com/atharvavidhate12-oss/http-anomaly-detector.git
cd http-anomaly-detector

2️⃣ Install Dependencies
pip install -r requirements.txt

▶️ Usage
🔍 Log-Based Detection
python main.py
Alerts will be generated in:
alerts/alerts.log

🤖 Train ML Model (Run Once)
python ml/train_model.py

🧱 Run Real-Time WAF
python waf/realtime_waf.py


Test:
curl "http://127.0.0.1:5000/?id=1' OR 1=1 --"
curl "http://127.0.0.1:5000/?q=<script>alert(1)</script>"

Expected:
403 Forbidden

⚠️ Risk Scoring Logic
Condition	Score
SQL Injection	+50
XSS	+40
Abnormal Frequency	+30
ML Anomaly	+40

🔐 Security Use Cases
SOC Analyst practice
IDS/WAF simulation
Log analysis automation
Blue Team portfolio project
Final-year cybersecurity project

🔮 Future Enhancements
Dockerized deployment
Streamlit dashboard
GeoIP-based scoring
SIEM integration
Telegram / Email alerts
Nginx live log streaming

📜 Disclaimer
⚠️ This tool is intended strictly for educational and defensive security purposes.
Unauthorized testing against systems you do not own is illegal.

👤 Author
Atharva Vidhate
🔗 GitHub: https://github.com/atharvavidhate12-oss