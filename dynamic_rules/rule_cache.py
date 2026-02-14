from api_client.threat_rules_api import fetch_rules

CACHE = None

def get_cached_rules():
    global CACHE
    if CACHE is None:
        CACHE = fetch_rules()
    return CACHE
