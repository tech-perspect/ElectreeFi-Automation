"""
Charge_IN FAQ's page content as reviewed on 2026-12-03 (app 1.0.10, staging page FAQ.html).
The FAQ device checks compare the text shown in the app with this baseline, word for word
(whitespace-insensitive). Update it only after a reviewed content change.
"""

FAQ_TITLE = "FAQs (Charge_iN by Mahindra)"

FAQ_SECTIONS = [
    ('Introduction:', [
        ('What is Charge_iN by Mahindra?',
         'Charge_iN by Mahindra is developing a cutting-edge public EV charging network across India to make electric mobility seamless and hassle-free. The Charge_iN app offers intelligent features such as trip planning, digital payments, and slot reservations, all within an intuitive user interface and experience. This initiative prioritizes ultrafast, safe, and reliable charging to reduce range anxiety and accelerate EV adoption nationwide.'),
        ('Are the stations 24*7 available',
         'Most of our charging stations are operational 24x7. However, availability may vary based on location-specific access and operating hours.'),
        ('What is a Captive/Restricted Station?',
         'These EV Charging stations are privately owned charging stations (e.g., in offices ) with limited access to specific users.'),
        ('Why are location pins shown in different colors on the map view?',
         'The colors indicate the status of the station/connectors: Green: At least one connector is available Amber: All connectors are occupied Grey: Station is temporarily unavailable'),
        ('How do I find the nearest available Charge_iN EV charging station?',
         'Please follow these steps: Go to "Nearby Stations" tab on the home page having a map view. Nearby charging stations will appear on the screen. Swipe through the cards or the visible locations pins to explore and select your preferred station.'),
        ('How can I add my vehicle in the app?',
         'On the home page, tap ‘More’ in the bottom navigation bar. Then tap your user profile (displayed as your name), select ‘Manage Vehicle,’ and add or delete vehicles as needed.'),
    ]),
    ('Planning and Booking:', [
        ('Can I book a charging slot in advance?',
         'Yes, you can reserve a slot using the reservation option in the app. After selecting a location and connector, tap the calendar + car icon on the top-right corner of the booking screen to reserve for a specific date and time.'),
        ('Is there a fee for making a future reservation?',
         'No, there is no upfront fee to reserve a slot as of now. However, if you’re unable to visit the station at the reserved time, we recommend cancelling the reservation to free up the slot for other users.'),
    ]),
    ('Payments and Wallet:', [
        ('How do I add money to my Charge_iN wallet?',
         'Go to the Wallet icon on home page. Tap on "top up" icon Enter the amount and proceed to payment pay. Select your preferred payment method and complete the transaction'),
        ('What payment methods are accepted?',
         'We accept all major payment options including credit/debit cards, net banking, and UPI for loading the wallet.'),
        ('Can I pay with cash for my charging session?',
         'No, payments must be made through the digital payment options available in the app.'),
        ('Is there a minimum wallet balance required for start of Charging?',
         'Yes, a minimum wallet balance of ₹100 is required to initiate EV charging. Additionally, we block 1.2 times the estimated charging amount to begin the session. For example, if you plan to charge for ₹1,000 (including GST), your wallet must have a minimum balance of ₹1,200 (including GST).'),
    ]),
    ('Charging Process:', [
        ('How do I start my charging session?',
         'Select your preferred charging station represented through the slider card or location pin. Choose preferred connector Select a billing unit—Time, SoC, Amount, or Energy Dispensed (in kWh). Review your booking and proceed to payment. You may need to recharge your wallet if the balance is low. Post completion of the transaction, you may View your recent transactions in the ‘Bookings’ section at home page.'),
        ('How long does it take to charge?',
         'Charge_iN aims to deliver an ultra-fast charging experience using high-speed chargers. However, actual charging time depends on factors such as vehicle’s demand for appropriate power basis its BMS (Battery Management System) etc.'),
        ('Can I see the state of charge of my EV during charging?',
         'Yes, the app displays the live state of charge (SoC) of the EV battery throughout the charging session.'),
        ('What is the difference between estimated price and actual price?',
         'Estimated price may vary from the actual cost due to factors like vehicle type, battery condition, and charging behaviour. The final amount is based on actual energy consumed, and the wallet is debited accordingly.'),
    ]),
    ('During Charging:', [
        ('Can I park at a charging station without charging my vehicle?',
         'No, parking at a charging station is strictly reserved for active charging sessions. Idle parking without charging may lead to penalties or towing, as it blocks access for other EV users. Please use the space only while your vehicle is actively charging.'),
        ('What should I do if an ICE (Internal Combustion Engine) vehicle is parked at a charging spot?',
         'If an ICE vehicle is blocking the charging station, please request assistance from the location partner/owner or their staff. If the issue persists, contact our 24x7 customer support for help in resolving the situation.'),
        ('What should I do if an EV is fully charged but hasn’t been removed from the charging spot?',
         'If a vehicle remains parked after reaching 100% charge and the owner is not traceable, please notify the location staff. If no assistance is available, contact our 24x7 customer support. We’ll coordinate with the location partner to help resolve the issue and ensure fair access for all users.'),
        ('What are the responsibilities and obligations of location partners at EV charging stations?',
         'Location partners are required to ensure smooth and uninterrupted access to EV charging facilities for all users. They are not permitted to prevent or restrict customers from charging their vehicles under any circumstances, provided the customer is following standard usage protocols. In case of any misbehaviour, misconduct, or obstruction by the location partner or their staff, users are encouraged to report the incident immediately through the app’s support section. Mahindra reserves the right to take appropriate action, including delisting the location, to maintain a safe and customer-friendly charging experience.'),
        ('What should I do in case of an emergency or fire at the charging station?',
         'In case of fire or any emergency, immediately move away from the charging area and alert nearby personnel (like location partner). Contact the call centre operations on Phone:- 918069236278 , Email:- CHARGEINHELP@mahindra.com for 24x7 support. If safe to do so, activate any emergency stop button at the station and contact local emergency services. You can directly dial: 101 for Fire Services 102 for Ambulance Services For quick access to any emergency—fire, medical, or police—112 is the recommended number to remember and use nationwide.'),
    ]),
    ('Support and Troubleshooting:', [
        ('What are the customer support or call centre numbers?',
         'For any assistance related to charging, app usage, or issue resolution, you can reach Mahindra customer care at Phone:- 918069236278 , Email:- CHARGEINHELP@mahindra.com Support is available 24x7 to ensure a seamless experience for all users'),
        ('What should I do if a charging station is down or not working?',
         'In the rare event that a charging station is non-operational, please report the issue by calling our 24x7 customer support. We’ll thrive to resolve it as quickly as possible.'),
        ('What happens if I’m charged but the session doesn’t start?',
         'If payment is deducted but the session fails to initiate due to a system error, an automatic refund will be processed to your original payment method or in-app wallet within 7 business days.'),
        ('What if the charger is offline or under maintenance after booking?',
         'If the charger is unavailable after a confirmed booking, the system will automatically initiate a refund—no manual request required.'),
        ('What should I do if I forget or leave behind a valuable item at a charging station?',
         'Users are responsible for their personal belongings at the charging stations. However, if you’ve left something behind, you can report it through the Charge_iN app. We’ll coordinate with the location partner on a best-effort basis to help recover the item, though retrieval cannot be guaranteed.'),
        ('What should I do if I have a complaint or query related to my Mahindra vehicle?',
         'For any vehicle-related concerns, please refer to the customer care contact details provided in your vehicle’s owner manual or visit the official Mahindra website. Dedicated support numbers and service channels are available there to assist you.'),
    ]),
    ('Post-Charging and Billing:', [
        ('How will I receive invoice after a charging session?',
         'A GST invoice will be available in the ‘Bookings’ section. Go to the ‘Completed’ tab, select the transaction, and tap ‘View Invoice’ to display and download it.'),
        ('How can I provide feedback on my charging experience?',
         'You can leave feedback in the ‘Reviews’ section of the EV charging station’s page. You may rate the experience out of 5 stars (5 being the best experience) & you may also leave comments.'),
    ]),
    ('Refunds:', [
        ('How can I request a refund?',
         'Please review Charge_iN’s return and refund policy to understand refund eligibility. If eligible, navigate to the Support section in the Charge_iN app, or contact our support team via email or phone with your transaction ID, date, and reason. All requests will be evaluated in accordance with the return and refund policy agreed upon in the Charge_iN app.'),
        ('When will I receive my refund?',
         'Approved refunds are typically processed within 7 business days. Timelines may vary based on your payment method and bank.'),
    ]),
]
