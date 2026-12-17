
# STEP 1: Import the dataset from Google Drive

!pip install -q gdown

import gdown

file_id = "1TelXmSkdbJ3q9DwSCctMHpKZCCDG2Aeo"
url = f"https://drive.google.com/uc?id={file_id}"

gdown.download(url, "dataset.csv", quiet=False)


# STEP 2: Import the necessary libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score


# STEP 3: Load and display the dataset

df = pd.read_csv("dataset.csv")

print("First five rows of the dataset:")
print(df.head())

print("\nDataset information:")
print(df.info())

print("\nColumn names:")
print(df.columns.tolist())


# STEP 4: Remove missing values

df = df.dropna()

print("\nDataset after removing null values:")
print(df.isnull().sum())


# STEP 5: Select columns for regression

# Change these two column names according to your dataset.
# X_COLUMN = Independent variable
# Y_COLUMN = Dependent variable

numeric_columns = df.select_dtypes(include=np.number).columns.tolist()

print("\nAvailable numeric columns:", numeric_columns)

if len(numeric_columns) < 2:
    raise ValueError("The dataset must contain at least two numeric columns.")

X_COLUMN = numeric_columns[0]
Y_COLUMN = numeric_columns[1]

print("\nIndependent variable:", X_COLUMN)
print("Dependent variable:", Y_COLUMN)

X = df[[X_COLUMN]]
y = df[Y_COLUMN]


# STEP 6: Split the dataset into training and testing data

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# STEP 7: Create and train the Linear Regression model

model = LinearRegression()

model.fit(X_train, y_train)


# STEP 8: Predict the values

y_pred = model.predict(X_test)


# STEP 9: Display the regression equation

slope = model.coef_[0]
intercept = model.intercept_

print("\nRegression Equation:")
print(f"Y = {slope:.4f}X + {intercept:.4f}")


# STEP 10: Evaluate the model

print("\nModel Evaluation:")
print("Mean Squared Error:", mean_squared_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))


# STEP 11: Plot the regression graph

plt.figure(figsize=(10, 6))

plt.scatter(
    X_test,
    y_test,
    color="blue",
    label="Actual Data"
)

plt.plot(
    X_test.values.flatten(),
    y_pred,
    color="red",
    linewidth=2,
    label="Regression Line"
)

plt.title("Linear Regression Graph")
plt.xlabel(X_COLUMN)
plt.ylabel(Y_COLUMN)
plt.legend()
plt.grid(True)

plt.show()
