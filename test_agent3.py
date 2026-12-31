
from crewai import Task, Crew

from agents import logging_agent


print("\n===== TECHMART LOGGING AGENT =====")


customer_query = input("\nEnter customer query: ")

source_agent = "Agent 1 - RAG"

final_output = (
    "TechMart accepts eligible returns within "
    "7 days of delivery, subject to its return policy."
)


logging_task = Task(
    description=f"""
    Record the following completed customer interaction.

    CUSTOMER QUERY:
    {customer_query}

    SOURCE AGENT:
    {source_agent}

    FINAL CUSTOMER OUTPUT:
    {final_output}

    Instructions:

    1. Use the TechMart Customer Interaction Logger tool.
    2. Pass the original customer query exactly.
    3. Pass the source agent exactly.
    4. Pass the final customer output exactly.
    5. Do not modify or invent any information.
    6. Confirm whether logging succeeded.

    Return the logging status and confirmation.
    """,

    expected_output=(
        "Confirmation that the customer interaction "
        "was successfully recorded."
    ),

    agent=logging_agent
)


crew = Crew(
    agents=[logging_agent],
    tasks=[logging_task],
    verbose=True
)


result = crew.kickoff()

print("\n===== AGENT 3 FINAL RESULT =====")
print(result)
