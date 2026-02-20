def detect_policy_from_query(query: str):

    q = query.lower()

    if "gdpr" in q:
        return "GDPR"

    elif "pci" in q:
        return "PCI-DSS"

    elif "nist" in q:
        return "NIST"

    return None
