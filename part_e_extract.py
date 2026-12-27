from pathlib import Path
import pandas as pd
from contract import build_prompt, validate_response


def extract_ticket(message):
    prompt = build_prompt(message)

    # Placeholder: a real mock LLM response is not connected yet.
    return {
        "status": "pending",
        "prompt": prompt,
        "valid": False
    }


def main():
    source = Path("data/clean/tickets.csv")

    if not source.exists():
        print("Tickets data is missing. Extraction cannot run yet.")
        return

    tickets = pd.read_csv(source).head(300)

    results = []

    for _, ticket in tickets.iterrows():
        message = str(ticket.get("message", ""))
        result = extract_ticket(message)
        results.append(result)

    print(f"Prepared {len(results)} tickets for extraction.")
    print("A mock LLM connection is still required.")


if __name__ == "__main__":
    main()