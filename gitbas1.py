# A list of products (dictionaries)
inventory = [
    {"name": "Coffee", "stock": 10},
    {"name": "Sugar", "stock": 2},
    {"name": "Milk", "stock": 5}
]

# Loop through and check for low stock
for item in inventory:
    if item["stock"] < 3:
        print(f"Warning: {item['name']} is almost empty!")