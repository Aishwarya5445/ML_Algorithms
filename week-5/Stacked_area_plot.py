import matplotlib.pyplot as plt
plt.figure("Stacked area plot")
# Data
months = ['Jan', 'Feb', 'Mar', 'Apr']

food = [2000, 2500, 2200, 2800]
rent = [5000, 5000, 5000, 5000]
travel = [1000, 1500, 1200, 1800]
shopping = [1500, 1000, 1800, 2000]

# Stacked area plot
plt.stackplot(months,
              food, rent, travel, shopping,
              labels=['Food', 'Rent', 'Travel', 'Shopping'],
              colors=['red', 'blue', 'green', 'orange'],
              alpha=0.7)

plt.title("Monthly Family Expenses")
plt.xlabel("Months")
plt.ylabel("Expenses")
plt.legend(loc='upper left')
plt.grid()

plt.show()