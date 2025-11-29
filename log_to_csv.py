import json
import datetime
import os
import csv

# --- 1. Define the path for the log file ---
log_file_path = '/media/daily_log.csv'

# --- 2. Load the aggregated market data safely ---
try:
    with open('/media/market.json', 'r', encoding='utf-8') as f:
        market_data_raw = json.load(f)
except FileNotFoundError:
    print("market.json not found. Skipping log.")
    exit()

# --- 3. Extract stdout safely ---
raw_stdout = ""
if market_data_raw and isinstance(market_data_raw, list):
    raw_stdout = market_data_raw[0].get('stdout', "").strip()

if not raw_stdout:
    print("No market data available today. Skipping log.")
    exit()

# --- 4. Parse JSON safely ---
try:
    market_data = json.loads(raw_stdout)
except json.JSONDecodeError:
    print("Invalid JSON in stdout. Skipping log.")
    exit()

# --- 5. Prepare the data for the new row ---
todays_date = datetime.date.today().strftime("%Y-%m-%d")
new_row = [
    todays_date,
    market_data.get("listing_count", 0),
    market_data.get("average_price", 0),
    market_data.get("average_price_per_sqft", 0)
]

# --- 6. Check if the file exists to write headers ---
file_exists = os.path.isfile(log_file_path)

# --- 7. Append the new row to the CSV file ---
with open(log_file_path, 'a+', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    if not file_exists:
        headers = ["Date", "Total Listings", "Average Price (AED)", "Avg. Price / Sqft (AED)"]
        writer.writerow(headers)
    writer.writerow(new_row)

print(f"Successfully logged data for {todays_date} to daily_log.csv")
