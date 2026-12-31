
from tools.logging_tool import log_customer_interaction


print("\n===== TECHMART LOGGING TOOL TEST =====")


query = "What is your return policy?"

source_agent = "Agent 1 - RAG"

final_output = (
    "TechMart accepts eligible returns within "
    "7 days of delivery, subject to its return policy."
)


result = log_customer_interaction.run(
    query,
    source_agent,
    final_output
)


print("\n===== LOGGING TOOL OUTPUT =====")
print(result)
