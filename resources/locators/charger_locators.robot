*** Settings ***
Documentation    Locators for Station Edit Form Tabs, Charger Creation Modal, Station Settings, and Load Management.

*** Variables ***
# Station Edit Tabs (in /ChargingStationManagement/ChargingStation/LoadChargingStationEditForm)
${EDIT_TAB_STATION}                 xpath://a[contains(@href, '#tab_1') or text()='Charging Station']
${EDIT_TAB_CHARGERS}                id:chargertab
${EDIT_TAB_CONNECTORS}              xpath://a[contains(@href, '#tab_3') or contains(text(), 'Connector')]
${EDIT_TAB_PRICE}                   xpath://a[contains(@href, '#tab_4') or text()='Price']
${EDIT_TAB_STATION_SETTINGS}        xpath://a[contains(@href, '#tab_7') or contains(text(), 'Station Setting')]
${EDIT_TAB_LOAD_MANAGEMENT}         xpath://a[contains(@href, '#tab_11') or contains(text(), 'Load Management')]
${EDIT_TAB_UPLOAD_PHOTOS}           xpath://a[contains(@href, '#tab_5') or contains(text(), 'Upload Photos')]
${EDIT_TAB_STAFF_DETAILS}           xpath://a[contains(@href, '#tab_26') or contains(text(), 'Staff Details')]
${EDIT_TAB_CAPTIVE_PERMISSIONS}     xpath://a[contains(@href, '#tab_8') or contains(text(), 'Captive Permissions')]
${EDIT_TAB_SITE_LAYOUT}             xpath://a[contains(@href, '#tab_10') or contains(text(), 'Site Layout')]
${EDIT_TAB_ADDITIONAL_DETAILS}      xpath://a[contains(@href, '#tab_14') or contains(text(), 'Additional Details')]
${EDIT_TAB_AUDIT_HISTORY}           xpath://a[contains(@href, '#tab_15') or contains(text(), 'Audit History')]

# Chargers Grid & Actions
${CHARGERS_CREATE_NEW_BUTTON}       xpath://a[contains(@onclick, 'LoadCreateChargerPopUp')]
${CHARGERS_GRID_CONTAINER}          id:ChargingStationChargersInformationGrid
${CHARGERS_GRID_TABLE}              xpath://div[@id='ChargingStationChargersInformationGrid']//table
${CHARGERS_ACTIVE_COUNT}            id:Active_record
${CHARGERS_DEACTIVE_COUNT}          id:deactive_record

# Charger Modal Navigation Tabs
${CHARGER_MODAL_CONTAINER}          id:ChargerPopUpViewForm
${CHARGER_TAB_DETAILS}              id:details-tab
${CHARGER_TAB_BOOKING}              id:booking-tab
${CHARGER_TAB_AUTH}                 id:auth-tab
${CHARGER_TAB_OCPP}                 id:ocpp-tab
${CHARGER_TAB_WARRANTY}             id:warranty-tab

# Tab 1: Charger Details
${CHARGER_CODE_INPUT}               id:ChargerCode
${CHARGER_DUE_SERVICE_DATE}         id:DueServiceDate
${CHARGER_MANUFACTURER_DROPDOWN}    id:ManufacturerId
${CHARGER_COMM_CHANNEL_DROPDOWN}    id:CommunicationChannel
${CHARGER_MODEL_DROPDOWN}           id:ChargingStationModelId
${CHARGER_BOOKING_REF_INPUT}        id:BookingReferenceNumber
${CHARGER_SERIAL_NUMBER_INPUT}      id:SerialNumber
${CHARGER_SIM_ID_INPUT}             id:SIMId
${CHARGER_BOOKING_FEE_INPUT}        xpath://div[@id='details']//input[@name='BookingFee']
${CHARGER_IS_CAPTIVE_SWITCH}        id:IsCaptive
${CHARGER_ALLOW_ADV_BOOKING_SWITCH}  id:CanBooked
${CHARGER_END_DATE_INPUT}           id:ExpiryDate
${CHARGER_CONVENIENCE_FEE_INPUT}    xpath://div[@id='details']//input[@name='TransactionFee']
${CHARGER_MIN_CONSUMPTION_INPUT}    xpath://div[@id='details']//input[@name='MinConsumptionForTransactionFee']
${CHARGER_ENABLE_SAP_SWITCH}        id:EnableSAPPosting
${CHARGER_UNIQUE_ID_WBS_INPUT}      id:WBS
${CHARGER_AUTH_BYPASS_SWITCH}       id:AuthenticationBypass

# Tab 2: Booking Configuration
${CHARGER_MAX_BOOKING_TIME_INPUT}   id:MaximumBookingTime
${CHARGER_RESERVED_TIME_INPUT}      id:BookingTime
${CHARGER_FREE_TIME_INPUT}          id:FreeTime
${CHARGER_STOP_CHARGING_SOC_SWITCH}  id:SessionDurationBySoC
${CHARGER_SOC_GAIN_INPUT}           id:SOCGain
${CHARGER_MAX_SOC_INPUT}            id:MaxSoC
${CHARGER_AUTO_START_SWITCH}        id:EnableAutoStart
${CHARGER_SUBSCRIPTION_TYPE_DROPDOWN}  id:SubscriptionType
${CHARGER_START_ON_POWER_LOSS_SWITCH}  id:AutoStartSessionOnPowerLoss
${CHARGER_RESERVATION_TYPE_DROPDOWN}   id:ReservationType

