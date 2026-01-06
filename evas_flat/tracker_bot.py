import time
import random
import re
import requests
import urllib.parse
import traceback
from datetime import datetime, timedelta
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# ---- CONFIG ----
TARGET_URL = "https://www.holland2stay.com/residences?page=1&city%5Bfilter%5D=Leiden%2C6293&no_of_rooms%5Bfilter%5D=1%2C105"
HEARTBEAT_INTERVAL_MIN = 30   # Heartbeat interval (minutes)

"""
---- USER ROLES SYSTEM: How Notifications Work ----

This script uses a modular, roles-based notification system for WhatsApp alerts.
Each user is defined in the 'users' list, with a phone number, API key, and a list of roles.
Roles control what types of messages each user receives.

Available Roles (you can add more as needed):

- "owner":      The main bot owner(s). Gets ALL types of alerts, including:
                    - New residence drops
                    - Errors (e.g. if the bot crashes or fails to scrape)
                    - Heartbeat/status ("still running") messages
                    - Startup notifications
- "user":       Regular notification users. Gets only:
                    - New residence drops
                    - Startup notification (when the bot launches or restarts)
- "errors":     (Optional, advanced) If you want to send error alerts to others besides the owner, 
                assign this role to users. (Not used in the default script.)

How to Assign Roles:
- You can give any user multiple roles by listing them, e.g. ["owner", "user"]
- If you want to add someone who should only get drop/startup alerts, use ["user"]
- To send a specific alert type, call alert_users(message, "role_name")
    - Example: alert_users(msg, "user") sends to all users with "user" role

Adding/Removing People:
- Just add or remove dict entries in the 'users' list at the top of the script.
- To make someone an owner (gets ALL alerts): add "owner" to their roles.
- To test: Make your own number both "owner" and "user" to receive every alert.

Roles are **flexible**—you can define more types (e.g. "heartbeat", "admin") 
and send messages only to those users by calling alert_users(msg, "role_name").

-----------------------------------------------
"""

users = [
    {"phone": "38640751121", "apikey": "8059591", "roles": ["owner", "user"]},      # Patrik
    #{"phone": "38670558107", "apikey": "6374202", "roles": ["user"]},       # Example friend
    # {"phone": "387YYYYYYY", "apikey": "FRIEND2_APIKEY", "roles": ["user"]},       # Another friend
    # {"phone": "387ZZZZZZZ", "apikey": "FRIEND3_APIKEY", "roles": ["errors"]},     # Only error alerts
]

filter_labels = ["Available to book", "Available in lottery", "Occupied"]

# ---- NOTIFICATION LOGIC ----
def send_whatsapp(msg, phone, apikey):
    encoded_msg = urllib.parse.quote_plus(msg)
    url = f"https://api.callmebot.com/whatsapp.php?phone={phone}&text={encoded_msg}&apikey={apikey}"
    try:
        response = requests.get(url, timeout=10)
        print(f"WhatsApp sent to {phone}: {response.text}")
        return True
    except Exception as e:
        print(f"Failed to send WhatsApp to {phone}: {e}")
        return False

def alert_users(msg, role):
    for u in users:
        if role in u["roles"]:
            send_whatsapp(msg, u["phone"], u["apikey"])

def alert_startup(msg):
    alert_users(msg, "user")   # everyone with 'user' role
def alert_drop(msg):
    alert_users(msg, "user")
def alert_error(msg):
    alert_users(msg, "owner")  # only owners (can add more roles)
    # Example: alert_users(msg, "errors") for an "errors" only role
def alert_heartbeat(msg):
    alert_users(msg, "owner")

def pretty_filters(url):
    parsed = urllib.parse.urlparse(url)
    params = urllib.parse.parse_qs(parsed.query)
    out = []
    if 'city[filter]' in params:
        city_raw = params['city[filter]'][0]
        city = city_raw.split(',')[0]
        out.append(f"- city: {city}")
    if 'no_of_rooms[filter]' in params:
        rooms_raw = params['no_of_rooms[filter]'][0]
        rooms = rooms_raw.split(',')[0]
        out.append(f"- no_of_rooms: {rooms}")
    return out

