# def build_citations(nodes):

#     citations = []

#     for n in nodes:

#         citations.append({
#             "source": n.metadata.get("file_name", "unknown"),
#             "score": round(n.score, 3) if n.score else None,
#             "text_preview": n.text[:200]
#         })

#     return citations
def build_citations(nodes):
    """
    Build structured citations from retrieved nodes.
    Safe for missing metadata and production-ready.
    """

    citations = []

    for n in nodes:
        metadata = n.metadata or {}

        # Try multiple possible metadata keys
        source = (
            metadata.get("file_name")
            or metadata.get("filename")
            or metadata.get("source")
            or metadata.get("file_path")
            or "unknown"
        )

        citation = {
            "source": source,
            "score": round(n.score, 3) if getattr(n, "score", None) else None,
            "text_preview": n.text[:200] if getattr(n, "text", None) else None,
        }

        citations.append(citation)

    return citations