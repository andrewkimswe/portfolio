WITH events (wafer, id, start_min, end_min) AS (
    SELECT 'W01', 1, 540, 720  -- 09:00 ~ 12:00
    UNION ALL SELECT 'W01', 2, 570, 600
    UNION ALL SELECT 'W01', 3, 660, 780
    UNION ALL SELECT 'W01', 4, 840, 870
    UNION ALL SELECT 'W02', 5, 540, 660
    UNION ALL SELECT 'W02', 6, 600, 720
),
prior_end AS (
    SELECT *,
           MAX(end_min) OVER (
               PARTITION BY wafer
               ORDER BY start_min, end_min, id
               ROWS BETWEEN UNBOUNDED PRECEDING
                        AND 1 PRECEDING
           ) AS prev_max
    FROM events
    WHERE end_min > start_min
),
islands AS (
    SELECT *,
           SUM(CASE WHEN prev_max IS NULL
                      OR start_min > prev_max
                    THEN 1 ELSE 0 END) OVER (
               PARTITION BY wafer
               ORDER BY start_min, end_min, id
               ROWS UNBOUNDED PRECEDING
           ) AS block_id
    FROM prior_end
),
merged AS (
    SELECT wafer, block_id,
           MIN(start_min) AS lo, MAX(end_min) AS hi
    FROM islands
    GROUP BY wafer, block_id
)
SELECT wafer, SUM(hi - lo) AS active_minutes
FROM merged
GROUP BY wafer
ORDER BY wafer;
