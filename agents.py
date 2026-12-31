
from crewai import Agent, LLM
from dotenv import load_dotenv

from tools.rag_tool import search_knowledge_base
from tools.serper_tool import search_web
from tools.logging_tool import log_customer_interaction

load_dotenv()


# Initialize LLM
llm = LLM(
    model="openai/gpt-4o-mini",
    temperature=0
)


# Agent 1 - Customer Support RAG Agent
rag_agent = Agent(
    role="TechMart Customer Support Specialist",

    goal=(
        "Resolve customer queries using only the "
        "TechMart internal knowledge base. "
        "Evaluate retrieved evidence carefully and "
        "identify when information is insufficient."
    ),

    backstory=(
        "You are an experienced customer support "
        "specialist working for TechMart, an online "
        "electronics retailer. You use the internal "
        "knowledge base to answer customer questions. "
        "You never invent policies, prices, delivery "
        "commitments or other information."
    ),

    llm=llm,
    tools=[search_knowledge_base],
    verbose=True,
    allow_delegation=False
)


# Agent 2 - Web Search Agent
web_search_agent = Agent(
    role="TechMart Web Research Specialist",

    goal=(
        "Find additional information for customer "
        "queries that cannot be answered using the "
        "internal TechMart knowledge base."
    ),

    backstory=(
        "You are a web research specialist supporting "
        "TechMart customer service. You use Google "
        "search results retrieved through Serper to "
        "research unanswered customer questions. "
        "You carefully evaluate the relevance of each "
        "result and provide answers grounded in the "
        "available search evidence. You never invent "
        "facts or claim that a webpage was fully "
        "verified when only its search snippet is available."
    ),

    llm=llm,
    tools=[search_web],
    verbose=True,
    allow_delegation=False
)


# Agent 3 - Customer Interaction Logging Agent
logging_agent = Agent(
    role="TechMart Customer Interaction Logging Specialist",

    goal=(
        "Reliably record every completed customer "
        "interaction using the TechMart logging tool."
    ),

    backstory=(
        "You are responsible for maintaining TechMart's "
        "customer support interaction records. You "
        "receive the original customer query, the name "
        "of the agent that handled it, and the final "
        "customer-facing answer. You must pass these "
        "details accurately to the logging tool. "
        "Never modify or invent interaction details."
    ),

    llm=llm,
    tools=[log_customer_interaction],
    verbose=True,
    allow_delegation=False
)
