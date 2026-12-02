
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Locate the project folder
project_folder = Path(__file__).resolve().parent.parent

# Load the analysis-ready dataset
file_path = (
    project_folder
    / "Data"
    / "cleaned"
    / "nairobi_properties_analysis_ready.csv"
)

df = pd.read_csv(file_path)

# Convert columns to numeric values
df["bedrooms"] = pd.to_numeric(df["bedrooms"], errors="coerce")
df["price_kes"] = pd.to_numeric(df["price_kes"], errors="coerce")

# Remove records with missing bedroom counts or prices
df = df.dropna(subset=["bedrooms", "price_kes"]).copy()

# Convert prices into millions of KSh
df["price_millions"] = df["price_kes"] / 1_000_000

# Calculate summary statistics
summary = (
    df.groupby("bedrooms")["price_millions"]
    .agg(["count", "mean", "median"])
    .round(2)
)

print("Research Question 4: Bedrooms vs Advertised Property Prices")
print("\nSummary of prices by bedroom count:")
print(summary)

# Prepare data for box plot
bedroom_counts = sorted(df["bedrooms"].unique())

price_data = [
    df.loc[df["bedrooms"] == bedroom, "price_millions"]
    for bedroom in bedroom_counts
]

labels = [
    f"{int(bedroom)} Bedrooms (n={len(data)})"
    for bedroom, data in zip(bedroom_counts, price_data)
]

# Create box plot
fig, ax = plt.subplots(figsize=(11, 7))

ax.boxplot(
    price_data,
    orientation="vertical",
    tick_labels=labels
)

ax.set_title(
    "Advertised Property Prices by Number of Bedrooms",
    fontsize=14,
    fontweight="bold",
    pad=15
)

ax.set_xlabel("Number of Bedrooms")
ax.set_ylabel("Advertised Selling Price (KSh Millions)")

ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.set_axisbelow(True)

plt.tight_layout()

# Save chart
output_folder = project_folder / "Visualisations"
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "bedrooms_vs_property_prices.png"

plt.savefig(output_file, dpi=300, bbox_inches="tight")

print("\nBedroom price chart saved successfully!")

plt.show()


