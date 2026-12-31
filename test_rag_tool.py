
from tools.rag_tool import search_knowledge_base

print("\n===== CREWAI RAG TOOL TEST =====")

query = input("\nEnter customer query: ")

# Pass the query as a string, not as a dictionary
result = search_knowledge_base.run(query)

print("\n===== RAG TOOL OUTPUT =====")
print(result)
