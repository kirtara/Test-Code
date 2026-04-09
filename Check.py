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

# Print full DataFrame
print("Full Data:")
print(df)

# --- NEW LINES ADDED BELOW ---

# Show first 2 rows
print("\nFirst 2 rows:")
print(df.head(2))

# Calculate average salary
avg_salary = df["salary"].mean()
print("\nAverage Salary:", avg_salary)

# Filter people with salary > 55000
high_salary = df[df["salary"] > 55000]
print("\nHigh Salary Employees:")
print(high_salary)
