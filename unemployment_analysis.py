# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read Dataset
df = pd.read_csv("Unemployment in India.csv")

# Display First Five Rows
print(df.head())

# Dataset Information
print(df.info())

# Check Missing Values
print(df.isnull().sum())

# Remove Missing Values
df = df.dropna()

# Rename Columns (optional)
df.columns = df.columns.str.strip()

# Display Statistical Summary
print(df.describe())

# Average Unemployment by State
state_unemployment = df.groupby("Region")["Estimated Unemployment Rate (%)"].mean()

print(state_unemployment)

# Plot Bar Graph
plt.figure(figsize=(12,6))

sns.barplot(
    x=state_unemployment.index,
    y=state_unemployment.values,
    palette="viridis"
)

plt.xticks(rotation=90)

plt.title("Average Unemployment Rate by State")

plt.xlabel("State")

plt.ylabel("Unemployment Rate (%)")

plt.tight_layout()

plt.show()

# Correlation Heatmap

plt.figure(figsize=(8,6))

sns.heatmap(df.corr(numeric_only=True),
            annot=True,
            cmap="coolwarm")

plt.title("Correlation Heatmap")

plt.show()