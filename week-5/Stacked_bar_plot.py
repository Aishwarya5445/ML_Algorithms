import matplotlib.pyplot as plt
plt.figure("Stacked bar plot")
# Data
subjects = ['Maths', 'Science', 'English', 'Computer']
boys = [70, 80, 65, 90]
girls = [80, 75, 85, 95]

# Stacked bar plot
plt.bar(subjects, boys,
        color='blue',
        label='Boys')

plt.bar(subjects, girls,
        bottom=boys,
        color='pink',
        label='Girls')

plt.title("Boys and Girls Marks")
plt.xlabel("Subjects")
plt.ylabel("Total Marks")
plt.legend()
plt.grid(axis='y')

plt.show()