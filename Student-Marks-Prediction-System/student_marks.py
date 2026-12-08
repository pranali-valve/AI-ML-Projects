# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("student_data.csv")
print(df.head())

# Data Exploration
print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# Exploratory Data Visualization
plt.figure(figsize=(8, 5))

plt.scatter(
    df['Study_Hours'],
    df['Exam_Marks']
)

plt.xlabel("Study Hours")
plt.ylabel("Exam Marks")
plt.title("Study Hours vs Exam Marks")
plt.grid(True)
plt.show()

# Prepare Data
X = df[['Study_Hours']]
y = df['Exam_Marks']

# Train Linear Regression Model
model = LinearRegression()
model.fit(X, y)
print("Model Training Completed!")
print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)