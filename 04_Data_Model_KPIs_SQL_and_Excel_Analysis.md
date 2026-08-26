# Phase 4: Data Model, KPI Design, Production SQL Analysis & Excel Analysis Guide

---

## 1. Data Model & Architecture Design

### 1.1 Architectural Rationale (Star Schema vs. Relational Normalized Schema)
For an HR analytics solution serving business intelligence tools (Power BI, Tableau, Excel), a **Star Schema / Flat Fact Table** approach centered around a consolidated Candidate Application Fact Table is optimal for:
* **Query Performance:** Avoids multi-table `JOIN` overhead for fast visual rendering ($\le 2.5\text{s}$).
* **Aggregation Simplicity:** Allows seamless slicing across dates, departments, sources, and recruiters.

However, for transactional database storage (OLTP), a 3NF Relational Model is used. The ER diagram below illustrates both normalized entity relationships and dimension mappings:

### 1.2 ER Diagram (Entity-Relationship Structure)

```mermaid
erDiagram
    CANDIDATES ||--o{ RECRUITMENT_STAGES : progresses_through
    DEPARTMENTS ||--o{ JOBS : owns
    JOBS ||--o{ CANDIDATES : applied_for
    RECRUITMENT_SOURCES ||--o{ CANDIDATES : originates_from
    RECRUITERS ||--o{ CANDIDATES : manages

    CANDIDATES {
        string Candidate_ID PK
        string Candidate_Name
        int Age
        string Gender
        string Education
        int Experience_Years
        string Department_ID FK
        string Job_ID FK
        string Source_ID FK
        string Recruiter_ID FK
        date Application_Date
        float Expected_Salary
        float Offered_Salary
        string Final_Status
    }

    DEPARTMENTS {
        string Department_ID PK
        string Department_Name
        string Department_Head
    }

    JOBS {
        string Job_ID PK
        string Job_Title
        string Department_ID FK
        int Open_Positions
    }

    RECRUITMENT_SOURCES {
        string Source_ID PK
        string Source_Name
        string Channel_Type
    }

    RECRUITERS {
        string Recruiter_ID PK
        string Recruiter_Name
        string Email
    }

    RECRUITMENT_STAGES {
        string Stage_Log_ID PK
        string Candidate_ID FK
        string Screening_Status
        string HR_Status
        string Tech_Status
        string Managerial_Status
        date Offer_Date
        date Joining_Date
        int Time_to_Hire
    }
```

---

## 2. Comprehensive KPI Definitions & Mathematical Formulas

The table below outlines the 14 core KPIs for the recruitment system:

