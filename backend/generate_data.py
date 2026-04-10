import json
import random
import os

# 🌍 Multiple cities (lat, lon)
CITIES = [
    ("Bangalore", 12.9716, 77.5946),
    ("Delhi", 28.7041, 77.1025),
    ("Mumbai", 19.0760, 72.8777),
    ("Chennai", 13.0827, 80.2707),
    ("Hyderabad", 17.3850, 78.4867),
    ("New York", 40.7128, -74.0060),
    ("London", 51.5074, -0.1278),
    ("Paris", 48.8566, 2.3522)
]

NUM_PLACES_PER_CITY = 30


def generate_place(city_name, base_lat, base_lon, i):
    # small random spread (~5km)
    lat = base_lat + random.uniform(-0.05, 0.05)
    lon = base_lon + random.uniform(-0.05, 0.05)

    return {
        "name": f"{city_name}_Place_{i}",

        "rating": round(random.uniform(3.0, 5.0), 1),
        "wifi": round(random.uniform(0, 1), 2),
        "noise": round(random.uniform(0, 1), 2),
        "crowd": round(random.uniform(0, 1), 2),

        # 🌍 GeoJSON format (VERY IMPORTANT)
        "location": {
            "type": "Point",
            "coordinates": [lon, lat]  # longitude first
        }
    }


def main():
    places = []

    for city_name, lat, lon in CITIES:
        for i in range(NUM_PLACES_PER_CITY):
            places.append(generate_place(city_name, lat, lon, i))

    # Save path
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(base_dir, "..", "data", "places.json")

    os.makedirs(os.path.dirname(data_path), exist_ok=True)

    with open(data_path, "w") as f:
        json.dump(places, f, indent=4)

    print(f"✅ Generated {len(places)} places across {len(CITIES)} cities")
    print(f"📁 Saved to: {data_path}")


if __name__ == "__main__":
    main()