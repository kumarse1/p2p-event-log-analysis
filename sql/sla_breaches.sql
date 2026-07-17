-- Assumption: cases taking more than 30 days breach the SLA

WITH case_durations AS (
    SELECT
        case_id,
        vendor,
        MIN(event_timestamp) AS start_time,
        MAX(event_timestamp) AS end_time,
        MAX(event_timestamp) - MIN(event_timestamp) AS cycle_time
    FROM p2p_events
    GROUP BY case_id, vendor
)
SELECT
    COUNT(*) AS total_cases,
    COUNT(*) FILTER (
        WHERE cycle_time > INTERVAL '30 days'
    ) AS sla_breaches,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE cycle_time > INTERVAL '30 days'
        ) / COUNT(*),
        2
    ) AS breach_percentage
FROM case_durations;