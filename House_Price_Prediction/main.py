import pickle
import numpy as np

model=pickle.load(open("house_model.pkl","rb"))

print("House Price Prediction System")

area=int(input("Enter Area: "))
bedrooms=int(input("Enter Bedrooms: "))
bathrooms=int(input("Enter Bathrooms: "))
stories=int(input("Enter Stories: "))
parking=int(input("Enter Parking: "))


import pandas as pd

data=pd.DataFrame(
    [[area,bedrooms,bathrooms,stories,parking]],
    columns=[
        "area",
        "bedrooms",
        "bathrooms",
        "stories",
        "parking"
    ]
)

price=model.predict(data)

amount=int(price[0])

print("Predicted House Price: ₹{:,}".format(amount))

print("---------------------------------")
print("Predicted House Price:",round(price[0]))
print("---------------------------------")