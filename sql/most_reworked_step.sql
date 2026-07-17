-- Rework means the same activity occurred more than once in one case

WITH repeated_steps AS (
    SELECT
        case_id,
        activity,
        COUNT(*) AS occurrence_count
    FROM p2p_events
    GROUP BY case_id, activity
    HAVING COUNT(*) > 1
)
SELECT
    activity,
    COUNT(*) AS cases_with_rework,
    SUM(occurrence_count - 1) AS total_rework_events
FROM repeated_steps
GROUP BY activity
ORDER BY total_rework_events DESC;