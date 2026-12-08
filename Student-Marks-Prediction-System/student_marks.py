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

# Visualize Regression Line 
predicted_marks = model.predict(X)

plt.figure(figsize=(8, 5))

plt.scatter(
    X,
    y,
    color='blue',
    label='Actual Marks'
)

plt.plot(
    X,
    predicted_marks,
    color='red',
    label='Regression Line'
)

plt.xlabel("Study Hours")
plt.ylabel("Exam Marks")

plt.title("Linear Regression - Student Marks Prediction")
plt.legend()
plt.grid(True)
plt.show()

# Predict Student Marks
new_students = pd.DataFrame({
    'Study_Hours': [3, 5, 7, 9, 11]
})

predictions = model.predict(new_students)
new_students['Predicted_Marks'] = predictions
print(new_students)

# Actual vs Predicted Visualization 
plt.figure(figsize=(8, 5))

plt.scatter(
    df['Study_Hours'],
    df['Exam_Marks'],
    color='blue',
    label='Actual'
)

plt.scatter(
    df['Study_Hours'],
    predicted_marks,
    color='red',
    marker='x',
    label='Predicted'
)

plt.xlabel("Study Hours")
plt.ylabel("Exam Marks")

plt.title("Actual vs Predicted Marks")

plt.legend()
plt.grid(True)
plt.show()

# Evaluate Model Performance 
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

mae = mean_absolute_error(y, predicted_marks)

mse = mean_squared_error(y, predicted_marks)

rmse = np.sqrt(mse)

r2 = r2_score(y, predicted_marks)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)