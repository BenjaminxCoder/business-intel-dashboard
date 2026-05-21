import requests
import pandas as pd
from datetime import datetime


def fetch_businesses(category: str, city: str, max_results: int = 50):
    """
    Fetch business data from OpenStreetMap via Overpass API.
    Categories: restaurant, cafe, bar, shop, hotel, gym, pharmacy
    """

    overpass_url = "https://overpass-api.de/api/interpreter"

    query = f"""
    [out:json][timeout:25];
    area[name="{city}"]->.searchArea;
    (
      node["amenity"="{category}"](area.searchArea);
      way["amenity"="{category}"](area.searchArea);
    );
    out body;
    >;
    out skel qt;
    """

    print(f"Fetching {category} businesses in {city}...")

    headers = {
    "User-Agent": "BusinessIntelDashboard/1.0 (dev.benML@outlook.com)"
    }
    response = requests.post(overpass_url, data=query, headers=headers)

    if response.status_code != 200:
        print(f"Error: {response.status_code}")
        return []

    data = response.json()
    businesses = []

    for element in data["elements"][:max_results]:
        tags = element.get("tags", {})
        name = tags.get("name")

        if not name:
            continue

        businesses.append({
            "name": name,
            "category": category,
            "city": city,
            "address": tags.get("addr:street", "N/A"),
            "housenumber": tags.get("addr:housenumber", ""),
            "phone": tags.get("phone", "N/A"),
            "website": tags.get("website", "N/A"),
            "opening_hours": tags.get("opening_hours", "N/A"),
            "lat": element.get("lat", "N/A"),
            "lon": element.get("lon", "N/A"),
            "scraped_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

    print(f"Found {len(businesses)} businesses")
    return businesses


def save_to_csv(businesses: list, category: str, city: str):
    if not businesses:
        print("No data to save.")
        return None

    df = pd.DataFrame(businesses)
    filename = f"data_{category}_{city}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv".replace(" ", "_")
    df.to_csv(filename, index=False)
    print(f"Saved to {filename}")
    return filename


if __name__ == "__main__":
    businesses = fetch_businesses("restaurant", "Seattle", max_results=50)
    save_to_csv(businesses, "restaurant", "Seattle")