# Phase 2: Business Requirements Document (BRD), Requirements, User Stories & Use Cases

---

## 1. Business Requirements Document (BRD) Overview

### 1.1 Document Header
* **Project Name:** HR Recruitment & Hiring Analytics System
* **Document Owner:** Lead Business Analyst (Internship Project)
* **Version:** 1.0
* **Target Audience:** HR Leadership, Recruiters, Hiring Managers, Data Analytics Team, Executive Management

### 1.2 Project Scope
* **In-Scope:**
  * Aggregation of recruitment data across applications, interviews, sourcing channels, departments, and offers.
  * Calculation and visualization of standardized HR recruitment KPIs.
  * Design of a 4-page interactive dashboard with filtering, funnel visualization, and performance tracking.
  * Export capabilities for aggregated PDF/Excel recruitment reports.
* **Out-of-Scope:**
  * Automated resume parsing / Machine Learning NLP models (kept simple & achievable for fresher level).
  * Direct automated candidate email scheduling integration.
  * Integration with external payroll or financial software.

### 1.3 Assumptions & Constraints
* **Assumptions:**
  * Recruitment data is updated at least once daily into the analytical repository.
  * Unique Candidate IDs and Job Requisition IDs are assigned upon initial application.
* **Constraints:**
  * Relies on clean structured data (Excel/SQL) provided by HR teams.
  * Solution must run efficiently on standard desktop environments (Power BI Desktop / Tableau Desktop / Excel / Web Dashboard).

---

## 2. Business Requirements (BR)

| Requirement ID | Requirement Description | Priority | Stakeholder | Business Value |
| :--- | :--- | :--- | :--- | :--- |
| **BR-01** | HR leadership must be able to monitor total candidates entering the pipeline across all roles and departments. | High | HR Manager | Provides baseline visibility into overall recruitment volume and candidate flow. |
| **BR-02** | HR must be able to track and monitor monthly and quarterly hiring trends over time. | High | HR Manager, HR Analyst | Enables forecasting of hiring velocity and seasonal recruitment patterns. |
| **BR-03** | HR and Management must be able to compare hiring performance, volume, and cycle times across departments. | High | Department Heads, HR Manager | Identifies underperforming or over-burdened departments needing recruitment support. |
| **BR-04** | HR must be able to compare the effectiveness and conversion rates of different recruitment sources. | High | HR Manager, Recruiter | Optimizes recruitment marketing budget toward high-converting channels (e.g., Referrals vs. Paid Ads). |
| **BR-05** | HR must be able to monitor time-to-hire metrics for every job role and department. | High | Hiring Manager, HR Manager | Helps reduce hiring duration and prevents top candidate drop-offs. |
| **BR-06** | HR leadership must be able to track offer issuance, acceptance, and decline rates. | High | HR Manager, Executive Mgmt | Reduces offer rejections and improves competitive compensation positioning. |
| **BR-07** | HR must be able to identify exact recruitment bottlenecks and drop-off points in the interview pipeline. | High | Recruiter, HR Analyst | Pinpoints specific interview stages causing candidate friction and delays. |
| **BR-08** | Executive Management must be able to view high-level consolidated recruitment KPIs on an executive summary dashboard. | High | Senior Management | Enables data-backed strategic workforce planning and ROI evaluation. |
| **BR-09** | HR leadership must be able to track individual recruiter workload, hire counts, and candidate conversion rates. | Medium | HR Manager | Facilitates recruiter performance management and workload balancing. |
| **BR-10** | HR must be able to monitor cost-per-hire across candidate sources and job roles. | Medium | CFO, HR Manager | Ensures recruitment spend stays within budget constraints. |
| **BR-11** | HR must be able to analyze salary expectations versus actual offered salaries across departments. | Medium | HR Manager, Compensation Team | Ensures internal compensation equity and market alignment. |
| **BR-12** | System must support filtering by Date Range, Department, Job Role, Source, Recruiter, and Status. | High | All Users | Allows users to slice and dice metrics for personalized analysis. |

---

## 3. Functional Requirements (FR)

