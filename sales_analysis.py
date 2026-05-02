import pandas as pd

# Real-style dataset
data = {
    "Product": ["Laptop", "Phone", "Tablet", "Laptop", "Phone", "Tablet"],
    "City": ["Stockholm", "Stockholm", "Stockholm", "Uppsala", "Uppsala", "Uppsala"],
    "Sales": [1200, 800, 400, 1000, 700, 300]
}

df = pd.DataFrame(data)

print("Data:")
print(df)

# Group by product
print("\nTotal sales by product:")
print(df.groupby("Product")["Sales"].sum())

# Group by city
print("\nTotal sales by city:")
print(df.groupby("City")["Sales"].sum())

# Best product
best = df.groupby("Product")["Sales"].sum().idxmax()
print("\nBest product:", best)