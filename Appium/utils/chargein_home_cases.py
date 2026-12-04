"""
Charge_IN Android Homepage test cases (11 feature modules), written 2026-12-03 from the live Home screen
(MapsFragment in BottomNavigationBarActivity, vivo V2143, app 1.0.10). NOT automated yet: every case is
collected and reported as Skipped ("written, not automated yet") until its device check is built.

Home screen elements (resource-id / content-desc):
  autoCompleteTextViewMap "Search Location" | filter_icon "Filter" | notification_icon_map "Notifications"
  available_station_txt "Available" | nearby_station_txt "Nearby Stations (20 Km)"
  right column: information_legends (Legend), favourite (Favourite), routePlanner (Route Plan details / Saved Route),
  chargingStationBottom (Charging Stations), refresh (Refresh), currentLocationBottom (current location)
Validate specs with:  python tools/validate_qa_specs.py
"""

PENDING_REASON = "Written and reviewed; not automated yet. The device check is pending."

# prefix -> (module key used by the catalog sync, module title)
HOME_MODULES = {
    "HSL": ("home_search", "Homepage - Search Location"),
    "HFL": ("home_filter", "Homepage - Filter"),
    "HNT": ("home_notifications", "Homepage - Notifications"),
    "HAV": ("home_available", "Homepage - Available"),
    "HNS": ("home_nearby", "Homepage - Nearby Stations (20 Km)"),
    "HLG": ("home_legend", "Homepage - Legend"),
    "HFV": ("home_favourite", "Homepage - Favourite"),
    "HSR": ("home_saved_route", "Homepage - Saved Route"),
    "HCS": ("home_charging_stations", "Homepage - Charging Stations"),
    "HRF": ("home_refresh", "Homepage - Refresh"),
    "HLI": ("home_location", "Homepage - Location Icon"),
}

_OPEN = ["Log in to the Charge_IN app with the test account.", "Allow location access and wait for the map."]
_INTRO = ("The test starts on the Home screen of the Charge_IN app after logging in with the test account, with "
          "location access allowed and the map loaded with the station pins. ")
_PEND = (" This case is written and reviewed but not automated yet, so it is reported as Skipped until its device "
         "check is built.")


def _c(n, module, title, detail, steps, expected):
    return {"tc_id": f"TC{n:03d}", "module": module, "title": title,
            "description": _INTRO + detail + _PEND, "steps": _OPEN + steps, "expected_result": expected}


# report "module" field (1-3 words); the catalog module keeps the full "Homepage - ..." title
_M = {k: v[1].replace("Homepage - ", "").replace(" (20 Km)", "") for k, v in HOME_MODULES.items()}

