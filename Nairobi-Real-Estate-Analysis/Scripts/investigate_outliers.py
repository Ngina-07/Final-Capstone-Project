
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "Data" / "raw" / "raw_listings.csv"

df = pd.read_csv(file_path)

# Investigate unusually small and large properties
print("\n--- UNUSUAL PROPERTY SIZES ---")

unusual_sizes = df[
    (df["size_sqft"] < 100) |
    (df["size_sqft"] > 10000)
]

print(
    unusual_sizes[
        ["location", "property_type", "size_sqft",
         "price_kes", "listing_url"]
    ].to_string(index=False)
)

# Investigate expensive properties
print("\n--- PROPERTIES ABOVE KSH 80 MILLION ---")

expensive = df[df["price_kes"] > 80000000]

print(
    expensive[
        ["location", "property_type", "bedrooms",
         "size_sqft", "price_kes", "listing_url"]
    ].to_string(index=False)
)

# Calculate advertised price per square foot
df["price_per_sqft"] = df["price_kes"] / df["size_sqft"]

print("\n--- HIGHEST PRICE PER SQUARE FOOT ---")

print(
    df.nlargest(10, "price_per_sqft")[
        ["location", "property_type", "size_sqft",
         "price_kes", "price_per_sqft"]
    ].to_string(index=False)
)
