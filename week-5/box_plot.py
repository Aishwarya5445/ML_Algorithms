import matplotlib.pyplot as plt
plt.figure("BOX PLOT")
# Data
maths = [60, 70, 75, 80, 85, 90, 95]
science = [55, 65, 70, 75, 80, 85, 90]
english = [50, 60, 65, 70, 75, 80, 85]
computer = [65, 75, 80, 85, 90, 95, 100]

data = [maths, science, english, computer]

# Box plot
plt.boxplot(data,
            tick_labels=['Maths', 'Science', 'English', 'Computer'],
            patch_artist=True,
            showmeans=True,
            vert=True)

plt.title("Subject Marks Distribution")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.grid(axis='y')

plt.show()