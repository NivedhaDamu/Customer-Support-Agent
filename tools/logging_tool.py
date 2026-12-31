
from datetime import datetime
from pathlib import Path

from crewai.tools import tool


BASE_DIR = Path(__file__).resolve().parent.parent

LOG_FILE = (
    BASE_DIR / "logs" / "customer_support_logs.txt"
)


@tool("TechMart Customer Interaction Logger")
def log_customer_interaction(
    customer_query: str,
    source_agent: str,
    final_output: str
) -> str:
    """
    Record a customer interaction in the TechMart
    customer support log file.

    Records:
    - Date
    - Timestamp
    - Original customer query
    - Source agent
    - Final customer-facing output
    """

    try:
        LOG_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        current_time = datetime.now()

        date = current_time.strftime("%Y-%m-%d")

        timestamp = current_time.strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        def clean_text(value):
            return (
                str(value)
                .replace("|", "/")
                .replace("\n", " ")
                .replace("\r", " ")
                .strip()
            )

        query = clean_text(customer_query)
        agent = clean_text(source_agent)
        output = clean_text(final_output)

        # Create table header for the first entry
        if not LOG_FILE.exists() or LOG_FILE.stat().st_size == 0:

            with open(
                LOG_FILE,
                "a",
                encoding="utf-8"
            ) as file:

                file.write(
                    "| Date | Timestamp | Customer Query "
                    "| Source Agent | Final Output |\n"
                )

                file.write(
                    "|---|---|---|---|---|\n"
                )

        # Append interaction
        with open(
            LOG_FILE,
            "a",
            encoding="utf-8"
        ) as file:

            file.write(
                f"| {date} | {timestamp} | "
                f"{query} | {agent} | {output} |\n"
            )

        return (
            "LOG_STATUS: SUCCESS\n"
            "Customer interaction recorded successfully.\n"
            f"Log file: {LOG_FILE}"
        )

    except Exception as error:

        return (
            "LOG_STATUS: ERROR\n"
            f"Unable to record customer interaction: {str(error)}"
        )
