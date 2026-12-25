#Step 1: Import Required Libraries
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

#Step 2: Load the Dataset (Boston.csv)
df = pd.read_csv("/content/boston.csv")
print(df.head())


#Step 3: Separate Independent & Dependent Variables
X = df.drop('MEDV', axis=1)   # Features
y = df['MEDV']                # Target


#Step 4: Plot the dataset
import matplotlib.pyplot as plt
for feature in X.columns:
    plt.scatter(X[feature], y)
    plt.xlabel(feature)
    plt.ylabel("medv (House Price)")
    plt.title(f"{feature} vs medv")
    plt.show()

#Step 5: Split Dataset into Train and Test Sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#Step 6: Train Multiple Linear Regression Model
model = LinearRegression()
model.fit(X_train, y_train)

#Step 7: Predict House Prices
y_pred = model.predict(X_test)

#Step 8: Evaluate the Model
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print("Mean Squared Error:", mse)
print("R² Score:", r2)

#STEP 9: Predict new house price
new_house = X_test.iloc[0].values.reshape(1, -1)
predicted_price = model.predict(new_house)
print("Predicted House Price:", predicted_price[0])
print(new_house)

#step:10 Actual vs predicted visualization
plt.scatter(y_test, y_pred)
plt.xlabel("Actual House Prices (MEDV)")
plt.ylabel("Predicted House Prices (MEDV)")
plt.title("Actual vs Predicted Prices (Multiple Linear Regression)")
plt.show()
