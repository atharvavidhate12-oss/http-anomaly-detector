import re
from datetime import datetime

LOG_PATTERN = re.compile(
    r'(?P<ip>\S+) .* \[(?P<time>.*?)\] "(?P<method>\S+) (?P<url>.*?) HTTP'
)

def parse_logs(log_file):
    parsed = []
    with open(log_file, "r") as f:
        for line in f:
            match = LOG_PATTERN.search(line)
            if match:
                data = match.groupdict()
                data["time"] = datetime.strptime(
                    data["time"], "%d/%b/%Y:%H:%M:%S"
                )
                parsed.append(data)
    return parsed
