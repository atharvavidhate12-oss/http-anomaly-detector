import re

SQL_KEYWORDS = ["select", "union", "insert", "delete", "drop", "update"]

def extract_features(logs):
    features = []

    for log in logs:
        url = log["url"].lower()

        length = len(url)
        special_chars = sum(not c.isalnum() for c in url)
        sql_keywords = sum(1 for k in SQL_KEYWORDS if k in url)

        features.append([
            length,
            special_chars,
            sql_keywords
        ])

    return features
