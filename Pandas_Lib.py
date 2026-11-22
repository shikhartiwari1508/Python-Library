# Program using Pandas Library

import pandas as pd

# Create student data
data = {
    "Name": ["Rahul", "Aman", "Priya", "Shikhar"],
    "Age": [20, 21, 19, 22],
    "Marks": [85, 90, 88, 95]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display student information
print("Student Details:")
print(df)

# Calculate average marks
print("\nAverage Marks:", df["Marks"].mean())
