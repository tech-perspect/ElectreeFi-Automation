"""
Authentication & Login Test Suite for ElectreeFi (Playwright).
"""
import pytest
from pages.login_page import LoginPage
from config.clients import get_client_config

CLIENT_KEY = "electreefi"


@pytest.fixture(scope="module")
def electreefi_config():
    return get_client_config(CLIENT_KEY)


@pytest.mark.login
@pytest.mark.p1
@pytest.mark.critical
def test_valid_user_authentication(page, electreefi_config):
    """TC01: Valid User Authentication (Positive) - Verifies login into ElectreeFi portal."""
    login_pg = LoginPage(page)
    login_pg.login(
        login_url=electreefi_config["login_url"],
        username=electreefi_config["username"],
        password=electreefi_config["password"],
        client_name=electreefi_config["name"]
    )


@pytest.mark.login
@pytest.mark.p2
def test_invalid_password_authentication(page, electreefi_config):
    """TC02: Invalid Password Authentication (Negative) - Asserts authentication rejection."""
    login_pg = LoginPage(page)
    login_pg.navigate_to_login(electreefi_config["login_url"])
    login_pg.enter_username(electreefi_config["username"])
    login_pg.enter_password("WrongPassword123!")
    login_pg.click_sign_in()
    alert_msg = login_pg.get_alert_modal_text(timeout=5000)
    login_pg.take_screenshot("invalid_password_alert.png")
    assert alert_msg != "", "Expected alert modal message for invalid credentials, but none appeared."
