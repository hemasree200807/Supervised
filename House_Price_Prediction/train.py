#Load Daataset
import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score,mean_absolute_error,mean_squared_error
data=pd.read_csv(r"C:\Supervised Learning\House_Price_Prediction\dataset.csv")
data.columns=data.columns.str.lower()

print(data.head())

#Features and Target
X=data.drop("price",axis=1)

y=data["price"]

#Split Data
X_train,X_test,y_train,y_test=train_test_split(
    X,y,test_size=0.2,random_state=42
)


#Model Training
model=LinearRegression()

model.fit(X_train,y_train)

#Prediction
y_pred=model.predict(X_test)


#Evaluation
print("------------------------------------")

print("R2 Score:",r2_score(y_test,y_pred))

print("MAE:",mean_absolute_error(y_test,y_pred))

print("RMSE:",mean_squared_error(y_test,y_pred)**5)

#Save Model
pickle.dump(model,
open("house_model.pkl","wb"))

print("Training Completed Successfully")