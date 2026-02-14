def build_result(raw, normalized, score, matches, threat):
    return {
        "original_subject": raw,
        "normalized_subject": normalized,
        "risk_score": score,
        "matches": matches,
        "threat_level": threat
    }
