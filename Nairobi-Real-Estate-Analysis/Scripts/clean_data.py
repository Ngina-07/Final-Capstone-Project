
import pandas as pd
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Load original dataset
input_file = project_folder / "Data" / "raw" / "raw_listings.csv"

df = pd.read_csv(input_file)

print("Original dataset:", df.shape)

# Remove exact duplicate records
df_clean = df.drop_duplicates()

print("Dataset after removing duplicates:", df_clean.shape)

# Create cleaned data folder
output_folder = project_folder / "Data" / "cleaned"
output_folder.mkdir(parents=True, exist_ok=True)

# Save cleaned dataset
output_file = output_folder / "nairobi_properties_cleaned.csv"

df_clean.to_csv(output_file, index=False)

print("\nCleaned dataset saved successfully!")
print("Saved location:", output_file)

print("\nRemaining duplicate rows:")
print(df_clean.duplicated().sum())