### 3.1 Dashboard & Visualization Requirements
* **FR-DB-01:** System shall render a 4-page responsive dashboard interface (Overview, Sourcing, Department/Hiring, Performance).
* **FR-DB-02:** System shall display high-level KPI cards (Total Candidates, Total Hires, Hiring Rate %, Offer Acceptance Rate %, Avg Time-to-Hire, Avg Cost-per-Hire).
* **FR-DB-03:** System shall update all visuals dynamically when slicers/filters are modified by the user.

### 3.2 Candidate Tracking & Status
* **FR-CT-01:** System shall track each candidate by Candidate ID, Application Date, Stage Status, and Final Outcome (`Hired`, `Rejected`, `In Progress`, `Offer Declined`).
* **FR-CT-02:** System shall calculate stage progression status (`Screening`, `HR Interview`, `Technical Interview`, `Managerial Interview`, `Offer`).

### 3.3 Recruitment Source Analysis
* **FR-SA-01:** System shall categorize candidates by `Recruitment_Source` (LinkedIn, Job Portal, Referral, Campus, Direct, Agency).
* **FR-SA-02:** System shall calculate source-wise application volume, hire volume, and hiring conversion rate (`Hires / Applications * 100`).

### 3.4 Department & Job Role Analysis
* **FR-DA-01:** System shall group candidate metrics by Department (Engineering, Product, Sales, Marketing, HR).
* **FR-DA-02:** System shall compare open requisitions vs. fulfilled requisitions by department.

### 3.5 Funnel & Time-to-Hire Analytics
* **FR-FN-01:** System shall display a stage-by-stage recruitment funnel showing pass counts and drop-off percentages between consecutive stages.
* **FR-TH-01:** System shall calculate Time-to-Hire in days (`Joining_Date - Application_Date` or `Offer_Date - Application_Date`).
* **FR-TH-02:** System shall highlight departments/roles exceeding the target SLA threshold of 35 days.

### 3.6 Offer Analysis
* **FR-OF-01:** System shall calculate Offer Acceptance Rate (`Accepted Offers / Total Offers Issued * 100`).
* **FR-OF-02:** System shall identify candidates who accepted offers but failed to join (`Offer Accepted` status but `Joining_Status = No`).

### 3.7 Filters & Interactivity
* **FR-FL-01:** System shall provide global slicers for Date Range (Year/Quarter/Month slider), Department, Job Role, Recruitment Source, Recruiter, Location, and Status.
* **FR-FL-02:** System shall allow reset of all applied filters to default view with a single click.

### 3.8 Reporting & Export
* **FR-RP-01:** System shall allow users to export visual data tables to CSV/Excel formats.
* **FR-RP-02:** System shall support exporting dashboard pages to printable PDF summary reports.

---

## 4. Non-Functional Requirements (NFR)

| NFR Category | NFR ID | Requirement Specification | Metric / Target |
| :--- | :--- | :--- | :--- |
| **Performance** | NFR-PF-01 | Dashboard visuals must load and update within acceptable response time upon filter selection. | ≤ 2.5 seconds response time. |
| **Security** | NFR-SC-01 | Data access must be restricted based on role-level security (RLS). Personal identifying data hidden or anonymized. | Anonymized candidate identifiers in public views. |
| **Usability** | NFR-US-01 | Dashboard design must follow standardized visual hierarchy, intuitive color-coding, and clear labels. | Zero training required for basic navigation. |
| **Scalability** | NFR-SB-01 | Data model must handle growing application volumes without degradation of performance. | Support up to 50,000+ candidate records smoothly. |
| **Data Accuracy** | NFR-DA-01 | KPI calculations (Time to Hire, Conversion Rate) must match mathematical formulas with 100% precision. | Zero discrepancy with underlying SQL queries. |
| **Availability** | NFR-AV-01 | Analytical dashboard should be accessible during standard business working hours. | 99.5% uptime during operational hours. |
| **Maintainability** | NFR-MN-01 | Data schema and formulas must be modular and documented to allow seamless future updates. | Data Dictionary & DAX/SQL comments provided. |

---

## 5. User Stories & Acceptance Criteria (US-01 to US-16)