| KPI ID | KPI Name | Business Definition | Mathematical Formula | Target Benchmark | Business Decision Supported |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **KPI-01** | **Total Candidates** | Total number of applications submitted. | $$\text{Total Candidates} = \sum \text{Candidate\_ID}$$ | N/A (Volume metric) | Evaluates talent attraction and top-of-funnel reach. |
| **KPI-02** | **Total Hires** | Total candidates who successfully onboarded. | $$\text{Total Hires} = \sum (\text{Joining\_Status} = \text{'Joined'})$$ | Meets Headcount Target | Determines headcount fulfillment velocity. |
| **KPI-03** | **Total Rejections** | Total candidates rejected during screening or interviews. | $$\text{Total Rejections} = \sum (\text{Final\_Status} = \text{'Rejected'})$$ | N/A | Monitors candidate filtering rigor. |
| **KPI-04** | **Hiring Rate (%)** | Percentage of applicants successfully hired. | $$\text{Hiring Rate} = \left( \frac{\text{Total Hires}}{\text{Total Candidates}} \right) \times 100$$ | 12% – 18% | Evaluates applicant quality and candidate selectivity. |
| **KPI-05** | **Rejection Rate (%)** | Percentage of applicants rejected. | $$\text{Rejection Rate} = \left( \frac{\text{Total Rejections}}{\text{Total Candidates}} \right) \times 100$$ | 80% – 88% | Measures pre-screening filter effectiveness. |
| **KPI-06** | **Offer Acceptance Rate (%)** | Percentage of issued offers accepted by candidates. | $$\text{Offer Acceptance} = \left( \frac{\text{Accepted Offers}}{\text{Total Offers Issued}} \right) \times 100$$ | $\ge 75\%$ | Assesses compensation competitiveness & employer brand. |
| **KPI-07** | **Avg Time to Hire** | Average days from application to joining date. | $$\text{Avg Time to Hire} = \frac{\sum (\text{Joining\_Date} - \text{Application\_Date})}{\text{Total Hires}}$$ | $\le 35\text{ days}$ | Pinpoints process friction & interview delays. |
| **KPI-08** | **Avg Cost per Hire** | Average sourcing cost incurred per hired candidate. | $$\text{Avg Cost per Hire} = \frac{\sum \text{Sourcing Spend}}{\text{Total Hires}}$$ | $\le \$1,200$ | Optimizes marketing budget across channels. |
| **KPI-09** | **Applications by Source** | Volume of applicants generated per channel. | $$\text{Apps}_{\text{Source}} = \sum_{\text{Source}} \text{Candidate\_ID}$$ | Channel-dependent | Measures reach of job portals, agencies, and referrals. |
| **KPI-10** | **Hires by Source** | Number of successful hires per channel. | $$\text{Hires}_{\text{Source}} = \sum_{\text{Source}} (\text{Joining\_Status} = \text{'Joined'})$$ | Referral $\ge 25\%$ | Identifies highest-yielding recruitment sources. |
| **KPI-11** | **Hiring by Department** | Total hires fulfilled per business unit. | $$\text{Hires}_{\text{Dept}} = \sum_{\text{Dept}} (\text{Joining\_Status} = \text{'Joined'})$$ | Department Plan | Balances HR resource allocation per department. |
| **KPI-12** | **Funnel Conversion Rate** | Percentage of candidates passing from Stage $i$ to Stage $i+1$. | $$\text{Conversion}_i = \left( \frac{\text{Candidates in Stage } i+1}{\text{Candidates in Stage } i} \right) \times 100$$ | Stage-dependent | Pinpoints exact evaluation stage bottlenecks. |
| **KPI-13** | **Monthly Hiring Growth** | Percentage change in hires month-over-month. | $$\text{MoM Growth} = \left( \frac{\text{Hires}_m - \text{Hires}_{m-1}}{\text{Hires}_{m-1}} \right) \times 100$$ | Steady Positive | Tracks recruitment velocity over time. |
| **KPI-14** | **Drop-off Rate (%)** | Percentage of candidates exiting at a specific stage. | $$\text{Drop-off Rate} = 100\% - \text{Funnel Conversion Rate}$$ | Tech Stage $\le 40\%$ | Evaluates interview panel responsiveness and candidate attrition. |

---

## 3. Production SQL Analysis (18 Verified Queries)

All queries below were executed against the SQLite database populated with `recruitment_data_cleaned.csv` (700 rows).

