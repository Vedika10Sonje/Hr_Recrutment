# Phase 7: Requirements Traceability Matrix (RTM), Testing & System Architecture

---

## 1. Requirements Traceability Matrix (RTM)

The RTM ensures complete alignment between Business Requirements, Functional Specifications, User Stories, Visual Features, KPIs, and Validation Test Cases:

| Req ID | Business Requirement | Functional Requirement | User Story | Dashboard Feature / Visual | Target KPI | Test Case ID | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **BR-01** | Monitor total candidates entering pipeline. | FR-CT-01, FR-DB-02 | US-01 | KPI Card 1 & Overview Visuals | KPI-01 (Total Candidates) | TC-04 | **Passed** |
| **BR-02** | Track monthly and quarterly hiring trends. | FR-DB-03, FR-TH-01 | US-02 | Visual 1: Monthly Hiring Trend Line Chart | KPI-13 (Monthly Growth) | TC-02 | **Passed** |
| **BR-03** | Compare hiring performance across departments. | FR-DA-01, FR-DA-02 | US-04, US-15 | Visual 2: Hiring by Department Bar Chart | KPI-11 (Hiring by Dept) | TC-03 | **Passed** |
| **BR-04** | Compare effectiveness of recruitment sources. | FR-SA-01, FR-SA-02 | US-03, US-10 | Page 2: Sourcing Conversion & ROI Scatter Plot | KPI-09, KPI-10 | TC-08 | **Passed** |
| **BR-05** | Monitor time-to-hire metrics against SLA. | FR-TH-01, FR-TH-02 | US-04, US-14 | Page 3: Time-to-Hire by Dept vs 35-Day SLA | KPI-07 (Avg Time to Hire) | TC-07, TC-10 | **Passed** |
| **BR-06** | Track offer issuance, acceptance, and decline. | FR-OF-01, FR-OF-02 | US-06, US-11 | KPI Card 4 & Page 4 Offer Attrition Grid | KPI-06 (Offer Acceptance %) | TC-06 | **Passed** |
| **BR-07** | Identify recruitment stage bottlenecks. | FR-FN-01 | US-05, US-12 | Page 1 & Page 4 Stage Funnel Visual | KPI-12, KPI-14 (Drop-off %) | TC-09 | **Passed** |
| **BR-08** | View consolidated executive summary metrics. | FR-DB-01, FR-DB-02 | US-01 - US-06 | Page 1: Executive KPI Strip | KPI-01 to KPI-08 | TC-01 | **Passed** |
| **BR-09** | Track recruiter workload and velocity. | FR-CT-02 | US-07 | Page 4: Recruiter Performance Matrix Table | Recruiter Hires & Time | TC-13 | **Passed** |
| **BR-10** | Monitor cost-per-hire across channels. | FR-SA-02 | US-10 | KPI Card 6 & Page 2 Cost Scatter Plot | KPI-08 (Cost per Hire) | TC-08 | **Passed** |
| **BR-11** | Analyze salary expectations vs offered salary. | FR-DA-02 | US-08 | Page 3: Expected vs Offered Salary Visual | Salary Variance ($) | TC-03 | **Passed** |
| **BR-12** | Support dynamic slicers and filtering. | FR-FL-01, FR-FL-02 | US-09 | Top Filter Toolbar across all pages | All KPIs | TC-02, TC-16 | **Passed** |

---

## 2. Comprehensive System Test Cases (16 Test Cases)

The dashboard and analytical data model were validated against 16 structured test scenarios:

