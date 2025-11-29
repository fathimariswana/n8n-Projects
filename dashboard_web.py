import json
import datetime
import os

# --- 1. Load Market Data safely ---
market_data = {"average_price": 0, "listing_count": 0, "average_price_per_sqft": 0}
market_file_path = '/media/market.json'

if os.path.exists(market_file_path):
    try:
        with open(market_file_path, 'r', encoding='utf-8') as f:
            market_data_raw = json.load(f)
            stdout_content = market_data_raw[0].get('stdout', '') if market_data_raw else ''
            if stdout_content.strip():
                market_data = json.loads(stdout_content)
    except Exception as e:
        print(f"Error loading market data: {e}")

# --- 2. Load News Data safely ---
articles = []
news_file_path = '/media/news.json'

if os.path.exists(news_file_path):
    try:
        with open(news_file_path, 'r', encoding='utf-8') as f:
            news_data_raw = json.load(f)
            articles = news_data_raw[0].get('articles', []) if news_data_raw else []
    except Exception as e:
        print(f"Error loading news data: {e}")

# --- 3. Extract and Format Metrics ---
todays_date = datetime.date.today().strftime("%d %B %Y")
avg_price = market_data.get("average_price", 0)
total_listings = market_data.get("listing_count", 0)
avg_price_sqft = market_data.get("average_price_per_sqft", 0)

# --- 4. Build HTML for News Tiles (up to 6) ---
news_tiles_html = ""
if not articles:
    news_tiles_html = "<p>No news articles found.</p>"
else:
    for article in articles[:6]:
        title = article.get('title', 'No Title')
        image_url = article.get('urlToImage') or "https://via.placeholder.com/400x250.png?text=No+Image"
        article_url = article.get('url', '#')
        news_tiles_html += f"""
        <a href="{article_url}" class="news-tile" target="_blank" rel="noopener noreferrer">
            <img src="{image_url}" alt="Article Image">
            <div class="tile-content">
                <h3>{title}</h3>
            </div>
        </a>
        """

# --- 5. Full HTML and CSS ---
html_template = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Real Estate Dashboard</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Arial, sans-serif;
            background-color: #f4f6f9;
            margin: 0;
            padding: 20px;
        }}
        .dashboard-container {{ width: 100%; max-width: 1200px; margin: auto; }}
        header {{
            text-align: center; background-color: #ffffff; border-radius: 10px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.08); padding: 20px 30px; margin-bottom: 30px;
        }}
        header h1 {{ margin: 0; font-size: 28px; color: #333; }}
        header p {{ margin: 5px 0 0; font-size: 16px; color: #666; }}
        .metrics-grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 30px; margin-bottom: 30px;
        }}
        .metric-card {{
            background-color: #ffffff; border-radius: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            padding: 20px; text-align: center;
        }}
        .metric-card h2 {{ margin: 0 0 10px; font-size: 16px; font-weight: 500; color: #555; }}
        .metric-card .value {{ font-size: 36px; font-weight: 700; }}
        .price {{ color: #007acc; }}
        .listings {{ color: #e67e22; }}
        .sqft {{ color: #27ae60; }}
        .news-section h2 {{ font-size: 24px; color: #333; margin-bottom: 20px; text-align: center; }}
        .news-grid {{
            display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 30px;
        }}
        .news-tile {{
            background-color: #ffffff; border-radius: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            overflow: hidden; text-decoration: none; color: inherit; display: flex; flex-direction: column;
            transition: transform 0.2s ease-in-out, box-shadow 0.2s ease-in-out;
        }}
        .news-tile:hover {{ transform: translateY(-5px); box-shadow: 0 8px 16px rgba(0,0,0,0.12); }}
        .news-tile img {{ width: 100%; height: 180px; object-fit: cover; }}
        .news-tile .tile-content {{ padding: 15px; flex-grow: 1; }}
        .news-tile h3 {{ margin: 0; font-size: 16px; line-height: 1.4; }}
    </style>
</head>
<body>
    <div class="dashboard-container">
        <header>
            <h1>Real Estate Market Snapshot</h1>
            <p>{todays_date}</p>
        </header>
        <div class="metrics-grid">
            <div class="metric-card">
                <h2>Average Price (AED)</h2>
                <p class="value price">{avg_price:,.0f}</p>
            </div>
            <div class="metric-card">
                <h2>Total Listings</h2>
                <p class="value listings">{total_listings}</p>
            </div>
            <div class="metric-card">
                <h2>Avg. Price / Sqft (AED)</h2>
                <p class="value sqft">{avg_price_sqft:,.0f}</p>
            </div>
        </div>
        <div class="news-section">
            <h2>Latest News</h2>
            <div class="news-grid">
                {news_tiles_html}
            </div>
        </div>
    </div>
</body>
</html>
"""

# --- 6. Write HTML to file safely ---
output_file_path = '/media/dashboard.html'
try:
    with open(output_file_path, 'w', encoding='utf-8') as f:
        f.write(html_template)
    print(f"Dashboard web page '{output_file_path}' created successfully.")
except Exception as e:
    print(f"Error writing dashboard HTML: {e}")