#### US-01: Total Candidates by Department
* **User Story:** As an **HR Manager**, I want to view total candidate applications broken down by department, so that I can evaluate recruitment demand across business units.
* **Priority:** High
* **Acceptance Criteria:**
  1. A bar chart displays candidate counts grouped by department (Engineering, Sales, etc.).
  2. Selecting a department updates all page visual metrics.
  3. Total count matches raw application counts in the dataset.

#### US-02: Monthly Hiring Trend
* **User Story:** As an **HR Analyst**, I want to visualize monthly hiring trends over the past 12 months, so that I can detect seasonal hiring spikes and track hiring progress.
* **Priority:** High
* **Acceptance Criteria:**
  1. Line chart plots total hires on the Y-axis and application/joining months on the X-axis.
  2. Hovering over a month displays total applications, total hires, and hiring rate.

#### US-03: Sourcing Channel Conversion Rate
* **User Story:** As a **Recruiter**, I want to compare candidate conversion rates across sourcing channels, so that I can focus my outreach on the most effective platforms.
* **Priority:** High
* **Acceptance Criteria:**
  1. Sourcing breakdown table displays Source Name, Applications, Hires, and Conversion Rate %.
  2. Visual clearly highlights top-performing sources (e.g., Referrals) vs. low-performing sources.

#### US-04: Average Time to Hire by Department
* **User Story:** As a **Department Manager**, I want to view average time-to-hire for my department compared to company average, so that I can address hiring delays in my team.
* **Priority:** High
* **Acceptance Criteria:**
  1. Bar chart displays average days to hire per department.
  2. Target benchmark line (35 days) is displayed across the visual for clear SLA comparison.

#### US-05: Recruitment Funnel & Drop-Off
* **User Story:** As an **HR Manager**, I want to view a funnel chart of candidates passing each recruitment stage, so that I can identify where the highest candidate drop-off occurs.
* **Priority:** High
* **Acceptance Criteria:**
  1. Funnel visual shows candidate counts at Screening, HR Interview, Technical Interview, Managerial Interview, Offer, and Joined.
  2. Drop-off percentage is displayed between consecutive stages.

#### US-06: Offer Acceptance Rate Tracking
* **User Story:** As an **Executive**, I want to view the overall offer acceptance rate percentage, so that I can gauge the competitiveness of our job offers.
* **Priority:** High
* **Acceptance Criteria:**
  1. KPI card displays overall Offer Acceptance Rate % (`Accepted Offers / Total Offers * 100`).
  2. Breakdown by department shows offer acceptance variation across business units.

#### US-07: Recruiter Performance Matrix
* **User Story:** As an **HR Manager**, I want to view hiring velocity and candidate placement counts by Recruiter, so that I can evaluate team productivity and balance workload.
* **Priority:** Medium
* **Acceptance Criteria:**
  1. Table view lists Recruiter Name, Total Assigned Candidates, Hires Completed, and Avg Time to Hire.
  2. Data can be sorted by any column header.

#### US-08: Salary Variance Analysis
* **User Story:** As an **HR Analyst**, I want to compare expected salary versus offered salary by department, so that I can analyze compensation expectations and offer competitiveness.
* **Priority:** Medium
* **Acceptance Criteria:**
  1. Clustered bar chart compares Average Expected Salary vs. Average Offered Salary across departments.
  2. Currency values formatted cleanly with standard currency symbols.

#### US-09: Filtering by Date & Department
* **User Story:** As a **User**, I want to filter the dashboard by date range and department, so that I can isolate specific timeframes and team metrics.
* **Priority:** High
* **Acceptance Criteria:**
  1. Date slicer allows custom range selection or dropdown (YTD, Q1, Q2, Month).
  2. All dashboard charts re-render instantly without data duplication.

#### US-10: Cost per Hire by Channel
* **User Story:** As a **Finance Lead / HR Manager**, I want to view average cost per hire by recruitment channel, so that I can optimize our candidate acquisition spending.
* **Priority:** Medium
* **Acceptance Criteria:**
  1. Visual shows total recruitment cost and average cost per hire broken down by source (Agency, Paid Ads, Referrals).