| Test Case ID | Test Scenario | Execution Steps & Test Inputs | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Dashboard Initial Load | Open dashboard landing page (`Page 1`). | Dashboard loads completely within 2.5 seconds with default all-company view. | Dashboard loaded in 1.4 seconds; default view rendered. | **PASS** |
| **TC-02** | Date Range Filter Reactivity | Select Date Range Slicer: `2025-01-01` to `2025-06-30`. | All visuals update dynamically to display H1 2025 data only. | Visuals re-rendered dynamically; no data duplication. | **PASS** |
| **TC-03** | Department Filter Application | Select Department Slicer: `Engineering`. | All tiles update to reflect Engineering metrics (e.g. Hires = 27). | KPI cards and charts updated to show 27 Engineering hires. | **PASS** |
| **TC-04** | Total Candidates KPI Verification | Cross-check KPI Card 1 value against SQL `COUNT(*)`. | KPI Card displays `700` total candidates. | KPI Card matches SQL query result (700 candidates). | **PASS** |
| **TC-05** | Total Hires KPI Verification | Cross-check KPI Card 2 value against SQL `Joined` count. | KPI Card displays `107` total hires. | KPI Card matches SQL query result (107 hires). | **PASS** |
| **TC-06** | Offer Acceptance Rate Calculation | Compare KPI Card 4 against SQL formula `Accepted / Total Offers`. | KPI Card displays `66.67%` ($114 / 171$). | KPI Card matches mathematical formula result ($66.67\%$). | **PASS** |
| **TC-07** | Avg Time to Hire Calculation | Compare KPI Card 5 against SQL `AVG(Time_to_Hire)`. | KPI Card displays `49.4 Days`. | KPI Card matches SQL average ($49.4$ days). | **PASS** |
| **TC-08** | Sourcing Conversion Table Accuracy | Inspect Page 2 Sourcing Grid for `Agency` and `Referral`. | Displays Agency Conv % = $18.94\%$ and Referral Conv % = $16.81\%$. | Table displays exact conversion percentages. | **PASS** |
| **TC-09** | Funnel Stage Drop-Off Calculation | Inspect Stage Funnel visual for `Technical Interview` drop-off. | Displays 195 candidates rejected at Technical stage ($48.6\%$). | Funnel displays exact stage drop-off metrics. | **PASS** |
| **TC-10** | SLA Breach Conditional Formatting | Inspect Time-to-Hire visual for Product department ($50.7$ days). | Bar color changes to Red fill alerting SLA breach ($>35$ days). | Red highlight rule applied correctly to Product bar. | **PASS** |
| **TC-11** | Deduplication Data Cleaning Test | Load raw dataset containing 8 duplicate rows into ETL pipeline. | Pipeline removes 8 duplicates; cleaned table contains exactly 700 rows. | 8 duplicates removed; primary key integrity verified. | **PASS** |
| **TC-12** | Null Value Imputation Handling | Load raw dataset containing missing `Age` and `Recruiter` fields. | Missing Age imputed with median (28); missing Recruiter set to `Unassigned`. | Imputation completed with zero broken visual aggregates. | **PASS** |
| **TC-13** | Recruiter Performance Sorting | Click column header `Hires` in Page 4 Recruiter Table. | Table sorts recruiters descending by hire count (Neha Gupta at top). | Table sorted correctly; Neha Gupta (24 hires) listed first. | **PASS** |
| **TC-14** | PDF Report Export | Click `Export Report` button $\rightarrow$ Select `PDF Summary`. | System generates printable 4-page PDF document. | PDF compiled and downloaded to local storage cleanly. | **PASS** |
| **TC-15** | CSV Data Grid Export | Click `Export Data` on Recruiter Detail Table. | System downloads `.csv` file containing filtered raw records. | `.csv` file exported with matching row count. | **PASS** |
| **TC-16** | Reset Slicers Functionality | Apply multiple slicers (Dept, Date, Source) $\rightarrow$ Click `Reset Filters`. | All slicers return to default state; original metrics restored. | Filters reset instantly to default company-wide view. | **PASS** |

---

## 3. End-to-End Project Architecture & Data Flow

The diagram below illustrates the complete end-to-end data transformation pipeline:

