# Phase 5: HR Recruitment Dashboard Design, Wireframes & Filter Specification

---

## 1. Dashboard Architecture & Navigation Strategy

The **HR Recruitment Analytics Dashboard** is structured into a 4-page interactive application designed for Power BI, Tableau, or Excel. The layout follows standard UX visual hierarchy:
* **Top Banner:** Header, company branding, and global date/department filters.
* **Top KPI Strip:** Key executive summary cards.
* **Main Canvas:** Primary trend line charts and comparative bar charts.
* **Bottom Canvas:** Granular funnel charts, breakdowns, and data tables.

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ Global Navigation: [ Page 1: Overview ]  [ Page 2: Sourcing ]  [ Page 3: Department ]  [ Page 4: Performance ] │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ Global Slicers: [ Date Range: 2025-2026 ▼ ]  [ Department: All ▼ ]  [ Recruiter: All ▼ ]  [ Source: All ▼ ] │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Page 1: "Recruitment Overview" Layout & Wireframe

### 2.1 Visual Wireframe Layout

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                                RECRUITMENT OVERVIEW                                    │
├──────────────┬──────────────┬──────────────┬──────────────┬──────────────┬─────────────┤
│ TOTAL APPS   │ TOTAL HIRES  │ HIRING RATE  │ OFFER ACCEPT │ AVG TIME HIRE│ AVG COST HIRE│
│     700      │     107      │    15.3%     │    66.7%     │  49.4 Days   │   $1,150    │
├──────────────┴──────────────┴──────────────┼──────────────┴──────────────┴─────────────┤
│  [ Visual 1: Monthly Hiring Trend ]        │  [ Visual 2: Hiring by Department ]       │
│  Line Chart: Apps vs Hires over Time       │  Horizontal Bar Chart: Hires per Dept     │
│                                            │                                           │
├────────────────────────────────────────────┼───────────────────────────────────────────┤
│  [ Visual 3: Recruitment Funnel ]          │  [ Visual 4: Candidates by Source ]       │
│  Funnel Chart: Stage Pass & Drop-off %     │  Donut Chart: Channel Distribution        │
│                                            │                                           │
└────────────────────────────────────────────┴───────────────────────────────────────────┘
```

### 2.2 Component & Chart Specifications

| Tile / Section | Chart Type | Data Fields (X/Y Axis, Metrics) | Visual Rationale & Business Purpose |
| :--- | :--- | :--- | :--- |
| **KPI Card 1** | Card | `Total Candidates` = 700 | Provides immediate awareness of top-of-funnel application volume. |
| **KPI Card 2** | Card | `Total Hires` = 107 | Tracks overall headcount fulfillment goal completion. |
| **KPI Card 3** | Card | `Hiring Rate %` = 15.3% | Displays overall candidate quality and hiring selectivity. |
| **KPI Card 4** | Card | `Offer Acceptance Rate %` = 66.7% | Gauges offer competitiveness (Target: $\ge 75\%$). |
| **KPI Card 5** | Card | `Avg Time to Hire` = 49.4 Days | Measures hiring speed against SLA target (35 Days). Highlighted in red. |
| **KPI Card 6** | Card | `Avg Cost per Hire` = $1,150 | Tracks financial spend per onboarded employee. |
| **Visual 1** | Dual-Axis Line Chart | X-Axis: `Application Month`<br>Y-Axis: `Applications` & `Hires` | Tracks seasonal hiring spikes and hiring velocity over an 18-month timeline. |
| **Visual 2** | Horizontal Bar Chart | X-Axis: `Total Hires`<br>Y-Axis: `Department` | Displays headcount distribution across Engineering, Marketing, Product, Sales, and HR. |
| **Visual 3** | Stage Funnel Chart | Stages: Applied $\rightarrow$ Screened $\rightarrow$ HR $\rightarrow$ Tech $\rightarrow$ Manager $\rightarrow$ Offer $\rightarrow$ Joined | Visualizes candidate attrition at each phase, identifying the Technical evaluation bottleneck. |
| **Visual 4** | Donut Chart | Legend: `Recruitment_Source`<br>Values: `Candidate Count` | Shows proportion of candidates originating from LinkedIn, Job Portals, Referrals, etc. |

---

## 3. Page 2: "Recruitment Source Analysis" Layout & Wireframe

### 3.1 Visual Wireframe Layout

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                             RECRUITMENT SOURCE ANALYSIS                                │
├────────────────────────────────────────────┬───────────────────────────────────────────┤
│  [ Visual 1: Applications vs Hires ]       │  [ Visual 2: Conversion Rate by Source ]  │
│  Clustered Bar: Apps & Hires per Channel   │  Bar Chart: Conversion % per Source       │
│                                            │                                           │
├────────────────────────────────────────────┼───────────────────────────────────────────┤
│  [ Visual 3: Sourcing Cost Efficiency ]    │  [ Visual 4: Channel Performance Table ]  │
│  Scatter Plot: Cost vs Conversion Rate %   │  Grid: Source, Apps, Hires, Conv %, Cost  │
│                                            │                                           │
└────────────────────────────────────────────┴───────────────────────────────────────────┘
```

### 3.2 Component & Chart Specifications

| Tile / Section | Chart Type | Data Fields | Visual Rationale & Business Purpose |
| :--- | :--- | :--- | :--- |
| **Visual 1** | Clustered Column Chart | X-Axis: `Recruitment_Source`<br>Y-Axis: `Applications` & `Hires` | Directly compares raw candidate volume against actual hires produced per channel. |
| **Visual 2** | Bar Chart (Sorted Desc) | X-Axis: `Conversion Rate %`<br>Y-Axis: `Recruitment_Source` | Identifies channel quality efficiency (e.g., Agency 18.9% vs LinkedIn 7.0%). |
| **Visual 3** | Scatter Plot | X-Axis: `Avg Cost per Hire`<br>Y-Axis: `Conversion Rate %` | Evaluates channel ROI: Identifies "Sweet Spot" channels (high conversion, low cost). |
| **Visual 4** | Data Table Grid | Columns: `Source`, `Apps`, `Hires`, `Conversion %`, `Total Cost` | Provides granular numeric summary for recruitment marketing budget planning. |