#### US-11: Offer Declined Reason Identification
* **User Story:** As an **HR Recruiter**, I want to view candidates who accepted offers but failed to join, so that I can conduct post-decline audits and backfill open slots.
* **Priority:** Medium
* **Acceptance Criteria:**
  1. Detail view filters candidates with `Offer_Status = Accepted` and `Joining_Status = No`.

#### US-12: Interactive Funnel Stage Breakdown
* **User Story:** As a **Hiring Manager**, I want to click on a specific funnel stage (e.g., Technical Interview) to see candidate lists, so that I can review pending evaluations.
* **Priority:** Medium
* **Acceptance Criteria:**
  1. Cross-filtering updates candidate list table with candidate names, job roles, and days spent in current stage.

#### US-13: Exporting Data Reports
* **User Story:** As an **HR Manager**, I want to export summary dashboard views to PDF or Excel, so that I can share hiring reports in weekly management meetings.
* **Priority:** High
* **Acceptance Criteria:**
  1. Export button triggers PDF download of the active dashboard view or CSV export of data grid.

#### US-14: SLA Breach Alerts Visual
* **User Story:** As a **Recruiter**, I want candidates who have been in an interview stage for > 10 days visually flagged, so that I can expedite their review.
* **Priority:** High
* **Acceptance Criteria:**
  1. Candidates exceeding stage duration threshold are highlighted in red conditional formatting in table view.

#### US-15: Open Requisition Overview
* **User Story:** As a **Department Head**, I want to view the status of open vs. filled requisitions in my department, so that I can plan operational bandwidth.
* **Priority:** High
* **Acceptance Criteria:**
  1. Visual displays Target Headcount, Filled Headcount, and Open Requisitions count per department.

#### US-16: Candidate Location Breakdown
* **User Story:** As a **Recruiter**, I want to analyze applicant distribution by geographic location, so that I can evaluate remote vs. on-site candidate pools.
* **Priority:** Low
* **Acceptance Criteria:**
  1. Visual displays applicant count by location/city.

---

## 6. Detailed Use Cases

### UC-01: View Dashboard
* **Use Case ID:** UC-01
* **Actor:** HR Manager, Executive Management, Hiring Manager
* **Preconditions:** System data is loaded and refreshed; user opens dashboard interface.
* **Main Flow:**
  1. User navigates to the HR Recruitment Analytics Dashboard landing page.
  2. System loads Page 1 ("Recruitment Overview") displaying top KPI cards (Total Candidates, Total Hires, Hiring Rate %, Offer Acceptance Rate %, Avg Time-to-Hire).
  3. System renders default visuals (Monthly Hiring Trend, Department Breakdown, Funnel, Source Breakdown).
  4. User reviews high-level performance indicators.
* **Alternative Flow:**
  * 2a. System fails to load data connection: System displays an error message ("Data source unavailable") and prompts refresh.
* **Postconditions:** User views consolidated hiring analytics.

### UC-02: Filter Recruitment Data
* **Use Case ID:** UC-02
* **Actor:** All Users (HR Manager, Recruiter, HR Analyst)
* **Preconditions:** User is viewing any dashboard page.
* **Main Flow:**
  1. User selects a specific Department (e.g., `Engineering`) from the Department Slicer.
  2. System filters all underlying dataset records matching `Department = 'Engineering'`.
  3. All charts, KPI cards, and tables dynamically update to reflect Engineering metrics.
  4. User adds a Date Range filter (e.g., `Q2 2026`).
  5. System updates metrics to reflect Q2 2026 Engineering hiring data.
* **Alternative Flow:**
  * 3a. Selected filter combination produces 0 candidate records: System displays empty state message ("No data available for selected filter criteria").
  * 3b. User clicks "Reset Filters" button: System clears all active slicers and restores default company-wide view.
* **Postconditions:** Visuals display slice of data corresponding to user criteria.

