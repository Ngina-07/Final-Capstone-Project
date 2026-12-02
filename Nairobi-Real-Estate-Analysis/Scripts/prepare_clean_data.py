
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

input_file = (
    project_folder / "Data" / "cleaned" /
    "nairobi_properties_cleaned.csv"
)

df = pd.read_csv(input_file)

# Keep missing bedroom and bathroom values as missing
# They will be excluded only when relevant to an analysis.

# Convert listing date to datetime
df["listing_date"] = pd.to_datetime(
    df["listing_date"], errors="coerce"
)

# Check final missing values
print("--- FINAL MISSING VALUES ---")
print(df.isnull().sum())

# Check duplicate rows
print("\n--- DUPLICATE CHECK ---")
print("Duplicates:", df.duplicated().sum())

# Save analysis-ready dataset
output_file = (
    project_folder / "Data" / "cleaned" /
    "nairobi_properties_analysis_ready.csv"
)

df.to_csv(output_file, index=False)

print("\nAnalysis-ready dataset saved!")
print("Dataset shape:", df.shape)
print("File:", output_file)
