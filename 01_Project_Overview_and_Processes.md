# Phase 1: Project Overview, Objectives, Stakeholders & Process Analysis

---

## 1. Project Overview

### 1.1 Business Scenario
A medium-sized enterprise (approx. 1,200 employees) experiencing rapid growth is facing significant operational challenges in managing, monitoring, and optimizing its hiring lifecycle. Currently, recruitment data is fragmented across isolated spreadsheets, email threads, Applicant Tracking System (ATS) logs, and manual HR logs. 

Because data is stored in silos, HR Leadership and Management lack real-time visibility into key hiring metrics. Specifically, it is difficult to answer critical operational and strategic questions:
* **Pipeline Volume:** How many candidates are entering the recruitment pipeline across different job roles?
* **Source Effectiveness:** Which sourcing channels (e.g., LinkedIn, Job Portals, Employee Referrals, Campus Drives) generate high-quality candidates versus high noise?
* **Departmental Demand:** Which departments (e.g., Engineering, Sales, Product, Marketing) have the highest hiring demand and open positions?
* **Stage Pass/Fail Rates:** What percentage of candidates pass or fail each evaluation stage (Resume Screening, HR Interview, Technical Interview, Managerial Interview)?
* **Hiring Duration:** How long does it take on average to convert an applicant into an active employee (Time-to-Hire / Cycle Time)?
* **Offer Acceptance Rates:** What percentage of selected candidates accept their job offers, and why do candidates decline?
* **Departmental Delays:** Which specific departments suffer from interview delays and bottlenecked candidate reviews?
* **Drop-out Points:** Where exactly in the pipeline do candidates drop out or withdraw their applications?
* **Performance Trends:** Is recruitment speed, quality, and cost efficiency improving or deteriorating quarter-over-quarter?

### 1.2 System Objective
The objective of the **HR Recruitment & Hiring Analytics System** is to consolidate disconnected recruitment data into a centralized, analytical data model and deliver an interactive business intelligence dashboard. This solution equips HR Managers, Recruiters, Department Heads, and Executive Management with actionable insights to streamline hiring workflows, eliminate bottlenecks, reduce cost-per-hire, and make data-driven recruitment decisions.

---

## 2. Business Objectives

The project is driven by 8 core business objectives, articulated in clear business language:

1. **Reduce Average Time to Hire:**
   * *Business Meaning:* Shorten the elapsed time from when a job vacancy is opened to when a candidate accepts an offer. Faster hiring prevents losing top talent to competitors and minimizes operational productivity loss in open roles.
2. **Improve Offer Acceptance Rate:**
   * *Business Meaning:* Increase the percentage of issued job offers accepted by candidates. Higher acceptance rates prevent wasted interview cycles and reduce re-recruitment costs.
3. **Identify Most Effective Candidate Sources:**
   * *Business Meaning:* Determine which recruitment channels produce the highest ratio of hires to applicants, allowing HR to allocate marketing and recruitment budgets to high-performing channels.
4. **Identify Recruitment Bottlenecks:**
   * *Business Meaning:* Pinpoint specific stages in the interview pipeline (e.g., technical evaluation delays or offer approval lags) causing friction and candidate drop-offs.
5. **Compare Hiring Performance Across Departments:**
   * *Business Meaning:* Benchmark recruitment velocity, volume, and offer acceptance across different business units to ensure equitable HR resource distribution and identify struggling departments.
6. **Monitor Recruitment Trends:**
   * *Business Meaning:* Track month-over-month and quarter-over-quarter metrics (e.g., applicant volume, hire counts, time-to-hire trends) to forecast future hiring capacity and seasonal patterns.
7. **Improve Recruitment Resource Allocation:**
   * *Business Meaning:* Direct recruiter workload, external agency spending, and interview panel time toward roles and channels with the highest strategic priority and return on investment.
8. **Support Data-Driven HR Decision-Making:**
   * *Business Meaning:* Replace intuitive/anecdotal hiring decisions with empirical evidence, structured SLAs, and objective performance metrics.

---

## 3. Stakeholders & Stakeholder Matrix

### 3.1 Stakeholder Analysis Table

