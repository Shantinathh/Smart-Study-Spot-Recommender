import json
import os
import pickle
import numpy as np
from sklearn.ensemble import RandomForestRegressor

# Load data
base_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(base_dir, "..", "data", "places.json")

with open(data_path, "r") as f:
    data = json.load(f)

X = []
y = []

for place in data:
    rating = place.get("rating", 3)
    wifi = place.get("wifi", 0.5)
    noise = place.get("noise", 0.5)
    crowd = place.get("crowd", 0.5)

    X.append([rating, wifi, noise, crowd])

    # Target = good place score
    score = rating + wifi - noise - crowd
    y.append(score)

X = np.array(X)
y = np.array(y)

# Train model
model = RandomForestRegressor()
model.fit(X, y)

# Save model
model_dir = os.path.join(base_dir, "..", "model")
os.makedirs(model_dir, exist_ok=True)

model_path = os.path.join(model_dir, "model.pkl")

with open(model_path, "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved successfully!")