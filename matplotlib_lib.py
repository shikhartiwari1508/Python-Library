# Program to create a Bar Chart using Matplotlib...

import matplotlib.pyplot as plt

# Student names and marks
students = ["Rahul", "Aman", "Priya", "Shikhar", "Ravi"]
marks = [75, 85, 90, 95, 89]

# Create Bar Chart
plt.bar(students, marks)

# Add title and labels
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")

# Display chart
plt.show()
