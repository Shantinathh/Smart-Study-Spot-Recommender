from pymongo import MongoClient

# ✅ Correct Atlas connection string
MONGO_URI = "mongodb+srv://admin:admin123@cluster0.notdabx.mongodb.net/?retryWrites=true&w=majority"

try:
    client = MongoClient(MONGO_URI)

    db = client["study_spot"]
    collection = db["places"]

    # Create geospatial index
    collection.create_index([("location", "2dsphere")])

    print("✅ MongoDB Connected Successfully")

except Exception as e:
    print("❌ MongoDB Connection Error:", e)
    collection = None