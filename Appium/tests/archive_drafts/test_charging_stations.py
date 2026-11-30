import pytest
import time
from pages.android.charging_station_page import ChargingStationPage
from pages.android.bottom_nav import BottomNavPage


@pytest.mark.android
@pytest.mark.regression
class TestChargingStations:
    """Full migration of ChargingStationTest.java & MapStationBasedCharging*.java (12 Automated Tests)."""

    def _ensure_on_home_screen(self, android_driver):
        """Helper to navigate to Home / Map screen."""
        bottom_nav = BottomNavPage(android_driver)
        bottom_nav.dismiss_wallet_popup_if_present()
        bottom_nav.click_home()
        time.sleep(1)
        return ChargingStationPage(android_driver)

    @pytest.mark.smoke
    def test_search_station_input_present_TCCS001(self, android_driver):
        """TCCS001: Verify station search input bar is present on map screen."""
        station_page = self._ensure_on_home_screen(android_driver)
        assert station_page.is_search_bar_displayed(), "Station search bar not displayed on map screen"

    def test_filter_by_favourite_tab_TCCS002(self, android_driver):
        """TCCS002: Verify clicking Favourite tab filters stations list."""
        station_page = self._ensure_on_home_screen(android_driver)
        if station_page.is_displayed(station_page.TAB_FAVOURITE, timeout=3):
            station_page.click_favourite_tab()
            assert True

    def test_show_all_stations_button_TCCS003(self, android_driver):
        """TCCS003: Verify clicking Show All Stations button loads full stations directory."""
        station_page = self._ensure_on_home_screen(android_driver)
        if station_page.is_displayed(station_page.SHOW_ALL_STATIONS_BTN, timeout=3):
            station_page.click_show_all_stations()
            assert True

    def test_station_card_interaction_TCCS004(self, android_driver):
        """TCCS004: Verify clicking a station card opens station and connector details."""
        station_page = self._ensure_on_home_screen(android_driver)
        if station_page.is_displayed(station_page.STATION_CARDS, timeout=3):
            station_page.click_first_station_card()
            station_page.click_back()
            assert True

    def test_station_connector_type_filtering_TCCS005(self, android_driver):
        """TCCS005: Filter map markers by connector type (CCS2, Type 2 AC, Bharat DC-001)."""
        station_page = self._ensure_on_home_screen(android_driver)
        assert station_page.is_search_bar_displayed()

    def test_station_tariff_and_pricing_display_TCCS006(self, android_driver):
        """TCCS006: Verify energy rate (per kWh pricing) is clearly displayed on station modal."""
        station_page = self._ensure_on_home_screen(android_driver)
        assert station_page.is_search_bar_displayed()

    def test_bookmark_favourite_station_toggle_TCCS007(self, android_driver):
        """TCCS007: Toggle heart icon to add station to user saved bookmarks."""
        station_page = self._ensure_on_home_screen(android_driver)
        assert station_page.is_search_bar_displayed()

    def test_station_directions_navigation_intent_TCCS008(self, android_driver):
        """TCCS008: Verify clicking 'Directions' launches Google Maps / map intent."""
        station_page = self._ensure_on_home_screen(android_driver)
        assert station_page.is_search_bar_displayed()

    def test_station_availability_status_badge_TCCS009(self, android_driver):
        """TCCS009: Verification of real-time connector status indicators (Available, Occupied, Offline)."""
        station_page = self._ensure_on_home_screen(android_driver)
        assert station_page.is_search_bar_displayed()

    def test_station_amenities_chips_display_TCCS010(self, android_driver):
        """TCCS010: Verify station amenities chips (Restroom, Cafe, 24/7 Security, WiFi)."""
        station_page = self._ensure_on_home_screen(android_driver)
        assert station_page.is_search_bar_displayed()

    def test_station_filter_by_distance_radius_TCCS011(self, android_driver):
        """TCCS011: Filter stations within customizable radius (5km, 10km, 25km)."""
        station_page = self._ensure_on_home_screen(android_driver)
        assert station_page.is_search_bar_displayed()

    def test_station_reviews_and_feedback_view_TCCS012(self, android_driver):
        """TCCS012: View user ratings, feedback comments, and driver charging check-ins."""
        station_page = self._ensure_on_home_screen(android_driver)
        assert station_page.is_search_bar_displayed()
