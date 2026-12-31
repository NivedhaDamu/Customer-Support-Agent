# TechMart AI Customer Support – Multi-Agent RAG System

An AI-powered customer support system built using **CrewAI, Vector RAG, FAISS, OpenAI and Serper**. It uses multiple specialised agents to answer customer queries from an internal knowledge base, search the web when information is unavailable, and maintain interaction logs.

## Project Overview

The system follows a conditional multi-agent architecture with three specialised agents.

### Multi-Agent Architecture

1. **Agent 1 – Customer Support RAG Agent**
   - Retrieves relevant information from TechMart's internal knowledge base.
   - Uses OpenAI embeddings and FAISS vector search.
   - Evaluates whether the retrieved information sufficiently answers the customer query.
   - Routes unanswered queries to Agent 2.

2. **Agent 2 – Web Search Agent**
   - Uses Serper API to search the web.
   - Retrieves relevant search results and source URLs.
   - Provides evidence-based responses.
   - Clearly communicates when information cannot be verified.

3. **Agent 3 – Logging Agent**
   - Records customer interactions.
   - Captures the original query, date, timestamp, source agent and final response.
   - Appends interaction records to a Markdown-formatted log file.

## Workflow

**Scenario 1: Internal Knowledge Base Answer**

Customer Query → Agent 1 (Vector RAG) → Agent 3 (Logging) → Final Response

**Scenario 2: Web Search Fallback**

Customer Query → Agent 1 (Vector RAG) → Agent 2 (Serper Web Search) → Agent 3 (Logging) → Final Response

The routing logic is controlled explicitly through Python conditional statements.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| CrewAI | Multi-agent orchestration |
| OpenAI GPT-4o-mini | Agent reasoning |
| OpenAI text-embedding-3-small | Text embeddings |
| FAISS | Vector similarity search |
| LangChain | Document loading and splitting |
| Serper API | Google web search |
| python-dotenv | Environment configuration |

## Project Structure

```text
customer-support-agent/
│
├── agents.py
├── main.py
├── requirements.txt
├── .env
├── .gitignore
│
├── knowledge_base/
│   ├── company_faq.txt
│   ├── return_policy.txt
│   └── shipping_policy.txt
│
├── rag/
│   ├── __init__.py
│   ├── ingest.py
│   └── retriever.py
│
├── tools/
│   ├── rag_tool.py
│   ├── serper_tool.py
│   └── logging_tool.py
│
├── vector_store/
│   └── faiss_index/
│
└── logs/
    └── customer_support_logs.txt
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/customer-support-agent.git
cd customer-support-agent
```

### 2. Create and activate a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
SERPER_API_KEY=your_serper_api_key
```

Never commit your actual API keys.

### 5. Build the vector database

```bash
python rag/ingest.py
```

### 6. Run the application

```bash
python main.py
```

Enter a customer query when prompted.

## Sample Test Scenarios

| Customer Query | Expected Routing |
|---|---|
| What is your return policy? | Agent 1 → Agent 3 |
| How long does standard delivery take? | Agent 1 → Agent 3 |
| Latest international shipping regulations in India | Agent 1 → Agent 2 → Agent 3 |
| Does TechMart guarantee delivery within 24 hours to every PIN code in India? | Agent 1 → Agent 2 → Agent 3 |

## Key Features

- Conditional multi-agent routing.
- Internal knowledge-base retrieval using Vector RAG.
- External web search fallback using Serper.
- Evidence-based customer responses.
- Handling of insufficient or unsupported information.
- Automated customer interaction logging.
- Modular and reusable Python components.

## Future Enhancements

- Streamlit-based customer support interface.
- Conversation memory.
- Better source verification and freshness checks.
- Structured interaction analytics.
- Production-ready deployment.

## Disclaimer

TechMart is a fictional company created for this learning project. The policies and customer-support information in the knowledge base are sample data and should not be treated as actual commercial commitments.
Developed as part of a hands-on Generative AI and multi-agent learning journey.

**Technologies:** CrewAI | Vector RAG | FAISS | OpenAI | Serper | Python
