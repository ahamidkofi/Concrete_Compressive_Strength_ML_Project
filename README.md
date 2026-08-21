# Concrete Compressive Strength Prediction Using Machine Learning

## Project Overview

This project develops a machine-learning regression system for predicting the compressive strength of concrete from its mixture composition and curing age.

The model uses eight concrete mix parameters as inputs and predicts compressive strength in MPa.

## Objectives

- Predict concrete compressive strength from mixture parameters.
- Compare multiple machine-learning regression models.
- Identify the best-performing model using standard regression metrics.
- Develop an interactive Streamlit application for rapid strength prediction.

## Dataset

The dataset contains 1,030 concrete mixtures with the following input features:

- Cement
- Blast Furnace Slag
- Fly Ash
- Water
- Superplasticizer
- Coarse Aggregate
- Fine Aggregate
- Age

### Target Variable

**Concrete Compressive Strength (MPa)**

## Machine Learning Models

Three regression models were trained and compared:

1. Linear Regression
2. Random Forest Regression
3. Gradient Boosting Regression

Models were evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

## Model Performance

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Linear Regression | 7.75 MPa | 9.80 MPa | 0.628 |
| Random Forest | 3.79 MPa | 5.57 MPa | 0.879 |
| Gradient Boosting | 4.09 MPa | 5.42 MPa | 0.886 |

Gradient Boosting achieved the highest R² score and was selected as the final model.

## Application

The trained model was integrated into an interactive Streamlit application.

Users can enter:

- Cement content
- Blast Furnace Slag
- Fly Ash
- Water
- Superplasticizer
- Coarse Aggregate
- Fine Aggregate
- Concrete age

The application then provides an estimated concrete compressive strength in MPa.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib
- Streamlit
- Jupyter Notebook


