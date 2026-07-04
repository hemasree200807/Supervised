# 🏡 House Price Prediction System

A machine learning-based House Price Prediction System developed using **Python**. The application predicts the estimated price of a house based on property features such as area, number of bedrooms, bathrooms, stories, and parking spaces. The project also compares multiple machine learning models to identify the best-performing prediction model.

---

## 📖 Project Overview

The House Price Prediction System uses historical housing data to train machine learning models capable of estimating house prices. Users can enter property details through a simple command-line interface, and the trained model predicts the estimated selling price of the house.

The project also includes a model comparison module to evaluate different machine learning algorithms and select the most suitable model for prediction.

---

## ✨ Features

- 🏡 Predict house prices based on property details
- 📐 Area-based price estimation
- 🛏️ Bedroom count analysis
- 🚿 Bathroom count analysis
- 🏢 Story count evaluation
- 🚗 Parking space analysis
- 📊 Machine learning model comparison
- ⚡ Fast price prediction
- 💻 Simple command-line interface

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Machine Learning

---

## 📂 Project Structure

```
House_Price_Prediction/
│── main.py
│── model.py
│── train.py
│── compare_model.py
    │── dataset.csv
│── requirements.txt

```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/hemasree200807/House-Price-Prediction.git
```

### Navigate to the project directory

```bash
cd House_Price_Prediction
```

### Install the required packages

```bash
pip install -r requirements.txt
```

### Train the Model

```bash
python train.py
```

### Compare Machine Learning Models

```bash
python compare_model.py
```

### Run the Prediction Application

```bash
python main.py
```

---

## ▶️ How It Works

1. Train the machine learning model using the housing dataset.
2. Compare different machine learning models to identify the best-performing model.
3. Run the prediction application.
4. Enter the property details:
   - Area
   - Bedrooms
   - Bathrooms
   - Stories
   - Parking Spaces
5. The trained model analyzes the input.
6. The application displays the estimated house price.

---

## 📊 Input Parameters

| Parameter | Description |
|-----------|-------------|
| Area | Total area of the house (square feet) |
| Bedrooms | Number of bedrooms |
| Bathrooms | Number of bathrooms |
| Stories | Number of floors in the house |
| Parking | Number of parking spaces |

---

## 📌 Sample Input

```
Enter Area: 3000
Enter Bedrooms: 5
Enter Bathrooms: 4
Enter Stories: 3
Enter Parking: 2
```

## 📌 Sample Output

```
Predicted House Price: ₹14,999,999

---------------------------------

Predicted House Price: 15000000

---------------------------------
```

---

## 📈 Future Enhancements

- Streamlit web application
- Interactive price prediction dashboard
- Property price visualization
- Map-based location analysis
- Support for additional property features
- House price trend analysis

---

## 👩‍💻 Developed By

**Hemasree**

GitHub: https://github.com/hemasree200807

---

## 📄 License

This project is developed for educational and learning purposes.
