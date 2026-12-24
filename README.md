# California Housing Price Prediction

Predicting median house values with regression models, built over two weeks as a beginner machine learning project.

## Week 1: Baseline and Linear Regression

- Explored the data with plots
- Split it into training and test sets
- Compared a mean-prediction baseline with Linear Regression
- Plotted predicted vs actual values

| Model | MAE |
|---|---|
| Mean baseline | 0.906 |
| Linear Regression | 0.533 |

Linear Regression also scored an RMSE of 0.746 and an R² of 0.576.

## Week 2: Tree Models

- Trained a Decision Tree and plotted how tree depth affects overfitting
- Trained a Random Forest
- Added a bedroom ratio feature
- Checked feature importances
- Compared models using 5-fold cross-validation
- Saved the model with joblib

| Model | 5-fold CV MAE |
|---|---|
| Linear Regression | 0.529 |
| Decision Tree | 0.423 |
| Random Forest | 0.348 |

**Random Forest performed best**, with a CV MAE about 34% lower than Linear Regression.

## Notes

- Target values are in units of $100,000, so an MAE of 0.348 is about $34,800.
- Lower MAE and RMSE are better.
- The saved model file is not included in this repository because of its size.

## Tools

Python, scikit-learn, Jupyter Notebook
