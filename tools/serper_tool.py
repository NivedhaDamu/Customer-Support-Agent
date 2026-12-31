
import os
import requests

from dotenv import load_dotenv
from crewai.tools import tool

load_dotenv()

SERPER_URL = "https://google.serper.dev/search"


@tool("TechMart Google Web Search")
def search_web(query: str) -> str:
    """
    Search Google using the Serper API.

    Use this tool when the internal TechMart knowledge
    base does not contain sufficient information.

    Returns search result titles, URLs and snippets.
    Do not invent information beyond the search results.
    """

    api_key = os.getenv("SERPER_API_KEY")

    if not api_key:
        return "WEB_SEARCH_STATUS: ERROR\nSERPER_API_KEY is missing."

    if not query or not query.strip():
        return "WEB_SEARCH_STATUS: ERROR\nSearch query cannot be empty."

    headers = {
        "X-API-KEY": api_key,
        "Content-Type": "application/json"
    }

    payload = {
        "q": query,
        "gl": "in",
        "hl": "en",
        "num": 5
    }

    try:
        response = requests.post(
            SERPER_URL,
            headers=headers,
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        organic_results = data.get("organic", [])

        if not organic_results:
            return (
                "WEB_SEARCH_STATUS: NO_RESULTS\n"
                "No relevant Google search results were found."
            )

        formatted_results = []

        for index, result in enumerate(organic_results, start=1):

            title = result.get("title", "No title")
            link = result.get("link", "No URL")
            snippet = result.get("snippet", "No description available")

            formatted_results.append(
                f"""
Result {index}
Title: {title}
URL: {link}
Snippet: {snippet}
"""
            )

        return (
            "WEB_SEARCH_STATUS: SUCCESS\n"
            "Google search results retrieved successfully.\n"
            "Use the results as evidence and do not invent facts.\n\n"
            + "\n".join(formatted_results)
        )

    except requests.exceptions.RequestException as error:

        return (
            "WEB_SEARCH_STATUS: ERROR\n"
            f"Serper API request failed: {str(error)}"
        )

    except ValueError as error:

        return (
            "WEB_SEARCH_STATUS: ERROR\n"
            f"Invalid Serper API response: {str(error)}"
        )
