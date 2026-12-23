-- Tier clinicians into three equal groups by baseline prescriptions,
-- then compare how often each tier is visited.
WITH tiered AS (
    SELECT doctor_id,
           NTILE(3) OVER (ORDER BY baseline_prescriptions DESC, doctor_id) AS tier_no
    FROM doctors
),
visit_counts AS (
    SELECT doctor_id, COUNT(*) AS n_visits FROM visits GROUP BY doctor_id
)
SELECT CASE t.tier_no WHEN 1 THEN 'High' WHEN 2 THEN 'Medium' ELSE 'Low' END AS tier,
       COUNT(*) AS clinicians,
       ROUND(AVG(COALESCE(v.n_visits, 0)), 2) AS avg_visits
FROM tiered t
LEFT JOIN visit_counts v USING (doctor_id)
GROUP BY t.tier_no
ORDER BY t.tier_no;
