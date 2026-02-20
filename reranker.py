from sentence_transformers import CrossEncoder

# Load once (enterprise pattern)
_reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


def rerank(query, nodes, top_k=5):
    """
    Rerank retrieved nodes using a cross-encoder.
    """

    if not nodes:
        return nodes

    pairs = [(query, node.text) for node in nodes]

    scores = _reranker.predict(pairs)

    ranked = sorted(
        zip(nodes, scores),
        key=lambda x: x[1],
        reverse=True
    )

    reranked_nodes = [node for node, _ in ranked[:top_k]]

    return reranked_nodes
