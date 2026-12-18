"""Charge_IN iOS Tabs & Map suites (History, Wallet, Scan QR, Homepage Map & Tools) - 14 tests."""
import pytest

from tests.ios.conftest import make_param, execute_ios_handler
from utils.ios_explore_tests import HANDLERS_HISTORY, HANDLERS_WALLET, HANDLERS_QR, HANDLERS_HOME

pytestmark = [pytest.mark.ios, pytest.mark.regression]

HISTORY_CASES = [
    make_param("IOS-HIS-01", "History", "Verify Charging History displays Ongoing, Cancelled and Completed tabs"),
    make_param("IOS-HIS-02", "History", "Verify switching across Ongoing, Cancelled and Completed History tabs"),
    make_param("IOS-HIS-03", "History", "Verify History Refresh button reloads Ongoing tab cleanly"),
]

WALLET_CASES = [
    make_param("IOS-WAL-01", "Wallet", "Verify Wallet tab displays header, rupee balance, Razorpay badge and Add Money"),
    make_param("IOS-WAL-02", "Wallet", "Verify Wallet info icon responds cleanly without crash"),
    make_param("IOS-WAL-03", "Wallet", "Verify Wallet displays Transaction history, Grievance policy and Help and support"),
    make_param("IOS-WAL-04", "Wallet", "Verify Add Money opens top-up screen and Back returns cleanly"),
]

QR_CASES = [
    make_param("IOS-QR-01", "Scan QR", "Verify Scan QR displays header, instruction text, gallery and flash controls"),
]

HOME_CASES = [
    make_param("IOS-HM-01", "Homepage - Map & Tools", "Verify Legend popup displays pin colors and CrossWhite closes it"),
    make_param("IOS-HM-02", "Homepage - Map & Tools", "Verify Favourites icon opens Favourite stations screen and returns"),
    make_param("IOS-HM-03", "Homepage - Map & Tools", "Verify Route Planner icon opens Saved Route flow and returns"),
    make_param("IOS-HM-04", "Homepage - Map & Tools", "Verify Refresh and My Location buttons respond cleanly on Home map"),
    make_param("IOS-HM-05", "Homepage - Map & Tools", "Verify nonexistent search query handles empty results without crash"),
    make_param("IOS-HM-06", "Homepage - Map & Tools", "Verify Charging Stations list renders all 4 sort chips and Show All"),
]


@pytest.mark.parametrize("tid", HISTORY_CASES)
def test_ios_history(tid, wda_session, request):
    """Charge_IN iOS History check."""
    execute_ios_handler(tid, HANDLERS_HISTORY, wda_session, request)


@pytest.mark.parametrize("tid", WALLET_CASES)
def test_ios_wallet(tid, wda_session, request):
    """Charge_IN iOS Wallet check."""
    execute_ios_handler(tid, HANDLERS_WALLET, wda_session, request)


@pytest.mark.parametrize("tid", QR_CASES)
def test_ios_scan_qr(tid, wda_session, request):
    """Charge_IN iOS Scan QR check."""
    execute_ios_handler(tid, HANDLERS_QR, wda_session, request)


@pytest.mark.parametrize("tid", HOME_CASES)
def test_ios_home_map_tools(tid, wda_session, request):
    """Charge_IN iOS Homepage Map & Tools check."""
    execute_ios_handler(tid, HANDLERS_HOME, wda_session, request)
