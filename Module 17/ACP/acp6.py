
# Central Limit Theorem using Python

# Import libraries
import numpy as np
import matplotlib.pyplot as plt

# Generate a population with a uniform distribution
population = np.random.uniform(0, 100, 10000)

# Set sample size
sample_size = 30

# Number of samples
number_of_samples = 1000

# Store sample means
sample_means = []

# Take random samples and calculate their means
for i in range(number_of_samples):
    sample = np.random.choice(
        population, sample_size
    )

    sample_mean = np.mean(sample)

    sample_means.append(sample_mean)

# Calculate population and sample mean
population_mean = np.mean(population)
average_sample_mean = np.mean(sample_means)

print("Population Mean:", round(population_mean, 2))
print("Average of Sample Means:",
      round(average_sample_mean, 2))

# Plot original population distribution
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.hist(population, bins=30, color="skyblue",
         edgecolor="black")

plt.title("Original Population Distribution")
plt.xlabel("Values")
plt.ylabel("Frequency")

# Plot sample means distribution
plt.subplot(1, 2, 2)
plt.hist(sample_means, bins=30, color="orange",
         edgecolor="black")

plt.title("Distribution of Sample Means")
plt.xlabel("Sample Means")
plt.ylabel("Frequency")

plt.tight_layout()
plt.show()
