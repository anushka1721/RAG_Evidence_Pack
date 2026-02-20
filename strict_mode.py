def enforce_strict_mode(nodes):
    """
    Prevent hallucinations.
    If no evidence is retrieved,
    DO NOT allow the LLM to answer.
    """

    if not nodes or len(nodes) == 0:

        return {
            "answer": "❌ Insufficient regulatory evidence found. Cannot generate a compliant answer.",
            "citations": [],
            "confidence": 0
        }

    return None