def get_availability_counts(driver):
    availability_counts = {}
    for label in filter_labels:
        label_elem = driver.find_elements(By.XPATH, f'//label[contains(.,"{label}")]')
        if label_elem:
            text = label_elem[0].text
            match = re.search(rf"{label}\s*\((\d+)\)", text)
            num = int(match.group(1)) if match else 0
            availability_counts[label] = num
        else:
            availability_counts[label] = 0
    return availability_counts

def build_status_message(count, url, driver, prefix=None):
    filter_lines = pretty_filters(url)
    availability_counts = get_availability_counts(driver)
    msg_lines = []
    if prefix:
        msg_lines.append(prefix)
    msg_lines.append(f"*{count}* residences, filters:")
    msg_lines += filter_lines
    msg_lines += [f"{label}: {availability_counts[label]}" for label in filter_labels]
    msg_lines.append(f"\n🔗 {url}")
    return "\n".join(msg_lines)

# ---- MONITORING BOT ----
chrome_options = Options()
# chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--window-size=1920,1080")
chrome_options.add_argument("--no-sandbox")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

def get_residence_count(driver):
    wait = WebDriverWait(driver, 15)
    elem = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".sorting_select .count")))
    return int(elem.text.strip())

def monitor_loop():
    print("🔔 Watching residence count for new drops (WhatsApp alerts enabled, modular roles)...")
    driver.get(TARGET_URL)
    last_count = get_residence_count(driver)
    print(f"Starting at {last_count} residences.")
    last_heartbeat = datetime.now()
    last_error_alert = datetime.now() - timedelta(minutes=HEARTBEAT_INTERVAL_MIN)

    # --- SEND STARTUP ALERT TO ALL USERS ---
    try:
        startup_msg = build_status_message(
            last_count, TARGET_URL, driver,
            prefix=f"🤖 Bot is now running!\n{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        )
        alert_startup(startup_msg)
    except Exception as e:
        print("Failed to send startup WhatsApp:", e)

    while True:
        driver.refresh()
        time.sleep(random.uniform(1.0, 2.8))
        now = datetime.now()

        # HEARTBEAT
        if (now - last_heartbeat).total_seconds() > HEARTBEAT_INTERVAL_MIN * 60:
            heartbeat_msg = build_status_message(
                last_count, TARGET_URL, driver,
                prefix=f"[Bot Heartbeat] Still running!\n{now.strftime('%Y-%m-%d %H:%M:%S')}"
            )
            print(f"[{now.strftime('%Y-%m-%d %H:%M:%S')}] Heartbeat sent.")
            alert_heartbeat(heartbeat_msg)
            last_heartbeat = now

        try:
            count = get_residence_count(driver)
            if count > last_count:
                print(f"\n🏠 NEW DROP! {last_count} ➡ {count}")
                msg = build_status_message(
                    count, TARGET_URL, driver,
                    prefix=f"*🏠 NEW DROP!* Residence count increased!"
                )
                alert_drop(msg)
                last_count = count
            elif count < last_count:
                print(f"Residences decreased: {last_count} ➡ {count}")
                last_count = count
        except Exception as e:
            print(f"[{now.strftime('%Y-%m-%d %H:%M:%S')}] ERROR: {e}")
            tb = traceback.format_exc()
            if (now - last_error_alert).total_seconds() > HEARTBEAT_INTERVAL_MIN * 60:
                error_msg = (
                    f"⚠️ [ALERT] Holland2Stay bot encountered an error at {now.strftime('%Y-%m-%d %H:%M:%S')}:\n"
                    f"{str(e)}\n\n"
                    f"Script will retry. Check logs.\n\n"
                    f"Traceback:\n{tb[:800]}...\n"
                    f"\n🔗 {TARGET_URL}"
                )
                alert_error(error_msg)
                last_error_alert = now
            time.sleep(10)

try:
    monitor_loop()
except KeyboardInterrupt:
    print("Stopped by user.")
finally:
    driver.quit()
