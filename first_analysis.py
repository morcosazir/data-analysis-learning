import pandas as pd

# Create simple dataset
data = {
    "Name": ["Ali", "Sara", "John", "Lina"],
    "Age": [20, 25, 30, 22],
    "Salary": [2000, 3000, 4000, 2500]
}

df = pd.DataFrame(data)

# Show data
print("Data:")
print(df)

# Basic analysis
print("\nAverage Age:", df["Age"].mean())
print("Max Salary:", df["Salary"].max())
print("Min Salary:", df["Salary"].min())