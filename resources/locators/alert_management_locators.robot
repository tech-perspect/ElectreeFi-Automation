*** Settings ***
Documentation       Locators for Module 2: Alert Management (Alert Configuration and My Alerts).

*** Variables ***
# ==========================================
# 1. Sidebar Navigation Locators
# ==========================================
${ALERT_MGMT_SUPER_PARENT_ID}          SuperParent_408
${ALERT_MGMT_SUBMENU_ID}               analyticsSubmenu_408
${ALERT_CONFIG_PARENT_ID}              Parent_410
${MY_ALERTS_PARENT_ID}                 Parent_411

${ALERT_MGMT_SIDEBAR_MENU}             id:SuperParent_408
${ALERT_MGMT_SIDEBAR_SUBMENU}          id:analyticsSubmenu_408
${ALERT_CONFIG_SIDEBAR_ITEM}           id:Parent_410
${MY_ALERTS_SIDEBAR_ITEM}              id:Parent_411

# ==========================================
# 2. Alert Configuration Page Locators
# ==========================================
${ALERT_CONFIG_HEADER_TITLE}           xpath://h3[contains(@class,'box-title') and contains(.,'Alert Configuration')]
${ALERT_CONFIG_CREATE_BUTTON}          xpath://h3[contains(@class,'box-title')]//a[contains(@onclick,'CreateNewAlert(0)') or contains(.,'Create')]

# Status Summary Widgets / Cards
${ALERT_CONFIG_ACTIVE_CARD}            xpath://div[contains(@class,'activeBox') or (contains(@class,'small-box') and contains(.,'Active Alerts'))]
${ALERT_CONFIG_INACTIVE_CARD}          xpath://div[contains(@class,'deactiveBox') or (contains(@class,'small-box') and contains(.,'Inactive Alerts'))]
${ALERT_CONFIG_DELETED_CARD}           xpath://div[contains(@class,'errorBox') or (contains(@class,'small-box') and contains(.,'Deleted Alerts'))]
${ALERT_CONFIG_ACTIVE_COUNT}           id:Active_record
${ALERT_CONFIG_DELETED_COUNT}          id:Close_record

# Master Alert Kendo Grid Locators
${ALERT_CONFIG_GRID}                   id:MasterAlert
${ALERT_CONFIG_GRID_TABLE}             xpath://div[@id='MasterAlert']//table[@class='k-selectable']
${ALERT_CONFIG_GRID_HEADER}            xpath://div[@id='MasterAlert']//div[@class='k-grid-header']
${ALERT_CONFIG_GRID_ROWS}              xpath://div[@id='MasterAlert']//table[@class='k-selectable']//tbody/tr
${ALERT_CONFIG_PAGER}                  xpath://div[@id='MasterAlert']//div[contains(@class,'k-grid-pager')]
${ALERT_CONFIG_EXCEL_EXPORT}           xpath://div[@id='MasterAlert']//a[contains(@class,'k-grid-excel')]
${ALERT_CONFIG_PDF_EXPORT}             xpath://div[@id='MasterAlert']//a[contains(@class,'k-grid-pdf')]

# Master Alert Row Actions & Column Filters
${ALERT_CONFIG_FIRST_ROW_EDIT}         xpath://div[@id='MasterAlert']//table[@class='k-selectable']//tbody/tr[1]//a[contains(text(),'Edit')]
${ALERT_CONFIG_FIRST_ROW_DEACT}        xpath://div[@id='MasterAlert']//table[@class='k-selectable']//tbody/tr[1]//a[contains(text(),'Deactivate')]
${ALERT_CONFIG_FIRST_ROW_DELETE}       xpath://div[@id='MasterAlert']//table[@class='k-selectable']//tbody/tr[1]//a[contains(text(),'Delete')]
${ALERT_CONFIG_CATEGORY_FILTER_BTN}    xpath://div[@id='MasterAlert']//th[contains(.,'Category')]//a[contains(@class,'k-grid-filter')]
${ALERT_CONFIG_PRIORITY_FILTER_BTN}    xpath://div[@id='MasterAlert']//th[contains(.,'Priority')]//a[contains(@class,'k-grid-filter')]
${ALERT_CONFIG_CPO_FILTER_BTN}         xpath://div[@id='MasterAlert']//th[contains(.,'CPO')]//a[contains(@class,'k-grid-filter')]
${ALERT_CONFIG_ID_FILTER_BTN}          xpath://div[@id='MasterAlert']//th[contains(.,'Alert Id')]//a[contains(@class,'k-grid-filter')]

