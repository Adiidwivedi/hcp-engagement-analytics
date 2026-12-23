-- Rank clinicians by prescribing potential (baseline) within each specialty.
SELECT doctor_id, doctor_name, specialty, baseline_prescriptions,
       DENSE_RANK() OVER (PARTITION BY specialty
                          ORDER BY baseline_prescriptions DESC) AS potential_rank
FROM doctors
ORDER BY specialty, potential_rank;
