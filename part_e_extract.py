from pathlib import Path
import pandas as pd
from contract import build_prompt, validate_response

def extract_ticket(message):
    text = str(message).lower()

    if any(word in text for word in ["urgent", "emergency", "no service", "disconnected"]):
        urgency = "urgent"
    elif any(word in text for word in ["slow", "problem", "issue", "complaint"]):
        urgency = "normal"
    else:
        urgency = "low"

    response = {
        "status": "simulated",
        "urgency": urgency,
        "category": "service_support",
        "valid": True
    }

    return response

def main():
    source = Path("data/clean/tickets.csv")
    output = Path("outputs")
    output.mkdir(exist_ok=True)

    if not source.exists():
        print("Tickets data is missing.")
        return

    tickets = pd.read_csv(source).head(300)
    results = []

    for _, ticket in tickets.iterrows():
        message = ticket.get("message", ticket.get("category", ""))
        result = extract_ticket(message)
        results.append(result)

    pd.DataFrame(results).to_csv(
        output / "extraction_results.csv", index=False
    )

    print("Saved outputs/extraction_results.csv")
    print("Prepared tickets:", len(results))
    print("Note: urgency is simulated using keyword rules, not an LLM.")

if __name__ == "__main__":
    main()
