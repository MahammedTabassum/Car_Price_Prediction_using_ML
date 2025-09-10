'''import time
import joblib
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# ✅ Setup Selenium WebDriver
options = Options()
options.add_argument("--headless")  # Run in background
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# ✅ Scrape CarDekho Prices
def scrape_cardekho(brand, location):
    search_url = f"https://www.cardekho.com/{location.lower()}-used-cars/{brand.lower()}-cars"
    driver.get(search_url)

    # Wait until price elements load
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "gsc_col-xs-7"))
        )
    except:
        return ["No data found"]

    # Scroll down to load more cars
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)  

    prices = []
    price_elements = driver.find_elements(By.CLASS_NAME, "gsc_col-xs-7")

    for element in price_elements:
        price_text = element.text.strip()
        if "Lakh" in price_text or "Cr" in price_text:
            prices.append(price_text)

    return prices[:5] if prices else ["No data found"]

# ✅ Scrape OLX Prices
def scrape_olx(brand, location):
    search_url = f"https://www.olx.in/{location.lower()}/cars_c84/q-{brand.lower()}"
    driver.get(search_url)

    # Wait until price elements load
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "_99c4f"))
        )
    except:
        return ["No data found"]

    # Scroll down to load more cars
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    prices = []
    price_elements = driver.find_elements(By.CLASS_NAME, "_99c4f")  # Updated class name

    for element in price_elements:
        price_text = element.text.strip()
        prices.append(price_text)

    return prices[:5] if prices else ["No data found"]

# ✅ Example Usage
brand = "Hyundai"
location = "Mumbai"

cardekho_prices = scrape_cardekho(brand, location)
olx_prices = scrape_olx(brand, location)

print("📌 CarDekho Prices:", cardekho_prices)
print("📌 OLX Prices:", olx_prices)

driver.quit()  # Close the browser
'''

import time
import joblib
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# ✅ Setup Selenium WebDriver
options = Options()
options.add_argument("--headless")  # Run in background
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# ✅ Scrape CarDekho Prices
def scrape_cardekho(brand, location):
    search_url = f"https://www.cardekho.com/{location.lower()}-used-cars/{brand.lower()}-cars"
    driver.get(search_url)

    # Wait until price elements load
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "Price"))
        )
    except:
        return ["No data found"]

    # Scroll down to load more cars
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    prices = []
    price_elements = driver.find_elements(By.CLASS_NAME, "Price")

    for element in price_elements:
        price_text = element.text.strip()
        if "₹" in price_text:  # Check if the text contains a price
            prices.append(price_text)

    return prices[:5] if prices else ["No data found"]

# ✅ Example Usage
brand = "Hyundai"
location = "Mumbai"

cardekho_prices = scrape_cardekho(brand, location)

print("📌 CarDekho Prices:", cardekho_prices)

driver.quit()  # Close the browser
