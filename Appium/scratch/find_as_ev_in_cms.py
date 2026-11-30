import json
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument("--headless=new")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--ignore-certificate-errors")

driver = webdriver.Chrome(options=options)
try:
    print("Navigating to CMS login...")
    driver.get("https://web-chargein.m-devsecops.com/Account/Login")
    time.sleep(3)

    driver.find_element(By.ID, "LoginId").send_keys("AmitSheoran")
    driver.find_element(By.ID, "password-field").send_keys("AmitSheoran@123")
    
    # Click Sign In via JS
    btn = driver.find_element(By.XPATH, "//input[@type='button' and @value='Sign In']")
    driver.execute_script("arguments[0].click();", btn)
    print("Submitted login form...")
    time.sleep(6)

    print("Current URL:", driver.current_url)

    # Navigate to Charging Station List
    driver.get("https://web-chargein.m-devsecops.com/ChargingStationManagement/ChargingStation/ChargingStationsInformation")
    time.sleep(5)

    # Search for AS EV in Kendo Grid
    print("Filtering grid dataSource for 'AS EV'...")
    driver.execute_script("""
        var grid = $('#ChargingStationKendoGrid').data('kendoGrid') || $('.k-grid').data('kendoGrid');
        if (grid) {
            grid.dataSource.filter({ field: 'ChargingStationName', operator: 'contains', value: 'AS EV' });
        }
    """)
    time.sleep(4)
    filtered = driver.execute_script("""
        var grid = $('#ChargingStationKendoGrid').data('kendoGrid') || $('.k-grid').data('kendoGrid');
        return grid ? grid.dataSource.view() : [];
    """)
    print("Filtered view count:", len(filtered) if isinstance(filtered, list) else filtered)
    if filtered:
        print(json.dumps(filtered, indent=2))
        station_id = filtered[0].get("ChargingStationId") or filtered[0].get("ChargingStationID") or filtered[0].get("Id")
        print("Station ID:", station_id)
        if station_id:
            driver.get(f"https://web-chargein.m-devsecops.com/ChargingStationManagement/ChargingStation/LoadChargingStationEditForm?chargingStationID={station_id}")
            time.sleep(5)
            # Switch to chargers tab
            chargers = driver.execute_script("""
                var cgrid = $('#ChargingStationChargersInformationGrid').data('kendoGrid');
                return cgrid ? cgrid.dataSource.data() : [];
            """)
            print("Chargers in Station:", json.dumps(chargers, indent=2))
finally:
    driver.quit()