```sql
-- Query 1: Total Candidates
SELECT COUNT(*) AS total_candidates 
FROM candidates;
-- Empirical Result: 700

-- Query 2: Total Hires
SELECT COUNT(*) AS total_hires 
FROM candidates 
WHERE Joining_Status = 'Joined';
-- Empirical Result: 107

-- Query 3: Hiring Rate (%)
SELECT ROUND(CAST(SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(*) * 100, 2) AS hiring_rate_pct 
FROM candidates;
-- Empirical Result: 15.29%

-- Query 4: Department-wise Hiring
SELECT Department, COUNT(*) AS total_apps, SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS hires 
FROM candidates 
GROUP BY Department 
ORDER BY hires DESC;
-- Empirical Result: Engineering (27), Marketing (24), Product (23), Sales (18), HR (15)

-- Query 5: Source-wise Applications
SELECT Recruitment_Source, COUNT(*) AS applications 
FROM candidates 
GROUP BY Recruitment_Source 
ORDER BY applications DESC;
-- Empirical Result: Agency (132), Job Portal (120), LinkedIn (114), Campus Drive (114), Referral (113), Direct (107)

-- Query 6: Source-wise Hires
SELECT Recruitment_Source, SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS hires 
FROM candidates 
GROUP BY Recruitment_Source 
ORDER BY hires DESC;
-- Empirical Result: Agency (25), Job Portal (22), Employee Referral (19), Direct (17), Campus Drive (16), LinkedIn (8)

-- Query 7: Offer Acceptance Rate (%)
SELECT ROUND(CAST(SUM(CASE WHEN Offer_Status = 'Accepted' THEN 1 ELSE 0 END) AS FLOAT) / 
       NULLIF(SUM(CASE WHEN Offer_Status IN ('Accepted', 'Declined') THEN 1 ELSE 0 END), 0) * 100, 2) AS offer_acceptance_rate_pct 
FROM candidates;
-- Empirical Result: 66.67% (114 Accepted / 171 Total Offers Issued)

-- Query 8: Average Time to Hire (Days)
SELECT ROUND(AVG(CAST(Time_to_Hire AS FLOAT)), 1) AS avg_time_to_hire_days 
FROM candidates 
WHERE Joining_Status = 'Joined';
-- Empirical Result: 49.4 Days (SLA Target: 35 Days)

-- Query 9: Monthly Hiring Trend (Applications vs Hires)
SELECT strftime('%Y-%m', Application_Date) AS month, 
       COUNT(*) AS applications, 
       SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS hires 
FROM candidates 
GROUP BY month 
ORDER BY month;
-- Empirical Result: Consistent 40-50 applications/month with 6-8 hires/month.

-- Query 10: Top Recruitment Sources by Conversion Rate
SELECT Recruitment_Source, 
       COUNT(*) AS apps, 
       SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS hires, 
       ROUND(CAST(SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(*) * 100, 2) AS conversion_rate_pct 
FROM candidates 
GROUP BY Recruitment_Source 
ORDER BY conversion_rate_pct DESC;
-- Empirical Result: Agency (18.94%), Job Portal (18.33%), Employee Referral (16.81%), Direct (15.89%), Campus (14.04%), LinkedIn (7.02%)

-- Query 11: Department with Highest Hiring
SELECT Department, COUNT(*) AS hires 
FROM candidates 
WHERE Joining_Status = 'Joined' 
GROUP BY Department 
ORDER BY hires DESC 
LIMIT 1;
-- Empirical Result: Engineering (27 Hires)

-- Query 12: Department with Longest Hiring Time
SELECT Department, ROUND(AVG(CAST(Time_to_Hire AS FLOAT)), 1) AS avg_days 
FROM candidates 
WHERE Joining_Status = 'Joined' 
GROUP BY Department 
ORDER BY avg_days DESC 
LIMIT 1;
-- Empirical Result: Product Department (50.7 Days)

-- Query 13: Candidate Funnel Stage Conversion
SELECT 
    COUNT(*) AS total_applied,
    SUM(CASE WHEN Screening_Status = 'Passed' THEN 1 ELSE 0 END) AS passed_screening,
    SUM(CASE WHEN HR_Interview_Status = 'Passed' THEN 1 ELSE 0 END) AS passed_hr,
    SUM(CASE WHEN Technical_Interview_Status = 'Passed' THEN 1 ELSE 0 END) AS passed_tech,
    SUM(CASE WHEN Managerial_Interview_Status = 'Passed' THEN 1 ELSE 0 END) AS passed_managerial,
    SUM(CASE WHEN Final_Status = 'Selected' THEN 1 ELSE 0 END) AS selected,
    SUM(CASE WHEN Offer_Status = 'Accepted' THEN 1 ELSE 0 END) AS offer_accepted,
    SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS joined
FROM candidates;
-- Empirical Result: Applied: 700 ➔ Screening: 488 (69.7%) ➔ HR: 401 (82.2%) ➔ Tech: 206 (51.4%) ➔ Mgr: 171 (83.0%) ➔ Offer Acc: 114 (66.7%) ➔ Joined: 107 (93.9%)

-- Query 14: Recruiter Performance
SELECT Recruiter, 
       COUNT(*) AS total_managed, 
       SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS hires, 
       ROUND(AVG(CASE WHEN Joining_Status = 'Joined' THEN CAST(Time_to_Hire AS FLOAT) END), 1) AS avg_time_to_hire 
FROM candidates 
GROUP BY Recruiter 
ORDER BY hires DESC;
-- Empirical Result: Neha Gupta (24 hires, 49.5d), Ananya Roy (23 hires, 46.7d), Vikram Patel (21 hires, 50.6d), Priya Sharma (21 hires, 49.8d), Rahul Verma (18 hires, 50.4d)

-- Query 15: Candidates Accepted Offer But Not Joined (Offer Attrition Audit)
SELECT Candidate_ID, Candidate_Name, Department, Job_Role, Recruiter 
FROM candidates 
WHERE Offer_Status = 'Accepted' AND Joining_Status = 'Not Joined';
-- Empirical Result: 7 candidates identified (e.g. CAND-0035, CAND-0254, CAND-0326, CAND-0400, CAND-0418).

-- Query 16: Rejected Candidates Breakdown by Stage
SELECT 
    SUM(CASE WHEN Screening_Status = 'Failed' THEN 1 ELSE 0 END) AS rejected_screening,
    SUM(CASE WHEN HR_Interview_Status = 'Failed' THEN 1 ELSE 0 END) AS rejected_hr,
    SUM(CASE WHEN Technical_Interview_Status = 'Failed' THEN 1 ELSE 0 END) AS rejected_tech,
    SUM(CASE WHEN Managerial_Interview_Status = 'Failed' THEN 1 ELSE 0 END) AS rejected_managerial
FROM candidates;
-- Empirical Result: Screening: 212, HR Interview: 87, Technical Interview: 195 (Largest Bottleneck!), Managerial Interview: 35

-- Query 17: Average Expected vs Offered Salary by Department
SELECT Department, 
       ROUND(AVG(Expected_Salary), 2) AS avg_expected_salary, 
       ROUND(AVG(CASE WHEN Offered_Salary != '' THEN CAST(Offered_Salary AS FLOAT) END), 2) AS avg_offered_salary 
FROM candidates 
GROUP BY Department;
-- Empirical Result: Engineering ($89,551 vs $90,538), HR ($92,298 vs $97,043), Marketing ($91,370 vs $92,131), Product ($87,732 vs $88,529), Sales ($86,801 vs $88,621)

-- Query 18: Monthly Hiring Trend by Joining Date
SELECT strftime('%Y-%m', Joining_Date) AS join_month, 
       COUNT(*) AS total_joined 
FROM candidates 
WHERE Joining_Status = 'Joined' 
GROUP BY join_month 
ORDER BY join_month;
-- Empirical Result: Distribution of onboarded hires across calendar months.
```

