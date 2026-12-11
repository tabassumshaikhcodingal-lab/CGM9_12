
# Probability Distribution and Binomial PMF

# Import libraries
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom

# Number of trials
n = 5

# Probability of success
p = 0.5

# Possible number of successes
x = np.arange(0, n + 1)

# Calculate Binomial PMF
probabilities = binom.pmf(x, n, p)

# Display probability distribution
print("Binomial Probability Distribution")

for i in range(len(x)):
    print("Successes:", x[i],
          "Probability:", round(probabilities[i], 4))

# Plot the distribution
plt.bar(x, probabilities, color="skyblue",
        edgecolor="black")

plt.title("Binomial Probability Distribution")
plt.xlabel("Number of Successes")
plt.ylabel("Probability")
plt.xticks(x)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.show()
