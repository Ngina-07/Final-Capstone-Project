
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Locate the project folder
project_folder = Path(__file__).resolve().parent.parent

# Load the cleaned analysis dataset
file_path = (
    project_folder
    / "Data"
    / "cleaned"
    / "nairobi_properties_analysis_ready.csv"
)

df = pd.read_csv(file_path)

# Convert prices into millions of KSh
df["price_millions"] = df["price_kes"] / 1_000_000

# Group prices by neighbourhood
neighbourhoods = (
    df.groupby("location")["price_millions"]
    .agg(["median", "count"])
    .sort_values("median")
)

# Prepare data for the box plot
locations = neighbourhoods.index.tolist()

price_data = [
    df.loc[df["location"] == location, "price_millions"].dropna()
    for location in locations
]

# Include listing counts in neighbourhood labels
labels = [
    f"{location} (n={neighbourhoods.loc[location, 'count']})"
    for location in locations
]

# Create box plot
fig, ax = plt.subplots(figsize=(13, 9))

ax.boxplot(
    price_data,
    vert=False,
    patch_artist=True,
    tick_labels=labels
)

ax.set_title(
    "Variation in Advertised Property Prices Across Nairobi Neighbourhoods",
    fontsize=14,
    fontweight="bold",
    pad=15
)

ax.set_xlabel("Advertised Selling Price (KSh Millions)")
ax.set_ylabel("Neighbourhood")

ax.grid(axis="x", linestyle="--", alpha=0.4)
ax.set_axisbelow(True)

plt.tight_layout()

# Save the visualisation
output_folder = project_folder / "Visualisations"
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "price_variation_by_neighbourhood.png"

plt.savefig(output_file, dpi=300, bbox_inches="tight")

print("Neighbourhood price variation chart saved successfully!")
print(neighbourhoods)

plt.show()
