from preprocess.parser import extract_subject
from preprocess.normalizer import normalize_text
from local_rules.critical_keywords import check_local_critical
from dynamic_rules.rule_cache import get_cached_rules
from dynamic_rules.keyword_matcher import match_keywords
from dynamic_rules.regex_engine import match_regex
from scoring.risk_calculator import calculate_score
from classification.threat_classifier import classify_threat
from models.result_model import build_result


def analyze_subject(raw_subject):

    subject = extract_subject(raw_subject)
    subject = normalize_text(subject)

    local_score, local_matches = check_local_critical(subject)

    rules = get_cached_rules()

    dyn_score, dyn_matches = match_keywords(subject, rules["keywords"])
    regex_score, regex_matches = match_regex(subject, rules["regex"])

    total_score = calculate_score(
        local_score,
        dyn_score,
        regex_score
    )

    threat = classify_threat(total_score)

    return build_result(
        raw_subject,
        subject,
        total_score,
        local_matches + dyn_matches + regex_matches,
        threat
    )
