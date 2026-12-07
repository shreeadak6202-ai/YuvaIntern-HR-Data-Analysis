
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("Final_code/Cleaned_HR_Dataset.csv")

# Department-wise employee count
department_count = df["Department"].value_counts()

# Create bar graph
department_count.plot(kind="bar")

plt.title("Employee Distribution by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("Final_code/Department_Analysis.png")

plt.show()

