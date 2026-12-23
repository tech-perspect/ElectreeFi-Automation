
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument('--headless=new')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--disable-gpu')

try:
    print('Testing Selenium Manager auto-downloading Chrome...')
    driver = webdriver.Chrome(options=options)
    driver.get('https://example.com')
    print('PAGE TITLE:', driver.title)
    driver.quit()
    print('SUCCESS: Headless Chrome works via Selenium Manager!')
except Exception as e:
    print('Selenium Error:', e)