| Stakeholder | Role | Responsibilities | Information Required | Interest in System | Influence Level |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **HR Manager** | Strategic HR Lead | Oversees end-to-end recruitment strategies, team allocation, and HR budgets. | Overall time-to-hire, offer acceptance rate, source conversion rates, recruiter workload. | **High** - Needs dashboard to monitor team KPIs and optimize strategy. | **High** - Approves project requirements and HR policy changes. |
| **Recruiter** | Operational Hiring Specialist | Manages job postings, screens resumes, schedules interviews, and tracks candidates. | Candidate pipeline status, upcoming interviews, stage progression, candidate contact history. | **High** - Uses system daily to manage candidate pipeline and follow up. | **Medium** - Primary end-user providing functional requirements and feedback. |
| **Hiring Manager** | Team Lead / Functional Manager | Defines role specs, conducts technical/departmental interviews, selects final candidates. | Candidate evaluation status, pipeline volume for open requisitions, time-in-stage metrics. | **High** - Wants open headcount filled quickly with top talent. | **High** - Influences candidate approval and interview scheduling timelines. |
| **Department Manager / Head** | Business Unit Director | Manages department budget, headcounts, and overall department output. | Departmental hiring progress, open vs. filled headcount, time-to-hire by job role. | **Medium** - Focused on resource capacity to achieve department goals. | **High** - Escalates hiring delays to senior management. |
| **HR Analyst** | Data & Reporting Specialist | Collects, cleans, models, and analyzes HR data to build operational reports. | Raw candidate logs, stage timestamps, source tags, compensation metrics, exportable data. | **High** - Builds queries, maintains data quality, and updates dashboards. | **Medium** - Technical owner of data modeling and visualization logic. |
| **Senior Management / Executives** | Executive Leadership (CHRO, COO, CFO) | Evaluates organizational growth, hiring budget efficiency, and macro capacity. | Executive Summary KPIs: Total Hires, Cost per Hire, Time to Hire, Hiring Rate vs. Business Plan. | **High** - Uses high-level KPIs for strategic quarterly headcount planning. | **High** - Final authority and sponsor of technology investments. |
| **Candidates** | External Applicants | Submits applications, attends interviews, accepts/declines offers. | Clear application status, interview schedules, offer letters, prompt feedback. | **Medium** - Desires a fast, transparent application experience. | **Low** - Indirect influence through feedback and decision to accept/decline. |

### 3.2 Power/Influence vs. Interest Matrix

```
                      HIGH INFLUENCE
                            |
   Keep Satisfied           |           Manage Closely
                            |
   • Department Heads       |   • HR Manager
   • Hiring Managers        |   • Senior Management (CHRO/CFO)
                            |
----------------------------+----------------------------
                            |
   Monitor (Low Priority)   |           Keep Informed
                            |
   • Candidates             |   • HR Analyst
                            |   • Recruiters
                            |
                      LOW INFLUENCE
LOW INTEREST ------------------------------------ HIGH INTEREST
```

---

## 4. Problem Statement

### 4.1 Structured Business Problem Definition

$$\text{Current Situation} \longrightarrow \text{Business Problem} \longrightarrow \text{Impact} \longrightarrow \text{Proposed Solution}$$

* **Current Situation:**
  The organization relies on manual tracking across disparate spreadsheets and email threads to manage over 1,000 candidate applications annually across 5 major business departments. Data regarding applicant stages, interview outcomes, sourcing channels, and dates is entered inconsistently.

* **Business Problem:**
  HR Leadership lacks a single source of truth for recruitment performance. Sourcing channel efficiency is unmonitored, candidate drop-offs at interview stages are untracked, and departmental hiring bottlenecks remain invisible until requisitions are severely delayed.

* **Impact:**
  1. **Extended Time to Hire:** Average hiring time has stretched to 54 days (industry benchmark: 30–35 days), causing loss of high-caliber talent to competitors.
  2. **High Candidate Drop-Off:** 38% of candidates drop out during lengthy technical and managerial evaluation cycles due to lack of timely follow-up.
  3. **Wasted Recruitment Spend:** Substantial budget is allocated to low-yield paid job portals while cost-effective channels (e.g., referrals) are underutilized.
  4. **Suboptimal Offer Acceptance:** Offer acceptance rate has dropped to 62%, leading to repeated, expensive hiring cycles for the same open positions.

* **Need for Proposed Solution:**
  An end-to-end **HR Recruitment & Hiring Analytics System** is required to centralize data, calculate standard recruitment KPIs, visualize pipeline bottlenecks, and empower HR and Management with actionable data to streamline hiring, cut cycle times, and improve candidate conversion.

---

## 5. AS-IS Process (Current Recruitment Workflow)

### 5.1 AS-IS Process Flowchart Structure

```
[ Job Requirement ] 
        │
        ▼
[ Job Posting (Manual) ]
        │
        ▼
[ Candidate Application ]
        │
        ▼
[ Resume Screening (Manual) ]
        │
        ▼
[ HR Interview ] ──────► (Candidate Rejected / Drops Out)
        │
        ▼
[ Technical Interview ] ─► (Candidate Rejected / Drops Out)
        │
        ▼
[ Managerial Interview ] ─► (Candidate Rejected / Drops Out)
        │
        ▼
[ Selection ]
        │
        ▼
[ Job Offer Issued ]
        │
        ▼
[ Offer Acceptance / Decline ]
        │
        ▼
[ Candidate Joining ]
```

