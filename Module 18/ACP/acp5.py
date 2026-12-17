
# STEP 1: Import the necessary libraries

import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# STEP 2: Create the given training and testing datasets

X_train = np.array([0,1,2,3,4,5,6,7,8,9]).reshape(-1, 1)
y_train = np.array([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5])

X_test = np.array([10,11,12,13,14]).reshape(-1, 1)
y_test = np.array([5,5.5,6,6.5,7])

# STEP 3: Create the Linear Regression model

model = LinearRegression()

# STEP 4: Train the model using training data

model.fit(X_train, y_train)

# STEP 5: Predict values using testing data

y_pred = model.predict(X_test)

print("Actual Values:", y_test)
print("Predicted Values:", y_pred)

# STEP 6: Display the regression equation

slope = model.coef_[0]
intercept = model.intercept_

print("\nRegression Equation:")
print("Y = {:.2f}X + {:.2f}".format(slope, intercept))

# STEP 7: Calculate Mean Squared Error (MSE)

mse = mean_squared_error(y_test, y_pred)

print("\nMean Squared Error:", mse)

# STEP 8: Calculate R-squared (R2) score

r2 = r2_score(y_test, y_pred)

print("R2 Score:", r2)

# STEP 9: Plot the regression graph

plt.figure(figsize=(10, 6))

# Plot training data
plt.scatter(X_train, y_train, color='blue',
            label='Training Data')

# Plot testing data
plt.scatter(X_test, y_test, color='green',
            label='Actual Testing Data')

# Plot regression line
X_all = np.concatenate((X_train, X_test))
X_line = np.linspace(0, 14, 100).reshape(-1, 1)
y_line = model.predict(X_line)

plt.plot(X_line, y_line, color='red',
         label='Regression Line')

plt.title('Linear Regression Graph')
plt.xlabel('X Values')
plt.ylabel('Y Values')
plt.legend()
plt.grid(True)

plt.show()
