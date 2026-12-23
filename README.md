# California Housing: Predicting House Prices

I explored the California Housing dataset and trained a Linear Regression
model to predict median house prices, then checked it against a simple baseline.

## Results
| Model | Test MAE | Test RMSE | R² |
|---|---|---|---|
| Baseline (always the average price) | 0.906 | 1.1455 | -0.00022 |
| Linear Regression | 0.533 | 0.746 | 0.576 |

## What is MAE?
MAE (Mean Absolute Error) is the average size of the model's mistakes.
Prices are in units of $100,000, so on average the prediction is off by about $53,300.
The baseline is off by about $90,600, so the model is a big improvement.

## Key findings
- Median income is the feature most related to price.
- House age has almost no relationship with price.
- Prices are capped at 5.0 ($500,000) in this dataset, so about 1,000 districts
  sit at the cap. This is a data limitation and makes high prices harder to predict.

## Other metrics
- **RMSE**: like MAE but squares errors first, so big misses count more.
- **R²**: the share of price variation the model explains (0 to 1).

## Run it
pip install pandas matplotlib scikit-learn jupyter
jupyter notebook housing.ipynb