---

## 4. Excel Analysis Guide & Workbook Setup

### 4.1 Recommended Sheet Layout
1. `Raw_Data`: Contains unmodified `recruitment_data_raw.csv`.
2. `Clean_Data`: Cleaned table `recruitment_data_cleaned.csv` formatted as an Excel Table (`Ctrl + T`).
3. `KPI_Summary`: Executive KPI Summary Card grid with dynamic Excel formulas.
4. `Pivot_Tables`: Backing Pivot Tables supporting dashboard charts.
5. `Interactive_Dashboard`: Visual dashboard containing Pivot Charts and Slicers.

### 4.2 Step-by-Step Data Cleaning in Excel
1. **Remove Duplicates:** Select dataset $\rightarrow$ Data tab $\rightarrow$ *Remove Duplicates* $\rightarrow$ Select `Candidate_ID`.
2. **Text Standardization:** Use `=UPPER(TRIM(CLEAN(Department)))` to eliminate whitespace and casing inconsistencies.
3. **Date Normalization:** Select Date columns $\rightarrow$ Format Cells $\rightarrow$ Custom Date `YYYY-MM-DD`.
4. **Handling Blank Fields:** Use `=IF(ISBLANK(Recruiter), "Unassigned", Recruiter)`.

### 4.3 Key Excel Formulas for Recruitment Analytics

* **Total Candidates Count:**
  `=COUNTA(Clean_Data[Candidate_ID])`
* **Total Hires Count:**
  `=COUNTIF(Clean_Data[Joining_Status], "Joined")`
* **Hiring Rate %:**
  `=COUNTIF(Clean_Data[Joining_Status], "Joined") / COUNTA(Clean_Data[Candidate_ID])`
* **Department Wise Hires (COUNTIFS):**
  `=COUNTIFS(Clean_Data[Department], "Engineering", Clean_Data[Joining_Status], "Joined")`
* **Average Time to Hire (AVERAGEIF):**
  `=AVERAGEIF(Clean_Data[Joining_Status], "Joined", Clean_Data[Time_to_Hire])`
* **Candidate Recruiter Lookup (XLOOKUP):**
  `=XLOOKUP(A2, Clean_Data[Candidate_ID], Clean_Data[Recruiter], "Not Found")`
* **Error Prevention (IFERROR):**
  `=IFERROR(Clean_Data[Offered_Salary] / Clean_Data[Expected_Salary], 1.0)`
* **Conditional Formatting (SLA Breach Red Alert):**
  Highlight cell rules $\rightarrow$ Greater Than $\rightarrow$ `35` $\rightarrow$ Light Red Fill with Dark Red Text.

---
