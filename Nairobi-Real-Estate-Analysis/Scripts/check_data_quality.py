
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

file_path = project_folder / "Data" / "raw" / "raw_listings.csv"

df = pd.read_csv(file_path)

# 1. Display exact duplicate records
print("\n--- DUPLICATE RECORDS ---")
print(df[df.duplicated(keep=False)])

# 2. Check duplicate listing URLs
print("\n--- DUPLICATE LISTING URLS ---")
print(df[df.duplicated(subset="listing_url", keep=False)])

# 3. Check largest properties
print("\n--- 10 LARGEST PROPERTIES ---")
print(
    df.nlargest(10, "size_sqft")[
        ["location", "property_type", "size_sqft", "price_kes"]
    ]
)

# 4. Check most expensive properties
print("\n--- 10 MOST EXPENSIVE PROPERTIES ---")
print(
    df.nlargest(10, "price_kes")[
        ["location", "property_type", "bedrooms", "size_sqft", "price_kes"]
    ]
)

# 5. Check property types
print("\n--- PROPERTY TYPES ---")
print(df["property_type"].value_counts())

# 6. Check listing dates
print("\n--- LISTING DATES ---")
print(df["listing_date"].value_counts())

print("\nQUALITY CHECK COMPLETE")
