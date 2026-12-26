import matplotlib.pyplot as plt

students = ['A', 'B', 'C', 'D']
marks = [80, 90, 70, 85]
attendance = [75, 85, 90, 80]

# Create subplots
plt.figure("subplot",figsize=(10, 7))

# First plot - Bar
plt.subplot(2, 2, 1)
plt.bar(students, marks, color='blue')
plt.title("Bar Plot")

# Second plot - Line
plt.subplot(2, 2, 2)
plt.plot(students, marks, color='red', marker='o')
plt.title("Line Plot")

# Third plot - Scatter
plt.subplot(2, 2, 3)
plt.scatter(students, marks, color='green')
plt.title("Scatter Plot")

# Fourth plot - Histogram
plt.subplot(2, 2, 4)
plt.hist(attendance, bins=4, color='orange')
plt.title("Histogram")

plt.tight_layout()
plt.show()