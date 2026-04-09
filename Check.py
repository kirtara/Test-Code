import pandas as pd

# Create data
data = {
    "name": ["Alice", "Bob", "Charlie","Rob"],
    "age": [25, 30, 35],
    "salary": [50000, 60000, 70000]
}

# Store data in a DataFrame
df = pd.DataFrame(data)

# Print the DataFrame
print(df)
