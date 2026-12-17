
# STEP 1: Download the dataset from Google Drive

!pip install -q gdown

import gdown

file_id = "1TelXmSkdbJ3q9DwSCctMHpKZCCDG2Aeo"
url = f"https://drive.google.com/uc?id={file_id}"

gdown.download(url, "dataset.csv", quiet=False)


# STEP 2: Import necessary libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score


# STEP 3: Load and display the dataset

df = pd.read_csv("dataset.csv")

print("First five rows:")
print(df.head())

print("\nAvailable columns:")
print(df.columns.tolist())


# STEP 4: Remove missing values

df = df.dropna()

# Select the first two numeric columns
numeric_columns = df.select_dtypes(include=np.number).columns.tolist()

if len(numeric_columns) < 2:
    raise ValueError("Dataset must contain at least two numeric columns.")

X_COLUMN = numeric_columns[0]
Y_COLUMN = numeric_columns[1]

print("\nIndependent variable:", X_COLUMN)
print("Dependent variable:", Y_COLUMN)

X = df[[X_COLUMN]].values
y = df[Y_COLUMN].values


# STEP 5: Split data into training and testing sets

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# STEP 6: Scale the data for better gradient descent performance

scaler_X = StandardScaler()
scaler_y = StandardScaler()

X_train_scaled = scaler_X.fit_transform(X_train)
X_test_scaled = scaler_X.transform(X_test)

y_train_scaled = scaler_y.fit_transform(
    y_train.reshape(-1, 1)
).flatten()


# STEP 7: Define the Gradient Descent function

def gradient_descent(X, y, learning_rate=0.01, epochs=1000):

    m = len(y)

    # Initialize slope and intercept
    w = 0.0
    b = 0.0

    cost_history = []

    for i in range(epochs):

        # Calculate predicted values
        y_pred = w * X.flatten() + b

        # Calculate errors
        error = y_pred - y

        # Calculate gradients
        dw = (2/m) * np.sum(error * X.flatten())
        db = (2/m) * np.sum(error)

        # Update slope and intercept
        w = w - learning_rate * dw
        b = b - learning_rate * db

        # Calculate Mean Squared Error
        cost = np.mean(error ** 2)
        cost_history.append(cost)

    return w, b, cost_history


# STEP 8: Train the model using Gradient Descent

w, b, cost_history = gradient_descent(
    X_train_scaled,
    y_train_scaled,
    learning_rate=0.01,
    epochs=1000
)

print("\nGradient Descent completed!")
print("Slope (w):", w)
print("Intercept (b):", b)


# STEP 9: Predict the testing values

y_pred_scaled = w * X_test_scaled.flatten() + b

# Convert predictions back to original scale
y_pred = scaler_y.inverse_transform(
    y_pred_scaled.reshape(-1, 1)
).flatten()


# STEP 10: Display the regression equation

print("\nRegression Equation:")
print("Y = {:.4f}X + {:.4f}".format(
    w * scaler_y.scale_[0] / scaler_X.scale_[0],
    scaler_y.mean_[0] + scaler_y.scale_[0] * b
    - (w * scaler_y.scale_[0] / scaler_X.scale_[0])
      * scaler_X.mean_[0]
))


# STEP 11: Calculate MSE and R2 score

mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nMean Squared Error:", mse)
print("R2 Score:", r2)


# STEP 12: Plot the regression graph

plt.figure(figsize=(10, 6))

plt.scatter(X_train, y_train, color="blue",
            label="Training Data")

plt.scatter(X_test, y_test, color="green",
            label="Testing Data")

# Generate points for the regression line
X_line = np.linspace(X.min(), X.max(), 100).reshape(-1, 1)

X_line_scaled = scaler_X.transform(X_line)

y_line_scaled = w * X_line_scaled.flatten() + b

y_line = scaler_y.inverse_transform(
    y_line_scaled.reshape(-1, 1)
).flatten()

plt.plot(X_line, y_line, color="red",
         linewidth=2, label="Gradient Descent Regression Line")

plt.title("Linear Regression using Gradient Descent")
plt.xlabel(X_COLUMN)
plt.ylabel(Y_COLUMN)
plt.legend()
plt.grid(True)

plt.show()


# STEP 13: Plot the cost reduction graph

plt.figure(figsize=(10, 5))

plt.plot(cost_history, color="purple")

plt.title("Gradient Descent - Cost Reduction")
plt.xlabel("Number of Iterations")
plt.ylabel("Mean Squared Error")

plt.grid(True)
plt.show()
