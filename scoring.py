def compute_confidence(nodes):
    """
    Simple but effective confidence score
    based on retrieval similarity.
    """

    if not nodes:
        return 0

    scores = [n.score for n in nodes if n.score]

    if not scores:
        return 0

    avg_score = sum(scores) / len(scores)

    return round(avg_score * 100, 2)
