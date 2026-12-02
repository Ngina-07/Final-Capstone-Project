
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

file_path = project_folder / "Data" / "raw" / "raw_listings.csv"

df = pd.read_csv(file_path)

# Check exact duplicate rows
print("\n--- EXACT DUPLICATES ---")
print("Number of duplicate rows:", df.duplicated().sum())

# Display duplicate records
duplicates = df[df.duplicated(keep=False)]
print(duplicates.to_string(index=False))

# Check duplicate listing URLs
print("\n--- DUPLICATE LISTING URLS ---")
print("Number of duplicate URLs:", df["listing_url"].duplicated().sum())

duplicate_urls = df[
    df["listing_url"].duplicated(keep=False)
]

print(duplicate_urls.to_string(index=False))

# Check number of unique listing URLs
print("\n--- UNIQUE LISTINGS ---")
print("Total rows:", len(df))
print("Unique listing URLs:", df["listing_url"].nunique())

print("\nDUPLICATE CHECK COMPLETE")
