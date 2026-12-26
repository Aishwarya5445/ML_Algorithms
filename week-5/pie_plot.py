import matplotlib.pyplot as plt

activities = ['Study', 'Sleep', 'Games', 'Food']
hours = [8, 8, 4, 4]
plt.figure("pie cahrt")
plt.pie(hours,
        labels=activities,
        autopct='%1.1f%%',
        colors=['red', 'blue', 'green', 'yellow'],
        explode=[0.1, 0, 0, 0],
        startangle=90,
        shadow=True)

plt.title("Daily Activities")
plt.show()