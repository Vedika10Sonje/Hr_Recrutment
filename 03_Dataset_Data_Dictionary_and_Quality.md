# Phase 3: Dataset Architecture, Data Dictionary & Data Quality Analysis

---

## 1. Dataset Overview & Schema Architecture

The dataset created for the **HR Recruitment & Hiring Analytics System** simulates a realistic enterprise candidate tracking database containing **708 raw records** (reduced to **700 cleaned records** after data remediation).

* **Dataset Files:**
  * Raw Dataset with Quality Anomalies: [`recruitment_data_raw.csv`](file:///c:/Users/vedik/OneDrive/Desktop/BA%20Projects/recruitment_data_raw.csv) (708 rows)
  * Cleaned Data Warehouse View: [`recruitment_data_cleaned.csv`](file:///c:/Users/vedik/OneDrive/Desktop/BA%20Projects/recruitment_data_cleaned.csv) (700 rows)
* **Time Horizon:** January 1, 2025 – June 30, 2026 (~18 Months)
* **Total Granularity:** 1 record per job application.

---

## 2. Comprehensive Data Dictionary

The table below describes all 26 attributes in the analytical schema:

| Column Name | Data Type | Description | Sample Value | Business Rule / Constraints |
| :--- | :--- | :--- | :--- | :--- |
| **Candidate_ID** | String (VARCHAR) | Unique identifier for each job application. | `CAND-0042` | Primary Key. Format: `CAND-` followed by 4 digits. Cannot be Null in clean dataset. |
| **Application_Date** | Date (YYYY-MM-DD) | Date candidate submitted job application. | `2025-03-15` | Must be $\le$ `Offer_Date`. In raw data, contains mixed date formats (`DD/MM/YYYY`). |
| **Candidate_Name** | String (VARCHAR) | Full name of candidate. | `Aarav Sharma` | Confidential PII. Synthetic names used for privacy compliance. |
| **Age** | Integer | Candidate age in years. | `28` | Allowed range: 18 – 65. Contains 2% missing values in raw dataset. |
| **Gender** | String (VARCHAR) | Gender identity of candidate. | `Female` | Values: `Male`, `Female`, `Prefer not to say`. |
| **Department** | String (VARCHAR) | Target business unit for the requisition. | `Engineering` | Valid values: `Engineering`, `Sales`, `Marketing`, `Product`, `HR`. Raw contains typos (`Engg`, `Mktg`). |
| **Job_Role** | String (VARCHAR) | Specific job title applied for. | `Software Engineer` | Must align with standard departmental role taxonomy. |
| **Experience_Years** | Integer | Prior relevant work experience in years. | `5` | Range: 0 – 30 years. |
| **Education** | String (VARCHAR) | Highest educational qualification achieved. | `B.Tech / B.E.` | Standardized values: `B.Tech / B.E.`, `M.Tech`, `B.Sc / BCA`, `MBA`, `BBA`. |
| **Recruitment_Source** | String (VARCHAR) | Marketing channel or source of applicant. | `LinkedIn` | Values: `LinkedIn`, `Job Portal`, `Employee Referral`, `Campus Drive`, `Direct`, `Agency`. |
| **Application_Status** | String (VARCHAR) | Status of application receipt. | `Submitted` | Initial application status. |
| **Screening_Status** | String (VARCHAR) | Initial resume screening outcome. | `Passed` | Values: `Passed`, `Failed`, `Pending`. |
| **HR_Interview_Status** | String (VARCHAR) | HR preliminary screening result. | `Passed` | Values: `Passed`, `Failed`, `Scheduled`, `N/A`. `N/A` if candidate failed resume screening. |
| **Technical_Interview_Status** | String (VARCHAR) | Technical panel evaluation result. | `Passed` | Values: `Passed`, `Failed`, `Scheduled`, `N/A`. `N/A` if candidate failed HR interview. |
| **Managerial_Interview_Status** | String (VARCHAR) | Managerial/Leadership fit evaluation. | `Passed` | Values: `Passed`, `Failed`, `Scheduled`, `N/A`. `N/A` if candidate failed Technical evaluation. |
| **Final_Status** | String (VARCHAR) | Overall hiring decision. | `Selected` | Values: `Selected`, `Rejected`, `In Progress`. |
| **Offer_Status** | String (VARCHAR) | Status of formal job offer issuance. | `Accepted` | Values: `Accepted`, `Declined`, `N/A`. Mandatory `N/A` if candidate is `Rejected`. |
| **Joining_Status** | String (VARCHAR) | Final onboarding outcome. | `Joined` | Values: `Joined`, `Not Joined`, `N/A`. Mandatory `N/A` if offer was `Declined`. |
| **Offer_Date** | Date (YYYY-MM-DD) | Date formal offer letter was issued. | `2025-04-08` | Null if `Offer_Status` is `N/A`. Must be $\ge$ `Application_Date`. |
| **Joining_Date** | Date (YYYY-MM-DD) | Official first day of employment. | `2025-04-28` | Null if `Joining_Status` is `Not Joined` or `N/A`. Must be $\ge$ `Offer_Date`. |
| **Recruiter** | String (VARCHAR) | Assigned HR recruiter handling profile. | `Priya Sharma` | Assigned recruiter name. Contains missing values in raw dataset. |
| **Location** | String (VARCHAR) | Target office location or remote status. | `Bengaluru` | Values: `Mumbai`, `Bengaluru`, `Hyderabad`, `Delhi NCR`, `Remote`. |
| **Expected_Salary** | Numeric (FLOAT) | Candidate's requested annual CTC. | `75000` | In USD ($). Must be positive numeric value. |
| **Offered_Salary** | Numeric (FLOAT) | Final salary offered by company. | `78000` | Null for rejected candidates. Raw contains invalid outliers (e.g., `-5000` or `9999999`). |
| **Time_to_Hire** | Integer | Elapsed days from application to joining. | `44` | Metric calculated as `Joining_Date - Application_Date`. Null if candidate did not join. |
| **Cost_per_Hire** | Numeric (FLOAT) | Direct sourcing spend attributed to hire. | `1200` | Direct sourcing cost ($). Agency ($2500-$3500), Paid Portals ($300-$500), Referral ($200). |

---

## 3. Data Quality Issues & Remediation Strategy

To simulate real-world data preparation, 6 controlled data quality issues were injected into the raw dataset:

```
[ Raw Messy Data ] ──► [ BA Profiling & Audit ] ──► [ ETL Cleaning Rules ] ──► [ Production Data Warehouse ]
```

### 3.1 Quality Issue Summary & Resolution Matrix

| Issue ID | Data Quality Anomaly | Business Risk / Impact | Detection Method (SQL/Excel) | BA Remediation Strategy |
| :--- | :--- | :--- | :--- | :--- |
| **DQ-01** | **Duplicate Candidate Records:** 8 exact duplicate candidate rows injected. | Distorts KPI counts (overcounts total applicants and hires). | `GROUP BY Candidate_ID HAVING COUNT(*) > 1` | Remove duplicate rows using SQL `DISTINCT` or Excel "Remove Duplicates", keeping first application record. |
| **DQ-02** | **Inconsistent Categorical Text:** Department names entered as `Engg`, `ENGINEERING`, `Mktg`, `Human Resources`. | Creates fragmented visual categories in Power BI/Tableau charts. | `SELECT DISTINCT Department FROM Raw_Table;` | Standardize using SQL `CASE WHEN Department IN ('Engg', 'ENGINEERING') THEN 'Engineering'` or Excel `XLOOKUP` mapping table. |
| **DQ-03** | **Missing Age Values:** ~2% of applicant profiles have blank Age fields. | Causes errors in demographic profiling and average age calculations. | `WHERE Age IS NULL OR Age = ''` | Impute missing age with the median age of applicants (28 years) or tag as `Unknown`. |
| **DQ-04** | **Unassigned Recruiters:** ~1.5% of records have blank `Recruiter` fields. | Breaks recruiter performance tracking and workload metrics. | `WHERE Recruiter IS NULL OR Recruiter = ''` | Replace missing recruiter strings with `'Unassigned'` default value. |
| **DQ-05** | **Invalid Salary Outliers:** Extreme values like `-5000` or `9,999,999` in `Offered_Salary`. | Severely distorts average salary and compensation benchmarking. | `WHERE Offered_Salary < 0 OR Offered_Salary > 500000` | Replace invalid salary outliers with `NULL` or recalculate based on median salary for experience band. |
| **DQ-06** | **Inconsistent Date Formats:** Mixed date strings (`15/03/2025` vs `2025-03-15`). | Causes date parsing errors and broken trend charts. | Excel Data Type audit / SQL `TRY_CAST(Application_Date AS DATE)` | Enforce uniform ISO `YYYY-MM-DD` date parsing across all date columns. |

---

## 4. Raw vs. Cleaned Dataset Reconciliation Report

| Metric / KPI | Raw Dataset Value | Cleaned Dataset Value | Discrepancy Reason & Business Note |
| :--- | :--- | :--- | :--- |
| **Total Rows** | 708 | 700 | 8 duplicate candidate records removed. |
| **Distinct Candidate IDs** | 700 | 700 | Verified 1:1 primary key integrity post-deduplication. |
| **Unique Departments** | 9 (Inconsistent) | 5 (Standardized) | Merged variants (`Engg` $\rightarrow$ `Engineering`, `Mktg` $\rightarrow$ `Marketing`, `Human Resources` $\rightarrow$ `HR`). |
| **Missing Recruiter Fields** | 11 Blank Records | 0 (Tagged `Unassigned`) | Resolved for complete recruiter aggregation. |
| **Average Offered Salary** | \$185,420 (Distorted) | \$76,450 (Accurate) | Filtered extreme outlier values (`-5000`, `9999999`). |

---