# Tab 3: Authorization Setting
${CHARGER_FIXED_OTP_SWITCH}         id:RFID_EnableFixedOTP
${CHARGER_CPO_STAFF_DROPDOWN}       id:RFID_UserId
${CHARGER_OTP_INPUT}                id:RFID_RFID_QrCode
${CHARGER_OTP_EXPIRE_INPUT}         id:RFID_Expire
${CHARGER_AVAILABLE_OFFLINE_SWITCH}  id:RFID_AvailableOffline
${CHARGER_IS_ACTIVE_SWITCH}         id:RFID_IsActive

# Tab 4: OCPP Setting
${CHARGER_OCPP_VERSION_DROPDOWN}    id:OCPPVersion
${CHARGER_OCPP_URL_INPUT}           id:OCPPUrl
${CHARGER_OCPP_RESERVATION_SWITCH}  id:CanReserve

# Tab 5: Charger Warranty
${CHARGER_WARRANTY_CONTAINER}       id:warrantyConatiner
${CHARGER_WARRANTY_START_DATE}      id:WarrantyStartDate
${CHARGER_WARRANTY_DURATION_MONTHS}  id:Duration
${CHARGER_WARRANTY_END_DATE}        id:WarrantyEndDate

# Charger Form Submit Button
${CHARGER_SUBMIT_BUTTON}            xpath://button[contains(@onclick, 'PostInsertUpdateChargerDetails')]

# Connectors Tab Locators (tab_3)
${CONNECTOR_FORM}                   id:CreateConnectorChargingStationForm
${CONNECTOR_CONTAINER}              id:ChargingPointsViewForm
${CONNECTOR_ADD_ROW_BUTTON}         id:addrowCharger
${CONNECTOR_VIEW_ADD_LINK}          xpath://a[contains(@onclick, 'AddChargingPoint')]
${CONNECTOR_ROW0_FORMAT}            id:z0__ConnectorFormatId
${CONNECTOR_ROW0_TYPE}              id:z0__ConnectorTypeId
${CONNECTOR_ROW0_POWER_TYPE}        id:z0__PowerTypeId
${CONNECTOR_ROW0_AMPERAGE}          id:z0__Amperage
${CONNECTOR_ROW0_CAPACITY}          id:z0__VoltageId
${CONNECTOR_ROW0_MATING_CYCLE}      id:z0__MatingCycle
${CONNECTOR_SUBMIT_BUTTON}          xpath://form[@id='CreateConnectorChargingStationForm']//button[contains(@onclick, 'ChargerConnectorTypeInformation')]

# Price Tab Locators (tab_4)
${PRICE_TAB_CONTAINER}              id:SetPriceViewForm
${PRICE_TREE_VIEW_CONTAINER}        xpath://div[contains(@class,'ChargingPriceTreeViewContainer')]
${PRICE_FORM_CONTAINER}             xpath://div[contains(@class,'ChargingPriceFormContainer')]
${PRICE_NEW_RECORD_BUTTON}          xpath://a[contains(@onclick, 'LoadPriceDetailsForSelectedMonth')]
${PRICE_CATEGORY_DROPDOWN}          xpath://select[@name='PriceHeader.PriceCategoryID']
${PRICE_TYPE_DROPDOWN}              xpath://select[@name='PriceHeader.PriceTypeID']
${PRICE_APPLICABLE_FROM_INPUT}      id:PriceHeader_ApplicableFrom
${PRICE_APPLICABLE_TILL_INPUT}      id:PriceHeader_ApplicableTill
${PRICE_RATE_PER_KWH_INPUT}         id:PriceHeader_PriceDetail_0__PriceX
${PRICE_DRAFT_SUBMIT_BUTTON}        id:btnDraftPrice

# Other Onboarding Step Locators
${PHOTOS_CONTAINER}                 xpath://div[@id='tab_5']//div[contains(@class,'ChargingStationImagesContainer')]
${STAFF_GRID}                       id:StaffDetail
${CAPTIVE_ROLE_DROPDOWN}            id:userList
${SITE_LAYOUT_FORM}                 id:InsertUpdateCSImageFrom
${ADDITIONAL_METER_INPUT}           id:txtMeterSerialNumber
${AUDIT_HISTORY_GRID}               id:AuditLogMasterKendoGrid

# Station Settings Tab Locators (tab_7)
${STATION_SETTINGS_FORM}            id:SubmitStationSettingsForm
${SETTINGS_ENABLE_QUICK_CHARGE}     id:EnableQuickCharge
${SETTINGS_ENABLE_QR_CODE}          id:EnableQRCode
${SETTINGS_ENABLE_AUTH_BYPASS}      id:EnableAuthenticationBypass
${SETTINGS_ENABLE_REV_SHARING}      id:EnableRevenueSharing
${SETTINGS_BOOKING_LEVEL}           id:BookingLevel
${SETTINGS_IS_AMENITY}              id:IsAmenity
${SETTINGS_IS_SERVICE}              id:IsService
${SETTINGS_INC_TAX}                 id:IncTax
${SETTINGS_ENABLE_ONLINE_PAYMENT}   id:EnableOnlinePayment
${SETTINGS_ENABLE_CASH_PAYMENT}     id:EnableCashPayment
${SETTINGS_QR_SCAN_TIME_INPUT}      id:CSQRCodeScanTime
${SETTINGS_SUBMIT_BUTTON}           xpath://form[@id='SubmitStationSettingsForm']//button[contains(@onclick, 'SubmitStationSettings')]

# Load Management Tab Locators (tab_11)
${LOAD_MGMT_FORM}                   id:SubmitStationLoadSettingsForm
${LOAD_MGMT_IS_ENABLE}              id:IsEnable
${LOAD_MGMT_AMPERAGE}               id:Amperage
${LOAD_MGMT_MAX_CURRENT}            id:MaxCurrent
${LOAD_MGMT_SUBMIT_BUTTON}          xpath://form[@id='SubmitStationLoadSettingsForm']//button[contains(@onclick, 'SubmitStationSettings')]
