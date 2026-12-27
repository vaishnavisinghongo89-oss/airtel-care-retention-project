CREATE TABLE IF NOT EXISTS subscribers (
    subscriber_id TEXT PRIMARY KEY,
    tenure_months REAL,
    monthly_charges_inr REAL,
    churned INTEGER
);

CREATE TABLE IF NOT EXISTS tickets (
    ticket_id TEXT PRIMARY KEY,
    subscriber_id TEXT,
    issue_type TEXT,
    urgency TEXT,
    created_at TEXT
);

CREATE TABLE IF NOT EXISTS monthly_usage (
    subscriber_id TEXT,
    month TEXT,
    usage_gb REAL
);