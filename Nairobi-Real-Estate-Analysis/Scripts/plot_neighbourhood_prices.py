
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder / "Data" / "cleaned" /
    "neighbourhood_price_analysis.csv"
)

df = pd.read_csv(file_path)

df = df.sort_values("average_price", ascending=True)

plt.figure(figsize=(11, 8))

plt.barh(df["location"], df["average_price"])

plt.title("Average Advertised Property Prices by Neighbourhood")
plt.xlabel("Average Advertised Price (KSh)")
plt.ylabel("Neighbourhood")

plt.ticklabel_format(style="plain", axis="x")
plt.tight_layout()

output_folder = project_folder / "Visualisations"
output_folder.mkdir(exist_ok=True)

plt.savefig(
    output_folder / "average_prices_by_neighbourhood.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Neighbourhood price chart saved successfully!")

