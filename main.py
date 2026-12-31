
import re

from crewai import Crew, Task

from agents import (
    rag_agent,
    web_search_agent,
    logging_agent
)


# --------------------------------------------------
# Helper: Extract the customer-facing answer
# --------------------------------------------------

def extract_final_answer(result):

    output = str(result).strip()

    match = re.search(
        r"FINAL_ANSWER:\s*(.*?)(?:\nSOURCES:|\Z)",
        output,
        re.DOTALL | re.IGNORECASE
    )

    if match:
        return match.group(1).strip()

    return output


# --------------------------------------------------
# Agent 1: Internal Vector RAG
# --------------------------------------------------

def run_rag_agent(customer_query):

    rag_task = Task(
        description=f"""
        A customer has asked:

        CUSTOMER QUERY:
        {customer_query}

        Instructions:

        1. Search the TechMart internal knowledge base
           using the RAG tool.

        2. Evaluate whether the retrieved evidence
           directly answers the customer's question.

        3. Return SUFFICIENT only when the evidence
           supports a complete and reliable answer.

        4. Return INSUFFICIENT when information is
           missing, irrelevant or not available.

        5. Never invent policies or facts.

        Return exactly this format:

        DECISION: SUFFICIENT or INSUFFICIENT

        FINAL_ANSWER:
        Your customer-facing answer.

        If insufficient, explain that additional
        information will be searched online.
        """,

        expected_output=(
            "A decision of SUFFICIENT or INSUFFICIENT "
            "and a customer-facing answer."
        ),

        agent=rag_agent
    )

    crew = Crew(
        agents=[rag_agent],
        tasks=[rag_task],
        verbose=True
    )

    return crew.kickoff()


# --------------------------------------------------
# Agent 2: Serper Web Search
# --------------------------------------------------

def run_web_search_agent(customer_query):

    web_task = Task(
        description=f"""
        The TechMart internal knowledge base could not
        sufficiently answer this customer query.

        ORIGINAL CUSTOMER QUERY:
        {customer_query}

        Instructions:

        1. Search the web using the Serper tool.
        2. Prioritize the original customer query.
        3. Evaluate the relevance of the search results.
        4. Answer using only the available search evidence.
        5. Include relevant source URLs.
        6. Do not invent facts.
        7. Do not claim that search snippets represent
           full webpage verification.
        8. If the results are insufficient, clearly
           explain that the information could not
           be verified.

        Return exactly this format:

        DECISION: ANSWER_FOUND or INSUFFICIENT

        FINAL_ANSWER:
        Your customer-facing answer.

        SOURCES:
        Relevant source URLs.
        """,

        expected_output=(
            "A grounded customer-facing answer with "
            "a decision and relevant source URLs."
        ),

        agent=web_search_agent
    )

    crew = Crew(
        agents=[web_search_agent],
        tasks=[web_task],
        verbose=True
    )

    return crew.kickoff()


# --------------------------------------------------
# Agent 3: Customer Interaction Logging
# --------------------------------------------------

def run_logging_agent(
    customer_query,
    source_agent,
    final_output
):

    logging_task = Task(
        description=f"""
        Record this completed customer interaction.

        CUSTOMER QUERY:
        {customer_query}

        SOURCE AGENT:
        {source_agent}

        FINAL CUSTOMER OUTPUT:
        {final_output}

        Instructions:

        1. Use the TechMart Customer Interaction Logger.
        2. Pass the original query exactly.
        3. Pass the source agent exactly.
        4. Pass the final output exactly.
        5. Do not modify or invent any information.
        6. Confirm whether logging succeeded.

        Return the logging status.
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

    return crew.kickoff()


# --------------------------------------------------
# MAIN CONTROLLER
# --------------------------------------------------

def main():

    print("\n======================================")
    print(" TECHMART AI CUSTOMER SUPPORT SYSTEM")
    print("======================================")

    customer_query = input(
        "\nEnter your customer query: "
    ).strip()

    if not customer_query:
        print("\nPlease enter a valid customer query.")
        return

    source_agent = "Agent 1 - RAG"

    final_output = ""

    # ----------------------------------------------
    # Step 1: Run Agent 1
    # ----------------------------------------------

    print("\n[ROUTING] Sending query to Agent 1 - RAG...")

    try:

        rag_result = run_rag_agent(customer_query)

        rag_text = str(rag_result)

        decision_match = re.search(
            r"DECISION:\s*(SUFFICIENT|INSUFFICIENT)",
            rag_text,
            re.IGNORECASE
        )

        decision = (
            decision_match.group(1).upper()
            if decision_match
            else "INSUFFICIENT"
        )

        print("\n[AGENT 1 DECISION]", decision)

        if decision == "SUFFICIENT":

            final_output = extract_final_answer(
                rag_text
            )

            source_agent = "Agent 1 - RAG"

            print(
                "\n[ROUTING] Agent 1 found sufficient "
                "information."
            )

        else:

            print(
                "\n[ROUTING] Agent 1 could not answer "
                "sufficiently. Switching to Agent 2..."
            )

            source_agent = "Agent 2 - Web Search"

            web_result = run_web_search_agent(
                customer_query
            )

            web_text = str(web_result)

            final_output = extract_final_answer(
                web_text
            )

            print(
                "\n[ROUTING] Agent 2 completed web research."
            )

    except Exception as error:

        print("\n[ERROR] Customer support processing failed.")

        print("Details:", error)

        final_output = (
            "We are sorry. We could not process your "
            "request at this time. Please contact "
            "TechMart customer support."
        )

        source_agent = (
            "Agent 1 - RAG"
            if not final_output
            else source_agent
        )

    # ----------------------------------------------
    # Step 2: Run Agent 3 in either routing path
    # ----------------------------------------------

    print("\n[ROUTING] Sending interaction to Agent 3 - Logging...")

    try:

        logging_result = run_logging_agent(
            customer_query,
            source_agent,
            final_output
        )

        print("\n[LOGGING AGENT RESULT]")
        print(logging_result)

    except Exception as error:

        print("\n[LOGGING ERROR]", error)

        print(
            "Warning: The customer response is available, "
            "but logging could not be confirmed."
        )

    # ----------------------------------------------
    # Step 3: Display final customer response
    # ----------------------------------------------

    print("\n======================================")
    print(" TECHMART CUSTOMER SUPPORT RESPONSE")
    print("======================================")

    print("\n", final_output)

    print("\n======================================")
    print(" Source Agent:", source_agent)
    print("======================================")


if __name__ == "__main__":
    main()
