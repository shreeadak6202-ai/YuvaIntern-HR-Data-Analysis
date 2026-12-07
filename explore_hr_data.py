
import pandas as pd

# Import the original HR dataset
df = pd.read_csv("Dataset/HR_Dataset.csv")

# Display first five records
print("\nFirst 5 Records:")
print(df.head())

# Display last five records
print("\nLast 5 Records:")
print(df.tail())

# Check dataset dimensions
print("\nDataset Shape:")
print(df.shape)

# Check column information and data types
print("\nDataset Information:")
df.info()

# Generate statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Count missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Count duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Check unique department names
print("\nDepartments:")
print(df["Department"].unique())
