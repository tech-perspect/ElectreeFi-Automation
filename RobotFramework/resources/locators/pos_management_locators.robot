*** Settings ***
Documentation    Locators for POS Management module: Device Inventory and Device Models pages, modals, and tables.

*** Variables ***
# Sidebar Navigation Locators
${POS_SIDEBAR_SUPER_PARENT}             id:SuperParent_420
${POS_SIDEBAR_SUBMENU}                  id:analyticsSubmenu_420
${POS_SIDEBAR_DEVICE_INVENTORY}         id:Parent_421
${POS_SIDEBAR_DEVICE_MODELS}            id:Parent_434

# POS Device Inventory - Grid & Table
${POS_INVENTORY_GRID}                   id:PosDeviceGrid
${POS_INVENTORY_TABLE}                  xpath://div[@id='PosDeviceGrid']//table[@role='grid']
${POS_INVENTORY_HEADER}                 xpath://div[@id='PosDeviceGrid']//thead
${POS_INVENTORY_ROWS}                   xpath://div[@id='PosDeviceGrid']//tbody/tr
${POS_INVENTORY_FIRST_ROW}              xpath://div[@id='PosDeviceGrid']//tbody/tr[1]
${POS_INVENTORY_FIRST_SERIAL_CELL}      xpath://div[@id='PosDeviceGrid']//tbody/tr[1]/td[3]
${POS_INVENTORY_HEADER_SERIAL}          xpath://div[@id='PosDeviceGrid']//th[contains(., 'Device Serial Number')]
${POS_INVENTORY_HEADER_MODEL}           xpath://div[@id='PosDeviceGrid']//th[contains(., 'Device Model Name')]
${POS_INVENTORY_HEADER_STATUS}          xpath://div[@id='PosDeviceGrid']//th[contains(., 'Status')]
${POS_INVENTORY_HEADER_ACTION}          xpath://div[@id='PosDeviceGrid']//th[contains(., 'Action')]

# POS Device Inventory - Actions & Toolbar
${POS_INVENTORY_ADD_DEVICE_BUTTON}      xpath://a[contains(@onclick, 'addNewDevice')]
${POS_INVENTORY_EXPORT_EXCEL_BUTTON}    xpath://div[@id='PosDeviceGrid']//a[contains(@class, 'k-grid-excel')]
${POS_INVENTORY_REFRESH_BUTTON}         xpath://div[@id='PosDeviceGrid']//a[contains(@class, 'k-pager-refresh')]

# POS Device Inventory - Filter Locators
${POS_INVENTORY_SERIAL_FILTER_ICON}     xpath://div[@id='PosDeviceGrid']//th[contains(., 'Device Serial Number')]//a[contains(@class, 'k-grid-filter')]
${POS_INVENTORY_MODEL_FILTER_ICON}      xpath://div[@id='PosDeviceGrid']//th[contains(., 'Device Model Name')]//a[contains(@class, 'k-grid-filter')]
${KENDO_FILTER_POPUP}                   xpath://*[contains(@class, 'k-filter-menu')]
${KENDO_FILTER_INPUT}                   xpath://*[contains(@class, 'k-filter-menu')]//input[contains(@class, 'k-textbox') or @title='Value']
${KENDO_FILTER_SUBMIT_BUTTON}           xpath://*[contains(@class, 'k-filter-menu')]//button[@type='submit' or contains(@class, 'k-primary')]
${KENDO_FILTER_CLEAR_BUTTON}            xpath://*[contains(@class, 'k-filter-menu')]//button[@type='reset']
${POS_FILTER_SIDEBAR_TOGGLE}            id:RightSideButtonId

