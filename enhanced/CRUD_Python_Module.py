from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self):
        # Connect to local MongoDB for development
        self.client = MongoClient(
            "mongodb://127.0.0.1:27017/"
        )

        # Access the Grazioso Salvare database
        self.database = self.client["aac"]
        self.collection = self.database["animals"]

    # Create a method to return the next available record number for use in the create method
            
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        if data is not None: 
            try:
                self.collection.insert_one(data)
                return True
            except Exception as e:
                print(f"Create error {e}")
                return False
        else: 
            raise Exception("Nothing to save, because data parameter is empty") 

    # Create method to implement the R in CRUD.
    def read(self, query):
        """Query documents from the animals collection"""
        if query is not None:
            try:
                data = self.collection.find(query)
                return list(data)
            except Exception as e:
                print(f"Read error: {e}")
                return []
        else:
            return []
        
    def update(self, query, new_values):
        """Update document(s) in animals collection"""
        if query is not None and new_values is not None:
            try:
                result = self.collection.update_many(query, new_values)
                return result.modified_count
            except Exception as e:
                print(f"Update error: {e}")
                return 0
        else:
            raise Exception("Update failed, because query or new_values parameter is empty")
            
    def delete(self, query):
        """Delete document(s) from animals collection"""
        if query is not None:
            try:
                result = self.collection.delete_many(query)
                return result.deleted_count
            except Exception as e:
                print(f"Delete error {e}")
                return 0
        else:
            raise Exception("Delete failed, because query parameter is empty")

    #Seach for animals with geographic radius
    def search_nearby(self, latitude, longitude, radius_miles, rescue_query=None):

        #Convert miles to meters for MongoDB
        radius_meters = radius_miles * 1609.344

        #construct geospatial query
        query = {
            "location" : {
                "$near": {
                    "$geometry": {
                        "type": "Point",
                        "coordinates": [longitude, latitude]
                    },
                    "$maxDistance": radius_meters
                }
            }
        }

        # Include existing rescue filters
        if rescue_query:
            query.update(rescue_query)

        #Return animals matching criteria 
        return list(self.collection.find(query))