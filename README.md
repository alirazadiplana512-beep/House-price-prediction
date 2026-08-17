# House-price-prediction
# 🏠 House Price Prediction Using Linear Regression

## 📌 Project Overview

This project focuses on predicting house prices using a Linear Regression model. The dataset was collected from Kaggle and analyzed in Visual Studio Code using Python.

The main objective of this project was to clean the dataset, analyze the relationships between different features, and build a machine learning model capable of predicting house prices based on important housing characteristics.

---

## 🎯 Project Objectives

- Load and analyze a real-world housing dataset.
- Clean and preprocess the data.
- Explore the relationships between different variables.
- Train a Linear Regression model.
- Predict house prices based on user input.
- Evaluate the model's performance using the R² score.

---

## 📂 Dataset Information

- **Source:** Kaggle
- **Total Records:** 2,000
- **Target Variable:** Price

### Features Used

| Feature | Description |
| --- | --- |
| Area | House area in square feet |
| Bedrooms | Number of bedrooms |
| Bathrooms | Number of bathrooms |
| Price | House price |

---

## 🧹 Data Cleaning

Several preprocessing techniques were applied to improve the quality of the dataset.

- Loaded the dataset using Pandas.
- Examined the dataset structure.
- Checked the data types.
- Removed unnecessary values.
- Analyzed the dataset using correlation analysis.

---

## 📊 Data Analysis

The relationship between the target variable and the input features was analyzed using a correlation matrix.

The following relationships were examined:

- Area and Price
- Bedrooms and Price
- Bathrooms and Price

This analysis helped identify the most important variables affecting house prices.

---

## 🤖 Machine Learning Model

**Algorithm:** Linear Regression

The model was trained using the following independent variables:

- Area
- Bedrooms
- Bathrooms

The target variable was:

- Price

---

## 🔮 Price Prediction

The model accepts the following user inputs:

- Area
- Number of bedrooms
- Number of bathrooms

After receiving the input values, the model predicts the estimated house price.

---

## 📈 Model Evaluation

The model was evaluated using the R² score.

**Evaluation Metric:**

- R² Score (Model Accuracy)

The model achieved a high prediction accuracy and successfully identified the relationship between housing features and house prices.

---

## 🛠️ Technologies Used

- Python
- Pandas
- Matplotlib
- Scikit-learn
- Visual Studio Code
- GitHub

---

## 🚀 Conclusion

This project demonstrates how machine learning can be used to predict house prices using historical housing data.

By combining data cleaning, correlation analysis, and Linear Regression, the model can provide accurate house price predictions based on user-defined features.