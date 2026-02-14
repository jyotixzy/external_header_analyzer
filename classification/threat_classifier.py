def classify_threat(score):

    if score <= 20:
        return "SAFE"
    elif score <= 50:
        return "SUSPICIOUS"
    else:
        return "PHISHING"
