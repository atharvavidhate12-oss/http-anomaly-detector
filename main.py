from utils.log_parser import parse_logs
from detectors.sql_xss_detector import detect_attack
from detectors.frequency_detector import detect_frequency
from utils.risk_scoring import calculate_risk

LOG_FILE = "logs/access.log"
ALERT_FILE = "alerts/alerts.log"

def main():
    logs = parse_logs(LOG_FILE)
    freq_alerts = detect_frequency(logs)
    freq_ips = {ip for ip, _ in freq_alerts}

    with open(ALERT_FILE, "w") as alert_log:
        for log in logs:
            attack = detect_attack(log["url"])
            freq_flag = log["ip"] in freq_ips

            if attack or freq_flag:
                risk = calculate_risk(attack, freq_flag)
                alert = (
                    f"[ALERT] IP={log['ip']} "
                    f"Attack={attack} "
                    f"Risk={risk} "
                    f"URL={log['url']}\n"
                )
                alert_log.write(alert)
                print(alert)

if __name__ == "__main__":
    main()
