"""
Authentication & Login Test Suite for Mahindra (Charge_IN) (Playwright).
"""
import pytest
from pages.login_page import LoginPage
from config.clients import get_client_config

CLIENT_KEY = "chargein"


@pytest.fixture(scope="module")
def chargein_config():
    return get_client_config(CLIENT_KEY)


@pytest.mark.login
@pytest.mark.p1
@pytest.mark.critical
def test_valid_user_authentication(page, chargein_config):
    """TC01: Valid User Authentication - Attempts login on Mahindra Charge_IN portal."""
    login_pg = LoginPage(page)
    login_pg.login(
        login_url=chargein_config["login_url"],
        username=chargein_config["username"],
        password=chargein_config["password"],
        client_name=chargein_config["name"]
    )
