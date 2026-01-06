import time
import re
import requests
import urllib.parse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# --- CONFIG ---
TARGET_URL = "https://www.holland2stay.com/residences?page=1&city%5Bfilter%5D=Leiden%2C6293&no_of_rooms%5Bfilter%5D=1%2C105"

# Multi-user WhatsApp (add as many friends as you want)
friends = [
    {"phone": "38640751121", "apikey": "8059591"},   # Patrik (example)
    # {"phone": "387XXXXXXX", "apikey": "YOUR_FRIEND_APIKEY"},
    # ...
]

def send_whatsapp(msg, phone, apikey):
    encoded_msg = urllib.parse.quote_plus(msg)
    url = f"https://api.callmebot.com/whatsapp.php?phone={phone}&text={encoded_msg}&apikey={apikey}"
    try:
        response = requests.get(url, timeout=10)
        print(f"WhatsApp sent to {phone}: {response.text}")
    except Exception as e:
        print(f"Failed to send WhatsApp to {phone}: {e}")

def alert_all_friends(msg):
    for f in friends:
        send_whatsapp(msg, f["phone"], f["apikey"])

def pretty_filters(url):
    """Only return city and no_of_rooms as user-friendly lines."""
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

chrome_options = Options()
# chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--window-size=1920,1080")
chrome_options.add_argument("--no-sandbox")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=chrome_options
)

try:
    driver.get(TARGET_URL)
    wait = WebDriverWait(driver, 15)
    # Get residence count at the top
    elem = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".sorting_select .count")))
    count = int(elem.text.strip())
    print(f"Residences found: {count}")

    # Get filter info for "Availability"
    availability_counts = {}
    filter_labels = ["Available to book", "Available in lottery", "Occupied"]
    for label in filter_labels:
        label_elem = driver.find_elements(By.XPATH, f'//label[contains(.,"{label}")]')
        if label_elem:
            text = label_elem[0].text
            match = re.search(rf"{label}\s*\((\d+)\)", text)
            num = int(match.group(1)) if match else 0
            availability_counts[label] = num
        else:
            availability_counts[label] = 0

    # Clean filter lines for WhatsApp
    filter_lines = pretty_filters(TARGET_URL)

    # Build the WhatsApp message
    msg_lines = [
        f"TEST: *{count}* residences, filters:"
    ] + filter_lines + [f"{label}: {availability_counts[label]}" for label in filter_labels]

    msg = "\n".join(msg_lines)

    alert_all_friends(msg)
    print(msg)

finally:
    driver.quit()
