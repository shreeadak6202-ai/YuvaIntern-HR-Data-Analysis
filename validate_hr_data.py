
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("Final_code/Cleaned_HR_Dataset.csv")

print("========== DATA VALIDATION ==========")

# 1. Check dataset dimensions
print("\nDataset Shape:", df.shape)

# 2. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Check duplicate employee IDs
print("\nDuplicate Employee IDs:")
print(df["Employee_ID"].duplicated().sum())

# 4. Check age range
print("\nAge Range:")
print(df["Age"].min(), "-", df["Age"].max())

# 5. Check salary range
print("\nSalary Range:")
print(df["Salary"].min(), "-", df["Salary"].max())

# 6. Check performance ratings
print("\nPerformance Ratings:")
print(df["Performance_Rating"].unique())

# 7. Department-wise employee count
print("\nDepartment-wise Employee Count:")
print(df["Department"].value_counts())

# 8. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

print("\nData Validation Completed!")

