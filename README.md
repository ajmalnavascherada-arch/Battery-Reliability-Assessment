# Battery Reliability Assessment and Remaining Useful Life Prediction of Lithium-Ion Cells

## Project Overview

This project investigates lithium-ion battery degradation using simulated lifecycle data representative of charge-discharge aging behavior. The objective is to evaluate battery health evolution, identify end-of-life conditions, and predict remaining useful life using machine learning techniques.

 
## Objectives

* Analyze battery capacity fade over cycling
* Calculate State of Health (SOH)
* Monitor internal resistance growth
* Identify battery End-of-Life (EOL)
* Predict EOL using Linear Regression
* Demonstrate battery reliability engineering concepts


| Metric | Value |
|----------|----------|
| Initial Capacity | 2.0 Ah |
| Final Capacity | 1.4 Ah |
| Capacity Loss | ~30% |
| Actual EOL | 647 Cycles |
| Predicted EOL | 665 Cycles |
| Prediction Error | ~2.8% |

## Methodology

### Dataset Generation

A synthetic battery lifecycle dataset was generated containing:

* Cycle Number
* Capacity (Ah)
* Temperature (°C)
* Internal Resistance (Ohm)
* Voltage (V)

The dataset simulates realistic battery degradation over 1000 cycles.

### Battery Health Metrics

State of Health (SOH) was calculated as:

SOH = Current Capacity / Initial Capacity × 100

The industry-standard End-of-Life threshold was defined as:

SOH = 80%

### Machine Learning

A Linear Regression model was developed using Scikit-Learn to predict battery degradation and estimate End-of-Life.

## Results

* Initial Capacity: ~2.0 Ah
* Final Capacity: ~1.4 Ah
* Capacity Loss: ~30%
* Actual End-of-Life: 647 cycles
* Predicted End-of-Life: 665 cycles
* Prediction Error: ~2.8%

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-Learn

## Engineering Relevance

This project demonstrates core concepts used in battery reliability engineering:

* Battery degradation analysis
* State-of-Health estimation
* Reliability assessment
* Remaining Useful Life prediction
* Engineering data analysis

## Author

Ajmal Navas Cherada
M.Sc. Chemical and Energy Engineering
Otto von Guericke University Magdeburg