HOME_QA = {
    # ------------------------------------------------------------------ 1. Search Location
    "HSL-001": _c(1, _M["HSL"], "Verify the Home search bar shows the Search Location hint before typing",
                  ("This case checks the search bar at the top of the map, which users use to look for any place. "
                   "Before anything is typed, the bar must show the hint text Search Location, so that users know "
                   "what it is for. The bar must be visible above the map next to the Filter and Notifications "
                   "icons, and tapping it must open the keyboard."),
                  ["Look at the search bar above the map.", "Read the hint text in the bar.",
                   "Tap the bar and check the keyboard opens."],
                  "Search bar shows the hint Search Location, and tapping it opens the keyboard."),
    "HSL-002": _c(2, _M["HSL"], "Verify typing a place name shows Google location suggestions below the search bar",
                  ("This case checks the live suggestions of the location search. The user types part of a real "
                   "place name, for example Noida Sector 18, into the Search Location bar. Within a few seconds, a "
                   "dropdown list of matching Google locations must appear below the bar, and every suggestion must "
                   "contain the typed words. The list must update as more letters are typed."),
                  ["Tap the Search Location bar.", "Type Noida Sector 18.", "Wait for the suggestion list.",
                   "Check each suggestion matches the typed text."],
                  "A list of matching Google location suggestions appears below the search bar."),
    "HSL-003": _c(3, _M["HSL"], "Verify selecting a location suggestion moves the map to that place",
                  ("This case checks what happens when a suggestion is chosen. The user types Noida Sector 18 and taps "
                   "the first suggestion in the dropdown. The dropdown must close, the search bar must show the chosen "
                   "location name, and the map must move and zoom to that place, so that the user can see the "
                   "charging stations around it. The map must not stay on the previous area."),
                  ["Type Noida Sector 18 in the search bar.", "Tap the first suggestion.",
                   "Check the bar shows the chosen place.", "Check the map moves to that place."],
                  "Chosen place fills the search bar, and the map moves and zooms to that location."),
    "HSL-004": _c(4, _M["HSL"], "Verify a meaningless search text shows no suggestions and no error",
                  ("This case checks the search with text that matches no real place. The user types random "
                   "characters such as zzqxv123 into the Search Location bar. The app must show no suggestions, or a "
                   "clear no result message, and must not crash, freeze or move the map. The user must still be able "
                   "to clear the text and search again for a valid place without restarting the app."),
                  ["Type zzqxv123 in the search bar.", "Wait a few seconds.",
                   "Check no suggestion or a no result message.", "Check the map and app still respond."],
                  "No suggestions appear for zzqxv123, the map stays as it was, and the app does not crash."),
    "HSL-005": _c(5, _M["HSL"], "Verify clearing the search text removes the location suggestion list again",
                  ("This case checks that the search can be cleared. The user types Noida into the Search Location "
                   "bar so that suggestions appear, and then deletes the whole text. The suggestion list must close, "
                   "the bar must show the Search Location hint again, and the map must stay where it was. A new "
                   "search must work straight away after clearing the text."),
                  ["Type Noida so that suggestions appear.", "Delete all the typed text.",
                   "Check the list closes and the hint returns.", "Type a new place and check suggestions."],
                  "Clearing the text closes the list and shows the Search Location hint again."),
    "HSL-006": _c(6, _M["HSL"], "Verify charging station pins are shown around a searched location",
                  ("This case checks that a search helps users find stations in another area. The user searches for a "
                   "city that has Charge_IN stations, for example Ghaziabad, and selects the suggestion. After the "
                   "map moves, the station pins in that area must be shown with their status colours, and tapping a "
                   "pin must open that station's card with its name and distance."),
                  ["Search for Ghaziabad and pick the suggestion.", "Wait for the map to move.",
                   "Check station pins appear around it.", "Tap a pin and check the station card."],
                  "Station pins appear around the searched city, and a pin opens the station card."),

    # ------------------------------------------------------------------ 2. Filter
    "HFL-001": _c(1, _M["HFL"], "Verify the Filter icon opens the station filter panel with its options",
                  ("This case checks the Filter icon next to the search bar. The user taps the Filter icon. A filter "
                   "panel must open with the options used to narrow the stations on the map, such as availability "
                   "and connector type, together with Apply and Clear actions. Every option must be readable and "
                   "selectable, and the panel must close again without changing the map when nothing is applied."),
                  ["Tap the Filter icon next to the search bar.", "Read the filter options shown.",
                   "Check the Apply and Clear actions.", "Close the panel without applying."],
                  "Filter panel opens with availability and connector options plus Apply and Clear."),
    "HFL-002": _c(2, _M["HFL"], "Verify applying the availability filter shows only the available charging stations",
                  ("This case checks the main filter. The user opens Filter, selects the option for available "
                   "stations, and taps Apply. The panel must close, the map must show only stations that have at "
                   "least one free connector, shown in green, and busy or unavailable stations must be hidden. The "
                   "Filter icon must show an indicator so that the user knows a filter is active."),
                  ["Open Filter and select available stations.", "Tap Apply.",
                   "Check only green pins remain.", "Check the Filter icon shows an indicator."],
                  "Only available green stations remain on the map, and the Filter icon shows it is active."),
    "HFL-003": _c(3, _M["HFL"], "Verify a connector type filter shows only stations with that connector",
                  ("This case checks filtering by connector type. The user opens Filter, selects one connector type, "
                   "for example CCS, and taps Apply. The map must show only stations that offer a CCS connector. "
                   "Tapping any remaining pin must open a station card that lists a CCS connector. Stations without "
                   "that connector must not be shown while the filter is active."),
                  ["Open Filter and select the CCS connector.", "Tap Apply.",
                   "Open a few remaining station pins.", "Check each station offers CCS."],
                  "Only stations with a CCS connector stay on the map while the filter is active."),
    "HFL-004": _c(4, _M["HFL"], "Verify Clear in the filter panel removes all filters and shows every station",
                  ("This case checks that filters can be removed. With an availability or connector filter already "
                   "applied, the user opens Filter and taps Clear. All selected options must be unselected, the map "
                   "must show all stations again in every status colour, and the active-filter indicator on the "
                   "Filter icon must disappear. The quick Available toggle must also be switched off."),
                  ["Apply an availability filter first.", "Open Filter and tap Clear.",
                   "Check every option is unselected.", "Check all stations and no indicator."],
                  "Clear removes every filter, all stations return, and the filter indicator disappears."),
    "HFL-005": _c(5, _M["HFL"], "Verify an applied filter is kept after returning from a station card",
                  ("This case checks that a filter is not lost during normal use. The user applies the availability "
                   "filter, taps one of the remaining pins to open its station card or details, and then goes back to "
                   "the map with the back arrow. The same filter must still be applied, only the matching stations "
                   "must be shown, and the Filter icon must still show the indicator."),
                  ["Apply the availability filter.", "Open a station from the map.",
                   "Go back to the map.", "Check the filter is still applied."],
                  "After going back to the map, the same filter is still active and shown on the icon."),

    "HFL-006": _c(6, _M["HFL"], "Verify the filter panel opens with the radius set to 20 km by default",
                  ("This case checks the default radius in the filter panel. The user opens the Filter icon without "
                   "any filter applied. The Radius (km) dropdown must show 20 km, the Connectors, Rating, Availability "
                   "and Autocharge sections must be visible, and nothing else must be preselected. Clear must bring "
                   "the radius back to 20 km."),
                  ["Tap the Filter icon on Home.", "Check Radius (km) shows 20 km.",
                   "Check no other option is selected.", "Tap Clear and check 20 km again."],
                  "Filter panel opens with Radius 20 km by default and no other option selected."),
    "HFL-007": _c(7, _M["HFL"], "Verify changing the radius shows only the stations inside the chosen distance",
                  ("This case checks the radius filter. The user opens the filter panel, picks a smaller radius such as "
                   "10 km from the Radius dropdown and taps Apply. The map must show only stations inside that "
                   "distance from the user, and the station cards must show distances within it. The radius is reset "
                   "to 20 km at the end."),
                  ["Open the filter panel.", "Choose 10 km in Radius and tap Apply.",
                   "Open stations and check their distance.", "Reset the radius to 20 km."],
                  "Only stations inside the chosen radius are shown after Apply."),
    "HFL-008": _c(8, _M["HFL"], "Verify a rating filter shows only stations with that rating or higher",
                  ("This case checks the Rating section of the filter panel, which offers 5.0, 4.0, 3.0, 2.0 and 1.0 "
                   "stars. The user selects 4.0 and taps Apply. The map must show only stations rated 4.0 or more, "
                   "and each opened station must show a matching rating. Clear removes the rating filter at the end."),
                  ["Open the filter panel.", "Select the 4.0 rating and tap Apply.",
                   "Open a few stations and read the rating.", "Tap Clear in the filter panel."],
                  "Only stations rated 4.0 or higher are shown with the 4.0 rating filter."),
    "HFL-009": _c(9, _M["HFL"], "Verify the 24/7 open option shows only stations that are always open",
                  ("This case checks the Availability section of the filter panel, which offers Show All stations and "
                   "Show 24/7 open stations. The user selects Show 24/7 open stations and taps Apply. Only stations "
                   "open all day must be shown, and their cards must show 24/7 timing. Choosing Show All stations "
                   "brings every station back."),
                  ["Open the filter panel.", "Select Show 24/7 open stations and tap Apply.",
                   "Open stations and check their timing.", "Select Show All stations and tap Apply."],
                  "Only stations open 24/7 are shown; Show All stations brings every station back."),
    "HFL-010": _c(10, _M["HFL"], "Verify the Autocharge option shows only stations that support Autocharge",
                   ("This case checks the Autocharge section of the filter panel. The user ticks Enable under Autocharge "
                    "and taps Apply. The map must show only stations that support Autocharge, where charging starts "
                    "when the vehicle is plugged in, and their cards must say so. Clear removes the Autocharge filter "
                    "at the end."),
                   ["Open the filter panel.", "Tick Enable under Autocharge and tap Apply.",
                    "Open stations and check Autocharge support.", "Tap Clear in the filter panel."],
                   "Only stations supporting Autocharge are shown with the Autocharge filter."),
    "HFL-011": _c(11, _M["HFL"], "Verify the Filter icon shows a count of the filters that are applied",
                   ("This case checks the count on the Filter icon. The user applies one filter, such as the CCS "
                    "connector, and the icon must show 1. The user then adds a 4.0 rating and the icon must show 2. "
                    "After Clear the count must disappear. The default 20 km radius must not be counted as a filter."),
                   ["Apply the CCS (DC) connector filter.", "Check the Filter icon shows 1.",
                    "Add the 4.0 rating and check 2.", "Tap Clear and check the count is gone."],
                   "Filter icon shows the number of applied filters and clears after Clear."),
    "HFL-012": _c(12, _M["HFL"], "Verify Search by Station in the filter panel finds a station by its name",
                   ("This case checks the Search by Station field at the top of the filter panel. The user types part "
                    "of a known station name, for example MP Test. Matching station names must be suggested, and "
                    "choosing one must show that station on the map. An unknown name must show no station and no "
                    "error."),
                   ["Open the filter panel.", "Type MP Test in Search by Station.",
                    "Choose the suggested station.", "Check the map shows that station."],
                   "Search by Station suggests matching stations and shows the chosen one on the map."),

    # ------------------------------------------------------------------ 3. Notifications
    "HNT-001": _c(1, _M["HNT"], "Verify the bell icon on Home opens the Notifications screen",
                  ("This case checks the Notifications icon at the top right of the map, shaped like a bell. The user "
                   "taps the bell. A Notifications screen must open with its title in the header and a back arrow. "
                   "The screen must load within a few seconds and must show either the list of notifications for the "
                   "account or a clear message that there are no notifications."),
                  ["Tap the bell icon next to Filter.", "Check the Notifications screen opens.",
                   "Check the title and back arrow.", "Check a list or an empty message."],
                  "Notifications screen opens with its title and shows a list or an empty message."),
    "HNT-002": _c(2, _M["HNT"], "Verify each notification shows its title, message and date with newest first",
                  ("This case checks the content of the notification list. On the Notifications screen, every item "
                   "must show a short title, the message text and the date and time it was received. The list must be "
                   "sorted with the newest notification at the top. Long messages must be readable and must not be "
                   "cut off in a way that hides the meaning."),
                  ["Open Notifications from the bell icon.", "Read the first three items.",
                   "Check title, message and date on each.", "Check the newest item is at the top."],
                  "Each notification shows title, message and date, sorted newest first."),
    "HNT-003": _c(3, _M["HNT"], "Verify tapping a notification opens its full details or related screen",
                  ("This case checks what happens when the user taps a notification. On the Notifications screen, "
                   "the user taps the first notification in the list. The app must open the full message, or the "
                   "screen the notification refers to, such as a booking or a charging session. The item must be "
                   "marked as read if the app shows an unread state, and back must return to the list."),
                  ["Open Notifications.", "Tap the first notification.",
                   "Check the full message or related screen.", "Go back and check the list."],
                  "Tapping a notification opens its details or related screen, and back returns to the list."),
    "HNT-004": _c(4, _M["HNT"], "Verify the back arrow on Notifications returns to the Home map",
                  ("This case checks the way out of the Notifications screen. The user opens Notifications from the "
                   "bell icon and then taps the back arrow in the header. The app must return to the Home map with the "
                   "same map position, search text and filters as before. The Android back key must have the same "
                   "result and must not close the app."),
                  ["Open Notifications from the bell icon.", "Tap the back arrow.",
                   "Check the Home map is shown unchanged.", "Repeat with the Android back key."],
                  "Back arrow and back key both return to the unchanged Home map."),

    "HNT-005": _c(5, _M["HNT"], "Verify a push notification sent to the user also appears in the Notifications list",
                  ("This case checks that every push notification is kept in the Notifications screen. A notification "
                   "is sent to the test account from the CMS. It must arrive on the phone as a push message, and when "
                   "the user opens the bell icon it must appear at the top of the list with the same title, message "
                   "and time."),
                  ["Send a push notification to the test account.", "Check the push arrives on the phone.",
                   "Open the bell icon on Home.", "Check it is first with the same text."],
                  "Push notification appears at the top of Notifications with the same title and message."),

    # ------------------------------------------------------------------ 4. Available
    "HAV-001": _c(1, _M["HAV"], "Verify the Available toggle shows only stations with a free connector",
                  ("This case checks the quick Available button below the search bar. The user taps Available. The "
                   "button must look selected, and the map must show only stations that have at least one free "
                   "connector, shown with the green available colour. Busy amber and unavailable stations must be "
                   "hidden while the toggle is on, without opening the Filter panel."),
                  ["Tap the Available button below the search bar.", "Check the button looks selected.",
                   "Check only green pins remain on the map."],
                  "Available looks selected and only stations with a free connector remain on the map."),
    "HAV-002": _c(2, _M["HAV"], "Verify tapping Available again turns the toggle off and shows all stations",
                  ("This case checks that the quick filter can be turned off. With Available switched on, the user "
                   "taps the Available button again. The button must return to its normal unselected look, and the "
                   "map must show all stations again in every status colour. Nothing else on the map, such as the "
                   "position or the search text, may change."),
                  ["Turn Available on.", "Tap Available again.",
                   "Check the button is no longer selected.", "Check all stations are shown again."],
                  "Second tap turns Available off and all stations return to the map."),
    "HAV-003": _c(3, _M["HAV"], "Verify the Available toggle and the Filter panel availability stay in sync",
                  ("This case checks that the quick toggle and the full filter agree. The user turns Available on and "
                   "then opens the Filter panel; the availability option must already be selected there. The user then "
                   "clears the filter in the panel; the Available button must switch off. Both controls must always "
                   "show the same state and the same stations."),
                  ["Turn Available on.", "Open Filter and check availability is selected.",
                   "Tap Clear in the panel.", "Check Available is switched off."],
                  "Available toggle and the Filter panel always show the same availability state."),
    "HAV-004": _c(4, _M["HAV"], "Verify the Available filter updates when a charging station status changes",
                  ("This case checks that the filter uses current data. With Available switched on, the user taps "
                   "Refresh, or waits for the map to update. Stations that became busy or unavailable must disappear "
                   "from the map, and stations that became free must appear, so that the user never travels to a "
                   "station that is shown as available but is in fact occupied."),
                  ["Turn Available on.", "Tap Refresh on the right side.",
                   "Compare the pins before and after.", "Open a pin and check it is available."],
                  "With Available on, only currently available stations are shown after a refresh."),

    "HAV-005": _c(5, _M["HAV"], "Verify the Available toggle hides the red unavailable and offline station pins",
                  ("This case checks that Available removes stations that cannot be used. The user notes a red "
                   "Unavailable pin on the map and then taps Available. The red pin and every other offline station "
                   "must disappear, and only green available stations must stay. Turning Available off must show the "
                   "red pin again."),
                  ["Note a red Unavailable pin on the map.", "Tap Available.",
                   "Check the red pin is hidden.", "Tap Available again and check it returns."],
                  "With Available on, red unavailable pins are hidden and only green stations stay."),

    # ------------------------------------------------------------------ 5. Nearby Stations (20 Km)
    "HNS-001": _c(1, _M["HNS"], "Verify the Nearby Stations button shows the 20 Km range in its label",
                  ("This case checks the label of the Nearby Stations button below the search bar. The button must "
                   "read Nearby Stations (20 Km), so that users know how far the search reaches. The distance must be "
                   "shown in brackets and must match the range the app really uses. The label must be fully visible "
                   "and must not be cut off on the phone screen."),
                  ["Look at the button next to Available.", "Read its label.", "Check it reads Nearby Stations (20 Km)."],
                  "Button label reads Nearby Stations (20 Km) in full, without being cut off."),
    "HNS-002": _c(2, _M["HNS"], "Verify Nearby Stations shows only stations within 20 Km and zooms the map",
                  ("This case checks the nearby search. The user taps Nearby Stations (20 Km). The button must look "
                   "selected, the map must zoom to the area around the current location, and only stations within 20 "
                   "kilometres must be shown. Opening any shown station must give a distance of 20 Km or less from "
                   "the current location."),
                  ["Tap Nearby Stations (20 Km).", "Check the map zooms to the user's area.",
                   "Open a few shown stations.", "Check each distance is 20 Km or less."],
                  "Map zooms to the user's area and shows only stations within 20 Km."),
    "HNS-003": _c(3, _M["HNS"], "Verify tapping Nearby Stations again removes the 20 Km limit",
                  ("This case checks that the nearby search can be turned off. With Nearby Stations (20 Km) switched "
                   "on, the user taps the button again. It must return to its normal look, and stations further than "
                   "20 kilometres away must be shown again when the map is zoomed out. The search text and other "
                   "filters must stay as they were."),
                  ["Turn Nearby Stations on.", "Tap the button again.",
                   "Zoom the map out.", "Check far stations are shown again."],
                  "Second tap removes the 20 Km limit, and stations further away are shown again."),
    "HNS-004": _c(4, _M["HNS"], "Verify Nearby Stations asks for location access when it is turned off",
                  ("This case checks Nearby Stations without location access. Before the test, location permission "
                   "for the app is denied or the phone location is switched off. The user taps Nearby Stations (20 "
                   "Km). The app must ask for location access or show a clear message that location is needed, and "
                   "must not show a wrong list or crash. Location is allowed again afterwards."),
                  ["Deny location for the app first.", "Tap Nearby Stations (20 Km).",
                   "Check a permission prompt or message.", "Allow location again afterwards."],
                  "Without location access the app asks for it or explains it is needed; it does not crash."),

    "HNS-005": _c(5, _M["HNS"], "Verify Nearby Stations brings the map back to 20 Km after zooming in or out",
                  ("This case checks Nearby Stations after the user has changed the zoom. The user zooms far out to see "
                   "several cities, or zooms closely into one street, and then taps Nearby Stations (20 Km). The map "
                   "must return to the user's position at the 20 Km view, showing only stations within that radius."),
                  ["Zoom the map far out.", "Tap Nearby Stations (20 Km).",
                   "Check the map shows the 20 Km area.", "Zoom in closely and repeat the check."],
                  "After any zoom, Nearby Stations returns the map to the user's 20 Km area."),
    "HNS-006": _c(6, _M["HNS"], "Verify Nearby Stations asks to remove filters and OK clears all applied filters",
                  ("This case checks Nearby Stations when filters are applied. The user applies a filter, such as the "
                   "CCS connector, and taps Nearby Stations (20 Km). A popup must ask whether to remove the filters. "
                   "Tapping OK must clear every filter, remove the count from the Filter icon and show all stations "
                   "within 20 Km."),
                  ["Apply the CCS (DC) connector filter.", "Tap Nearby Stations (20 Km).",
                   "Check the remove filters popup appears.", "Tap OK and check all filters are cleared."],
                  "A popup asks to remove filters; OK clears them and shows all stations within 20 Km."),
    "HNS-007": _c(7, _M["HNS"], "Verify cancelling the remove filters popup keeps the applied filters unchanged",
                  ("This case checks the other choice on the remove filters popup. With a filter applied, the user "
                   "taps Nearby Stations (20 Km) and then cancels the popup. The popup must close, the filter must stay "
                   "applied, the Filter icon count must stay the same, and only matching stations must remain on the "
                   "map."),
                  ["Apply the CCS (DC) connector filter.", "Tap Nearby Stations (20 Km).",
                   "Cancel the remove filters popup.", "Check the filter and its count stay."],
                  "Cancelling the popup keeps the filter, its count and the filtered stations."),

    # ------------------------------------------------------------------ 6. Legend
    "HLG-001": _c(1, _M["HLG"], "Verify the Legend icon explains every station pin colour on the map",
                  ("This case checks the information legend on the right side of the map. The user taps the Legend "
                   "icon. A Legend panel must open with three rows: a green pin labelled Available, an amber pin "
                   "labelled Busy, and a red pin labelled Unavailable, for faulted or offline stations. Each label "
                   "must be readable, and the panel must have a close cross."),
                  ["Tap the Legend icon on the right side.", "Check green is labelled Available.",
                   "Check amber is Busy and red is Unavailable."],
                  "Legend shows green Available, amber Busy and red Unavailable, each with its label."),
    "HLG-002": _c(2, _M["HLG"], "Verify the station pins on the map use the colours shown in the legend",
                  ("This case checks that the legend matches the map. The user opens the legend and notes the colour "
                   "for each status, closes it, and then opens a green pin, an amber pin and an unavailable pin. Each "
                   "station card must show the status that the legend gives for that colour. The FAQ's page describes "
                   "the same colours and must not contradict the legend."),
                  ["Open the legend and note the colours.", "Close the legend.",
                   "Open one pin of each colour.", "Check each status matches the legend."],
                  "Each pin colour matches the station status explained in the legend."),
    "HLG-003": _c(3, _M["HLG"], "Verify the legend closes and the map stays unchanged afterwards",
                  ("This case checks closing the legend. With the legend open, the user closes it with its close "
                   "control, or taps outside it, or presses the Android back key. The legend must close each time, "
                   "and the map must keep the same position, zoom, search text and filters as before. The back key "
                   "must not close the app while the legend is open."),
                  ["Open the legend.", "Close it with its close control.",
                   "Open it again and press back.", "Check the map is unchanged."],
                  "Legend closes by its control and the back key, and the map is unchanged."),

    # ------------------------------------------------------------------ 7. Favourite
    "HFV-001": _c(1, _M["HFV"], "Verify the Favourite icon shows only the user's favourite stations on the map",
                  ("This case checks the Favourite icon on the right side of the map, shaped like a heart. The user "
                   "taps it. Every station that is not marked as favourite must disappear from the map, and only the "
                   "favourite stations must stay as pins. If no station is marked, the map must show no pins or a "
                   "clear message."),
                  ["Tap the Favourite icon on the right side.", "Check only favourite station pins stay.",
                   "Open a pin and check it is a favourite."],
                  "Only stations marked as favourite remain on the map after tapping the Favourite icon."),
    "HFV-002": _c(2, _M["HFV"], "Verify marking a station as favourite adds its pin to the Favourite view",
                  ("This case checks adding a favourite. The user opens a station from the map and taps its favourite "
                   "mark. The mark must change to the selected look, and the app may confirm the change. When the "
                   "user taps the Favourite icon, that station's pin must be shown on the map. The station is marked "
                   "again as not favourite at the end to restore the account."),
                  ["Open a station from the map.", "Tap its favourite mark.",
                   "Tap the Favourite icon on the right side.", "Check its pin is shown, then unmark it."],
                  "Marked station shows as favourite and its pin appears in the Favourite view."),
    "HFV-003": _c(3, _M["HFV"], "Verify removing the favourite mark takes the station out of the Favourite view",
                  ("This case checks removing a favourite. A station is first marked as favourite. The user then "
                   "removes the mark on the station card. The mark must return to the normal look, and when the user "
                   "taps the Favourite icon the station's pin must no longer be shown. If it was the only favourite, "
                   "the map must show no favourite pins."),
                  ["Mark a station as favourite.", "Remove the favourite mark.",
                   "Tap the Favourite icon on the right side.", "Check the station pin is gone."],
                  "The unmarked station's pin is no longer shown in the Favourite view."),
    "HFV-004": _c(4, _M["HFV"], "Verify tapping a favourite station pin opens that station's details card",
                  ("This case checks reaching a favourite station quickly. With the Favourite view on, the user taps "
                   "one of the favourite pins. The station card must open for the same station, with its name, "
                   "distance, address, connector types and status, so that the user can start charging or navigate "
                   "there."),
                  ["Tap the Favourite icon on the right side.", "Tap a favourite station pin.",
                   "Check the station card opens.", "Check name, connectors and status."],
                  "Tapping a favourite pin opens that station's card with connectors and status."),
    "HFV-005": _c(5, _M["HFV"], "Verify tapping the Favourite icon again shows all the charging stations again",
                  ("This case checks leaving the Favourite view. With only favourite stations shown, the user taps the "
                   "Favourite icon a second time. All charging station pins must come back on the map, in the same "
                   "area and zoom, and the Available and Nearby buttons must keep working as before."),
                  ["Tap the Favourite icon on the right side.", "Check only favourites are shown.",
                   "Tap the Favourite icon again.", "Check all station pins are back."],
                  "A second tap on the Favourite icon brings all station pins back on the map."),

    # ------------------------------------------------------------------ 8. Saved Route
    "HSR-001": _c(1, _M["HSR"], "Verify the route icon opens Saved Routes with the list or an empty state",
                  ("This case checks the route icon on the right side of the map. The user taps it. The Saved Routes "
                   "screen must open, listing each saved route with its name, start and destination, or showing a "
                   "clear message that no route is saved, together with the option to plan a new route. Back must "
                   "return to the map."),
                  ["Tap the route icon on the right side.", "Check Saved Routes opens.",
                   "Check the route list or empty message.", "Check the option to plan a new route."],
                  "Saved Routes opens with saved routes or an empty message, and offers a new route."),
    "HSR-002": _c(2, _M["HSR"], "Verify planning a route fills the start and suggests destinations",
                  ("This case checks planning a new route. From Saved Routes, the user starts a new route. The start "
                   "point must be filled with the current location, and typing a destination, for example Jaipur, "
                   "must show Google place suggestions. After choosing one, the app must show the route with the "
                   "charging stations available along the way."),
                  ["Open Saved Routes and start a new route.", "Check the start is the current location.",
                   "Type Jaipur as destination and pick it.", "Check the route and stations along it."],
                  "Start is pre-filled, destination suggestions appear, and the route shows stations on the way."),
    "HSR-003": _c(3, _M["HSR"], "Verify a planned route can be saved with a name and appears in the list",
                  ("This case checks saving a route for later. After planning a route, the user taps save and enters "
                   "a name such as Automation Test Route. The app must confirm the save, and the route must appear in "
                   "Saved Routes with its name, start and destination. The route is deleted again at the end of the "
                   "test so that the account stays clean."),
                  ["Plan a route to Jaipur.", "Tap save and enter Automation Test Route.",
                   "Open Saved Routes.", "Check the route is listed, then delete it."],
                  "Saved route appears in Saved Routes with its name, start and destination."),
    "HSR-004": _c(4, _M["HSR"], "Verify deleting a saved route asks for confirmation and removes it",
                  ("This case checks deleting a saved route. With a test route saved, the user chooses delete on it. "
                   "The app must ask for confirmation. Cancel must keep the route. Confirming must remove the route "
                   "from Saved Routes, and when no route is left the empty message must be shown. Only the route "
                   "created by the test is deleted."),
                  ["Save a test route first.", "Choose delete and tap Cancel.",
                   "Check the route is kept.", "Delete again and confirm."],
                  "Delete asks for confirmation; Cancel keeps the route and confirming removes it."),
    "HSR-005": _c(5, _M["HSR"], "Verify navigating a saved route opens Google Maps with the same destination",
                  ("This case checks starting navigation from a saved route. With a test route saved, the user chooses "
                   "navigate on it. Google Maps, or the phone's maps app, must open with directions to the same "
                   "destination as the saved route. The test only checks the destination and returns to the Charge_IN "
                   "app without starting the trip."),
                  ["Save a test route first.", "Choose navigate on the route.",
                   "Check Google Maps shows the same destination.", "Return to the Charge_IN app."],
                  "Google Maps opens with directions to the saved route's destination."),

    "HSR-006": _c(6, _M["HSR"], "Verify a saved route shows the charging stations available along that route",
                  ("This case checks the main use of a saved route. The user opens Saved Routes and opens a saved route, "
                   "such as Noida to Jaipur. The route must be drawn on the map with the charging stations along it "
                   "shown as pins, and each pin must open the station card with its status."),
                  ["Tap the route icon on the right side.", "Open the Noida to Jaipur saved route.",
                   "Check stations are shown along the route.", "Open one station and check its status."],
                  "Saved route is drawn with the charging stations along it, each opening its card."),

    # ------------------------------------------------------------------ 9. Charging Stations
    "HCS-001": _c(1, _M["HCS"], "Verify the Charging Stations icon opens the screen with the Availability list",
                  ("This case checks the Charging Stations icon on the right side of the map. The user taps it. The "
                   "Charging Stations screen must open with a dropdown set to Availability, the list of available "
                   "stations with name, distance and status, and a Show All Charging Stations button at the bottom."),
                  ["Tap the Charging Stations icon on the right.", "Check the dropdown shows Availability.",
                   "Check the available station list.", "Check the Show All Charging Stations button."],
                  "Charging Stations opens on Availability with available stations and a Show All button."),
    "HCS-002": _c(2, _M["HCS"], "Verify the Charging Stations dropdown offers Availability, Favourite, Frequently visited and Rating",
                  ("This case checks the choices on the Charging Stations screen. The user opens the dropdown at the "
                   "top. It must offer exactly four choices: Availability, Favourite, Frequently visited and Rating, "
                   "spelt correctly and readable. Choosing any of them must close the dropdown and show that choice in the field."),
                  ["Open the Charging Stations screen.", "Open the dropdown at the top.",
                   "Check the four choices and their spelling.", "Choose Rating and check the field."],
                  "Dropdown offers Availability, Favourite, Frequently visited and Rating, and shows the chosen one."),
    "HCS-003": _c(3, _M["HCS"], "Verify tapping a station in the list opens its details with connectors",
                  ("This case checks opening a station from the list. The user opens the Charging Stations list and "
                   "taps the first station. The station details must open with the same name, the address, the "
                   "connector types with their power and status, the price, and the action to start charging or "
                   "navigate. Back must return to the list in the same position."),
                  ["Open the Charging Stations list.", "Tap the first station.",
                   "Check name, connectors, power and price.", "Go back and check the list position."],
                  "Station details open with connectors, power, status and price; back returns to the list."),
    "HCS-004": _c(4, _M["HCS"], "Verify the back arrow on the station list returns to the Home map",
                  ("This case checks the way out of the Charging Stations list. The user opens the list from the right "
                   "side of the map and then taps the back arrow, and repeats it with the Android back key. Both must "
                   "return to the Home map with the same position, search text and filters as before, and the app "
                   "must not close."),
                  ["Open the Charging Stations list.", "Tap the back arrow.",
                   "Open the list again and press back.", "Check the map is unchanged."],
                  "Back arrow and back key both return to the unchanged Home map."),
    "HCS-005": _c(5, _M["HCS"], "Verify choosing Favourite on Charging Stations lists only the favourite stations",
                  ("This case checks the Favourite choice. The user opens the Charging Stations screen and chooses "
                   "Favourite in the dropdown. Only the stations marked as favourite by the user must be listed, with "
                   "their name, distance and status, matching the pins shown by the Favourite icon on the map."),
                  ["Open the Charging Stations screen.", "Choose Favourite in the dropdown.",
                   "Check only favourite stations are listed.", "Compare with the Favourite icon view."],
                  "Favourite choice lists only the user's favourite stations, matching the map."),
    "HCS-006": _c(6, _M["HCS"], "Verify choosing Frequently visited lists the stations the user has charged at",
                  ("This case checks the Frequently visited choice. The user opens the Charging Stations screen and "
                   "chooses Frequently visited. The stations where the account has charged before must be listed, "
                   "such as M&M testing from the Completed history, with the most visited station first, or a clear empty "
                   "message."),
                  ["Open the Charging Stations screen.", "Choose Frequently visited in the dropdown.",
                   "Check visited stations are listed.", "Compare with the Completed history."],
                  "Frequently visited lists the stations used before, matching the charging history."),
    "HCS-007": _c(7, _M["HCS"], "Verify choosing Rating lists the stations from the highest rating downwards",
                  ("This case checks the Rating choice. The user opens the Charging Stations screen and chooses Rating. "
                   "The stations must be listed with their star rating, from the highest rating at the top to the "
                   "lowest at the bottom, and any stations without a rating must come last in the list."),
                  ["Open the Charging Stations screen.", "Choose Rating in the dropdown.",
                   "Read the rating of the listed stations.", "Check ratings go from high to low."],
                  "Rating choice lists stations from the highest rating to the lowest."),
    "HCS-008": _c(8, _M["HCS"], "Verify Show All Charging Stations lists every station whatever its status",
                  ("This case checks the Show All Charging Stations button at the bottom of the screen. The user taps "
                   "it. Every station must be listed, including busy and unavailable ones, each with its name, "
                   "distance and status, so that the list is not limited by the current dropdown choice."),
                  ["Open the Charging Stations screen.", "Tap Show All Charging Stations.",
                   "Check busy and unavailable stations appear.", "Check each name, distance and status."],
                  "Show All lists every station, including busy and unavailable ones."),

    # ------------------------------------------------------------------ 10. Refresh
    "HRF-001": _c(1, _M["HRF"], "Verify Refresh reloads the station status and centres the map on the current location",
                  ("This case checks the Refresh icon on the right side of the map. The user moves the map to another "
                   "area and taps Refresh. A loading indicator may show briefly, the status of every station pin must "
                   "be reloaded, and the map must return to its default view focused on the user's current location."),
                  ["Move the map to another area.", "Tap Refresh on the right side.",
                   "Check the station pins reload.", "Check the map centres on the current location."],
                  "Station status reloads and the map returns to the default view at the current location."),
    "HRF-002": _c(2, _M["HRF"], "Verify Refresh shows the latest status colour of the stations",
                  ("This case checks that Refresh brings current data. The user notes the colour of a few station "
                   "pins, waits while a station changes status, for example when a charging session starts or ends, "
                   "and taps Refresh. The changed station must show its new status colour, and its card must show the "
                   "same new status."),
                  ["Note the colour of a few station pins.", "Wait for a station status to change.",
                   "Tap Refresh.", "Check the new colour and card status."],
                  "After Refresh, station pins and cards show the latest status."),
    "HRF-003": _c(3, _M["HRF"], "Verify Refresh keeps the active filters and the Available toggle",
                  ("This case checks that Refresh does not reset the user's choices. The user turns Available on, or "
                   "applies a connector filter, and then taps Refresh. After the reload, the same filter must still be "
                   "applied, only matching stations must be shown, and the Filter icon or the Available button must "
                   "still show that the filter is active."),
                  ["Turn Available on or apply a filter.", "Tap Refresh.",
                   "Check the filter is still applied.", "Check only matching stations show."],
                  "Applied filters and the Available toggle stay active after a Refresh."),

    # ------------------------------------------------------------------ 11. Location Icon
    "HLI-001": _c(1, _M["HLI"], "Verify the location icon centres the map on the phone's current location",
                  ("This case checks the current location icon at the bottom of the right side column. The user drags "
                   "the map far away from the current position and taps the location icon. The map must move back and "
                   "centre on the phone's current location, shown with the location marker, at a zoom level where "
                   "nearby stations can be seen."),
                  ["Drag the map far from the current position.", "Tap the location icon on the right.",
                   "Check the map centres on the current location.", "Check nearby stations are visible."],
                  "Map returns to and centres on the phone's current location."),
    "HLI-002": _c(2, _M["HLI"], "Verify the location icon asks for location access when it is not allowed",
                  ("This case checks the location icon without permission. Before the test, location access for the "
                   "app is denied or the phone location is switched off. The user taps the location icon. The app "
                   "must ask for location access or explain that location is needed, and must not crash or move the "
                   "map to a wrong place. Location is allowed again afterwards."),
                  ["Deny location for the app first.", "Tap the location icon.",
                   "Check a permission prompt or message.", "Allow location again afterwards."],
                  "Without location access, the app asks for it or explains it is needed, without crashing."),
    "HLI-003": _c(3, _M["HLI"], "Verify the location icon returns home after searching another place",
                  ("This case checks moving between a searched place and the user's own position. The user searches "
                   "for a distant city, for example Mumbai, and selects it so that the map moves there. The user then "
                   "taps the location icon. The map must return to the current location, and the station pins around "
                   "the user must be shown again."),
                  ["Search for Mumbai and select it.", "Check the map moves to Mumbai.",
                   "Tap the location icon.", "Check the map returns to the current location."],
                  "After a search, the location icon brings the map back to the current location."),
}

# Merged 2026-12-04: the automated Saved Routes checks SR-001..012 already cover these five, so they are
# kept here for reference only and are not part of the suite.
HOME_MERGED = {"HSR-001": "SR-001 / SR-002", "HSR-002": "SR-004 / SR-005", "HSR-003": "SR-008 / SR-009",
               "HSR-004": "SR-012", "HSR-005": "SR-011"}
for _tid in HOME_MERGED:
    HOME_QA.pop(_tid, None)

HOME_PENDING = {tid: PENDING_REASON for tid in HOME_QA}
