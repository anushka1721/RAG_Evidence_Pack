from ingestion.loader import load_embedder
from ingestion.indexer import build_index
from app.main import ask


def main():

    print("🔹 Starting Compliance RAG...\n")

    embed = load_embedder()

    # ⭐ Build index at startup (stable)
    index, client = build_index(embed)

    print("\n✅ Compliance RAG Ready!")
    print("Type 'exit' to stop.\n")

    try:
        while True:

            query = input("💬 Ask your compliance question: ")

            if query.lower() == "exit":
                break

            response = ask(query, index)

            print("\n📌 ANSWER:\n")
            print(response["answer"])

            print("\n📚 CITATIONS:")
            for c in response["citations"]:
                print("-", c["source"])

            print(f"\n🔥 Confidence: {response['confidence']}%")
            print("\n" + "="*60 + "\n")

    finally:
        client.close()
        print("✅ Session closed.")


if __name__ == "__main__":
    main()
