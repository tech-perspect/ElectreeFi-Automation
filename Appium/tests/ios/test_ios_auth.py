"""Charge_IN iOS Auth suites (Login & Sign Up UI validation) - 10 non-destructive tests."""
import pytest

from tests.ios.conftest import make_param, execute_ios_handler
from utils.ios_auth_account_tests import HANDLERS_AUTH, HANDLERS_SIGNUP

pytestmark = [pytest.mark.ios, pytest.mark.regression]

LOGIN_CASES = [
    make_param("IOS-LOG-01", "Login", "Verify Login screen logo, +91 prefix, mobile input, Login button and Sign Up link"),
    make_param("IOS-LOG-02", "Login", "Verify blank mobile number submit on Login stays on Login screen"),
    make_param("IOS-LOG-03", "Login", "Verify short (<10 digit) mobile number is rejected on Login screen"),
    make_param("IOS-LOG-04", "Login", "Verify valid registered mobile opens PIN Verification screen cleanly"),
    make_param("IOS-LOG-05", "Login", "Verify wrong PIN attempt is rejected cleanly without logging in"),
]

SIGNUP_CASES = [
    make_param("IOS-SGN-01", "Sign Up", "Verify Sign Up link opens Registration screen with mobile field and submit button"),
    make_param("IOS-SGN-02", "Sign Up", "Verify Sign Up header title and Back arrow returns cleanly to Login"),
    make_param("IOS-SGN-03", "Sign Up", "Verify Sign Up screen renders Terms and Privacy agreement text"),
    make_param("IOS-SGN-04", "Sign Up", "Verify blank mobile submit on Sign Up is rejected without OTP"),
    make_param("IOS-SGN-05", "Sign Up", "Verify short (<10 digit) mobile number on Sign Up is rejected cleanly"),
]


@pytest.mark.parametrize("tid", LOGIN_CASES)
def test_ios_login(tid, wda_session, request):
    """Charge_IN iOS Login check."""
    execute_ios_handler(tid, HANDLERS_AUTH, wda_session, request)


@pytest.mark.parametrize("tid", SIGNUP_CASES)
def test_ios_signup_ui(tid, wda_session, request):
    """Charge_IN iOS Sign Up UI validation check."""
    execute_ios_handler(tid, HANDLERS_SIGNUP, wda_session, request)
