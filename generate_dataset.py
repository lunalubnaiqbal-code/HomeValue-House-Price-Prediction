
import pandas as pd
import numpy as np
import os

np.random.seed(42)

locations = {
    "Kannur": 4500,
    "Kozhikode": 5500,
    "Kochi": 7500,
    "Thiruvananthapuram": 6500,
    "Mangalore": 5000,
    "Bangalore": 8500,
    "Chennai": 7500,
    "Mumbai": 15000,
    "Delhi": 10000,
    "Thrissur": 4800
}

rows = []

for i in range(3000):
    location = np.random.choice(list(locations.keys()))
    area = np.random.randint(500, 4000)
    bhk = np.random.randint(1, 6)
    bathrooms = np.random.randint(1, 5)
    age = np.random.randint(0, 31)

    furnishing = np.random.choice([
        "Furnished",
        "Semi-Furnished",
        "Unfurnished"
    ])

    base_price = area * locations[location]

    furnishing_factor = {
        "Furnished": 1.12,
        "Semi-Furnished": 1.05,
        "Unfurnished": 1.0
    }

    price = (
        base_price
        * furnishing_factor[furnishing]
        * (1 + (bhk - 2) * 0.04)
        * (1 + (bathrooms - 2) * 0.02)
        * (1 - age * 0.005)
    )

    price += np.random.normal(0, price * 0.05)

    rows.append([
        location, area, bhk, bathrooms,
        age, furnishing, max(0, price)
    ])

df = pd.DataFrame(rows, columns=[
    "location",
    "area",
    "bhk",
    "bathrooms",
    "age",
    "furnishing",
    "price"
])

os.makedirs("dataset", exist_ok=True)

df.to_csv("dataset/house_prices.csv", index=False)

print("Dataset created successfully!")
print("Total records:", len(df))
print(df.head())
