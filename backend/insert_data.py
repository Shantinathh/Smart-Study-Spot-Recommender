import json
import os
from pymongo import MongoClient

# 🔗 Replace with your MongoDB connection string
MONGO_URL = "mongodb://admin:admin123@ac-zyygsbi-shard-00-00.notdabx.mongodb.net:27017,ac-zyygsbi-shard-00-01.notdabx.mongodb.net:27017,ac-zyygsbi-shard-00-02.notdabx.mongodb.net:27017/?ssl=true&replicaSet=atlas-dc26re-shard-0&authSource=admin&appName=Cluster0"

client = MongoClient(MONGO_URL)

db = client["study_spot"]
collection = db["places"]

# 📂 Load JSON data
base_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(base_dir, "..", "data", "places.json")

with open(data_path, "r") as f:
    places = json.load(f)

# 🧹 Clear old data
collection.delete_many({})

# ✅ Insert new data (already in correct format)
collection.insert_many(places)

print("✅ Data inserted successfully!")
print(f"📊 Total inserted: {len(places)}")