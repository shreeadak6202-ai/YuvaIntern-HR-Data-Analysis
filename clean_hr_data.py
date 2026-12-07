
import pandas as pd
import numpy as np

# Step 1: Load original dataset
df = pd.read_csv("Dataset/HR_Dataset.csv")

print("Original Dataset Shape:", df.shape)

# Step 2: Remove duplicate employee IDs
df = df.drop_duplicates(subset=["Employee_ID"], keep="first")

# Step 3: Convert numerical columns into numeric format
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")

df["Experience"] = pd.to_numeric(
    df["Experience"], errors="coerce"
)

# Step 4: Handle missing numerical values using median
df["Age"] = df["Age"].fillna(df["Age"].median())

df["Salary"] = df["Salary"].fillna(df["Salary"].median())

df["Experience"] = df["Experience"].fillna(
    df["Experience"].median()
)

# Step 5: Standardize department names
df["Department"] = df["Department"].str.strip().str.upper()

df["Department"] = df["Department"].replace({
    "HUMAN RESOURCES": "HR"
})

# Step 6: Handle missing department using mode
df["Department"] = df["Department"].fillna(
    df["Department"].mode()[0]
)

# Step 7: Convert Joining_Date into datetime format
df["Joining_Date"] = pd.to_datetime(
    df["Joining_Date"], errors="coerce"
)

# Step 8: Validate performance rating
df.loc[
    ~df["Performance_Rating"].between(1, 5),
    "Performance_Rating"
] = np.nan

# Step 9: Check cleaned dataset
print("\nCleaned Dataset Information:")
print(df.info())

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Employee IDs:")
print(df["Employee_ID"].duplicated().sum())

print("\nStandardized Departments:")
print(df["Department"].unique())

# Step 10: Export cleaned dataset
df.to_csv(
    "Final_code/Cleaned_HR_Dataset.csv",
    index=False
)

print("\nCleaned HR Dataset Exported Successfully!")
print("Final Dataset Shape:", df.shape)
