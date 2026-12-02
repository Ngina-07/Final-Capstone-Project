
import pandas as pd
from pathlib import Path

# Project directory
project_folder = Path(__file__).resolve().parent.parent

# Load original dataset
file_path = project_folder / "Data" / "raw" / "raw_listings.csv"

df = pd.read_csv(file_path)

# Inspect dataset
print("DATASET OVERVIEW")
print("================")

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst five records:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated().sum())

print("\nNumerical summary:")
print(df.describe())

print("\nInspection completed!")
