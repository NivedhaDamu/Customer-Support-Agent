
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

# Load environment variables
load_dotenv()

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"
VECTOR_STORE_DIR = BASE_DIR / "vector_store" / "faiss_index"


def load_documents():
    """Load all TXT documents from the knowledge base."""

    documents = []

    for file_path in KNOWLEDGE_BASE_DIR.glob("*.txt"):
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        if content.strip():
            documents.append(
                Document(
                    page_content=content,
                    metadata={"source": file_path.name}
                )
            )

    if not documents:
        raise ValueError(
            "No documents found in the knowledge_base folder."
        )

    print(f"Loaded {len(documents)} documents.")

    return documents


def split_documents(documents):
    """Split documents into smaller chunks."""

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    chunks = text_splitter.split_documents(documents)

    print(f"Created {len(chunks)} text chunks.")

    return chunks


def create_vector_store(chunks):
    """Generate embeddings and save them in FAISS."""

    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("OPENAI_API_KEY is missing from .env")

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    VECTOR_STORE_DIR.mkdir(parents=True, exist_ok=True)

    vector_store.save_local(str(VECTOR_STORE_DIR))

    print(f"FAISS index saved at: {VECTOR_STORE_DIR}")


def main():
    print("\n===== CUSTOMER SUPPORT RAG INGESTION =====")

    documents = load_documents()

    chunks = split_documents(documents)

    create_vector_store(chunks)

    print("\nRAG ingestion completed successfully!")


if __name__ == "__main__":
    main()
