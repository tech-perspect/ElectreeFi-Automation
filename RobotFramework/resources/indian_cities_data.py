"""
Indian Cities Test Data Provider for ElectreeFi / Charge_IN Automation
Generates realistic, unique, and valid geographic test profiles across Indian cities
with coordinates formatted to at least 8 decimal places.
"""

import random
import time
from datetime import datetime

INDIAN_CITY_PROFILES = [
    {
        "city": "Gurgaon",
        "state": "Haryana",
        "country": "India",
        "zone": "North",
        "postal_code": "122002",
        "address": "DLF Cyber City, Building 10, DLF Phase 2, Sector 24, Gurgaon",
        "latitude": 28.49062385,
        "longitude": 77.08883492,
    },
    {
        "city": "Noida",
        "state": "Uttar Pradesh",
        "country": "India",
        "zone": "North",
        "postal_code": "201309",
        "address": "Sector 62, Electronic City, Institutional Area, Noida",
        "latitude": 28.62798120,
        "longitude": 77.36485670,
    },
    {
        "city": "New Delhi",
        "state": "Delhi",
        "country": "India",
        "zone": "North",
        "postal_code": "110001",
        "address": "Connaught Place, Barakhamba Road, Inner Circle, New Delhi",
        "latitude": 28.63152410,
        "longitude": 77.21672150,
    },
    {
        "city": "Bengaluru",
        "state": "Karnataka",
        "country": "India",
        "zone": "South",
        "postal_code": "560066",
        "address": "ITPB, Whitefield Main Road, Pattandur Agrahara, Bengaluru",
        "latitude": 12.96981240,
        "longitude": 77.74998760,
    },
    {
        "city": "Pune",
        "state": "Maharashtra",
        "country": "India",
        "zone": "West",
        "postal_code": "411057",
        "address": "Hinjawadi Rajiv Gandhi Infotech Park, Phase 1, Pune",
        "latitude": 18.59127630,
        "longitude": 73.73891450,
    },
    {
        "city": "Mumbai",
        "state": "Maharashtra",
        "country": "India",
        "zone": "West",
        "postal_code": "400051",
        "address": "Bandra Kurla Complex, G Block, Bandra East, Mumbai",
        "latitude": 19.06642130,
        "longitude": 72.86873420,
    },
    {
        "city": "Hyderabad",
        "state": "Telangana",
        "country": "India",
        "zone": "South",
        "postal_code": "500081",
        "address": "HITEC City, Madhapur, Cyberabad, Hyderabad",
        "latitude": 17.44741280,
        "longitude": 78.37623040,
    },
    {
        "city": "Jaipur",
        "state": "Rajasthan",
        "country": "India",
        "zone": "North",
        "postal_code": "302017",
        "address": "Gaurav Tower Road, Malviya Nagar, Jaipur",
        "latitude": 26.85324560,
        "longitude": 75.80521430,
    },
    {
        "city": "Chandigarh",
        "state": "Chandigarh",
        "country": "India",
        "zone": "North",
        "postal_code": "160017",
        "address": "Sector 17 Plaza, City Centre, Sector 17, Chandigarh",
        "latitude": 30.73981240,
        "longitude": 76.78274150,
    },
    {
        "city": "Faridabad",
        "state": "Haryana",
        "country": "India",
        "zone": "North",
        "postal_code": "121007",
        "address": "Mathura Road, Sector 15A, Crown Plaza, Faridabad",
        "latitude": 28.40891230,
        "longitude": 77.31782340,
    }
]

def get_random_station_profile(preferred_city=None):
    """
    Returns a dynamic profile with unique names and codes.
    """
    ts = datetime.now().strftime("%H%M%S")
    
    if preferred_city:
        matched = [p for p in INDIAN_CITY_PROFILES if preferred_city.lower() in p["city"].lower()]
        profile = dict(matched[0] if matched else INDIAN_CITY_PROFILES[0])
    else:
        profile = dict(random.choice(INDIAN_CITY_PROFILES))
        
    profile["timestamp"] = ts
    profile["station_name"] = f"ChargeIN {profile['city']} Hub {ts}"
    profile["station_code"] = f"CIN{ts}"
    profile["charger_code"] = f"PCS{ts}"
    profile["serial_number"] = f"SNM{ts}"
    profile["latitude_str"] = f"{profile['latitude']:.8f}"
    profile["longitude_str"] = f"{profile['longitude']:.8f}"
    return profile
