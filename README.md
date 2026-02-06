# IT-Helpdesk-Analytics-Project

<img width="759" height="516" alt="Screenshot 2026-02-06 at 1 42 59 AM" src="https://github.com/user-attachments/assets/df01fb25-ca1f-4659-96e5-f593c0fbb9f8" />

<img width="588" height="83" alt="Screenshot 2026-02-06 at 1 43 24 AM" src="https://github.com/user-attachments/assets/b9d0ec88-3f9a-45f2-a3c0-b1d9a9015934" />

## 📊 Project Overview
This project aligns IT infrastructure with organizational goals by analyzing 10,000+ helpdesk records. I performed automated data cleansing and built a reporting dashboard to improve MIS efficiency and track hardware inventory performance.

## 🛠️ Tech Stack
* **Language:** Python (Pandas)
* **Tools:** Microsoft Excel (PivotTables, PivotCharts), VS Code
* **Methodology:** Data Cleansing, Master Data Management, SLA Reporting

## 🧹 Data Cleansing (Python)
I used a Python script to programmatically clean the raw dataset:
* **Slicing:** Filtered 100k+ rows to a manageable 2025 dataset.
* **Standardization:** Fixed date formatting errors and standardized category names.
* **Handling Nulls:** Identified missing `Asset_ID` fields and filled `resolution_time_hours` gaps to ensure reporting accuracy.

## 📈 Key Insights & MIS Alignment
* **Prioritization:** Data confirms "Urgent" tickets are resolved 70% faster than "Low" priority ones, meeting department triage goals.
* **Platform Efficiency:** Identified that the `api_client` platform has the highest resolution burden, leading to a recommendation for new documentation.
* **Data Dictionary:** Built a comprehensive schema to support organizational data standards.

## 📂 Repository Structure
raw data: synthetic_it_support_tickets.csv from https://www.kaggle.com/datasets/ahsanneural/synthetic-it-support-tickets 
python script: `clean_data.py` (Pandas cleansing script)
final dashboard: `Cleaned_Tickets_2025.xlsx`
