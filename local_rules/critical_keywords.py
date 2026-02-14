CRITICAL = [
    # Account / Security Threats
    "verify your password",
    "verify your account",
    "account suspended",
    "account locked",
    "security alert",
    "unauthorized login attempt",
    "password expired",
    "confirm your identity",
    "suspicious activity detected",
    "reset your password now",

    # Financial / Payment Urgency
    "urgent payment required",
    "payment failed",
    "invoice overdue",
    "pending payment",
    "wire transfer request",
    "bank verification required",
    "refund available now",
    "claim your refund",
    "transaction declined",
    "update billing information",

    # Executive / CEO Fraud
    "ceo urgent payment",
    "urgent request from ceo",
    "confidential payment request",
    "immediate action required boss",
    "urgent assistance needed",
    "purchase gift cards urgently",

    # Prize / Reward Scams
    "you won a prize",
    "claim your reward",
    "lottery winner",
    "free gift card",
    "exclusive offer just for you",
    "limited time reward",

    # Delivery / Package Scams
    "package delivery failed",
    "delivery attempt failed",
    "track your shipment now",
    "customs clearance required",
    "update delivery address",

    # Legal / Threat Messages
    "legal notice",
    "lawsuit filed against you",
    "final warning",
    "court summons",
    "tax penalty notice",
    "irs action required",

    # Malware / Attachment Lures
    "important document attached",
    "scan attached file",
    "open attachment immediately",
    "secure message attached",
    "invoice attached urgent",

    # Urgency / Pressure Words
    "act immediately",
    "urgent response needed",
    "time sensitive request",
    "respond within 24 hours",
    "immediate verification required"
]


def check_local_critical(subject):
    score = 0
    matches = []

    for kw in CRITICAL:
        if kw in subject:
            score += 30
            matches.append(kw)

    return score, matches
