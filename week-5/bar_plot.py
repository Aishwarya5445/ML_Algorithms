import matplotlib.pyplot as plt
students = ['A', 'B', 'C', 'D']
marks = [85, 90, 75, 95]
plt.figure("Score of Students")
plt.bar(students, marks, color='skyblue', edgecolor='black', width=0.5)
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.grid(axis='y')
plt.show()