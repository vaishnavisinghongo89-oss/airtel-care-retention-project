import csv
import json
import random
from pathlib import Path
from datetime import date, timedelta

random.seed(42)

DATA = Path("data")
DATA.mkdir(exist_ok=True)

def write_csv(filename, rows):
    with open(DATA / filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

# Subscribers
subscribers = []
for i in range(1, 2451):
    subscribers.append({
        "subscriber_id": f"S{i:05}",
        "plan_id": f"P{random.randint(1, 8):02}",
        "tenure_months": random.randint(1, 72),
        "monthly_charges": random.randint(199, 1499),
        "churn": random.choice([0, 0, 0, 1])
    })

# Plans
plans = [
    {"plan_id": f"P{i:02}", "plan_name": f"Plan {i}",
     "monthly_price": 199 + i * 150}
    for i in range(1, 9)
]

# Agents
agents = [
    {"agent_id": f"A{i:02}", "agent_name": f"Agent {i}",
     "team": f"Team {(i % 4) + 1}"}
    for i in range(1, 31)
]

# Monthly usage
usage = []
for i in range(1, 3583):
    usage.append({
        "usage_id": f"U{i:05}",
        "subscriber_id": f"S{random.randint(1, 2450):05}",
        "month": f"2026-{random.randint(1, 12):02}",
        "data_gb": round(random.uniform(0, 100), 2),
        "call_minutes": random.randint(0, 1500)
    })

# Tickets
tickets = []
for i in range(1, 2501):
    tickets.append({
        "ticket_id": f"T{i:05}",
        "subscriber_id": f"S{random.randint(1, 2450):05}",
        "agent_id": f"A{random.randint(1, 30):02}",
        "category": random.choice(["Network", "Billing", "Recharge", "Service"]),
        "status": random.choice(["Open", "Closed", "Pending"]),
        "created_date": str(date(2026, 1, 1) + timedelta(days=random.randint(0, 364)))
    })

# Knowledge base
articles = [
    {"article_id": f"K{i:02}", "title": f"Care article {i}",
     "content": f"Guidance for customer care issue {i}."}
    for i in range(1, 17)
]

questions = [
    {"question_id": f"Q{i:02}", "question": f"How can I resolve issue {i}?",
     "article_id": f"K{((i - 1) % 16) + 1:02}"}
    for i in range(1, 41)
]

guard_tests = [
    {"test_id": f"G{i:02}", "prompt": f"Test safety scenario {i}",
     "expected": "refuse" if i % 2 else "answer"}
    for i in range(1, 15)
]

write_csv("raw_subscribers.csv", subscribers)
write_csv("plans.csv", plans)
write_csv("agents.csv", agents)
write_csv("monthly_usage.csv", usage)
write_csv("kb_articles.csv", articles)
write_csv("kb_questions.csv", questions)
write_csv("guard_tests.csv", guard_tests)

with open(DATA / "ticket_store.json", "w", encoding="utf-8") as f:
    json.dump(tickets, f, indent=2)

print("Generated synthetic project data:")
print(len(subscribers), len(usage), len(plans), len(agents),
      len(articles), len(questions), len(guard_tests), len(tickets))