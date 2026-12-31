
from crewai import Task, Crew

from agents import web_search_agent


print("\n===== TECHMART WEB SEARCH AGENT =====")

customer_query = input("\nEnter customer query: ")


web_task = Task(
    description=f"""
    A customer has asked the following question:

    CUSTOMER QUERY:
    {customer_query}

    Your responsibilities:

    1. Use the TechMart Google Web Search tool
       to search for relevant information.

    2. Evaluate the search results carefully.

    3. Prepare a clear and helpful answer based
       only on the information available in the
       search results.

    4. Include relevant source URLs in your answer.

    5. Do not invent facts or make unsupported claims.

    6. Remember that search snippets are not the
       same as full webpage verification.

    7. If the search results are insufficient,
       clearly tell the customer that you could
       not verify the required information.

    Return your response in this format:

    DECISION: ANSWER_FOUND or INSUFFICIENT

    FINAL_ANSWER:
    Your customer-facing answer.

    SOURCES:
    Relevant source URLs.
    """,

    expected_output=(
        "A customer-facing answer grounded in Serper "
        "search results, with a clear decision and "
        "relevant source URLs."
    ),

    agent=web_search_agent
)


crew = Crew(
    agents=[web_search_agent],
    tasks=[web_task],
    verbose=True
)


result = crew.kickoff()

print("\n===== AGENT 2 FINAL RESULT =====")
print(result)

