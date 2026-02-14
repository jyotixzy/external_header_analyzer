from scoring.weight_config import WEIGHTS

def match_keywords(subject, keyword_rules):
    score = 0
    matches = []

    for category, words in keyword_rules.items():
        for w in words:
            if w in subject:
                score += WEIGHTS.get(category, 5)
                matches.append(w)

    return score, matches
