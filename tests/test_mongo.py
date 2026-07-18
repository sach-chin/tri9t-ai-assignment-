from app.database.mongo import generation_collection

generation_collection.insert_one({
    "test": "MongoDB Connected Successfully"
})

print("MongoDB Working!")