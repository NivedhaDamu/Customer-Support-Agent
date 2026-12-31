
from tools.serper_tool import search_web

print("\n===== SERPER WEB SEARCH TEST =====")

query = input("\nEnter search query: ")

result = search_web.run(query)

print("\n===== SERPER TOOL OUTPUT =====")
print(result)