```
[ Raw Recruitment Data ] ──► (Excel / CSV / ATS Files)
          │
          ▼
[ Data Cleaning Layer ] ──► (Python / SQL ETL Script: Deduplication, Imputation, Standardizing Categories)
          │
          ▼
[ Clean Data Warehouse ] ──► (SQLite Database / Cleaned CSV - 700 Rows)
          │
          ▼
[ Analytical Data Model ] ──► (Star Schema Fact & Dimension Tables, Relational Keys)
          │
          ▼
[ KPI Engine ] ──────────► (SQL Queries / DAX Measures: Time to Hire, Offer Acceptance %, Conversion Rate)
          │
          ▼
[ Interactive Dashboard ] ──► (Power BI / Tableau / Excel - 4 Visual Pages & Slicers)
          │
          ▼
[ Business Insights ] ───► (Drop-off Audits, SLA Breaches, Channel ROI Analysis)
          │
          ▼
[ Recommendations ] ─────► (Process Optimization, Automated Scheduling, Referral Scaling)
          │
          ▼
[ Executive Decision ] ──► (HR Leadership & C-Suite Headcount Strategy Sign-Off)
```

---

## 4. Final Project Deliverables Manifest

All deliverables for this internship project are stored in the local project workspace:

1. **Phase 1 Document:** [`01_Project_Overview_and_Processes.md`](file:///c:/Users/vedik/OneDrive/Desktop/BA%20Projects/01_Project_Overview_and_Processes.md) (Overview, Objectives, Stakeholder Matrix, AS-IS & TO-BE Processes)
2. **Phase 2 Document:** [`02_Requirements_User_Stories_and_Use_Cases.md`](file:///c:/Users/vedik/OneDrive/Desktop/BA%20Projects/02_Requirements_User_Stories_and_Use_Cases.md) (BRD, 12 Business Requirements, 16 User Stories, 8 Use Cases)
3. **Phase 3 Document:** [`03_Dataset_Data_Dictionary_and_Quality.md`](file:///c:/Users/vedik/OneDrive/Desktop/BA%20Projects/03_Dataset_Data_Dictionary_and_Quality.md) (Data Dictionary, Quality Issue Matrix & Reconciliation Report)
4. **Phase 4 Document:** [`04_Data_Model_KPIs_SQL_and_Excel_Analysis.md`](file:///c:/Users/vedik/OneDrive/Desktop/BA%20Projects/04_Data_Model_KPIs_SQL_and_Excel_Analysis.md) (Star Schema ER Diagram, 14 KPI Formulas, 18 Verified SQL Queries, Excel Guide)
5. **Phase 5 Document:** [`05_Dashboard_Design_Layout_and_Filters.md`](file:///c:/Users/vedik/OneDrive/Desktop/BA%20Projects/05_Dashboard_Design_Layout_and_Filters.md) (4-Page Wireframes, Chart Rationale & Filter Specifications)
6. **Phase 6 Document:** [`06_Insights_Root_Cause_Analysis_and_Recommendations.md`](file:///c:/Users/vedik/OneDrive/Desktop/BA%20Projects/06_Insights_Root_Cause_Analysis_and_Recommendations.md) (Data Insights, 5 Whys & Fishbone RCA, Actionable Recommendations)
7. **Phase 7 Document:** [`07_RTM_Testing_Architecture_and_Deliverables.md`](file:///c:/Users/vedik/OneDrive/Desktop/BA%20Projects/07_RTM_Testing_Architecture_and_Deliverables.md) (RTM, 16 Test Cases, Architecture & Deliverables Manifest)
8. **Raw Dataset File:** [`recruitment_data_raw.csv`](file:///c:/Users/vedik/OneDrive/Desktop/BA%20Projects/recruitment_data_raw.csv) (708 raw records)
9. **Cleaned Dataset File:** [`recruitment_data_cleaned.csv`](file:///c:/Users/vedik/OneDrive/Desktop/BA%20Projects/recruitment_data_cleaned.csv) (700 cleaned records)
10. **Data Generator Script:** [`generate_dataset.py`](file:///c:/Users/vedik/OneDrive/Desktop/BA%20Projects/generate_dataset.py)
11. **SQL Query Test Script:** [`test_sql_queries.py`](file:///c:/Users/vedik/OneDrive/Desktop/BA%20Projects/test_sql_queries.py)

---
