"""Charge_IN iOS More Menu suites (Legal Documents, Contact Us, FAQ's, Complaint) - 12 tests."""
import pytest

from tests.ios.conftest import make_param, execute_ios_handler
from utils.ios_explore_tests import HANDLERS_LEGAL, HANDLERS_CONTACT, HANDLERS_FAQ, HANDLERS_COMPLAINT

pytestmark = [pytest.mark.ios, pytest.mark.regression]

LEGAL_CASES = [
    make_param("IOS-LD-01", "Legal Documents", "Verify Legal Documents lists Privacy, Refund, Terms and About Us entries"),
    make_param("IOS-LD-02", "Legal Documents", "Verify Privacy Policy opens with loaded document content and Back returns"),
    make_param("IOS-LD-03", "Legal Documents", "Verify Refund And Cancellation Policy opens with content and Back returns"),
    make_param("IOS-LD-04", "Legal Documents", "Verify Terms And Conditions opens with content and Back returns"),
    make_param("IOS-LD-05", "Legal Documents", "Verify About Us opens with content and Back returns to More"),
]

CONTACT_CASES = [
    make_param("IOS-CU-01", "Contact Us", "Verify Contact Us displays logo, Send an email and Call us links"),
    make_param("IOS-CU-02", "Contact Us", "Verify Contact Us shows Kandivali Mumbai address and Back returns to More"),
]

FAQ_CASES = [
    make_param("IOS-FAQ-01", "FAQ's", "Verify FAQ's screen displays header, Introduction and Charge_iN questions"),
    make_param("IOS-FAQ-02", "FAQ's", "Verify tapping FAQ question toggles accordion item and Back returns"),
]

COMPLAINT_CASES = [
    make_param("IOS-CG-01", "Complaint or Grievance", "Verify Complaint screen shows Open, Closed tabs and Create a Ticket"),
    make_param("IOS-CG-02", "Complaint or Grievance", "Verify switching Open and Closed complaint tabs works cleanly"),
    make_param("IOS-CG-03", "Complaint or Grievance", "Verify Create a Ticket opens form and Back returns without submitting"),
]


@pytest.mark.parametrize("tid", LEGAL_CASES)
def test_ios_legal_documents(tid, wda_session, request):
    """Charge_IN iOS Legal Documents check."""
    execute_ios_handler(tid, HANDLERS_LEGAL, wda_session, request)


@pytest.mark.parametrize("tid", CONTACT_CASES)
def test_ios_contact_us(tid, wda_session, request):
    """Charge_IN iOS Contact Us check."""
    execute_ios_handler(tid, HANDLERS_CONTACT, wda_session, request)


@pytest.mark.parametrize("tid", FAQ_CASES)
def test_ios_faqs(tid, wda_session, request):
    """Charge_IN iOS FAQ's check."""
    execute_ios_handler(tid, HANDLERS_FAQ, wda_session, request)


@pytest.mark.parametrize("tid", COMPLAINT_CASES)
def test_ios_complaints(tid, wda_session, request):
    """Charge_IN iOS Complaint or Grievance check."""
    execute_ios_handler(tid, HANDLERS_COMPLAINT, wda_session, request)
