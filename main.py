# from llm.loader import load_llm
# from evidence.citation import build_citations
# from evidence.scoring import compute_confidence
# from evidence.strict_mode import enforce_strict_mode


# # Load once at startup (VERY GOOD practice)
# llm = load_llm()


# def ask(query, index):

#     retriever = index.as_retriever(similarity_top_k=5)

#     nodes = retriever.retrieve(query)

#     # ✅ Strict compliance check
#     strict = enforce_strict_mode(nodes)

#     if strict:
#         return strict

#     # ✅ Limit context size (prevents overflow)
#     context = "\n\n".join([n.text[:1000] for n in nodes])

#     # ⭐ MUCH STRONGER PROMPT
#     prompt = f"""
# You are a regulatory compliance assistant.

# RULES:
# - Answer ONLY using the provided evidence.
# - If the evidence is insufficient, say so.
# - DO NOT guess.
# - DO NOT use prior knowledge.
# - Be precise and formal.

# EVIDENCE:
# {context}

# QUESTION:
# {query}

# ANSWER:
# """

#     # ✅ Lower temperature = safer answers
#     answer = llm(
#         prompt,
#         temperature=0.2,
#         max_new_tokens=512
#     )

#     return {
#         "answer": answer.strip(),
#         "citations": build_citations(nodes),
#         "confidence": compute_confidence(nodes)
#     }
import os
from dotenv import load_dotenv

from llm.loader import load_llm
from evidence.citation import build_citations
from evidence.scoring import compute_confidence
from evidence.strict_mode import enforce_strict_mode
from retrieval.policy_detector import detect_policy_from_query
from retrieval.reranker import rerank


from llama_index.core.vector_stores import MetadataFilters, ExactMatchFilter


load_dotenv()

# ✅ Load Groq once at startup
llm = load_llm()


def ask(query, index):

    # 🔥 Detect policy from query
    policy = detect_policy_from_query(query)

    if policy:

        print(f"✅ Policy detected: {policy}")

        filters = MetadataFilters(
            filters=[
                ExactMatchFilter(
                    key="policy",
                    value=policy
                )
            ]
        )

        retriever = index.as_retriever(
            similarity_top_k=5,
            filters=filters
        )

    else:

        print("⚠️ No policy detected — searching all documents.")

        retriever = index.as_retriever(similarity_top_k=5)

    #nodes = retriever.retrieve(query)
    # Step 1: Retrieve broader candidate set
    nodes = retriever.retrieve(query)

    # Step 2: Rerank for true relevance
    nodes = rerank(query, nodes, top_k=5)



    # ✅ Strict compliance guardrail
    strict = enforce_strict_mode(nodes)

    if strict:
        return strict

    # ✅ Prevent context overflow
    context = "\n\n".join([n.text[:1000] for n in nodes])

    # ⭐ Strong compliance prompt
    prompt = prompt = f"""
You are an enterprise regulatory compliance assistant.

You must answer ONLY using the provided regulatory evidence.

STRICT RULES:
1. Do NOT use outside knowledge.
2. Do NOT guess.
3. If evidence is insufficient, clearly state:
   "Insufficient regulatory evidence found."
4. Extract the most relevant requirement details.
5. If a specific requirement number is mentioned, clearly explain its objective and controls.
6. Provide structured, precise, compliance-style language.

FORMAT:
- Start with a clear heading (if applicable).
- Provide bullet points for requirements.
- Be formal and audit-ready.

REGULATORY EVIDENCE:
{context}

QUESTION:
{query}

FINAL ANSWER:
"""


    # ✅ Groq Chat Completion
    response = llm.chat.completions.create(
        model=os.getenv("GROQ_MODEL"),
        messages=[
            {"role": "system", "content": "You are a regulatory compliance assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=512
    )

    answer = response.choices[0].message.content.strip()

    return {
        "answer": answer,
        "citations": build_citations(nodes),
        "confidence": compute_confidence(nodes)
    }