# ==========================================
# 3. Create / Edit Alert Configuration Form Locators
# ==========================================
${ALERT_FORM_TITLE}                    xpath://h3[contains(.,'Alert Configuration') or contains(.,'Create Alert')]
${ALERT_SCOPE_CPO_RADIO}               xpath://input[@name='scope' and @value='1']
${ALERT_SCOPE_STATION_RADIO}           xpath://input[@name='scope' and @value='2']
${ALERT_SCOPE_MODEL_RADIO}             xpath://input[@name='scope' and @value='3']
${ALERT_SCOPE_CHARGER_RADIO}           xpath://input[@name='scope' and @value='4']
${ALERT_CATEGORY_DROPDOWN}             id:AlertCategoryId
${ALERT_DURATION_INPUT}                id:DurationInMin
${ALERT_CPO_DROPDOWN}                  id:CPOId
${ALERT_STATES_SELECT}                 id:ddlstates
${ALERT_MANUFACTURER_SELECT}           id:ddlmanufacturer
${ALERT_MODEL_SELECT}                  id:ddlmodel
${ALERT_CHARGERS_SELECT}               id:ddlchargers
${ALERT_INTERNAL_USER_CHECK}           id:chk_internal
${ALERT_EXTERNAL_USER_CHECK}           id:chk_external
${ALERT_MANUAL_USER_CHECK}             id:chk_manual
${ALERT_REPETITION_NO_EXPIRY}          xpath://input[@name='alertrepetition' and @value='1']
${ALERT_REPETITION_EXPIRY}             xpath://input[@name='alertrepetition' and @value='2']
${ALERT_EXPIRY_DATE_INPUT}             id:ExpiryDate
${ALERT_TYPE_INFORMATIVE}              xpath://input[@name='alertType' and @value='1']
${ALERT_TYPE_ACTIONABLE}               xpath://input[@name='alertType' and @value='2']
${ALERT_RESOLUTION_DAYS_INPUT}         id:ResolutionDays
${ALERT_PRIORITY_DROPDOWN}             id:Priority
${ALERT_ENABLE_ESCALATION_CHECK}       id:enableEscalation
${ALERT_ESCALATION_L1_CHECK}           id:EnableEscalation_L1
${ALERT_ESCALATION_L1_DAYS}            id:days_L1
${ALERT_SUBMIT_BUTTON}                 xpath://button[contains(@onclick,'SubmitAlertDetails')]
${ALERT_CANCEL_BUTTON}                 xpath://button[contains(@onclick,'LoadCancel')]

# ==========================================
# 4. My Alerts (Sent Alerts) Page Locators
# ==========================================
${MY_ALERTS_HEADER_TITLE}              xpath://h3[contains(@class,'box-title') and contains(.,'My Alerts')]
${MY_ALERTS_ACTIVE_CARD}               xpath://a[contains(@onclick,'LoadGridByFilter(1')]//div[contains(@class,'activeBox')]
${MY_ALERTS_RESOLVED_CARD}             xpath://a[contains(@onclick,'LoadGridByFilter(6')]//div[contains(@class,'deactiveBox')]
${MY_ALERTS_CLOSED_CARD}               xpath://a[contains(@onclick,'LoadGridByFilter(8')]//div[contains(@class,'errorBox')]
${MY_ALERTS_ACTIVE_COUNT}              id:Active_record
${MY_ALERTS_RESOLVED_COUNT}            id:deactive_record
${MY_ALERTS_CLOSED_COUNT}              id:Close_record

