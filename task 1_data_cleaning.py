import pandas as pd
import numpy as np
import os
print("Current folder:",os.getcwd())

# Load dataset
df = pd.read_csv("data.csv")

print("Original Data:")
print(df)

# -------------------------
# 1. Remove duplicates
# -------------------------
df = df.drop_duplicates()

# -------------------------
# 2. Handle missing values
# -------------------------
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Salary'] = df['Salary'].fillna(df['Salary'].median())

# Fill missing text values
df['Email'] = df['Email'].fillna("unknown@email.com")

# -------------------------
# 3. Fix inconsistent formats
# -------------------------
df['Email'] = df['Email'].str.lower()

# -------------------------
# 4. Structural validation
# -------------------------
# Ensure Age and Salary are numeric
df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')

# Remove invalid rows if needed
df = df.dropna()

# -------------------------
# Final cleaned data
# -------------------------
print("\nCleaned Data:")
print(df)

# Save cleaned file
df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned data saved successfully!")