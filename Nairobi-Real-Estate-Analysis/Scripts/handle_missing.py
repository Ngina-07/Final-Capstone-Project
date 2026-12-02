
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

input_file = project_folder / "Data" / "cleaned" / "nairobi_properties_cleaned.csv"

df = pd.read_csv(input_file)

print("--- MISSING VALUES BEFORE TREATMENT ---")
print(df.isnull().sum())

# Check missing values in important research columns
print("\n--- RESEARCH COLUMN MISSING VALUES ---")

research_columns = [
    "location",
    "price_kes",
    "size_sqft",
    "bedrooms",
    "property_type"
]

print(df[research_columns].isnull().sum())

# Save a report without changing the data
missing_report = df.isnull().sum().reset_index()
missing_report.columns = ["column", "missing_count"]

output_file = project_folder / "Data" / "cleaned" / "missing_values_report.csv"

missing_report.to_csv(output_file, index=False)

print("\nMissing values report saved!")
print(output_file)
