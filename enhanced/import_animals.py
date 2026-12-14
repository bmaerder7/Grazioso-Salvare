import csv
from pymongo import MongoClient

client = MongoClient("mongodb://127.0.0.1:27017/")
collection = client["aac"]["animals"]

with open("aac_shelter_outcomes.csv",
          newline="", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file)
    records = []

    for record in reader:
        # Convert numeric fields for database queries
        for field in (
            "age_upon_outcome_in_weeks",
            "location_lat",
            "location_long"
        ):
            if field in record:
                value = record[field].strip()
                record[field] = float(value) if value else None

        records.append(record)

if collection.count_documents({}) == 0 and records:
    collection.insert_many(records)
    print("Imported", len(records), "animal records.")
else:
    print("Import skipped: collection already contains data"
          " or CSV is empty.")

print("Database:", collection.database.name)
print("Collection:", collection.name)
print("Total records:", collection.count_documents({}))