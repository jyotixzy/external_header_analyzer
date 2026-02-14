import re

def match_regex(subject, patterns):
    score = 0
    matches = []

    for p in patterns:
        if re.search(p, subject):
            score += 20
            matches.append(f"regex:{p}")

    return score, matches
