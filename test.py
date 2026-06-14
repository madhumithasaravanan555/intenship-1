from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
url = "https://coinmarketcap.com/"
driver.get(url)
time.sleep(5)

data = []
rows = driver.find_elements(By.CSS_SELECTOR, "table.cmc-table tbody tr")

for row in rows[:10]:
    cols = row.find_elements(By.TAG_NAME, "td")
    if len(cols) < 10:
        continue

    rank_text = cols[1].text.strip()
    if not rank_text.isdigit():
        continue
    rank = rank_text

    name_col = cols[2]
    name = name_col.find_element(By.TAG_NAME, "p").text.replace('\n', ' ').strip()
    symbol = name_col.find_element(By.CSS_SELECTOR, "p.coin-item-symbol").text.strip()

    price = cols[3].text.replace('\n', ' ').strip()
    change_1h = cols[4].text.replace('\n', ' ').strip()
    change_24h = cols[5].text.replace('\n', ' ').strip()
    change_7d = cols[6].text.replace('\n', ' ').strip()
    market_cap = cols[7].text.replace('\n', ' ').strip()
    volume_24h = cols[8].text.replace('\n', ' ').strip()
    circulating_supply = cols[9].text.replace('\n', ' ').strip()

    data.append([
        rank, name, symbol, price, change_1h, change_24h,
        change_7d, market_cap, volume_24h, circulating_supply
    ])

driver.quit()

columns = ["Rank", "Name", "Symbol", "Price", "1h %", "24h %", "7d %", "Market Cap", "Volume(24h)", "Circulating Supply"]
df = pd.DataFrame(data, columns=columns)
df.to_csv("crypto_data.csv", index=False, encoding="utf-8")
print("Data saved to crypto_data.csv")
print(df.head())