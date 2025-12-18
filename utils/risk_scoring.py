def calculate_risk(attack_type, frequency_flag):
    score = 0

    if attack_type == "SQL Injection":
        score += 50
    elif attack_type == "XSS":
        score += 40

    if frequency_flag:
        score += 30

    return score
