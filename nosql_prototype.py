from pymongo import MongoClient

# 1. Connect to local MongoDB instance
client = MongoClient("mongodb://localhost:27017/")
db = client["zict_product_catalog"]
collection = db["products"]

# Clear any previous test entries for a clean run
collection.delete_many({})

print("--- 1. CREATE (Adding Sample Data) ---")
product1 = {
    "product_id": "P001",
    "name": "Wireless Gaming Mouse",
    "category": "Electronics",
    "price": 45.99,
    "specs": {"dpi": 16000, "battery_life": "60 hours"},
    "tags": ["gaming", "wireless"]
}
product2 = {
    "product_id": "P002",
    "name": "Mechanical Keyboard",
    "category": "Electronics",
    "price": 89.99,
    "features": ["RGB Backlit", "Blue Switches"]
}
collection.insert_many([product1, product2])
print("Sample products inserted successfully.")

print("\n--- 2. RETRIEVE (Reading Data) ---")
for prod in collection.find():
    print(prod)

print("\n--- 3. UPDATE (Modifying Data) ---")
collection.update_one(
    {"product_id": "P001"},
    {"$set": {"price": 39.99, "in_stock": True}}
)
updated_prod = collection.find_one({"product_id": "P001"})
print("Updated Product P001:", updated_prod)

print("\n--- 4. DELETE (Removing Data) ---")
collection.delete_one({"product_id": "P002"})
print("Remaining products in catalog:")
for prod in collection.find():
    print(prod["name"])
