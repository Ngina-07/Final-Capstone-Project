

import os
from pathlib import Path

import requests
import pandas as pd
from dotenv import load_dotenv

# Locate the main project folder
project_folder = Path(__file__).resolve().parent.parent

# Load the GitHub token
load_dotenv(project_folder / ".env")
token = os.getenv("GITHUB_TOKEN")

if not token:
    raise ValueError("Token not found. Check your .env file.")

# GitHub repository
owner = "JoMatata"
repo = "nairobi-house-prices"

headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

# Get repository information
repo_url = f"https://api.github.com/repos/{owner}/{repo}"
response = requests.get(repo_url, headers=headers)
response.raise_for_status()

branch = response.json()["default_branch"]

# Find the dataset in the repository
tree_url = (
    f"https://api.github.com/repos/{owner}/{repo}"
    f"/git/trees/{branch}?recursive=1"
)

response = requests.get(tree_url, headers=headers)
response.raise_for_status()

files = response.json()["tree"]

csv_files = [
    item["path"] for item in files
    if item["path"].lower().endswith("raw_listings.csv")
]

if len(csv_files) != 1:
    raise ValueError(f"Dataset file not found or ambiguous: {csv_files}")

csv_path = csv_files[0]

# Download the CSV
download_url = (
    f"https://raw.githubusercontent.com/"
    f"{owner}/{repo}/{branch}/{csv_path}"
)

response = requests.get(download_url)
response.raise_for_status()

# Save the dataset
output_folder = project_folder / "data" / "raw"
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "raw_listings.csv"
output_file.write_bytes(response.content)

# Read and inspect the dataset
df = pd.read_csv(output_file)

print("Dataset downloaded successfully!")
print("Dataset shape:", df.shape)
print("\nFirst five records:")
print(df.head())
