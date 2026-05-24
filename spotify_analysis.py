
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('spotify_sample.csv')

# Basic EDA
print(df.head())
print(df.describe())

# Correlation
correlation = df['energy'].corr(df['popularity'])
print(f"Correlation between energy and popularity: {correlation}")

# Visualization
plt.scatter(df['energy'], df['popularity'])
plt.xlabel('Energy')
plt.ylabel('Popularity')
plt.title('Energy vs Popularity')
plt.show()
