import sqlite3
import pandas as pd

# Load cleaned CSV into SQLite DB
df = pd.read_csv("c:/Users/vedik/OneDrive/Desktop/BA Projects/recruitment_data_cleaned.csv")
conn = sqlite3.connect("c:/Users/vedik/OneDrive/Desktop/BA Projects/recruitment_analytics.db")

df.to_sql("candidates", conn, if_exists="replace", index=False)

cursor = conn.cursor()

queries = {
    "1. Total Candidates": "SELECT COUNT(*) AS total_candidates FROM candidates;",
    "2. Total Hires": "SELECT COUNT(*) AS total_hires FROM candidates WHERE Joining_Status = 'Joined';",
    "3. Hiring Rate": "SELECT ROUND(CAST(SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(*) * 100, 2) AS hiring_rate_pct FROM candidates;",
    "4. Department-wise Hiring": "SELECT Department, COUNT(*) AS total_apps, SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS hires FROM candidates GROUP BY Department ORDER BY hires DESC;",
    "5. Source-wise Applications": "SELECT Recruitment_Source, COUNT(*) AS applications FROM candidates GROUP BY Recruitment_Source ORDER BY applications DESC;",
    "6. Source-wise Hires": "SELECT Recruitment_Source, SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS hires FROM candidates GROUP BY Recruitment_Source ORDER BY hires DESC;",
    "7. Offer Acceptance Rate": "SELECT ROUND(CAST(SUM(CASE WHEN Offer_Status = 'Accepted' THEN 1 ELSE 0 END) AS FLOAT) / NULLIF(SUM(CASE WHEN Offer_Status IN ('Accepted', 'Declined') THEN 1 ELSE 0 END), 0) * 100, 2) AS offer_acceptance_rate_pct FROM candidates;",
    "8. Average Time to Hire": "SELECT ROUND(AVG(CAST(Time_to_Hire AS FLOAT)), 1) AS avg_time_to_hire_days FROM candidates WHERE Joining_Status = 'Joined';",
    "9. Monthly Hiring Trend": "SELECT strftime('%Y-%m', Application_Date) AS month, COUNT(*) AS applications, SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS hires FROM candidates GROUP BY month ORDER BY month;",
    "10. Top Recruitment Sources": "SELECT Recruitment_Source, COUNT(*) AS apps, SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS hires, ROUND(CAST(SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(*) * 100, 2) AS conversion_rate_pct FROM candidates GROUP BY Recruitment_Source ORDER BY conversion_rate_pct DESC;",
    "11. Department Highest Hiring": "SELECT Department, COUNT(*) AS hires FROM candidates WHERE Joining_Status = 'Joined' GROUP BY Department ORDER BY hires DESC LIMIT 1;",
    "12. Department Longest Hiring Time": "SELECT Department, ROUND(AVG(CAST(Time_to_Hire AS FLOAT)), 1) AS avg_days FROM candidates WHERE Joining_Status = 'Joined' GROUP BY Department ORDER BY avg_days DESC LIMIT 1;",
    "13. Candidate Funnel": """SELECT 
        COUNT(*) AS total_applied,
        SUM(CASE WHEN Screening_Status = 'Passed' THEN 1 ELSE 0 END) AS passed_screening,
        SUM(CASE WHEN HR_Interview_Status = 'Passed' THEN 1 ELSE 0 END) AS passed_hr,
        SUM(CASE WHEN Technical_Interview_Status = 'Passed' THEN 1 ELSE 0 END) AS passed_tech,
        SUM(CASE WHEN Managerial_Interview_Status = 'Passed' THEN 1 ELSE 0 END) AS passed_managerial,
        SUM(CASE WHEN Final_Status = 'Selected' THEN 1 ELSE 0 END) AS selected,
        SUM(CASE WHEN Offer_Status = 'Accepted' THEN 1 ELSE 0 END) AS offer_accepted,
        SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS joined
    FROM candidates;""",
    "14. Recruiter Performance": "SELECT Recruiter, COUNT(*) AS total_managed, SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS hires, ROUND(AVG(CASE WHEN Joining_Status = 'Joined' THEN CAST(Time_to_Hire AS FLOAT) END), 1) AS avg_time_to_hire FROM candidates GROUP BY Recruiter ORDER BY hires DESC;",
    "15. Accepted Offer But Not Joined": "SELECT Candidate_ID, Candidate_Name, Department, Job_Role, Recruiter FROM candidates WHERE Offer_Status = 'Accepted' AND Joining_Status = 'Not Joined';",
    "16. Rejected Candidates by Stage": """SELECT 
        SUM(CASE WHEN Screening_Status = 'Failed' THEN 1 ELSE 0 END) AS rejected_screening,
        SUM(CASE WHEN HR_Interview_Status = 'Failed' THEN 1 ELSE 0 END) AS rejected_hr,
        SUM(CASE WHEN Technical_Interview_Status = 'Failed' THEN 1 ELSE 0 END) AS rejected_tech,
        SUM(CASE WHEN Managerial_Interview_Status = 'Failed' THEN 1 ELSE 0 END) AS rejected_managerial
    FROM candidates;""",
    "17. Average Salary by Department": "SELECT Department, ROUND(AVG(Expected_Salary), 2) AS avg_expected_salary, ROUND(AVG(CASE WHEN Offered_Salary != '' THEN CAST(Offered_Salary AS FLOAT) END), 2) AS avg_offered_salary FROM candidates GROUP BY Department;",
    "18. Hiring Trend by Month": "SELECT strftime('%Y-%m', Joining_Date) AS join_month, COUNT(*) AS total_joined FROM candidates WHERE Joining_Status = 'Joined' GROUP BY join_month ORDER BY join_month;"
}

print("=== SQL QUERY EXECUTION RESULTS ===")
for title, q in queries.items():
    print(f"\n--- {title} ---")
    cursor.execute(q)
    rows = cursor.fetchall()
    cols = [description[0] for description in cursor.description]
    print(pd.DataFrame(rows, columns=cols).head(5))

conn.close()
