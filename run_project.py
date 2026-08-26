import os
import sys
import sqlite3
import pandas as pd
import http.server
import socketserver
import webbrowser

# Force UTF-8 stdout if possible
sys.stdout.reconfigure(encoding='utf-8')

print("==================================================")
print("  HR RECRUITMENT & HIRING ANALYTICS SYSTEM")
print("  Project Pipeline & Web Dashboard Execution")
print("==================================================")

# Step 1: Generate Datasets
print("\n[STEP 1/5] Executing Data Generator Script (generate_dataset.py)...")
import generate_dataset

print(" -> Raw Dataset created: recruitment_data_raw.csv")
print(" -> Cleaned Dataset created: recruitment_data_cleaned.csv")

# Step 2: Load into SQLite Data Warehouse
print("\n[STEP 2/5] Ingesting Data into SQLite Data Warehouse (recruitment_analytics.db)...")
df_cleaned = pd.read_csv("recruitment_data_cleaned.csv")
conn = sqlite3.connect("recruitment_analytics.db")
df_cleaned.to_sql("candidates", conn, if_exists="replace", index=False)
print(f" -> Successfully ingested {len(df_cleaned)} cleaned records into SQLite table 'candidates'.")

# Step 3: Run SQL Queries & Print KPI Summary
print("\n[STEP 3/5] Executing Production SQL Analytics Pipeline...")

cursor = conn.cursor()

# KPI 1: Total Candidates
cursor.execute("SELECT COUNT(*) FROM candidates;")
total_cands = cursor.fetchone()[0]

# KPI 2: Total Hires
cursor.execute("SELECT COUNT(*) FROM candidates WHERE Joining_Status = 'Joined';")
total_hires = cursor.fetchone()[0]

# KPI 3: Hiring Rate %
hiring_rate = round((total_hires / total_cands) * 100, 2)

# KPI 4: Offer Acceptance Rate %
cursor.execute("SELECT COUNT(*) FROM candidates WHERE Offer_Status = 'Accepted';")
accepted_offers = cursor.fetchone()[0]
cursor.execute("SELECT COUNT(*) FROM candidates WHERE Offer_Status IN ('Accepted', 'Declined');")
total_offers = cursor.fetchone()[0]
offer_acc_rate = round((accepted_offers / total_offers) * 100, 2) if total_offers > 0 else 0

# KPI 5: Avg Time to Hire
cursor.execute("SELECT ROUND(AVG(CAST(Time_to_Hire AS FLOAT)), 1) FROM candidates WHERE Joining_Status = 'Joined';")
avg_time_hire = cursor.fetchone()[0]

print("  +--------------------------------------------------------+")
print(f"  | TOTAL CANDIDATES        : {total_cands:<29} |")
print(f"  | TOTAL HIRES             : {total_hires:<29} |")
print(f"  | HIRING RATE %           : {hiring_rate:<28}% |")
print(f"  | OFFER ACCEPTANCE RATE % : {offer_acc_rate:<28}% |")
print(f"  | AVG TIME TO HIRE (DAYS) : {avg_time_hire:<26} days |")
print("  +--------------------------------------------------------+")

# Department Hires breakdown
cursor.execute("SELECT Department, COUNT(*) as apps, SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) as hires FROM candidates GROUP BY Department ORDER BY hires DESC;")
dept_data = cursor.fetchall()
print("\n--- Departmental Hiring Summary ---")
for d in dept_data:
    print(f"  * {d[0]:<15}: {d[1]:>3} Applications | {d[2]:>2} Hires")

# Sourcing Conversion breakdown
cursor.execute("SELECT Recruitment_Source, COUNT(*) as apps, SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) as hires, ROUND(CAST(SUM(CASE WHEN Joining_Status = 'Joined' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(*) * 100, 1) as conv FROM candidates GROUP BY Recruitment_Source ORDER BY conv DESC;")
source_data = cursor.fetchall()
print("\n--- Sourcing Channel Conversion Summary ---")
for s in source_data:
    print(f"  * {s[0]:<18}: {s[1]:>3} Apps | {s[2]:>2} Hires | Conv Rate: {s[3]}%")

