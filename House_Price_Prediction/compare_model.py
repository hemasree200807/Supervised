import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.linear_model import LinearRegression

from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import r2_score,mean_absolute_error

#Load data

data=pd.read_csv(r"C:\Supervised learning\House_Price_Prediction\dataset.csv")

data.columns=data.columns.str.lower()

#Features

X=data.drop("price",axis=1)

y=data["price"]

#Split
X_train,X_test,y_train,y_test=train_test_split(
    X,y,test_size=0.3,random_state=42
)

#Linear Regression

lr=LinearRegression()

lr.fit(X_train,y_train)

lr_pred=lr.predict(X_test)

#Random Forest

rf=RandomForestRegressor(
    n_estimators=200,
    max_depth=5,
    min_samples_split=2,
    random_state=42
)

rf.fit(X_train,y_train)

rf_pred=rf.predict(X_test)

#Results

print("Linear Regression")

print("R2 Score:",round(r2_score(y_test,lr_pred)*100,2),"%")

print("MAE:",round(mean_absolute_error(y_test,lr_pred)))

print("----------------------------")

print("Random Forest")

print("R2 Score:",round(r2_score(y_test,rf_pred)*100,2),"%")

print("MAE:",round(mean_absolute_error(y_test,rf_pred)))

import matplotlib.pyplot as plt

plt.figure(figsize=(8,5))

plt.scatter(
    y_test,
    lr_pred
)

plt.xlabel("Actual Price")

plt.ylabel("Predicted Price")

plt.title("Actual vs Predicted House Price")

plt.show()