# Sent Alert Kendo Grid Locators
${MY_ALERTS_GRID}                      id:SentAlert
${MY_ALERTS_GRID_TABLE}                xpath://div[@id='SentAlert']//table[@class='k-selectable']
${MY_ALERTS_GRID_HEADER}               xpath://div[@id='SentAlert']//div[@class='k-grid-header']
${MY_ALERTS_GRID_ROWS}                 xpath://div[@id='SentAlert']//table[@class='k-selectable']//tbody/tr
${MY_ALERTS_PAGER}                     xpath://div[@id='SentAlert']//div[contains(@class,'k-grid-pager')]

# Column Filters & Search Controls
${MY_ALERTS_ID_FILTER_BTN}             xpath://div[@id='SentAlert']//th[contains(.,'Id')]//a[contains(@class,'k-grid-filter')]
${MY_ALERTS_CATEGORY_FILTER_BTN}       xpath://div[@id='SentAlert']//th[contains(.,'Alert Category')]//a[contains(@class,'k-grid-filter')]
${MY_ALERTS_PRIORITY_FILTER_BTN}       xpath://div[@id='SentAlert']//th[contains(.,'Priority')]//a[contains(@class,'k-grid-filter')]
${MY_ALERTS_CPO_FILTER_BTN}            xpath://div[@id='SentAlert']//th[contains(.,'CPO')]//a[contains(@class,'k-grid-filter')]
${MY_ALERTS_CREATEDON_FILTER_BTN}      xpath://div[@id='SentAlert']//th[contains(.,'CreatedOn')]//a[contains(@class,'k-grid-filter')]
${MY_ALERTS_SLIDE_FILTER_BUTTON}       id:RightSideButtonId

# Kendo Filter Popup Elements
${KENDO_FILTER_POPUP_FORM}             xpath://form[contains(@class,'k-filter-menu')]
${KENDO_FILTER_VALUE_INPUT}            xpath://form[contains(@class,'k-filter-menu')]//input[contains(@class,'k-textbox')]
${KENDO_FILTER_SUBMIT_BUTTON}          xpath://form[contains(@class,'k-filter-menu')]//button[@type='submit' or contains(@class,'k-primary')]
${KENDO_FILTER_CLEAR_BUTTON}           xpath://form[contains(@class,'k-filter-menu')]//button[@type='reset']

# Row Action Links
${MY_ALERTS_FIRST_ROW_UPDATE_STATUS}   xpath://div[@id='SentAlert']//table[@class='k-selectable']//tbody/tr[1]//a[contains(text(),'Update Status')]
${MY_ALERTS_FIRST_ROW_VIEW_HISTORY}    xpath://div[@id='SentAlert']//table[@class='k-selectable']//tbody/tr[1]//a[contains(text(),'View History')]
${MY_ALERTS_FIRST_ROW_VIEW_ESCALATION}    xpath://div[@id='SentAlert']//table[@class='k-selectable']//tbody/tr[1]//a[contains(text(),'View Escalation')]

# Update Status Modal Locators
${UPDATE_STATUS_MODAL}                 id:UpdateIssueStatus
${UPDATE_STATUS_CATEGORY_INPUT}        id:AlertCategory
${UPDATE_STATUS_DROPDOWN}              id:Status
${UPDATE_STATUS_PRIORITY_DROPDOWN}     xpath://select[@id='Priority' and contains(@name,'UpdateAlertModel')]
${UPDATE_STATUS_ESTIMATED_TIME}        id:EstimatedTime
${UPDATE_STATUS_SUBMIT_BUTTON}         xpath://button[contains(@onclick,'UpdateStatus')]
