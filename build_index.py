from ingestion.loader import load_embedder
from ingestion.indexer import build_index


def main():

    embed_model = load_embedder()
    build_index(embed_model)

    print("✅ INDEX BUILD COMPLETE")


if __name__ == "__main__":
    main()
