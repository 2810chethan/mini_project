import random
import csv

names = ["Amit", "Ravi", "Sita", "John", "Priya"]
foods = ["Biryani", "Pizza", "Burger", "Dosa", "Fried Rice"]
cities = ["Hyderabad", "Chennai", "Bangalore"]

with open("food_orders.csv", "w", newline="") as f:
    writer = csv.writer(f)
    
    writer.writerow(["Name", "Age", "City", "Food", "Price", "Rating"])

    for i in range(100):
        writer.writerow([
            random.choice(names),
            random.randint(18, 50),
            random.choice(cities),
            random.choice(foods),
            random.randint(100, 500),
            round(random.uniform(1, 5), 1)
        ])

print("Dataset created successfully!")