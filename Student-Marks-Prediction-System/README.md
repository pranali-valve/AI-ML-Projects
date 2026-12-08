# Student Marks Prediction Using Linear Regression

## Project Overview

This project uses **Linear Regression**, a Supervised Machine Learning algorithm, to predict students' exam marks based on the number of hours they study.

The project explores the relationship between study hours and exam performance through data analysis, visualization, model training, and prediction.

## Objectives

- Analyze student study hours and exam marks.
- Explore relationships between input and target variables.
- Visualize data using Matplotlib.
- Build a Linear Regression model using Scikit-learn.
- Predict exam marks for new students.
- Evaluate model performance using regression metrics.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- VS Code

## Project Structure

```text
Student_Marks_Prediction/
│
├── student_marks.py
├── student_data.csv
└── README.md
```

## Dataset Description

The dataset contains two columns:

| Column | Description |
|---|---|
| Study_Hours | Number of hours a student studies |
| Exam_Marks | Marks obtained by the student |

The dataset contains 10 sample records.

## Machine Learning Algorithm

**Linear Regression**

Linear Regression is a supervised learning algorithm used to predict continuous numerical values by identifying the relationship between independent and dependent variables.

### Mathematical Equation

`y = b0 + b1*x`

Where:

- `y` = Predicted exam marks
- `b0` = Intercept
- `b1` = Regression coefficient (slope)
- `x` = Study hours

## Project Workflow

1. Import required Python libraries.
2. Load the dataset using Pandas.
3. Perform basic data exploration.
4. Visualize study hours versus exam marks.
5. Separate features and target variables.
6. Train the Linear Regression model.
7. Visualize the regression line.
8. Predict marks for new students.
9. Compare actual and predicted values.
10. Evaluate model performance.

## Data Visualizations

The project includes the following visualizations:

1. **Scatter Plot:** Shows the relationship between study hours and exam marks.
2. **Regression Line:** Displays the best-fit line learned by the model.
3. **Actual vs Predicted Plot:** Compares actual observations with model predictions.

## Model Evaluation Metrics

The model is evaluated using:

| Metric | Description |
|---|---|
| MAE | Mean Absolute Error |
| MSE | Mean Squared Error |
| RMSE | Root Mean Squared Error |
| R² Score | Coefficient of Determination |

**Note:** Initial evaluation on the training dataset is for demonstration. A train-test split should be used to assess performance on unseen data.

## Key Learnings

Through this project, I learned:

- Fundamentals of Supervised Machine Learning.
- Simple Linear Regression.
- Independent and dependent variables.
- Model training and prediction.
- Data visualization using Matplotlib.
- Regression evaluation metrics.
- Basic Machine Learning workflow using Scikit-learn.

## Future Improvements

- Implement train-test splitting.
- Evaluate model performance on unseen data.
- Add more features to the dataset.
- Experiment with Multiple Linear Regression.
- Develop an interactive prediction application using Streamlit.

## Author

**Pranali Valve**

Aspiring AI/ML Engineer | Python | SQL | Machine Learning | Data Analysis

## Project Status

Completed – Beginner-Level Machine Learning Mini Project.
