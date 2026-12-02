
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

input_file = (
    project_folder / "Data" / "cleaned" /
    "nairobi_properties_analysis_ready.csv"
)

df = pd.read_csv(input_file)

# Flag unusually small or large property sizes
df["size_review"] = "Normal"

df.loc[df["size_sqft"] < 100, "size_review"] = "Review - Small size"

df.loc[df["size_sqft"] > 10000, "size_review"] = "Review - Large size"

# Display flagged records
flagged = df[df["size_review"] != "Normal"]

print("--- PROPERTY SIZE REVIEW ---")
print(
    flagged[
        ["location", "property_type", "size_sqft",
         "price_kes", "size_review"]
    ].to_string(index=False)
)

print("\nNumber of flagged records:", len(flagged))

print("\nSize review summary:")
print(df["size_review"].value_counts())

# Save a separate file with review flags
output_file = (
    project_folder / "Data" / "cleaned" /
    "nairobi_properties_size_review.csv"
)

df.to_csv(output_file, index=False)

print("\nSize review file saved successfully!")
