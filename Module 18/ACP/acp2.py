
# 1. Import Necessary Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import gdown

# 2. Download Datasets from Google Drive

gdown.download(
    "https://drive.google.com/uc?id=1FkZcFmb0vDNfBYw_mQFSb8hDfLNczHR_",
    "Matches.csv",
    quiet=False
)

gdown.download(
    "https://drive.google.com/uc?id=1-qquA5q-bqY6v7QfBK_mDgu5hldzS05F",
    "Deliveries.csv",
    quiet=False
)

# 3. Import Datasets

matches = pd.read_csv("Matches.csv")
deliveries = pd.read_csv("Deliveries.csv")

print("MATCHES DATASET")
display(matches.head())

print("DELIVERIES DATASET")
display(deliveries.head())


# 4. Check and Clean Matches Dataset

print("\nShape of Matches:", matches.shape)
print("\nMatches Information:")
matches.info()

print("\nNull Values in Matches:")
print(matches.isnull().sum())

# Visualize null values using heatmap

plt.figure(figsize=(12, 6))
sns.heatmap(matches.isnull(), cbar=False, cmap="viridis")
plt.title("Matches Dataset - Null Values")
plt.show()

# Remove completely empty columns

matches.dropna(axis=1, how='all', inplace=True)

# Handle missing values

for col in matches.columns:
    if matches[col].isnull().any():
        if matches[col].dtype == 'object':
            matches[col] = matches[col].fillna("Unknown")
        else:
            matches[col] = matches[col].fillna(matches[col].median())

print("\nNull Values After Cleaning Matches:")
print(matches.isnull().sum())

# Drop unwanted columns if present

unwanted_matches = ['umpire3']

matches.drop(
    columns=[col for col in unwanted_matches if col in matches.columns],
    inplace=True
)

print("\nRemaining Matches Columns:")
print(matches.columns.tolist())


# 5. Check and Clean Deliveries Dataset

print("\nShape of Deliveries:", deliveries.shape)
print("\nDeliveries Information:")
deliveries.info()

print("\nNull Values in Deliveries:")
print(deliveries.isnull().sum())

# Visualize null values using heatmap

plt.figure(figsize=(14, 7))
sns.heatmap(deliveries.isnull(), cbar=False, cmap="viridis")
plt.title("Deliveries Dataset - Null Values")
plt.show()

# Remove completely empty columns

deliveries.dropna(axis=1, how='all', inplace=True)

# Handle missing values

for col in deliveries.columns:
    if deliveries[col].isnull().any():
        if deliveries[col].dtype == 'object':
            deliveries[col] = deliveries[col].fillna("Unknown")
        else:
            deliveries[col] = deliveries[col].fillna(deliveries[col].median())

print("\nNull Values After Cleaning Deliveries:")
print(deliveries.isnull().sum())

# Drop unwanted columns if present

unwanted_deliveries = []

deliveries.drop(
    columns=[col for col in unwanted_deliveries if col in deliveries.columns],
    inplace=True
)

print("\nRemaining Deliveries Columns:")
print(deliveries.columns.tolist())


# 6. Find Common Columns Between Datasets

if 'id' in matches.columns and 'match_id' not in matches.columns:
    matches.rename(columns={'id': 'match_id'}, inplace=True)

common_columns = list(
    set(matches.columns).intersection(set(deliveries.columns))
)

print("\nCommon Columns:")
print(common_columns)


# 7. Merge Both Datasets

if 'match_id' in common_columns:

    final_dataset = pd.merge(
        deliveries,
        matches,
        on='match_id',
        how='left',
        suffixes=('_delivery', '_match')
    )

    print("\nDatasets Merged Successfully!")

    display(final_dataset.head())

    print("\nFinal Dataset Shape:")
    print(final_dataset.shape)

    print("\nNull Values in Final Dataset:")
    print(final_dataset.isnull().sum())

    # Save merged dataset
    final_dataset.to_csv("Merged_IPL_Dataset.csv", index=False)

else:
    print("\nNo common linking column found. Merging skipped.")


# 8. Save Cleaned Datasets

matches.to_csv("Cleaned_Matches.csv", index=False)
deliveries.to_csv("Cleaned_Deliveries.csv", index=False)

print("\nAll Operations Completed Successfully!")

print("Cleaned_Matches.csv saved")
print("Cleaned_Deliveries.csv saved")

if 'final_dataset' in globals():
    print("Merged_IPL_Dataset.csv saved")
