"""
iOS Basic Sanity (Charge_IN) as pytest tests, for the Device Agent / Cockpit.

Wraps the 18 read-only checks in utils/ios_sanity_tests.py, which talk to
WebDriverAgent directly (started on the phone by go-ios, no Mac / Xcode needed).
Run with:  pytest tests/ios --platform ios
"""
import pytest

from utils.ios_sanity_tests import HANDLERS
from tests.ios.conftest import execute_ios_handler

pytestmark = [pytest.mark.ios, pytest.mark.sanity]


@pytest.mark.parametrize("tid", sorted(HANDLERS))
def test_ios_sanity(tid, wda_session, request):
    """Each IOS-NN read-only sanity check (docstring of the handler = scenario)."""
    execute_ios_handler(tid, HANDLERS, wda_session, request)
