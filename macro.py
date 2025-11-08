import os
import time
import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
from thought_philosophy import decide_stations_forecasted
from odtenv import load_dotenv
load_dotenv()

# === Paths ===
data_dir = os.getenv("DATA_DIRECTORY", "./data")
df = pd.read_csv(os.path.join(data_dir, "merge-csv.com__67eacd10076e0.csv"))
timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
csv_filename = os.path.join(data_directory, f"order_fulfillment_data_{timestamp}.csv")
os.makedirs(data_directory, exist_ok=True)

# === Chrome Setup ===
chrome_options = Options()
chrome_options.add_experimental_option("prefs", {
    "download.default_directory": data_directory,
    "download.prompt_for_download": False,
    "directory_upgrade": True
})
driver = webdriver.Chrome(options=chrome_options)
driver.get("https://gamelytics.net/order-fulfillment-game.html")

# === Login ===
try:
    email_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, "login-email")))
    password_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, "login-password")))
    email_input.send_keys(os.getenv("GAMELYTICS_EMAIL"))
    password_input.send_keys(os.getenv("GAMELYTICS_PASSWORD"))

    login_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-formid="membership-login-form"]'))
    )
    login_button.click()
    print("🔐 Logged in successfully.")
except Exception as e:
    print("❌ Login failed:", e)
    driver.quit()
    exit()

# === Game Loop Setup ===
time.sleep(3)
results = []
backlog = 0
order_history = []

def wait_for_int(xpath):
    while True:
        val = driver.find_element(By.XPATH, xpath).get_attribute("value")
        if val.isdigit():
            return int(val)
        time.sleep(0.2)

# === Simulation Loop ===
for day in range(30):
    try:
        if day == 0:
            stations = 5  # Safe default for Day 1
        else:
            new_orders = wait_for_int('/html/body/div[1]/div[2]/div/div/div/div/div/div/div[5]/div/input[5]')
            stations = decide_stations_forecasted(new_orders, backlog, order_history)

        # Set station count
        station_input = driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/div/div/div/div/div/div/div[5]/div/input[2]')
        station_input.clear()
        station_input.send_keys(str(stations))
        driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/div/div/div/div/div/div/div[5]/div/input[3]').click()

        time.sleep(1)

        # Read values after day runs
        new_orders = wait_for_int('/html/body/div[1]/div[2]/div/div/div/div/div/div/div[5]/div/input[5]')
        row = {
            'Day': driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/div/div/div/div/div/div/div[5]/div/input[4]').get_attribute("value"),
            'Stations': stations,
            'NewOrdersToday': new_orders,
            'TotalOrdersReceived': wait_for_int('/html/body/div[1]/div[2]/div/div/div/div/div/div/div[5]/div/input[6]'),
            'TotalOrdersFulfilled': wait_for_int('/html/body/div[1]/div[2]/div/div/div/div/div/div/div[5]/div/input[7]'),
            'TotalOrdersUnfulfilled': wait_for_int('/html/body/div[1]/div[2]/div/div/div/div/div/div/div[5]/div/input[8]')
        }
        results.append(row)

        # Update history and backlog
        order_history.append(new_orders)
        backlog = row['TotalOrdersUnfulfilled']

        print(f"📦 Day {row['Day']} | Stations: {stations} | New Orders: {new_orders} | Backlog: {backlog}")

    except Exception as e:
        print(f"⚠️ Error on Day {day + 1}:", e)

# === Save Results ===
if results:
    with open(csv_filename, "w", newline='') as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)
    print(f"✅ Data saved to: {csv_filename}")
else:
    print("❌ No data collected.")

driver.quit()
