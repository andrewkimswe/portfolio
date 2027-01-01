WITH usage_per_issue AS (
    SELECT issue_id, SUM(qty) AS used_qty
    FROM material_use
    WHERE cancelled = 0
    GROUP BY issue_id
)
SELECT u.issue_id, u.used_qty, i.issued_qty,
       CASE
           WHEN i.issue_id IS NULL THEN 'MISSING'
           WHEN u.used_qty <> i.issued_qty THEN 'MISMATCH'
           ELSE 'OK'
       END AS result
FROM usage_per_issue AS u
LEFT JOIN material_issue AS i
  ON i.issue_id = u.issue_id;
