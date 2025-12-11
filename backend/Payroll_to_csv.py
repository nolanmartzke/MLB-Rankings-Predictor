from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
import os

# --- Setup ---
options = Options()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

url = "https://www.spotrac.com/mlb/rankings/player/_/year/2025/sort/cash_total"
print(f"🚀 Opening {url}")
driver.get(url)
time.sleep(4)  # Give time for JS to render list items

# --- Scrape ---
rows = driver.find_elements(By.CSS_SELECTOR, "li.list-group-item")
print(f"Found {len(rows)} player rows")

data = []
for row in rows:
    try:
        player = row.find_element(By.CSS_SELECTOR, "div.link a").text.strip()
        team_pos = row.find_element(By.TAG_NAME, "small").text.strip()
        salary = row.find_element(By.CSS_SELECTOR, "span.medium").text.strip()
        salary_val = float(salary.replace("$", "").replace(",", ""))

        parts = team_pos.split(",", 1)
        team = parts[0].strip()
        pos = parts[1].strip() if len(parts) > 1 else "UNK"

        data.append({"Player": player, "Team": team, "Pos": pos, "Salary": salary_val})
    except Exception:
        continue

driver.quit()

# --- Save ---
salary_df = pd.DataFrame(data)

# Build safe relative path (../data/player_salaries_2025.csv)
base_dir = os.path.dirname(__file__)
output_path = os.path.join(base_dir, "..", "data", "player_salaries_2025.csv")
os.makedirs(os.path.dirname(output_path), exist_ok=True)

salary_df.to_csv(output_path, index=False)
print(f"✅ Saved {len(salary_df)} players → {output_path}")

