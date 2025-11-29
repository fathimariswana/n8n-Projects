import sys
import json
from datetime import datetime, timezone

# Load market.json
try:
    with open("/media/market.json", "r", encoding="utf-8") as f:
        input_data = json.load(f)
except FileNotFoundError:
    print(json.dumps({"status": "error", "message": "market.json not found"}))
    sys.exit(0)

# Extract stdout safely
raw_stdout = input_data[0].get("stdout", "").strip() if input_data else ""
if not raw_stdout:
    print(json.dumps({"status": "error", "message": "No stdout found in market.json"}))
    sys.exit(0)

# Parse JSON safely
try:
    market_data = json.loads(raw_stdout)
except json.JSONDecodeError:
    print(json.dumps({"status": "error", "message": "Invalid JSON in stdout", "raw": raw_stdout}))
    sys.exit(0)

# Prepare dashboard
dashboard_data = {
    "date": datetime.now(timezone.utc).isoformat(),
    "market_summary": market_data,
    "top_news": []  # You can populate from news.json if needed
}

# Print JSON for n8n
print(json.dumps(dashboard_data, indent=2))
