import requests
import pandas as pd
import os

# Create output folder if it doesn't exist
os.makedirs("data/raw/live_navs", exist_ok=True)

schemes = {
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

for scheme_name, scheme_code in schemes.items():

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        print(f"\nFetching {scheme_name}...")

        print("Scheme Name :", data["meta"]["scheme_name"])

        nav_df = pd.DataFrame(data["data"])

        output_file = f"data/raw/live_navs/{scheme_name}.csv"

        nav_df.to_csv(output_file, index=False)

        print(f"Saved -> {output_file}")

    else:

        print(f"Failed for {scheme_name}")