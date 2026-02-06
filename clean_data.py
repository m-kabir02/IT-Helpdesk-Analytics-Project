import pandas as pd  # This loads the "Pandas" tool you installed

print("Step 1: Loading the massive file... please wait.")

# REPLACE 'your_file_name.csv' with the actual name of your big file!
# we use nrows=10000 to just take the first 10,000 rows so it doesn't crash your PC
df = pd.read_csv('synthetic_it_support_tickets.csv', nrows=10000) 

print("Step 1: Successfully loaded data. Starting the cleaning process...")

# 2. Fix the Date (Using 'created_at' from your screenshot)
print("Formatting dates...")
df['created_at'] = pd.to_datetime(df['created_at'], errors='coerce')

# 3. Handle Missing Data (Data Cleansing)
# This hits the NYCEDC requirement for "Data Cleansing using SQL/Excel"
print("Cleaning missing values...")
# If resolution time is empty, we fill it with 0 for our math later
df['resolution_time_hours'] = df['resolution_time_hours'].fillna(0)

# 4. Filter for only 2025 (Making the data 'Bite-Sized')
print("Filtering for 2025 tickets...")
df_2025 = df[df['created_at'].dt.year == 2025]

# 5. Save the final "MIS Report"
output_name = 'Cleaned_Tickets_2025.csv'
df_2025.to_csv(output_name, index=False)

print("-" * 30)
print(f"SUCCESS! Created a report with {len(df_2025)} tickets.")
print(f"File saved as: {output_name}")