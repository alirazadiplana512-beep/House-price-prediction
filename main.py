import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# Load dataset
df = pd.read_csv("House price 1(in).csv")

# Dataset information
print(df)
print(df.info())

# Correlation
print(df.corr(numeric_only=True)["price"])

# Features and target
X = df[["area", "bedrooms", "bathrooms"]]
y = df["price"]

# Train model
model = LinearRegression()
model.fit(X, y)

# User input
area = int(input("Enter area: "))
bedrooms = int(input("Enter bedrooms: "))
bathrooms = int(input("Enter bathrooms: "))

# Prediction
prediction = model.predict([[area, bedrooms, bathrooms]])

print("Predicted Price:", prediction[0])

# Accuracy
accuracy = r2_score(y, model.predict(X))
print("Model Accuracy:", accuracy)

# Graph
plt.scatter(df["area"], y)
plt.plot(df["area"], model.predict(X))
plt.scatter(area, prediction[0])

plt.xlabel("Area")
plt.ylabel("Price")

plt.show()