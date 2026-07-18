from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

mongo_db = client["tri9t_ai"]

generation_collection = mongo_db["generated_testcases"]