# POS Device Inventory - Add Device Modal
${ADD_DEVICE_MODAL}                     id:addNewDeviceModalPopup
${ADD_DEVICE_MODAL_TITLE}               xpath://div[@id='addNewDeviceModalPopup']//div[contains(@class, 'modal-title') or contains(., 'Device Inventory')]
${ADD_DEVICE_MODEL_SELECT}              id:ddlDeviceModel
${ADD_DEVICE_SERIAL_INPUT}              id:txtDeviceSerialNumber
${ADD_DEVICE_PURCHASE_DATE_INPUT}       id:txtPurchaseDate
${ADD_DEVICE_EXPIRY_DATE_INPUT}         id:txtExpiryDate
${ADD_DEVICE_SUBMIT_BUTTON}             xpath://div[@id='addNewDeviceModalPopup']//button[contains(@onclick, 'submitNewDevice')]
${ADD_DEVICE_CLOSE_BUTTON}              xpath://div[@id='addNewDeviceModalPopup']//button[contains(@class, 'btn-close') or @id='modalclose']

# POS Device Inventory - Additional Modals
${DEVICE_ASSOCIATION_MODAL}             id:deviceAssociationPopupModal
${DEVICE_DEASSOCIATION_MODAL}           id:deviceDeAssociationPopupModal
${WALLET_LINKING_MODAL}                 id:managePGWalletLinkingPopupModal
${UPDATE_DEVICE_MODAL}                  id:updateDeviceModalPopup
${ALERT_MESSAGE_MODAL}                  id:alertMessageDetails

# POS Device Inventory - Status Badges and Row Actions
${POS_INVENTORY_STATUS_BADGE}           xpath://div[@id='PosDeviceGrid']//tbody/tr[1]//input[@type='checkbox']
${POS_INVENTORY_ROW_ASSOCIATION_LINK}   xpath://div[@id='PosDeviceGrid']//tbody/tr[1]//a[contains(text(), 'Association')]
${POS_INVENTORY_ROW_EDIT_LINK}          xpath://div[@id='PosDeviceGrid']//tbody/tr[1]//a[contains(text(), 'Edit')]
${POS_INVENTORY_ROW_VIEW_LINK}          xpath://div[@id='PosDeviceGrid']//tbody/tr[1]//a[contains(text(), 'View Details')]

# POS Device Models - Grid & Table
${POS_MODELS_GRID}                      id:PosDeviceModelGrid
${POS_MODELS_TABLE}                     xpath://div[@id='PosDeviceModelGrid']//table[@role='grid']
${POS_MODELS_HEADER}                    xpath://div[@id='PosDeviceModelGrid']//thead
${POS_MODELS_ROWS}                      xpath://div[@id='PosDeviceModelGrid']//tbody/tr
${POS_MODELS_FIRST_ROW}                 xpath://div[@id='PosDeviceModelGrid']//tbody/tr[1]
${POS_MODELS_FIRST_NAME_CELL}           xpath://div[@id='PosDeviceModelGrid']//tbody/tr[1]/td[2]
${POS_MODELS_HEADER_ID}                 xpath://div[@id='PosDeviceModelGrid']//th[contains(., 'Device Model ID')]
${POS_MODELS_HEADER_NAME}               xpath://div[@id='PosDeviceModelGrid']//th[contains(., 'Device Model Name')]
${POS_MODELS_HEADER_STATUS}             xpath://div[@id='PosDeviceModelGrid']//th[contains(., 'Status')]
${POS_MODELS_HEADER_ACTION}             xpath://div[@id='PosDeviceModelGrid']//th[contains(., 'Action')]

# POS Device Models - Action Buttons & Links
${POS_MODELS_EDIT_BUTTON}               xpath://div[@id='PosDeviceModelGrid']//a[contains(@onclick, 'editDeviceModel')]
${POS_MODELS_VIEW_BUTTON}               xpath://div[@id='PosDeviceModelGrid']//a[contains(@onclick, 'viewDeviceModel')]
${POS_MODELS_ADD_MODEL_BUTTON}          xpath://a[contains(@onclick, 'addNewDeviceModel') or contains(text(), 'Add Model')]
${POS_MODELS_FILTER_NAME_ICON}          xpath://div[@id='PosDeviceModelGrid']//th[contains(., 'Device Model Name')]//a[contains(@class, 'k-grid-filter')]

# POS Device Models - Modals & Status
${POS_MODELS_VIEW_MODAL}                id:modal-default
${POS_MODELS_STATUS_CELL}               xpath://div[@id='PosDeviceModelGrid']//tbody/tr[1]/td[3]
