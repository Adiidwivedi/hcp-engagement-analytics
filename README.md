# HCP Engagement Analytics: Optimizing Pharma Sales Rep Targeting
`Repository Name: hcp-engagement-analytics`

## 💼 Business Problem
Pharmaceutical medical representatives frequently visit Healthcare Professionals (HCPs) to drive brand adoption. However, without analytical territory planning, visit frequencies are routinely misallocated—leaving high-potential clinicians underserved while low-potential accounts receive redundant engagement loops. 

This project engineers an end-to-end data processing pipeline and business intelligence framework to segment clinicians by value, rank field force effectiveness, identify churn risks, and optimize commercial resource allocation.

## 🎯 Strategic Objectives
* **HCP Segmentation:** Classify doctors into actionable strategic tiers (High / Medium / Low potential) based on historical adoption capacity.
* **Sales Force Effectiveness Index:** Compute strict regional performance benchmarks to rank representatives by incremental value generated per engagement.
* **Attrition Risk Inversion:** Systematically isolate at-risk accounts showing declining post-visit brand engagement.
* **Operational Gap Analysis:** Quantify current territory coverage inefficiencies and formulate targeted corrective field action plans.

## 📊 Dataset Ingestion & Architecture
Real HCP-level prescription behavior data is heavily protected under global healthcare privacy standards (e.g., HIPAA). To model real-world complexities, this framework utilizes a synthetically compiled, statistically correlated dataset engineered to simulate multi-layered pharma operations:
* **500 Doctors Master Registry:** Distributed across 5 geographic regions and 5 core medical therapeutic specialties.
* **25 Field Sales Representatives:** Mapped dynamically by tenure, experience metrics, and territory distribution rules.
* **3,904 Transactional Interaction Records:** Longitudinal data captured across a 12-month period, mapping absolute baseline, pre-visit, and post-visit volumetric performance shifts.

## 🛠️ Production Tech Stack
* **Python (pandas, NumPy):** Powers the core Extract-Transform-Load (ETL) pipeline, data generation protocols, and preliminary structural validations.
* **SQL (SQLite Engine):** Serves as the high-performance storage and analytical engine—utilizing complex table constraints, optimized staging views, and execution-ready **Window Functions (`LAG`, `DENSE_RANK`)**.
* **Power BI Desktop:** Delivers the interactive executive business intelligence workspace driving cross-filtering dashboard diagnostics, territory reviews, and action triggers.

## ⚙️ Core Analytical Approach
1. **ETL Pipeline & Ingestion:** Ingest raw relational attributes into an optimized SQLite staging layer while asserting data integrity, strict null-value pruning, and primary-foreign key relationships.
2. **Back-End Metrics Optimization:** Rather than forcing rendering lag on the BI front-end, complex metric processing—specifically "Prescription Lift" ($Post-Visit\ Volume - Pre-Visit\ Volume$)—is computed directly at the database view level.
3. **Advanced Window Querying:** Longitudinal drift is derived via SQL `LAG` arrays to trace chronological drop alerts per account, while `DENSE_RANK` partitions absolute rep performance across regional bounds.
4. **BI Cross-Filtering Mapping:** Establish a low-latency relational data model (Star Schema) in Power BI Desktop to translate analytical data arrays into responsive executive cockpits.

## Key Results (synthetic data)
* **Visit allocation:** clinicians were split into three equal tiers by baseline prescriptions. Average visits per year: High 7.55, Medium 7.93, Low 7.95. There is no meaningful gap, which is expected because the generator assigns visits at random.
* **Trends and rep scores:** `python analysis.py` writes declining clinicians and per-rep scores to `outputs/`.
* **Limitation:** rep lift depends on experience by construction, so these results demonstrate the method and are not business findings.

## 📂 Repository Blueprint
```text
hcp-engagement-analytics/
├── data/                          # doctors.csv, reps.csv, visits.csv
├── sql_queries/
│   ├── 01_schema_and_views.sql    # Tables and analytical view
│   ├── 02_kpi_analysis.sql        # LAG trends and DENSE_RANK rep ranking
│   ├── 03_clinician_tiering.sql   # High / Medium / Low tiers and visit comparison
│   └── 04_clinician_ranking.sql   # DENSE_RANK of clinicians by potential
├── analysis.py                    # Declining-trend flags and rep scores
├── build_db.py                    # Builds the database from the CSVs
├── pharma_data.db                 # SQLite database
├── setup_pharma.py                # Synthetic data generator
├── pharma_analytics.pbix          # Power BI dashboard
└── README.md
```

## Schema
| Table | Columns |
|---|---|
| `doctors` | doctor_id (PK), doctor_name, specialty, region, hospital_type, baseline_prescriptions |
| `reps` | rep_id (PK), rep_name, region, experience_years |
| `visits` | visit_id (PK), doctor_id (FK), rep_id (FK), visit_date, prescriptions_before, prescriptions_after |

## How to Reproduce
1. `pip install pandas numpy`
2. `python build_db.py`
3. Run the files in `sql_queries/` (02 to 04) against `pharma_data.db`.
4. `python analysis.py`
