import os
from dotenv import load_dotenv
import qdrant_client

from llama_index.core import VectorStoreIndex
from llama_index.vector_stores.qdrant import QdrantVectorStore
from llama_index.readers.file import PyMuPDFReader
from llama_index.core.node_parser import SentenceSplitter

load_dotenv()


# 🔎 Detect regulation from filename
def detect_policy(file_name):

    name = file_name.lower()

    if "gdpr" in name:
        return "GDPR"
    elif "pci" in name:
        return "PCI-DSS"
    elif "nist" in name:
        return "NIST"

    return "GENERAL"


def build_index(embed_model):

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(BASE_DIR, "data", "policies")

    loader = PyMuPDFReader()
    documents = []

    print("\n✅ Loading documents...\n")

    for file in os.listdir(data_path):
        if file.endswith(".pdf"):

            policy = detect_policy(file)

            docs = loader.load_data(os.path.join(data_path, file))

            for doc in docs:
                # Attach metadata early
                doc.metadata["policy"] = policy
                doc.metadata["source_file"] = file

            documents.extend(docs)

            print(f"Loaded: {file} → Tagged as {policy}")

    print(f"\n📚 Total documents loaded: {len(documents)}")

    # 🔥 ENTERPRISE CHUNKING
    splitter = SentenceSplitter(
        chunk_size=800,
        chunk_overlap=120
    )

    nodes = splitter.get_nodes_from_documents(documents)

    print(f"🧩 Total nodes created after chunking: {len(nodes)}")

    # 🔥 In-memory Qdrant (stable for development)
    client = qdrant_client.QdrantClient(":memory:")

    vector_store = QdrantVectorStore(
        client=client,
        collection_name="rag_evidence"
    )

    index = VectorStoreIndex(
        nodes,
        vector_store=vector_store,
        embed_model=embed_model
    )

    print("\n✅ Enterprise vector index created successfully!")

    return index, client
