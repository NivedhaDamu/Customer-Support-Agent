
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

VECTOR_STORE_DIR = (
    BASE_DIR / "vector_store" / "faiss_index"
)

# Initialize embeddings
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)


def load_vector_store():
    """Load the existing FAISS vector database."""

    if not VECTOR_STORE_DIR.exists():
        raise FileNotFoundError(
            "FAISS index not found. Run rag/ingest.py first."
        )

    vector_store = FAISS.load_local(
        str(VECTOR_STORE_DIR),
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store


def retrieve_documents(query: str, top_k: int = 3):
    """Retrieve relevant knowledge base chunks."""

    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("OPENAI_API_KEY is missing.")

    if not query.strip():
        raise ValueError("Customer query cannot be empty.")

    vector_store = load_vector_store()

    results = vector_store.similarity_search_with_score(
        query,
        k=top_k
    )

    retrieved_data = []

    for document, distance in results:

        retrieved_data.append({
            "content": document.page_content,
            "source": document.metadata.get("source", "Unknown"),
            "distance": float(distance)
        })

    return retrieved_data


if __name__ == "__main__":

    print("\n===== RAG RETRIEVAL TEST =====")

    customer_query = input(
        "\nEnter customer query: "
    )

    results = retrieve_documents(customer_query)

    if not results:
        print("\nNo relevant documents found.")

    else:
        for index, result in enumerate(results, start=1):

            print(f"\n--- Result {index} ---")

            print("Source:", result["source"])

            print("Distance:", round(result["distance"], 4))

            print("Content:", result["content"])

    print("\n===== RETRIEVAL COMPLETED =====")
