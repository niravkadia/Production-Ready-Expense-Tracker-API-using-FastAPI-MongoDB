from pymongo import MongoClient
import os

MONGO_URL = "mongodb://localhost:27017"
client = MongoClient(MONGO_URL)
db = client["expense_tracker_db"]
expense_collection = db["expenses"]