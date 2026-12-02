
import pandas as pd
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Load cleaned dataset
file_path = (
    project_folder / "Data" / "cleaned" /
    "nairobi_properties_analysis_ready.csv"
)

df = pd.read_csv(file_path)

# Calculate average and median prices by neighbourhood
neighbourhood_analysis = (
    df.groupby("location")["price_kes"]
    .agg(
        average_price="mean",
        median_price="median",
        number_of_listings="count"
    )
    .reset_index()
)

# Sort from highest to lowest average price
neighbourhood_analysis = neighbourhood_analysis.sort_values(
    by="average_price",
    ascending=False
)

print("\n--- AVERAGE PROPERTY PRICES BY NEIGHBOURHOOD ---")

print(
    neighbourhood_analysis.to_string(
        index=False,
        formatters={
            "average_price": "KSh {:,.0f}".format,
            "median_price": "KSh {:,.0f}".format
        }
    )
)

print("\n--- FIVE MOST EXPENSIVE NEIGHBOURHOODS ---")
print(neighbourhood_analysis.head(5).to_string(index=False))

print("\n--- FIVE MOST AFFORDABLE NEIGHBOURHOODS ---")
print(
    neighbourhood_analysis.tail(5)
    .sort_values("average_price")
    .to_string(index=False)
)

# Save results
output_folder = project_folder / "Data" / "cleaned"
output_file = output_folder / "neighbourhood_price_analysis.csv"

neighbourhood_analysis.to_csv(output_file, index=False)

print("\nAnalysis saved successfully!")
print(output_file)