### UC-03: Analyze Candidate Sources
* **Use Case ID:** UC-03
* **Actor:** Recruiter, HR Manager
* **Preconditions:** User navigates to Page 2 ("Recruitment Source Analysis").
* **Main Flow:**
  1. User selects Page 2 tab on the dashboard.
  2. System displays Sourcing visuals: Applications by Source, Hires by Source, Source Conversion Rate %, and Average Cost per Source.
  3. User compares `Employee Referral` vs. `Job Portal` conversion rates.
  4. User observes high volume but low conversion in `Job Portal` and high conversion in `Referral`.
  5. User exports sourcing data table to CSV for budget planning.
* **Alternative Flow:** None.
* **Postconditions:** User gains insights into channel efficiency to optimize recruitment budget.

### UC-04: Analyze Hiring Funnel & Bottlenecks
* **Use Case ID:** UC-04
* **Actor:** HR Manager, HR Analyst
* **Preconditions:** User is viewing Page 1 or Page 3 of dashboard.
* **Main Flow:**
  1. User views the Recruitment Funnel chart showing stage progression (`Screening` ➔ `HR Interview` ➔ `Technical Interview` ➔ `Managerial Interview` ➔ `Offer` ➔ `Joined`).
  2. User inspects drop-off percentages between consecutive stages.
  3. User identifies that `Technical Interview` stage has a 55% drop-off rate.
  4. User cross-filters by `Department = 'Engineering'` to verify if technical drop-off is concentrated in Engineering.
* **Alternative Flow:** None.
* **Postconditions:** Bottleneck identified at Technical Evaluation stage for targeted process improvement.

### UC-05: Compare Departments
* **Use Case ID:** UC-05
* **Actor:** Department Head, HR Manager
* **Preconditions:** User opens Page 3 ("Department & Hiring Analysis").
* **Main Flow:**
  1. User opens Department Analysis tab.
  2. System renders comparative bar charts showing Hires by Department and Avg Time to Hire by Department.
  3. User compares Engineering (Avg Time to Hire: 48 days) against Sales (Avg Time to Hire: 28 days).
  4. User evaluates open requisitions count across all 5 departments.
* **Alternative Flow:** None.
* **Postconditions:** Departmental hiring variance and resource needs documented.

### UC-06: Analyze Time to Hire
* **Use Case ID:** UC-06
* **Actor:** HR Analyst, HR Manager
* **Preconditions:** User opens Page 4 ("Recruitment Performance").
* **Main Flow:**
  1. User views Time-to-Hire trend line chart and distribution table.
  2. User filters by `Job Role = 'Senior Software Engineer'`.
  3. System updates average cycle time for Senior SE role (52 days vs SLA target of 35 days).
  4. User investigates stage breakdown to locate which specific stage accounts for majority of days (e.g., scheduling delay).
* **Alternative Flow:** None.
* **Postconditions:** Data root cause for high time-to-hire isolated.

### UC-07: Analyze Offer Acceptance
* **Use Case ID:** UC-07
* **Actor:** HR Manager, Compensation Lead
* **Preconditions:** User is viewing Offer Analysis section on Page 4.
* **Main Flow:**
  1. User views Offer Acceptance Rate KPI card (e.g., 65%).
  2. User views breakdown table of Offered Salary vs. Expected Salary by Department.
  3. User notes that offered salary in Product department is 12% below expected salary, correlating with a lower offer acceptance rate (50%).
* **Alternative Flow:** None.
* **Postconditions:** Compensation discrepancy identified as root cause for declined offers.

### UC-08: Generate Recruitment Report
* **Use Case ID:** UC-08
* **Actor:** HR Manager, HR Analyst
* **Preconditions:** Dashboard metrics have been filtered to desired reporting timeframe (e.g., Monthly Summary).
* **Main Flow:**
  1. User clicks the "Export Report" button on the navigation toolbar.
  2. System prompts selection of format: `PDF Summary` or `Excel Data Table`.
  3. User selects `PDF Summary`.
  4. System compiles formatted multi-page PDF document containing visual snapshots and KPI summaries.
  5. User saves PDF to local storage.
* **Alternative Flow:**
  * 4a. User selects `Excel Data Table`: System generates `.xlsx` file containing filtered raw data table.
* **Postconditions:** Standardized recruitment report generated for executive presentation.

---
