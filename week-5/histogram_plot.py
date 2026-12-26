import matplotlib.pyplot as plt
marks = [45, 50, 55, 60, 65, 70, 75,  80, 85, 90, 55, 65, 75, 85, 95]
plt.figure("Histogram of student marks")
plt.hist(marks,  bins=5,  color='orange',  edgecolor='black',  alpha=0.8, rwidth=0.9)
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.grid(axis='y')
plt.show()

