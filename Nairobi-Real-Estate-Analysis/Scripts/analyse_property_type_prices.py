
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

# Convert price to numeric
df["price_kes"] = pd.to_numeric(
    df["price_kes"],
    errors="coerce"
)

# Remove records missing property type or price
df = df.dropna(
    subset=["property_type", "price_kes"]
).copy()

# Convert price into millions
df["price_millions"] = df["price_kes"] / 1_000_000

# Calculate summary statistics
summary = (
    df.groupby("property_type")["price_millions"]
    .agg(["count", "mean", "median"])
    .round(2)
    .sort_values("mean", ascending=False)
)

print("Research Question 5: Property Type vs Advertised Prices")
print("\nProperty price summary:")
print(summary)

# Create bar chart using average prices
fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.bar(
    summary.index,
    summary["mean"]
)

# Add price labels
for bar, price in zip(bars, summary["mean"]):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"KSh {price:.2f}M",
        ha="center",
        va="bottom",
        fontsize=10
    )

ax.set_title(
    "Average Advertised Property Prices by Property Type",
    fontsize=14,
    fontweight="bold",
    pad=15
)

ax.set_xlabel("Property Type")
ax.set_ylabel("Average Advertised Selling Price (KSh Millions)")

ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.set_axisbelow(True)

plt.tight_layout()

# Save chart
output_folder = project_folder / "Visualisations"
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "property_type_vs_prices.png"

plt.savefig(output_file, dpi=300, bbox_inches="tight")

print("\nProperty type price chart saved successfully!")

plt.show()
