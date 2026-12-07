
import pandas as pd
import numpy as np

# Create a simulated HR dataset
np.random.seed(42)

n = 100

df = pd.DataFrame({
    "Employee_ID": range(101, 101 + n),
    "Name": [f"Employee_{i}" for i in range(1, n + 1)],
    "Age": np.random.randint(22, 55, n),
    "Gender": np.random.choice(["Male", "Female"], n),
    "Department": np.random.choice(
        ["IT", "HR", "Finance", "Sales"], n
    ),
    "Job_Role": np.random.choice(
        ["Analyst", "Manager", "Developer", "Executive"], n
    ),
    "Salary": np.random.randint(25000, 90000, n),
    "Experience": np.random.randint(0, 20, n),
    "Performance_Rating": np.random.randint(1, 6, n),
    "Joining_Date": pd.date_range(
        start="2020-01-01", periods=n, freq="15D"
    ),
    "Employment_Status": np.random.choice(
        ["Active", "Resigned"], n
    )
})

# Introduce missing values
df.loc[5, "Age"] = np.nan
df.loc[10, "Salary"] = np.nan
df.loc[15, "Department"] = np.nan
df.loc[20, "Experience"] = np.nan

# Introduce inconsistent department names
df.loc[25, "Department"] = "it"
df.loc[30, "Department"] = "human resources"

# Introduce an incorrect salary value
df["Salary"] = df["Salary"].astype(object)
df.loc[35, "Salary"] = "Not Available"

# Introduce a duplicate employee record
df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

# Save original dataset
df.to_csv("Dataset/HR_Dataset.csv", index=False)

print("HR dataset created successfully!")
print("Dataset shape:", df.shape)
print(df.head())
