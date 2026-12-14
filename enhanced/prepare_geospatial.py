from pymongo import MongoClient, UpdateOne

#connect to local mongoDB database
client = MongoClient("mongodb://127.0.0.1:27017/")
collection = client["aac"]["animals"]

# Find animals that do not yet have GeoJSON locations
animals = collection.find(
    {"location": {"$exists": False}},
    {"location_lat": 1, "location_long": 1}
)

operations = []

for animal in animals:

    latitude = float(animal["location_lat"])
    longitude = float(animal["location_long"])

    #Create GeoJSON point
    location = {
        "type": "Point",
        "coordinates": [longitude, latitude]
    }

    operations.append(
        UpdateOne(
            {"_id": animal["_id"]},
            {"$set": {"location": location}}
        )
    )

    #update records in batches of 500
    if len(operations) >= 500:
        collection.bulk_write(operations)
        operations.clear()

#Update any remaining records
if operations:
    collection.bulk_write(operations)

print("Total animals:", collection.count_documents({}))
print("Animals with GeoJSON:", collection.count_documents({"location.type": "Point"}))

# Create geospatial index for location searches
index_name = collection.create_index(
    [("location", "2dsphere")]
)

print("Geospatial index created:", index_name)

# Verify the index exists
for index in collection.list_indexes():
    print(index["name"], index["key"])