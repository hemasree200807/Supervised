from sklearn.linear_model import LinearRegression 
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score,mean_absolute_error
import pandas as pd
import pickle

def train_model():
    
    data=pd.read_csv("dataset.csv")

    X=data.drop("price",axis=1)
    y=data["price"]

    X_train,X_test,y_train,y_test=train_test_split(
        X,y,test_size=0.2,random_state=42
    )

    model=LinearRegression()

    model.fit(X_train,y_train)

    prediction=model.predict(X_train)
    
    print("Accuracy:",r2_score(y_test,prediction))
    print("MAE:",mean_absolute_error(y_test,prediction))

    pickle.dump(model,open("house_model.pkl","wb"))

    print("Model saved successfully")

train_model()