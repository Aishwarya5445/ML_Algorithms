# 1.import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 2.load dataset
df=pd.read_csv("/content/temperatures.csv")
print("Dataset:")
print(df.head())
print("\n dataset Information")
print(df.info())

# 3.data preprocessing
# convert the temperature columns into numeric  values.
columns=["ANNUAL","JAN-FEB","MAR-MAY","JUN-SEP","OCT-DEC"] 
for col in columns:
  df[col]=pd.to_numeric(df[col],errors="coerce")
#removing missing values
df=df.dropna(subset=columns)
#classify annual temperature
def classify(temp):
  if temp<20:
    return "cold";
  elif temp<24:
    return "moderate";
  elif temp<27:
    return "warm"
  else:
    return "Hot";
#create target column
df["class"]=df["ANNUAL"].apply(classify)
#input and output variable
x=df[["JAN-FEB","MAR-MAY","JUN-SEP","OCT-DEC"]]
y=df["class"]
print("\n processing completed")
print(df.head())

# 4.tarin and test spliting
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
print("\n training data:",x_train.shape)
print("\n testing data:",x_test.shape)

#5.model training
model=RandomForestClassifier(n_estimators=100,random_state=42)
model.fit(x_train,y_train)

#6.testing and evaluation
y_pred=model.predict(x_test)
#calculate accuracy
accuracy=accuracy_score(y_test,y_pred)
print("\n model accuracy:",accuracy*100,"%")

# 7. prediction
new_data=pd.DataFrame({
    "JAN-FEB":[22.5],
    "MAR-MAY":[28.0],
    "JUN-SEP":[29.0],
    "OCT-DEC":[23.5]
})
prediction=model.predict(new_data)
print("prediction model:",prediction)   


