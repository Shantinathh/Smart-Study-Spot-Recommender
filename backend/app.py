from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from backend.database import collection
from backend.utils import haversine
import pickle
import os

app = FastAPI()

# ✅ CORS FIX (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Load ML model
base_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(base_dir, "..", "model", "model.pkl")

with open(model_path, "rb") as f:
    model = pickle.load(f)


@app.get("/")
def home():
    return {"message": "Study Spot Recommender API is running 🚀"}


@app.get("/recommend")
def recommend(
    lat: float = Query(...),
    lon: float = Query(...),
    preference: str = "balanced"
):
    try:
        # 🎯 Preference weights
        if preference == "quiet":
            w_rating, w_wifi, w_noise, w_crowd = 0.2, 0.1, 0.5, 0.2
        elif preference == "wifi":
            w_rating, w_wifi, w_noise, w_crowd = 0.2, 0.5, 0.1, 0.2
        elif preference == "less_crowd":
            w_rating, w_wifi, w_noise, w_crowd = 0.2, 0.1, 0.2, 0.5
        else:  # balanced
            w_rating, w_wifi, w_noise, w_crowd = 0.4, 0.2, 0.2, 0.2

        # 🔥 Geo query (with safe fallback)
        try:
            places = collection.find({
                "location": {
                    "$near": {
                        "$geometry": {
                            "type": "Point",
                            "coordinates": [lon, lat]
                        },
                        "$maxDistance": 20000  # 20 km
                    }
                }
            })
        except Exception as e:
            print("⚠️ Geo query failed, using fallback:", e)
            places = collection.find()

        results = []

        for place in places:
            try:
                coords = place["location"]["coordinates"]
                p_lon, p_lat = coords[0], coords[1]

                distance = haversine(lat, lon, p_lat, p_lon)

                rating = place.get("rating", 3)
                wifi = place.get("wifi", 0.5)
                noise = place.get("noise", 0.5)
                crowd = place.get("crowd", 0.5)

                # 🤖 ML prediction
                features = [[rating, wifi, noise, crowd]]
                ml_score = model.predict(features)[0]

                # 🧠 Rule-based score
                rule_score = (
                    w_rating * rating +
                    w_wifi * wifi +
                    w_noise * (1 - noise) +
                    w_crowd * (1 - crowd)
                )

                # 🎯 Final score
                final_score = (
                    0.6 * ml_score +
                    0.4 * rule_score -
                    (0.1 * distance)
                )

                results.append({
                    "name": place.get("name", "Unknown"),
                    "distance_km": round(distance, 2),
                    "rating": rating,
                    "wifi": wifi,
                    "noise": noise,
                    "crowd": crowd,
                    "score": round(final_score, 3)
                })

            except Exception as e:
                print("Error processing place:", e)

        # 🔽 Sort by score
        results = sorted(results, key=lambda x: x["score"], reverse=True)

        return results[:10]

    except Exception as e:
        print("🔥 ERROR:", e)
        return {"error": "Something went wrong"}