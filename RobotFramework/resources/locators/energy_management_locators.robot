*** Settings ***
Documentation    Locators for Module 1: Energy Management (Charger Load and Energy Consumption).

*** Variables ***
# Sidebar Navigation Locators
${SIDEBAR_ENERGY_MANAGEMENT_MENU}      id:SuperParent_402
${SIDEBAR_ENERGY_MANAGEMENT_SUBMENU}   id:analyticsSubmenu_402
${SIDEBAR_CHARGER_LOAD_ITEM}           id:Parent_403
${SIDEBAR_ENERGY_CONSUMPTION_ITEM}     id:Parent_404

# Page Structure & Breadcrumb
${EM_BREADCRUMB}                       css:ul.breadcrumb
${EM_CARD_CONTAINER}                   css:div.card
${EM_MAIN_CHART_CONTAINER}             id:mainChartCont
${EM_ENERGY_LOSS_CONTAINER}            id:EnergyLossViewContainer
${EM_CHART_CONTAINER}                  id:chart-container
${EM_HIGHCHARTS_CONTAINER}             css:.highcharts-container

# Charger Load Page Sub-Tabs
${CHARGER_LOAD_IDLE_LOSS_TAB}          id:energyLoss
${CHARGER_LOAD_CONSUMPTION_TAB}        id:energyconsumption
${CHARGER_LOAD_LOAD_TAB}               id:chargerLoad

# Energy Consumption Page Sub-Tabs
${METER_LOAD_ENERGY_LOSS_TAB}          id:meterEnergyLoss
${METER_LOAD_ENERGY_USAGE_TAB}         id:energyUsage
${METER_LOAD_METER_LOGS_TAB}           id:meterLogs
${METER_LOAD_HUB_LAYOUT_TAB}           id:hubLayout

# Filter Controls
${EM_CPO_DROPDOWN}                     id:CPO_Id
${EM_STATION_DROPDOWN}                 id:stationId
${EM_STATION_LIST_CONTAINER}           id:allstationlist
${EM_SEARCH_TOGGLE_BUTTON}             id:RightSideButtonId

# Date Range Picker Controls
${EM_DATERANGE_BUTTON}                 id:chart-1-daterange-btn
${EM_DATERANGE_BUTTON_TEXT}            xpath://button[@id='chart-1-daterange-btn']/span
${EM_DATERANGE_DROPDOWN}               css:div.daterangepicker.dropdown-menu
${EM_DATERANGE_START_INPUT}            xpath://div[contains(@class,'daterangepicker')]//input[@name='daterangepicker_start']
${EM_DATERANGE_END_INPUT}              xpath://div[contains(@class,'daterangepicker')]//input[@name='daterangepicker_end']
${EM_DATERANGE_APPLY_BUTTON}           xpath://div[contains(@class,'daterangepicker')]//button[contains(@class,'applyBtn')]
${EM_DATERANGE_CANCEL_BUTTON}          xpath://div[contains(@class,'daterangepicker')]//button[contains(@class,'cancelBtn')]

# Date Range Preset Options
${EM_RANGE_TODAY}                      xpath://div[contains(@class,'daterangepicker')]//li[@data-range-key='Today']
${EM_RANGE_YESTERDAY}                  xpath://div[contains(@class,'daterangepicker')]//li[@data-range-key='Yesterday']
${EM_RANGE_LAST_7_DAYS}                xpath://div[contains(@class,'daterangepicker')]//li[@data-range-key='Last 7 Days']
${EM_RANGE_LAST_30_DAYS}               xpath://div[contains(@class,'daterangepicker')]//li[@data-range-key='Last 30 Days']
${EM_RANGE_THIS_MONTH}                 xpath://div[contains(@class,'daterangepicker')]//li[@data-range-key='This Month']
${EM_RANGE_LAST_MONTH}                 xpath://div[contains(@class,'daterangepicker')]//li[@data-range-key='Last Month']
${EM_RANGE_CUSTOM_RANGE}               xpath://div[contains(@class,'daterangepicker')]//li[@data-range-key='Custom Range']

# View Mode Selector Controls (Chart vs Grid)
${EM_VIEW_DROPDOWN_BUTTON}             xpath://div[contains(@class,'dropdown') and contains(@class,'pull-right')]//button[contains(@class,'dropdown-toggle')]
${EM_VIEW_CHART_OPTION}                xpath://div[contains(@class,'dropdown') and contains(@class,'pull-right')]//a[contains(.,'Chart View')]
${EM_VIEW_GRID_OPTION}                 xpath://div[contains(@class,'dropdown') and contains(@class,'pull-right')]//a[contains(.,'Grid View')]

# Data Grid and Visualization Elements
${EM_DATA_GRID_TABLE}                  xpath://div[@id='EnergyLossViewContainer']//table
${EM_DATA_GRID_HEADER}                 xpath://div[@id='EnergyLossViewContainer']//table//thead

# Export Controls
${EM_HIGHCHARTS_EXPORT_GROUP}          xpath://*[name()='g' and contains(@class,'highcharts-exporting-group')]
${EM_HIGHCHARTS_EXPORT_BUTTON}         xpath://*[name()='g' and contains(@class,'highcharts-button')]
${EM_HIGHCHARTS_CONTEXT_MENU}          css:.highcharts-contextmenu
${EM_MY_DOWNLOADS_LINK}                xpath://a[contains(@href,'ExportRequest')]
${EM_GRID_EXPORT_BUTTON}               xpath://div[@id='EnergyLossViewContainer']//*[contains(@class,'buttons-excel') or contains(@class,'buttons-csv') or contains(@class,'export')]
