
from crewai.tools import tool

from rag.retriever import retrieve_documents


@tool("TechMart Knowledge Base RAG Search")
def search_knowledge_base(query: str) -> str:
    """
    Search the TechMart internal knowledge base using
    vector similarity retrieval.

    Use this tool to find information about:
    company FAQs, payment methods, shipping, delivery,
    returns, refunds, damaged products and order policies.

    Returns relevant document content, source filenames
    and retrieval distance scores.

    If no useful information is available, the agent
    must report that the knowledge base cannot answer
    the question and request web search fallback.
    """

    try:
        results = retrieve_documents(query, top_k=3)

        if not results:
            return (
                "RAG_STATUS: INSUFFICIENT\n"
                "No relevant information was retrieved "
                "from the TechMart knowledge base."
            )

        formatted_results = []

        for index, result in enumerate(results, start=1):

            formatted_results.append(
                f"""
                Result {index}
                Source: {result['source']}
                Distance: {result['distance']:.4f}
                Content:
                {result['content']}
                """
            )

        response = "\n".join(formatted_results)

        return (
            "RAG_STATUS: RETRIEVAL_COMPLETED\n"
            "Evaluate whether the retrieved information "
            "actually answers the customer's question.\n\n"
            f"{response}"
        )

    except Exception as error:

        return (
            "RAG_STATUS: ERROR\n"
            f"Knowledge base retrieval failed: {str(error)}"
        )
