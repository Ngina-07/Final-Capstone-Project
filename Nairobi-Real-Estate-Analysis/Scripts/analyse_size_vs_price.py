
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Locate the project folder
project_folder = Path(__file__).resolve().parent.parent

# Load the dataset containing size review labels
file_path = (
    project_folder
    / "Data"
    / "cleaned"
    / "nairobi_properties_size_review.csv"
)

df = pd.read_csv(file_path)

# Keep records with normal property sizes
df["size_review"] = df["size_review"].astype(str).str.strip().str.lower()

df = df[df["size_review"] == "normal"].copy()

# Ensure analysis columns are numeric
df["size_sqft"] = pd.to_numeric(df["size_sqft"], errors="coerce")
df["price_kes"] = pd.to_numeric(df["price_kes"], errors="coerce")

# Remove records missing size or price
df = df.dropna(subset=["size_sqft", "price_kes"])

# Convert prices into millions of KSh
df["price_millions"] = df["price_kes"] / 1_000_000

print("Number of properties included:", len(df))

# Create scatter plot
fig, ax = plt.subplots(figsize=(11, 7))

ax.scatter(
    df["size_sqft"],
    df["price_millions"],
    alpha=0.6
)

ax.set_title(
    "Relationship Between Property Size and Advertised Selling Price",
    fontsize=14,
    fontweight="bold",
    pad=15
)

ax.set_xlabel("Property Size (Square Feet)")
ax.set_ylabel("Advertised Selling Price (KSh Millions)")

ax.grid(True, linestyle="--", alpha=0.4)

plt.tight_layout()

# Save chart
output_folder = project_folder / "Visualisations"
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "property_size_vs_price.png"

plt.savefig(output_file, dpi=300, bbox_inches="tight")

print("Scatter plot saved successfully!")

plt.show()
