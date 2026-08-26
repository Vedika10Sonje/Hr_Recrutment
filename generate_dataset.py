import csv
import random
from datetime import datetime, timedelta

# Seed for reproducibility
random.seed(42)

first_names = ["Aarav", "Ananya", "Rohan", "Priya", "Vikram", "Neha", "Rahul", "Sneha", "Aditya", "Pooja",
               "Siddharth", "Kavya", "Amit", "Riya", "Karan", "Divya", "Varun", "Isha", "Manish", "Tanvi",
               "Rajesh", "Simran", "Deepak", "Meera", "Suresh", "Nisha", "Alok", "Shweta", "Gaurav", "Anjali"]
last_names = ["Sharma", "Verma", "Gupta", "Patel", "Roy", "Singh", "Kumar", "Joshi", "Mehta", "Nair",
              "Rao", "Shah", "Reddy", "Chopra", "Das", "Bhat", "Deshmukh", "Kapoor", "Malhotra", "Saxena"]

departments_clean = ["Engineering", "Sales", "Marketing", "Product", "HR"]
departments_raw_variants = {
    "Engineering": ["Engineering", "Engineering", "Engineering", "Engg", "ENGINEERING"],
    "Sales": ["Sales", "Sales", "SALES"],
    "Marketing": ["Marketing", "Marketing", "Mktg"],
    "Product": ["Product", "Product"],
    "HR": ["HR", "HR", "Human Resources"]
}

roles_by_dept = {
    "Engineering": ["Software Engineer", "Senior Software Engineer", "DevOps Engineer", "QA Engineer", "Data Engineer"],
    "Sales": ["Account Executive", "Sales Manager", "Business Development Rep"],
    "Marketing": ["Content Specialist", "Digital Marketer", "Growth Manager"],
    "Product": ["Product Manager", "UX Designer"],
    "HR": ["HR Generalist", "Technical Recruiter"]
}

sources = ["LinkedIn", "Job Portal", "Employee Referral", "Campus Drive", "Direct", "Agency"]
recruiters = ["Priya Sharma", "Rahul Verma", "Ananya Roy", "Vikram Patel", "Neha Gupta"]
locations = ["Mumbai", "Bengaluru", "Hyderabad", "Delhi NCR", "Remote"]
educations = ["B.Tech / B.E.", "M.Tech", "B.Sc / BCA", "MBA", "BBA"]

start_date = datetime(2025, 1, 1)

records_raw = []
records_cleaned = []

num_records = 700