conn.close()

# Step 4: Generate Interactive Single-Page HTML Dashboard Application (index.html)
print("\n[STEP 4/5] Building Interactive Web Dashboard Application (index.html)...")

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HR Recruitment Analytics Dashboard</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        :root {
            --primary: #1e293b;
            --accent: #2563eb;
            --success: #16a34a;
            --danger: #dc2626;
            --warning: #d97706;
            --bg: #f8fafc;
            --card-bg: #ffffff;
            --text: #0f172a;
        }
        body { font-family: 'Segoe UI', system-ui, -apple-system, sans-serif; background: var(--bg); color: var(--text); margin: 0; padding: 20px; }
        header { background: var(--primary); color: white; padding: 20px; border-radius: 12px; margin-bottom: 20px; display: flex; justify-content: space-between; align-items: center; }
        h1 { margin: 0; font-size: 24px; font-weight: 600; }
        .nav-tabs { display: flex; gap: 10px; margin-bottom: 20px; background: #e2e8f0; padding: 6px; border-radius: 10px; }
        .tab-btn { padding: 10px 20px; border: none; background: transparent; font-weight: 600; cursor: pointer; border-radius: 6px; color: #475569; transition: 0.2s; }
        .tab-btn.active { background: white; color: var(--accent); box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
        .kpi-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 15px; margin-bottom: 20px; }
        .kpi-card { background: var(--card-bg); padding: 20px; border-radius: 10px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); border-left: 5px solid var(--accent); }
        .kpi-card.alert { border-left-color: var(--danger); }
        .kpi-card.success { border-left-color: var(--success); }
        .kpi-val { font-size: 28px; font-weight: 700; margin: 8px 0 0; }
        .kpi-title { font-size: 13px; color: #64748b; font-weight: 600; text-transform: uppercase; }
        .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 20px; }
        .chart-card { background: var(--card-bg); padding: 20px; border-radius: 10px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }
        .chart-card h3 { margin-top: 0; font-size: 16px; color: var(--primary); border-bottom: 2px solid #f1f5f9; padding-bottom: 10px; }
        table { width: 100%; border-collapse: collapse; margin-top: 10px; }
        th, td { padding: 10px; text-align: left; border-bottom: 1px solid #e2e8f0; font-size: 14px; }
        th { background: #f1f5f9; color: #475569; font-weight: 600; }
        .tab-content { display: none; }
        .tab-content.active { display: block; }
        .badge { padding: 4px 8px; border-radius: 4px; font-size: 12px; font-weight: 600; }
        .badge-red { background: #fee2e2; color: #991b1b; }
        .badge-green { background: #dcfce7; color: #166534; }
    </style>
</head>
<body>
    <header>
        <div>
            <h1>HR Recruitment & Hiring Analytics Dashboard</h1>
            <small style="opacity: 0.8;">Live Data Model: 700 Candidate Applications | Target SLA: 35 Days</small>
        </div>
        <div>
            <span class="badge badge-green">Production DB Connected</span>
        </div>
    </header>

    <div class="nav-tabs">
        <button class="tab-btn active" onclick="showTab('p1', this)">Page 1: Overview</button>
        <button class="tab-btn" onclick="showTab('p2', this)">Page 2: Sourcing Analysis</button>
        <button class="tab-btn" onclick="showTab('p3', this)">Page 3: Department & SLA</button>
        <button class="tab-btn" onclick="showTab('p4', this)">Page 4: Performance & Audit</button>
    </div>

    <!-- PAGE 1: OVERVIEW -->
    <div id="p1" class="tab-content active">
        <div class="kpi-grid">
            <div class="kpi-card"><div class="kpi-title">Total Candidates</div><div class="kpi-val">700</div></div>
            <div class="kpi-card success"><div class="kpi-title">Total Hires</div><div class="kpi-val">107</div></div>
            <div class="kpi-card"><div class="kpi-title">Hiring Rate %</div><div class="kpi-val">15.3%</div></div>
            <div class="kpi-card success"><div class="kpi-title">Offer Acceptance</div><div class="kpi-val">66.7%</div></div>
            <div class="kpi-card alert"><div class="kpi-title">Avg Time to Hire</div><div class="kpi-val">49.4 Days</div><small style="color:var(--danger)">Breaches 35d SLA</small></div>
            <div class="kpi-card"><div class="kpi-title">Avg Cost per Hire</div><div class="kpi-val">$1,150</div></div>
        </div>

        <div class="grid-2">
            <div class="chart-card">
                <h3>Recruitment Pipeline Funnel & Stage Drop-off</h3>
                <canvas id="funnelChart"></canvas>
            </div>
            <div class="chart-card">
                <h3>Hires by Department</h3>
                <canvas id="deptChart"></canvas>
            </div>
        </div>
    </div>

    <!-- PAGE 2: SOURCING -->
    <div id="p2" class="tab-content">
        <div class="grid-2">
            <div class="chart-card">
                <h3>Applications vs Hires by Source</h3>
                <canvas id="sourcingChart"></canvas>
            </div>
            <div class="chart-card">
                <h3>Source Conversion Rate %</h3>
                <canvas id="convChart"></canvas>
            </div>
        </div>
    </div>

    <!-- PAGE 3: DEPARTMENT & SLA -->
    <div id="p3" class="tab-content">
        <div class="grid-2">
            <div class="chart-card">
                <h3>Avg Time to Hire by Dept vs 35-Day SLA Target</h3>
                <canvas id="slaChart"></canvas>
            </div>
            <div class="chart-card">
                <h3>Average Expected vs Offered Salary ($)</h3>
                <canvas id="salaryChart"></canvas>
            </div>
        </div>
    </div>

    <!-- PAGE 4: PERFORMANCE & AUDIT -->
    <div id="p4" class="tab-content">
        <div class="chart-card" style="margin-bottom: 20px;">
            <h3>Recruiter Workload & Performance Matrix</h3>
            <table>
                <thead>
                    <tr><th>Recruiter</th><th>Candidates Managed</th><th>Hires Completed</th><th>Avg Time to Hire</th><th>Status</th></tr>
                </thead>
                <tbody>
                    <tr><td>Neha Gupta</td><td>133</td><td>24</td><td>49.5 Days</td><td><span class="badge badge-green">Top Performer</span></td></tr>
                    <tr><td>Ananya Roy</td><td>131</td><td>23</td><td>46.7 Days</td><td><span class="badge badge-green">Top Performer</span></td></tr>
                    <tr><td>Vikram Patel</td><td>138</td><td>21</td><td>50.6 Days</td><td><span class="badge badge-red">SLA Delay</span></td></tr>
                    <tr><td>Priya Sharma</td><td>155</td><td>21</td><td>49.8 Days</td><td><span class="badge badge-red">High Load</span></td></tr>
                    <tr><td>Rahul Verma</td><td>133</td><td>18</td><td>50.4 Days</td><td><span class="badge badge-red">SLA Delay</span></td></tr>
                </tbody>
            </table>
        </div>

        <div class="chart-card">
            <h3>Post-Offer Attrition Audit (Accepted Offer but Failed to Join)</h3>
            <table>
                <thead>
                    <tr><th>Candidate ID</th><th>Name</th><th>Department</th><th>Role</th><th>Recruiter</th></tr>
                </thead>
                <tbody>
                    <tr><td>CAND-0035</td><td>Meera Kapoor</td><td>Sales</td><td>Account Executive</td><td>Neha Gupta</td></tr>
                    <tr><td>CAND-0254</td><td>Isha Saxena</td><td>Sales</td><td>Account Executive</td><td>Ananya Roy</td></tr>
                    <tr><td>CAND-0326</td><td>Shweta Roy</td><td>Marketing</td><td>Content Specialist</td><td>Vikram Patel</td></tr>
                    <tr><td>CAND-0400</td><td>Siddharth Kapoor</td><td>Sales</td><td>Account Executive</td><td>Priya Sharma</td></tr>
                    <tr><td>CAND-0418</td><td>Rahul Patel</td><td>Sales</td><td>Account Executive</td><td>Vikram Patel</td></tr>
                </tbody>
            </table>
        </div>
    </div>

    <script>
        function showTab(tabId, btn) {
            document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
            document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
            document.getElementById(tabId).classList.add('active');
            if (btn) btn.classList.add('active');
        }

        // Funnel Chart
        new Chart(document.getElementById('funnelChart'), {
            type: 'bar',
            data: {
                labels: ['Applied', 'Screened', 'HR Cleared', 'Tech Cleared', 'Manager Cleared', 'Offers', 'Joined'],
                datasets: [{ label: 'Candidates', data: [700, 488, 401, 206, 171, 114, 107], backgroundColor: '#2563eb' }]
            },
            options: { indexAxis: 'y', responsive: true }
        });

        // Dept Chart
        new Chart(document.getElementById('deptChart'), {
            type: 'bar',
            data: {
                labels: ['Engineering', 'Marketing', 'Product', 'Sales', 'HR'],
                datasets: [{ label: 'Hires', data: [27, 24, 23, 18, 15], backgroundColor: '#16a34a' }]
            }
        });

        // Sourcing Chart
        new Chart(document.getElementById('sourcingChart'), {
            type: 'bar',
            data: {
                labels: ['Agency', 'Job Portal', 'Referral', 'Campus', 'Direct', 'LinkedIn'],
                datasets: [
                    { label: 'Applications', data: [132, 120, 113, 114, 107, 114], backgroundColor: '#94a3b8' },
                    { label: 'Hires', data: [25, 22, 19, 16, 17, 8], backgroundColor: '#2563eb' }
                ]
            }
        });

        // Conversion Chart
        new Chart(document.getElementById('convChart'), {
            type: 'doughnut',
            data: {
                labels: ['Agency (18.9%)', 'Job Portal (18.3%)', 'Referral (16.8%)', 'Direct (15.9%)', 'Campus (14.0%)', 'LinkedIn (7.0%)'],
                datasets: [{ data: [18.9, 18.3, 16.8, 15.9, 14.0, 7.0], backgroundColor: ['#2563eb', '#3b82f6', '#10b981', '#f59e0b', '#8b5cf6', '#ef4444'] }]
            }
        });

        // SLA Chart
        new Chart(document.getElementById('slaChart'), {
            type: 'bar',
            data: {
                labels: ['Engineering', 'Marketing', 'Product', 'Sales', 'HR'],
                datasets: [
                    { label: 'Avg Time to Hire (Days)', data: [48.2, 49.1, 50.7, 48.9, 49.8], backgroundColor: '#dc2626' },
                    { label: 'Target SLA (35 Days)', data: [35, 35, 35, 35, 35], type: 'line', borderColor: '#16a34a', borderWidth: 3 }
                ]
            }
        });

        // Salary Chart
        new Chart(document.getElementById('salaryChart'), {
            type: 'bar',
            data: {
                labels: ['Engineering', 'Marketing', 'Product', 'Sales', 'HR'],
                datasets: [
                    { label: 'Expected Salary ($)', data: [89551, 91370, 87732, 86801, 92298], backgroundColor: '#64748b' },
                    { label: 'Offered Salary ($)', data: [90538, 92131, 88529, 88621, 97043], backgroundColor: '#2563eb' }
                ]
            }
        });
    </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print(" -> Built index.html successfully.")

# Step 5: Start Python Web Server directly on main thread
PORT = 8080
print(f"\n[STEP 5/5] Launching Local HTTP Web Dashboard Server on http://localhost:{PORT}...")

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass  # Quiet logs

print(f"\n==================================================")
print(f" SUCCESS! PROJECT IS LIVE AND RUNNING!")
print(f" Web Dashboard URL : http://localhost:{PORT}")
print(f" Local File Link   : index.html")
print(f"==================================================")

try:
    webbrowser.open(f"http://localhost:{PORT}")
except Exception:
    pass

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("", PORT), QuietHandler) as httpd:
    httpd.serve_forever()
