# Project plan

Fill this in **before** you start the analysis, then push it. One page is enough. Replace each comment (the grey text between `<!--` and `-->`) with your own words; you can delete the comments.

## Route
Route: B – Curated dataset (Breast Cancer Wisconsin Diagnostic)


## Question

How well can a machine learning model distinguish between benign and malignant breast tumours using measurements from the Breast Cancer Wisconsin Diagnostic dataset? How much does model performance change when using only three measurements instead of all available measurements?

## Why it matters

Understanding which measurements help distinguish between benign and malignant tumours is an interesting machine learning task. This project will demonstrate how Python can be used to explore scientific data, build classification models and evaluate their performance. The model is for educational purposes only and is not intended for medical diagnosis.

## Data

I will use the publicly available Breast Cancer Wisconsin (Diagnostic) dataset. It contains measurements calculated from digitised images of breast mass samples and labels indicating whether each sample is benign or malignant. I will access the dataset using the load_breast_cancer function from scikit-learn. The original dataset source and licence information will be recorded in data/README.md, together with the access date. No personal patient information will be used.

## Methods

I will use Python with pandas, matplotlib, seaborn and scikit-learn. First, I will inspect the dataset, check for missing values and explore the distribution of the target classes and selected measurements.

I will split the data into training and test sets using a stratified split and a fixed random seed. The test set will remain untouched until the final evaluation.

I will compare a simple baseline classifier with a logistic regression model. I will use a scikit-learn pipeline with standardisation and logistic regression. Model settings will be selected using cross-validation on the training data only.

I will compare a model using all available measurements with a model using three measurements selected in advance. I will evaluate performance using ROC AUC, a confusion matrix, sensitivity and specificity. I will also investigate feature importance and discuss the limitations of this method.

## Expected figures

1. A bar chart showing the number of benign and malignant samples.

2. Boxplots comparing selected measurements between benign and malignant samples.

3. ROC curves comparing the baseline model and the logistic regression models using all measurements and three measurements.

## Risks

The dataset is relatively small, and some measurements may be strongly correlated. This could affect model interpretation and feature importance. The model may perform well on this dataset but may not generalise to other populations or clinical settings. The test set must not be used for model selection or parameter tuning. Results will be interpreted carefully, and no medical conclusions or diagnostic recommendations will be made.