### 5.2 Description of AS-IS Stages

1. **Job Requirement:** Hiring Manager identifies headcount need, creates requisition on paper/email, and submits to HR for manual sign-off.
2. **Job Posting:** Recruiter manually posts job ads across random job portals, company career page, and social media without channel tagging.
3. **Candidate Application:** Candidates apply via email or web forms; resumes land in a shared inbox with no automated tracking.
4. **Resume Screening:** Recruiters manually review hundreds of resumes in PDF/Word format; top profiles forwarded to Hiring Managers via email.
5. **HR Interview:** Recruiter schedules a 15–30 min phone screening to verify basic fit, salary expectations, and notice period.
6. **Technical Interview:** Departmental technical panel conducts technical evaluation. Feedback logged in individual notes or emails.
7. **Managerial Interview:** Senior Manager conducts behavioral/culture fit interview.
8. **Selection:** Panel verbally agrees on candidate selection; candidate profile sent for salary approval.
9. **Offer:** HR manually drafts offer letter and emails candidate.
10. **Offer Acceptance:** Candidate signs or negotiates offer via email over multiple days.
11. **Joining:** Candidate completes onboarding paperwork on Day 1.

### 5.3 AS-IS Process Bottlenecks & Operational Pain Points

| Process Stage | Identified Bottleneck / Problem | Root Cause | Business Impact |
| :--- | :--- | :--- | :--- |
| **Requisition & Posting** | Delayed requisition approval (5-7 days). | Manual email approvals; lack of standardized job requisition workflow. | Slow time-to-market for critical vacant positions. |
| **Resume Screening** | Recruiter screening fatigue; resume backlog. | Unstructured resumes; no automated keyword screening or parsing. | Qualified candidates ignored; slow response time. |
| **Interview Scheduling** | Schedule conflicts & back-and-forth emails (8-12 days delay). | No centralized calendar tool; interviewers prioritizing daily work over hiring. | High candidate drop-off rate (candidates accept other offers). |
| **Technical Evaluation** | Inconsistent candidate scoring and delayed feedback logging. | Lack of standardized rubrics; feedback provided days after interview. | Distorted candidate evaluations; bottleneck at technical stage. |
| **Offer Approval** | Salary negotiation stalls & delayed offer letter issuance. | Manual compensation approval hierarchy; lack of compensation benchmarks. | Candidate declines offer due to slow offer generation. |

---

## 6. TO-BE Process (Data-Driven Recruitment Workflow)

### 6.1 TO-BE Process Flowchart Structure

```
[ Job Requirement & Requisition SLA ]
        │
        ▼
[ Multi-Channel Posting with UTM Sourcing Tracking Tags ]
        │
        ▼
[ Structured Application Capture into Analytics DB ]
        │
        ▼
[ Automated Pre-Screening & Candidate Scoring ]
        │
        ▼
[ SLA-Monitored Interview Stages (HR ➔ Tech ➔ Managerial) ]
        │
        ▼
[ Candidate Evaluation Analytics & Scorecard Logging ]
        │
        ▼
[ Data-Backed Selection & Offer Benchmark Optimization ]
        │
        ▼
[ Real-Time Offer Acceptance Tracking ]
        │
        ▼
[ Onboarding & Joining Verification ]
        │
        ▼
[ Post-Hiring Performance & Channel Quality Monitoring ]
```

### 6.2 Key Analytics Improvements in TO-BE Stages

1. **Source Tracking:**
   * *Analytics Enhancement:* Every applicant is automatically tagged with a unique `Recruitment_Source` ID. Real-time conversion tracking measures cost-per-hire and applicant-to-hire ratio per source.
2. **Application Screening:**
   * *Analytics Enhancement:* Automated pre-screening filters candidates based on core parameters (years of experience, required tech stack, education), generating a screening score to prioritize top applicants.
3. **SLA-Driven Interviewing:**
   * *Analytics Enhancement:* Stage duration is tracked against pre-set SLAs (e.g., max 3 days per interview stage). Alerts notify HR when candidates stall in a stage for over 48 hours.
4. **Structured Candidate Evaluation:**
   * *Analytics Enhancement:* Standardized scorecards log interview results directly into the database, generating pass/fail analytics by interviewer and stage.
5. **Data-Driven Offer Management:**
   * *Analytics Enhancement:* Compensation data is benchmarked against market rates and expected salary ranges, reducing offer rejection probability.
6. **Post-Hiring Performance Monitoring:**
   * *Analytics Enhancement:* Sourcing channels are evaluated not just on hire volume, but on candidate 90-day retention and performance ratings.

---
