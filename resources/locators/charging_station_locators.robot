*** Settings ***
Documentation    Locators for Charging Station Management and Create New form.

*** Variables ***
# Listing Page
${CREATE_NEW_BUTTON}            xpath://a[contains(@href, 'LoadChargingStationForm')]

# Station Form - General Info
${CPO_DROPDOWN}                 id:TenantID
${REGISTER_AS_DROPDOWN}         id:RegisteredAs
${IS_PLANT_CHECKBOX}            id:IsPlantChargingStation
${ELECTRICITY_TYPE_DROPDOWN}    id:ElectricityType
${STATION_NAME_INPUT}           id:ChargingStationName
${STATION_CODE_INPUT}           id:ChargingStationCode
${SITE_CODE_INPUT}              id:SiteCode
${CONTACT_PERSON_INPUT}         id:ChargingStationContactPersonName
${DESIGNATION_INPUT}            id:Designation
${CONTACT_NUMBER_INPUT}         id:ChargingStationMobileNumber
${EMAIL_INPUT}                  id:ChargingStationEmailId
${SHOW_ON_MAP_CHECKBOX}         id:chkDisplayOnMap

# Station Form - Location & Timings
${COUNTRY_DROPDOWN}             id:ChargingStationCountryId
${STATE_DROPDOWN}               id:ChargingStationStateId
${CITY_DROPDOWN}                id:ChargingStationCityId
${LOCATION_TYPE_DROPDOWN}       id:LocationTypeId
${ADDRESS_TEXTAREA}             id:ChargingStationAddress
${ZONE_DROPDOWN}                id:Zone
${POSTAL_CODE_INPUT}            id:PostalCode
${LATITUDE_INPUT}               id:LatValue
${LONGITUDE_INPUT}              id:LongValue
${FIND_LOCATION_BUTTON}         id:findLocationBtn
${OPEN_TIME_INPUT}              id:OpenAt
${CLOSE_TIME_INPUT}             id:CloseAt
${IS_24_7_CHECKBOX}             id:IsTwentyFourSeven
${DESCRIPTION_INPUT}            id:Description
${IS_FORCE_CAPTIVE_CHECKBOX}    id:IsForceCaptive

# Form Actions
${SUBMIT_STATION_BUTTON}        xpath://button[contains(@onclick, 'PostChargingStationsInformation')]
${CANCEL_STATION_BUTTON}        xpath://button[contains(@onclick, 'LoadCancel')]

# Alert & Confirmation Modal
${STATION_ALERT_MODAL}                  xpath://div[contains(@class, 'modal-header') and contains(@class, 'callout')]
${STATION_ALERT_MESSAGE}                xpath://p[contains(@class, 'messagePara')]
${STATION_ALERT_OK_BUTTON}              id:okButton
${STATION_ALERT_NOT_OK_BUTTON}          id:notOkButton
${STATION_CONFIRM_COMMENT_TEXTAREA}     xpath://textarea[contains(@class, 'ConfirmComment')]

# Validation Error Spans
${VALIDATION_ERROR_SPANS}       xpath://span[contains(@class, 'errorMessage')]
${CONTACT_ERROR_SPAN}           xpath://span[contains(@class, 'errorMessage') and contains(., 'Contact')]
${POSTAL_ERROR_SPAN}            xpath://span[contains(@class, 'errorMessage') and contains(., 'Postal')]
${EMAIL_ERROR_SPAN}             xpath://span[contains(@class, 'errorMessage') and contains(., 'Email')]
${ADDRESS_ERROR_SPAN}           xpath://span[contains(@class, 'errorMessage') and contains(., 'characters')]

# Station Listing Grid & Actions
${STATION_GRID_TABLE}           xpath://table[contains(@class, 'k-grid-table')] | xpath://div[contains(@class, 'k-grid')]
${STATION_SEARCH_INPUT}         id:txtSearch
${STATION_FIRST_ROW}            xpath://table//tbody//tr[1]
${STATION_VIEW_LINK}            xpath://a[contains(@class, 'roleMenuCanViewAccess')]
${STATION_EDIT_LINK}            xpath://a[contains(@class, 'roleMenuCanEditAccess')]
${STATION_DEACTIVATE_LINK}      xpath://a[contains(@class, 'roleMenuCanDeactivateAccess')]
${STATION_DELETE_LINK}          xpath://a[contains(@class, 'roleMenuCanDeleteAccess')]
${STATION_MAP_LINK}             xpath://a[contains(text(), 'View on map')]

# Edit Form Tabs
${EDIT_STATION_TAB_CHARGERS}    xpath://a[contains(text(), 'Chargers')]
${EDIT_STATION_TAB_PRICE}       xpath://a[contains(text(), 'Price')]
${EDIT_STATION_TAB_SETTINGS}    xpath://a[contains(text(), 'Station Settings')]
