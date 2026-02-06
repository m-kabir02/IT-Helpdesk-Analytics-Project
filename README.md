# IT-Helpdesk-Analytics-Project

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
* `/raw_data`: synthetic_it_support_tickets.csv from https://www.kaggle.com/datasets/ahsanneural/synthetic-it-support-tickets 
* `/scripts`: `clean_data.py` (Pandas cleansing script)
* `/reports`: `Cleaned_Tickets_2025.xlsx` (Final Dashboard & SOP)
