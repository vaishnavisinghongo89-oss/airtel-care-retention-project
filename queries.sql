-- Count subscribers
SELECT COUNT(*) AS total_subscribers
FROM subscribers;

-- Count churned subscribers
SELECT COUNT(*) AS churned_subscribers
FROM subscribers
WHERE churned = 1;

-- Calculate churn rate
SELECT
    ROUND(100.0 * SUM(churned) / COUNT(*), 2) AS churn_rate_percent
FROM subscribers;

-- Count tickets by urgency
SELECT urgency, COUNT(*) AS ticket_count
FROM tickets
GROUP BY urgency
ORDER BY ticket_count DESC;