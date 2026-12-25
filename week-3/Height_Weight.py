# step 1: import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error,r2_score

# step 2: load dataset
import pandas as pd
data=pd.read_csv("/content/SOCR-HeightWeight (1).csv")
print(data.head())

# step 3: visualization of dataset
plt.scatter(data["Height(Inches)"],data["Weight(Pounds)"])
plt.xlabel("Height(Inches)")
plt.ylabel("Weight(Pounds)")
plt.title("Height vs Wieght")
plt.show()

# step 4: select feature and target
x=data[['Height(Inches)']]
y=data['Weight(Pounds)']

# step5: spilt into train-test sets
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)

# step6: create and train the model
model=LinearRegression()
model.fit(x_train,y_train)

#step 7: create and train model
y_pred=model.predict(x_test)
print("first 5 predictions")
print(y_pred[:5])

#step 8: evaluation
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print("Mean Squared Error:", mse)
print("R2 Score:", r2)

# Step 9: Visualize regression line
plt.scatter(x_test, y_test,color='blue',label='Actual')
plt.plot(x_test,y_pred, color='red',label='predicted Line')
plt.xlabel("Height (inches)")
plt.ylabel("Weight (pounds)")
plt.title("Linear Regression")
plt.legend()
plt.show()
