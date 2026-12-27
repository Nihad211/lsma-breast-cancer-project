
# Breast Cancer Classification with Machine Learning

## Project overview

This independent project investigates how well machine learning can distinguish between benign and malignant breast tumours using the Breast Cancer Wisconsin Diagnostic dataset.

The main research question is:

**How well can a machine learning model distinguish between benign and malignant breast tumours using measurements from the Breast Cancer Wisconsin Diagnostic dataset? How much does model performance change when using only three measurements instead of all available measurements?**

## Dataset

The project uses the publicly available Breast Cancer Wisconsin (Diagnostic) dataset, accessed through scikit-learn.

The dataset contains 569 samples and 30 numerical features describing cell nuclei.

Source: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic)

Licence: CC BY 4.0 (see the dataset source and data/README.md).

## Methods

The analysis includes:

- Exploratory data analysis.
- A stratified 80/20 train-test split.
- A majority-class baseline classifier.
- Logistic regression using all 30 features.
- Logistic regression using three selected features.
- Five-fold stratified cross-validation.
- Evaluation using ROC-AUC and accuracy.
- Permutation feature importance.

The analysis uses a fixed random seed of 42.

## Main results

| Model | Test ROC-AUC | Test accuracy |
|---|---:|---:|
| Baseline | 0.500 | 63.2% |
| All features | 0.996 | 96.5% |
| Three features | 0.984 | 92.1% |

The model using all 30 features performed best. The model using only three features also achieved strong results.

## Project structure

- `plan.md`: project plan and research question.
- `data/README.md`: dataset source and licence information.
- `scripts/analysis.py`: analysis script.
- `figures/`: generated figures.
- `results/`: generated result tables.
- `report.md`: full project report.

## Reproducibility

Install the required packages:

```bash
python3 -m pip install pandas matplotlib seaborn scikit-learn
```

Run the analysis from the project root folder:

```bash
python3 scripts/analysis.py
```

## Limitations

This is an educational analysis of a public dataset. The test results come from one train-test split and should not be interpreted as evidence of clinical performance. The dataset may not represent all patient populations or clinical settings.

## AI use

ChatGPT was used to support coding, explain Python errors and assist with interpreting results and preparing project documentation. The code was run locally, and the generated outputs were checked. The project author remains responsible for verifying the analysis and conclusions.
