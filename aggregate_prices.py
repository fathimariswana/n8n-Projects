import json

# Path to your file
file_path = "/media/listings.json"  # inside Docker; on Windows it's C:\Users\Hp\n8n-ffmpeg-setup\media\listings.json

# Read JSON file
with open(file_path, "r", encoding="utf-8") as f:
    data = json.load(f)

# If your file has a wrapper like [{"fileContent": "..."}], extract the real JSON inside
if isinstance(data, list) and "fileContent" in data[0]:
    data = json.loads(data[0]["fileContent"])

# Now your data is a dictionary; adjust key according to your actual structure
hits = data.get("results", [])  # your sample uses "results" not "hits"

prices = []
price_per_sqft = []

for prop in hits:
    price = prop.get("price")
    size = prop.get("area", {}).get("built_up")  # in sqft
    if price:
        prices.append(price)
        if size and size > 0:
            price_per_sqft.append(price / size)

avg_price = sum(prices)/len(prices) if prices else 0
avg_ppsqft = sum(price_per_sqft)/len(price_per_sqft) if price_per_sqft else 0
listing_count = len(hits)

# Output aggregated data as JSON
output = {
    "average_price": round(avg_price, 2),
    "average_price_per_sqft": round(avg_ppsqft, 2),
    "listing_count": listing_count
}

print(json.dumps(output))




# import sys, json
# import pandas as pd

# data = json.load(sys.stdin)

# df = pd.DataFrame(data)
# avg_price = df['price'].mean()
# avg_price_per_sqft = (df['price'] / df['area']).mean()

# output = {
#     "average_price": round(avg_price, 2),
#     "average_price_per_sqft": round(avg_price_per_sqft, 2),
#     "total_listings": len(df)
# }

# print(json.dumps(output))
