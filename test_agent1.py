
from crewai import Task, Crew

from agents import rag_agent


print("\n===== TECHMART CUSTOMER SUPPORT =====")

customer_query = input("\nEnter customer query: ")


rag_task = Task(
    description=f"""
    A customer has asked the following question:

    CUSTOMER QUERY:
    {customer_query}

    Your responsibilities:

    1. Use the TechMart Knowledge Base RAG Search
       tool to retrieve relevant information.

    2. Carefully evaluate the retrieved content.

    3. Decide whether the retrieved information
       sufficiently answers the customer's question.

    4. Mark the result SUFFICIENT only when the
       retrieved evidence directly supports a
       complete and reliable answer.

    5. Mark the result INSUFFICIENT when:
       - No relevant information is available.
       - Important details are missing.
       - The customer asks for latest information
         not available in the knowledge base.
       - The retrieved content does not answer
         the actual question.

    6. Never invent facts or policies.

    Return your response in exactly this format:

    DECISION: SUFFICIENT or INSUFFICIENT

    FINAL_ANSWER:
    Your customer-facing answer.

    If information is insufficient, explain briefly
    that you will search for additional information.
    """,

    expected_output=(
        "A clear decision of SUFFICIENT or INSUFFICIENT, "
        "followed by a customer-facing answer."
    ),

    agent=rag_agent
)


crew = Crew(
    agents=[rag_agent],
    tasks=[rag_task],
    verbose=True
)


result = crew.kickoff()

print("\n===== AGENT 1 FINAL RESULT =====")
print(result)
