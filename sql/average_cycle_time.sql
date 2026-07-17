-- Average cycle time per vendor
-- Cycle time = last event timestamp - first event timestamp

WITH case_cycle_times AS (
    SELECT
        case_id,
        vendor,
        MIN(event_timestamp) AS start_time,
        MAX(event_timestamp) AS end_time,
        MAX(event_timestamp) - MIN(event_timestamp) AS cycle_time
    FROM p2p_events
    WHERE vendor IS NOT NULL
    GROUP BY case_id, vendor
)
SELECT
    vendor,
    COUNT(*) AS total_cases,
    AVG(cycle_time) AS average_cycle_time
FROM case_cycle_times
GROUP BY vendor
ORDER BY average_cycle_time DESC;