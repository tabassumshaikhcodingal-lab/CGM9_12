
# 1. Install and Import Necessary Libraries

!pip install gdown -q

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import gdown

# 2. Download Dataset from Google Drive

file_id = "1JaqGV4I6pLP-RSuu4D3XKRG8qaNXl8qG"

url = f"https://drive.google.com/uc?id={file_id}"

gdown.download(url, "Titanic.csv", quiet=False)

# 3. Import the Dataset

df = pd.read_csv("Titanic.csv")

print("First Five Rows of Dataset:")
display(df.head())

print("\nDataset Information:")
df.info()

print("\nDataset Shape:")
print(df.shape)

# 4. Check for Null Values

print("\nNull Values Before Cleaning:")
print(df.isnull().sum())

# Visualize Null Values Using Heatmap

plt.figure(figsize=(10, 5))
sns.heatmap(df.isnull(), cbar=False, cmap="viridis")
plt.title("Null Values in Titanic Dataset")
plt.show()

# 5. Remove Null Values

df.dropna(inplace=True)

print("\nNull Values After Cleaning:")
print(df.isnull().sum())

print("\nDataset Shape After Cleaning:")
print(df.shape)

# 6. Display Survived and Dead Passengers

print("\nSurvival Count:")
print(df["Survived"].value_counts())

plt.figure(figsize=(6, 4))

sns.countplot(data=df, x="Survived")

plt.title("Survived vs Dead Passengers")
plt.xlabel("Passenger Status (0 = Dead, 1 = Survived)")
plt.ylabel("Number of Passengers")
plt.xticks([0, 1], ["Dead", "Survived"])
plt.show()

# 7. Display Survival Count of Male Passengers

male = df[df["Sex"] == "male"]

print("\nMale Passenger Survival Count:")
print(male["Survived"].value_counts())

plt.figure(figsize=(6, 4))

sns.countplot(data=male, x="Survived")

plt.title("Survival Count of Male Passengers")
plt.xlabel("Passenger Status")
plt.ylabel("Number of Male Passengers")
plt.xticks([0, 1], ["Dead", "Survived"])
plt.show()

# 8. Display Survival Count of Female Passengers

female = df[df["Sex"] == "female"]

print("\nFemale Passenger Survival Count:")
print(female["Survived"].value_counts())

plt.figure(figsize=(6, 4))

sns.countplot(data=female, x="Survived")

plt.title("Survival Count of Female Passengers")
plt.xlabel("Passenger Status")
plt.ylabel("Number of Female Passengers")
plt.xticks([0, 1], ["Dead", "Survived"])
plt.show()

# 9. Display Survival Count Based on Passenger Class

print("\nSurvival Count Based on Passenger Class:")
print(pd.crosstab(df["Pclass"], df["Survived"]))

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="Pclass",
    hue="Survived"
)

plt.title("Survival Count Based on Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Number of Passengers")
plt.legend(
    title="Passenger Status",
    labels=["Dead", "Survived"]
)
plt.show()

# 10. Final Dataset Information

print("\nFinal Cleaned Dataset:")
display(df.head())

print("\nData Preprocessing and Visualization Completed!")
