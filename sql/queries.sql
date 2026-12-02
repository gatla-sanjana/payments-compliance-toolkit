-- name: failure_rate_by_method
SELECT method,
       COUNT(*) AS payments,
       SUM(CASE WHEN status = 'FAILED' THEN 1 ELSE 0 END) AS failed,
       ROUND(100.0 * SUM(CASE WHEN status = 'FAILED' THEN 1 ELSE 0 END) / COUNT(*), 2) AS failure_rate_pct,
       ROUND(AVG(amount_eur), 2) AS avg_amount_eur
FROM payments
GROUP BY method
ORDER BY failure_rate_pct DESC;

-- name: instant_within_10s_by_hour
SELECT CAST(strftime('%H', timestamp) AS INTEGER) AS hour_of_day,
       COUNT(*) AS instant_payments,
       SUM(CASE WHEN processing_seconds <= 10 THEN 1 ELSE 0 END) AS within_10s,
       ROUND(100.0 * SUM(CASE WHEN processing_seconds <= 10 THEN 1 ELSE 0 END) / COUNT(*), 2) AS within_10s_pct
FROM payments
WHERE method = 'SEPA_INSTANT' AND status = 'SETTLED'
GROUP BY hour_of_day
ORDER BY hour_of_day;

-- name: failure_reasons_by_method
SELECT method, failure_reason, COUNT(*) AS cases,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (PARTITION BY method), 1) AS share_of_method_failures_pct
FROM payments
WHERE status = 'FAILED'
GROUP BY method, failure_reason
ORDER BY method, cases DESC;

-- name: daily_volume_by_method
SELECT DATE(timestamp) AS day, method, COUNT(*) AS payments, ROUND(SUM(amount_eur), 2) AS total_eur
FROM payments
GROUP BY day, method
ORDER BY day, method;

-- name: largest_payments
SELECT txn_id, timestamp, customer_id, method, amount_eur, country, status
FROM payments
ORDER BY amount_eur DESC
LIMIT 10;

-- name: velocity_flags
-- Customers with 8 or more instant payments within a 10-minute window
WITH counted AS (
  SELECT customer_id, txn_id, timestamp,
         COUNT(*) OVER (PARTITION BY customer_id ORDER BY CAST(strftime('%s', timestamp) AS INTEGER)
                        RANGE BETWEEN 600 PRECEDING AND CURRENT ROW) AS payments_in_10min
  FROM payments
  WHERE method = 'SEPA_INSTANT'
)
SELECT customer_id, MAX(payments_in_10min) AS max_payments_in_10min, MIN(timestamp) AS first_seen
FROM counted
WHERE payments_in_10min >= 8
GROUP BY customer_id
ORDER BY max_payments_in_10min DESC;



-- name: instant_within_5s_by_hour
SELECT
    CAST(strftime('%H', timestamp) AS INTEGER) AS hour_of_day,
    COUNT(*) AS instant_payments,
    SUM(CASE WHEN processing_seconds <= 5
        THEN 1 ELSE 0 END) AS within_5s,
    ROUND(
        100.0 * SUM(CASE WHEN processing_seconds <= 5
        THEN 1 ELSE 0 END) / COUNT(*), 2
    ) AS within_5s_pct
FROM payments
WHERE method = 'SEPA_INSTANT'
AND status = 'SETTLED'
GROUP BY hour_of_day
ORDER BY hour_of_day;



-- name: instant_processing_summary
SELECT
    COUNT(*) AS total_payments,
    ROUND(AVG(processing_seconds), 2) AS avg_seconds,
    SUM(CASE
        WHEN processing_seconds <= 5 THEN 1
        ELSE 0
    END) AS within_5s,
    SUM(CASE
        WHEN processing_seconds <= 10 THEN 1
        ELSE 0
    END) AS within_10s,
    ROUND(
        100.0 * SUM(CASE
            WHEN processing_seconds <= 5 THEN 1
            ELSE 0
        END) / COUNT(*), 2
    ) AS within_5s_pct,
    ROUND(
        100.0 * SUM(CASE
            WHEN processing_seconds <= 10 THEN 1
            ELSE 0
        END) / COUNT(*), 2
    ) AS within_10s_pct
FROM payments
WHERE method = 'SEPA_INSTANT'
AND status = 'SETTLED';