---

## 4. Page 3: "Department & Hiring Analysis" Layout & Wireframe

### 4.1 Visual Wireframe Layout

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                            DEPARTMENT & HIRING ANALYSIS                                │
├────────────────────────────────────────────┬───────────────────────────────────────────┤
│  [ Visual 1: Avg Time-to-Hire by Dept ]    │  [ Visual 2: Salary Expectation Variance ]│
│  Bar Chart + Target SLA Line (35 Days)     │  Clustered Bar: Expected vs Offered Sal   │
│                                            │                                           │
├────────────────────────────────────────────┼───────────────────────────────────────────┤
│  [ Visual 3: Dept Funnel Breakdown ]       │  [ Visual 4: Requisition Fulfillment ]   │
│  Stacked Bar: Stage Status per Dept        │  Bar Chart: Open vs Filled Headcount      │
│                                            │                                           │
└────────────────────────────────────────────┴───────────────────────────────────────────┘
```

### 4.2 Component & Chart Specifications

| Tile / Section | Chart Type | Data Fields | Visual Rationale & Business Purpose |
| :--- | :--- | :--- | :--- |
| **Visual 1** | Bar Chart + Reference Line | X-Axis: `Department`<br>Y-Axis: `Avg Time to Hire`<br>Ref Line: `35 Days` | Highlights departments breaching target hiring SLAs (e.g., Product at 50.7 days). |
| **Visual 2** | Clustered Column Chart | X-Axis: `Department`<br>Y-Axis: `Avg Expected Salary` & `Avg Offered Salary` | Evaluates offer competitiveness and salary negotiation variance across departments. |
| **Visual 3** | 100% Stacked Bar Chart | X-Axis: `Department`<br>Y-Axis: `% Candidate Distribution by Stage` | Pinpoints department-specific interview bottlenecks. |
| **Visual 4** | Gauge / Progress Bar | Value: `Filled Headcount`<br>Target: `Open Requisitions` | Monitors department headcount closure status against quarterly targets. |

---

## 5. Page 4: "Recruitment Performance" Layout & Wireframe

### 5.1 Visual Wireframe Layout

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                              RECRUITMENT PERFORMANCE                                   │
├────────────────────────────────────────────┬───────────────────────────────────────────┤
│  [ Visual 1: Recruiter Workload Matrix ]   │  [ Visual 2: Candidate Drop-Off Audit ]   │
│  Data Table: Recruiter, Apps, Hires, SLA   │  Bar Chart: Rejections by Stage           │
│                                            │                                           │
├────────────────────────────────────────────┼───────────────────────────────────────────┤
│  [ Visual 3: Offer Attrition List ]        │  [ Visual 4: Time-to-Hire Distribution ]  │
│  Detail Grid: Candidates Accepted/Not Joined│ Histogram: Days to Hire Distribution      │
│                                            │                                           │
└────────────────────────────────────────────┴───────────────────────────────────────────┘
```

### 5.2 Component & Chart Specifications

| Tile / Section | Chart Type | Data Fields | Visual Rationale & Business Purpose |
| :--- | :--- | :--- | :--- |
| **Visual 1** | Matrix Table | Columns: `Recruiter`, `Assigned Apps`, `Hires`, `Avg Time to Hire` | Evaluates individual recruiter workload balancing and performance. |
| **Visual 2** | Bar Chart | X-Axis: `Stage Name`<br>Y-Axis: `Total Candidate Rejections` | Identifies major drop-off stages (Screening: 212, Tech: 195). |
| **Visual 3** | Interactive Table | Fields: `Candidate ID`, `Name`, `Dept`, `Recruiter`, `Offer Status` | Audit list of the 7 candidates who accepted offers but failed to join. |
| **Visual 4** | Histogram / Bar | X-Axis: `Time to Hire Buckets (0-30d, 31-45d, 46-60d, 60d+)` | Visualizes cycle time skewness and identifies long-tail hiring delays. |

---

## 6. Slicers & Dynamic Filtering Matrix

The table below outlines all dashboard slicers and their exact business utility:

| Filter / Slicer Name | Filter Type | Field Source | Business Purpose & User Value |
| :--- | :--- | :--- | :--- |
| **Date Range** | Slider / Calendar Dropdown | `Application_Date` | Allows HR leadership to analyze specific quarters (Q1, Q2) or annual trends. |
| **Department** | Single / Multi-Select Dropdown | `Department` | Enables Department Heads to isolate hiring metrics strictly for their own team. |
| **Job Role** | Dropdown | `Job_Role` | Allows granular analysis for critical technical roles (e.g., Senior Software Engineer). |
| **Recruitment Source** | Checkbox Slicer | `Recruitment_Source` | Evaluates individual channel performance (e.g., comparing LinkedIn vs Referrals). |
| **Recruiter** | Dropdown | `Recruiter` | Enables HR Managers to review individual recruiter metrics during 1-on-1 reviews. |
| **Location** | Dropdown | `Location` | Slices performance by geographic office (Mumbai, Bengaluru, Remote). |
| **Application Status** | Buttons | `Final_Status` | Filters canvas by `Selected`, `Rejected`, or `In Progress` candidate pools. |
| **Offer Status** | Dropdown | `Offer_Status` | Isolates accepted vs declined offer records for compensation audits. |

---
