def fetch_rules():
    return {
        "keywords": {
            "urgency": [
                "urgent",
                "act now",
                "immediate action required",
                "respond immediately",
                "time sensitive",
                "final warning",
                "last chance",
                "deadline today",
                "response needed asap"
            ],
            "credential": [
                "verify account",
                "confirm password",
                "reset your password",
                "login required",
                "account verification",
                "security check required",
                "update credentials",
                "re-authenticate",
                "confirm identity",
                "suspicious login attempt"
            ],
            "financial": [
                "payment pending",
                "invoice attached",
                "payment required",
                "wire transfer",
                "bank verification",
                "transaction failed",
                "refund available",
                "billing update required",
                "overdue invoice",
                "payment declined"
            ],
            "delivery": [
                "delivery failed",
                "package on hold",
                "shipment delayed",
                "track your package",
                "customs clearance required",
                "update delivery address"
            ],
            "legal": [
                "legal notice",
                "court summons",
                "tax penalty",
                "compliance warning",
                "lawsuit notice",
                "final legal warning"
            ],
            "executive_fraud": [
                "ceo request",
                "urgent request from boss",
                "confidential task",
                "gift card purchase",
                "executive request",
                "manager needs help urgently"
            ]
        },
        "regex": [
            # Urgency + Financial combo
            r"(urgent|immediate).*(payment|transfer|invoice)",

            # Credential harvesting
            r"(verify|confirm|update).*(account|password|credentials)",
            r"(login|sign[\s-]?in).*(required|attempt|alert)",

            # Financial fraud patterns
            r"(wire|bank|transfer).*(urgent|today|now)",
            r"(invoice|payment).*(overdue|pending|failed)",

            # Delivery scams
            r"(delivery|shipment|package).*(failed|delayed|hold)",

            # Legal threats
            r"(legal|court|tax).*(notice|warning|action)",

            # Executive impersonation
            r"(ceo|boss|manager).*(urgent|request|payment)",

            # Attachment lure
            r"(invoice|document|file).*(attached|secure|encrypted)",

            # Urgency pressure
            r"(respond|act).*(now|immediately|within\s?\d+\s?hours)"
        ]
    }