for i in range(1, num_records + 1):
    cand_id = f"CAND-{i:04d}"
    name = f"{random.choice(first_names)} {random.choice(last_names)}"
    age = random.randint(21, 45)
    gender = random.choice(["Male", "Female", "Prefer not to say"])
    
    dept_clean = random.choice(departments_clean)
    role = random.choice(roles_by_dept[dept_clean])
    exp = random.randint(0, 15)
    edu = random.choice(educations)
    source = random.choice(sources)
    recruiter = random.choice(recruiters)
    loc = random.choice(locations)
    
    # Dates
    app_days_offset = random.randint(0, 500)
    app_date_obj = start_date + timedelta(days=app_days_offset)
    app_date_str = app_date_obj.strftime("%Y-%m-%d")
    
    # Workflow Logic
    screening = random.choices(["Passed", "Failed"], weights=[0.7, 0.3])[0]
    hr_status = "N/A"
    tech_status = "N/A"
    mgr_status = "N/A"
    final_status = "Rejected"
    offer_status = "N/A"
    joining_status = "N/A"
    
    offer_date_str = ""
    joining_date_str = ""
    time_to_hire = ""
    
    # Expected & Offered Salary
    base_sal = 40000 + (exp * 6000) + random.randint(-5000, 10000)
    exp_salary = round(base_sal, -3)
    offered_salary = ""
    
    # Sourcing cost
    cost_per_hire = random.choice([200, 300, 500, 1200, 2500, 3500]) if source in ["Agency", "Job Portal"] else random.choice([0, 100, 200, 500])

    if screening == "Passed":
        hr_status = random.choices(["Passed", "Failed"], weights=[0.8, 0.2])[0]
        if hr_status == "Passed":
            tech_status = random.choices(["Passed", "Failed"], weights=[0.55, 0.45])[0]
            if tech_status == "Passed":
                mgr_status = random.choices(["Passed", "Failed"], weights=[0.85, 0.15])[0]
                if mgr_status == "Passed":
                    final_status = "Selected"
                    offer_status = random.choices(["Accepted", "Declined"], weights=[0.72, 0.28])[0]
                    
                    offered_salary = round(exp_salary * random.uniform(0.95, 1.10), -3)
                    offer_days = random.randint(18, 35)
                    offer_date_obj = app_date_obj + timedelta(days=offer_days)
                    offer_date_str = offer_date_obj.strftime("%Y-%m-%d")
                    
                    if offer_status == "Accepted":
                        joining_status = random.choices(["Joined", "Not Joined"], weights=[0.90, 0.10])[0]
                        if joining_status == "Joined":
                            join_days = random.randint(15, 30)
                            join_date_obj = offer_date_obj + timedelta(days=join_days)
                            joining_date_str = join_date_obj.strftime("%Y-%m-%d")
                            time_to_hire = (join_date_obj - app_date_obj).days

    # Raw Record with potential quality issues
    dept_raw = random.choice(departments_raw_variants[dept_clean])
    age_raw = "" if random.random() < 0.02 else str(age)
    recruiter_raw = "" if random.random() < 0.015 else recruiter
    exp_sal_raw = exp_salary
    offered_sal_raw = offered_salary

    # Introduce invalid salary outlier occasionally
    if random.random() < 0.008 and final_status == "Selected":
        offered_sal_raw = -5000 if random.random() < 0.5 else 9999999

    # Inconsistent date format occasionally for raw
    app_date_raw = app_date_str
    if random.random() < 0.03:
        app_date_raw = app_date_obj.strftime("%d/%m/%Y")

    rec_raw = {
        "Candidate_ID": cand_id,
        "Application_Date": app_date_raw,
        "Candidate_Name": name,
        "Age": age_raw,
        "Gender": gender,
        "Department": dept_raw,
        "Job_Role": role,
        "Experience_Years": exp,
        "Education": edu,
        "Recruitment_Source": source,
        "Application_Status": "Submitted",
        "Screening_Status": screening,
        "HR_Interview_Status": hr_status,
        "Technical_Interview_Status": tech_status,
        "Managerial_Interview_Status": mgr_status,
        "Final_Status": final_status,
        "Offer_Status": offer_status,
        "Joining_Status": joining_status,
        "Offer_Date": offer_date_str,
        "Joining_Date": joining_date_str,
        "Recruiter": recruiter_raw,
        "Location": loc,
        "Expected_Salary": exp_sal_raw,
        "Offered_Salary": offered_sal_raw,
        "Time_to_Hire": time_to_hire,
        "Cost_per_Hire": cost_per_hire
    }
    records_raw.append(rec_raw)

    # Cleaned Record
    rec_clean = {
        "Candidate_ID": cand_id,
        "Application_Date": app_date_str,
        "Candidate_Name": name,
        "Age": age if age_raw != "" else 28,  # Imputed median
        "Gender": gender,
        "Department": dept_clean,  # Standardized
        "Job_Role": role,
        "Experience_Years": exp,
        "Education": edu,
        "Recruitment_Source": source,
        "Application_Status": "Submitted",
        "Screening_Status": screening,
        "HR_Interview_Status": hr_status,
        "Technical_Interview_Status": tech_status,
        "Managerial_Interview_Status": mgr_status,
        "Final_Status": final_status,
        "Offer_Status": offer_status,
        "Joining_Status": joining_status,
        "Offer_Date": offer_date_str,
        "Joining_Date": joining_date_str,
        "Recruiter": recruiter if recruiter_raw != "" else "Unassigned",
        "Location": loc,
        "Expected_Salary": exp_salary,
        "Offered_Salary": offered_salary if (isinstance(offered_sal_raw, (int, float)) and 0 < offered_sal_raw < 500000) else (offered_salary if offered_salary != "" else ""),
        "Time_to_Hire": time_to_hire,
        "Cost_per_Hire": cost_per_hire
    }
    records_cleaned.append(rec_clean)

# Add 8 Duplicate Records to raw
for d in range(8):
    records_raw.append(records_raw[d].copy())

fieldnames = list(records_raw[0].keys())

# Save RAW CSV
with open("c:/Users/vedik/OneDrive/Desktop/BA Projects/recruitment_data_raw.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(records_raw)

# Save CLEANED CSV
with open("c:/Users/vedik/OneDrive/Desktop/BA Projects/recruitment_data_cleaned.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(records_cleaned)

print(f"Generated {len(records_raw)} raw records and {len(records_cleaned)} cleaned records successfully.")
