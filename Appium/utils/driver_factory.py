import logging
import time
from appium import webdriver
from config import config
from config.caps import get_android_options, get_ios_options

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

class DriverFactory:
    @staticmethod
    def create_driver(platform: str = "android", app_package=None, app_activity=None, app_path=None):
        """Creates and returns an Appium WebDriver instance for Android or iOS."""
        platform = platform.lower()
        server_url = config.APPIUM_SERVER_URL

        logger.info(f"Connecting to Appium server at {server_url} for platform: {platform.upper()}")

        if platform == "android":
            options = get_android_options(app_package, app_activity, app_path)
            driver = webdriver.Remote(command_executor=server_url, options=options)

            # Ensure the target application is explicitly brought to the foreground
            pkg = app_package or config.ANDROID_APP_PACKAGE
            if pkg:
                try:
                    logger.info(f"Activating app in foreground: {pkg}")
                    driver.activate_app(pkg)
                    time.sleep(2)
                except Exception as e:
                    logger.warning(f"Could not activate app: {e}")
                    
        elif platform == "ios":
            options = get_ios_options()
            driver = webdriver.Remote(command_executor=server_url, options=options)
        else:
            raise ValueError(f"Unsupported platform: {platform}. Choose 'android' or 'ios'.")

        driver.implicitly_wait(config.DEFAULT_IMPLICIT_WAIT)
        logger.info(f"Driver initialized successfully for {platform.upper()} (Session ID: {driver.session_id})")
        return driver
