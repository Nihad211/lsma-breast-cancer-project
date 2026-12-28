
# Breast Cancer Classification Using Logistic Regression: Comparing 30 Features with Three Selected Features

## Summary

This project investigated how well machine learning can distinguish between benign and malignant breast tumours using the Breast Cancer Wisconsin Diagnostic dataset. A second aim was to determine whether a model using only three selected measurements could achieve performance close to a model using all 30 available measurements.

The analysis used a logistic regression classifier. The dataset was divided into training and test sets using a stratified 80:20 split. Model performance was assessed using five-fold stratified cross-validation and a final evaluation on the held-out test set. A majority-class baseline was included for comparison.

The model using all 30 features achieved a mean cross-validation ROC-AUC of approximately 0.996 (SD = 0.005). The model using three selected features achieved a mean ROC-AUC of approximately 0.976 (SD = 0.008). On the test set, the all-feature model achieved a ROC-AUC of 0.996 and an accuracy of 96.5%. The three-feature model achieved a ROC-AUC of 0.984 and an accuracy of 92.1%. The baseline achieved an accuracy of 63.2% and a ROC-AUC of 0.500.

These results suggest that the three selected measurements contain substantial information for classification, although the full feature set performed better in this experiment.

## Question

The main research question was:

How well can a machine learning model distinguish between benign and malignant breast tumours using measurements from the Breast Cancer Wisconsin Diagnostic dataset? How much does model performance change when using only three measurements instead of all available measurements?

This question is relevant because machine learning models can identify patterns in numerical measurements that may help distinguish between different tumour classes. However, a model with fewer measurements may be easier to understand and potentially less demanding to collect.

The project compared two logistic regression models. The first used all 30 numerical features. The second used three selected features: mean radius, mean texture and mean concavity.

The aim was not to develop a clinical diagnostic tool. Instead, this was an educational investigation of classification methods using a public dataset.

## Data

The project used the Breast Cancer Wisconsin (Diagnostic) dataset, available through the UCI Machine Learning Repository and through scikit-learn.

The dataset contains 569 observations and 30 numerical features. Each observation represents measurements derived from a digitised image of a fine needle aspirate of a breast mass. The features describe characteristics of cell nuclei, including radius, texture, perimeter, area, smoothness and concavity.

The original target variable distinguishes benign and malignant tumours. For this analysis, the target was recoded so that malignant cases were represented by 1 and benign cases by 0.

The dataset was loaded using the `load_breast_cancer` function from scikit-learn. No separate raw data file was required. The source, licence information and processing details are documented in `data/README.md`.

The dataset is public and does not contain direct patient identifiers in the version used for this educational project. No private patient records were used.

The data were checked for missing values. Rows containing missing values would have been removed during cleaning. The resulting dataset contained the observations used in the analysis.

One limitation is that this dataset is relatively small and represents a specific historical collection. It may not represent the diversity of patients, imaging procedures or clinical settings encountered in modern healthcare.

## Methods

The analysis was conducted in Python using pandas, matplotlib, seaborn and scikit-learn.

First, the dataset was loaded into a pandas DataFrame. The target variable was recoded to represent malignant tumours as 1 and benign tumours as 0. Missing values were checked and removed if present.

Exploratory data analysis was performed before model fitting. A class distribution plot was created to show the number of benign and malignant observations. A boxplot of mean radius by tumour class was also produced to examine differences between the groups.

The dataset was divided into training and test sets. The test set contained 20% of the observations, while 80% were used for training and model comparison. Stratification was applied to preserve the proportions of the two tumour classes in both sets. A fixed random seed of 42 was used to make the split reproducible.

A majority-class dummy classifier was used as the baseline. This classifier always predicted the most frequent class in the training data. It provided a simple reference point against which the logistic regression models could be compared.

Two logistic regression models were developed. The first used all 30 available numerical features. The second used only three selected features: mean radius, mean texture and mean concavity.

Both models included a StandardScaler followed by logistic regression. Scaling was necessary because the numerical features have different units and ranges. The scaler was included in a scikit-learn pipeline so that it was fitted separately within each training fold during cross-validation. This helped prevent information leakage from validation data into the scaling procedure.

Model comparison was performed using five-fold stratified cross-validation on the training data. ROC-AUC was used as the main comparison metric. The mean and standard deviation of the five fold scores were recorded.

After cross-validation, both logistic regression models were fitted using the full training set and evaluated on the held-out test set. The test set was not used during model fitting or cross-validation.

Performance was assessed using ROC-AUC and accuracy. ROC-AUC measures how well a classifier ranks positive cases above negative cases across different classification thresholds. Accuracy measures the proportion of predictions that were correct at the default classification threshold.

ROC curves were plotted for both logistic regression models. A confusion matrix was also created for the all-feature model.

Finally, permutation importance was calculated for the all-feature model. This method measures how much model performance decreases when the values of one feature are randomly shuffled. Features that cause a larger decrease in ROC-AUC when shuffled are considered more important to the fitted model.

## Results

The dataset contained 569 observations and 30 numerical features. Exploratory analysis was performed to examine the class distribution and the relationship between mean radius and tumour class.

The baseline classifier achieved a test accuracy of 63.2% and a ROC-AUC of 0.500. Its ROC-AUC indicates that it did not meaningfully distinguish between benign and malignant cases.

The all-feature logistic regression model performed substantially better. Its mean cross-validation ROC-AUC was 0.9958, with a standard deviation of 0.0047. On the independent test set, it achieved a ROC-AUC of 0.9960 and an accuracy of 96.5%.

The model using three selected features also performed well. Its mean cross-validation ROC-AUC was 0.9762, with a standard deviation of 0.0075. On the test set, it achieved a ROC-AUC of 0.9838 and an accuracy of 92.1%.

The difference in test accuracy between the two logistic regression models was approximately 4.4 percentage points. The difference in test ROC-AUC was approximately 0.012.

The results therefore indicate that using all 30 features produced the strongest classification performance in this experiment. However, the three-feature model retained a high level of discrimination despite using substantially fewer measurements.

The ROC curves provide a visual comparison of the models across classification thresholds. The permutation importance analysis provides an additional view of which features contributed most to the predictions of the all-feature model.

The generated figures and numerical results are saved in the `figures/` and `results/` directories.

## Figures

![Distribution of tumour classes](figures/class_distribution.png)

*Figure 1: Distribution of tumour classes.* The dataset contains 357 benign (62.7%) and 212 malignant (37.3%) cases. The classes are moderately imbalanced, which is why a stratified split was used.

![Mean radius by tumour class](figures/mean_radius_boxplot.png)

*Figure 2: Mean radius by tumour class.* Malignant tumours tend to have a larger mean radius (median about 17.3 compared with 12.2). The boxes do not overlap, but the full ranges do, so mean radius alone cannot separate all cases.

![ROC curves](figures/roc_curves.png)

*Figure 3: ROC curves on the test set.* The curves show the true positive rate against the false positive rate across all thresholds. Both models perform far better than random guessing. The all-feature model (AUC = 0.996) performs slightly better than the three-feature model (AUC = 0.984).

![Confusion matrix](figures/confusion_matrix.png)

*Figure 4: Confusion matrix for the all-feature model.* The model misclassified 4 of 114 test cases: one benign tumour and three malignant tumours.

![Top 10 permutation importances](figures/feature_importance.png)

*Figure 5: Top 10 permutation importances for the all-feature model.* Worst texture had the largest effect, followed by radius error and worst symmetry. All decreases in ROC-AUC were small (below 0.007), possibly because correlated features share information. The three selected features are not among the top 10, but this does not mean that they are uninformative. Permutation importance indicates predictive usefulness, not causation.

## Discussion and limitations

The results show that logistic regression can achieve high classification performance on the Breast Cancer Wisconsin Diagnostic dataset. The model using all 30 features achieved a test ROC-AUC close to 1.0 and an accuracy of 96.5%. This was considerably better than the majority-class baseline.

The three-feature model also achieved strong results. Its test ROC-AUC was 0.984 and its accuracy was 92.1%. This suggests that mean radius, mean texture and mean concavity contain useful information for distinguishing between the two tumour classes.

However, reducing the number of features resulted in a decrease in performance. The all-feature model had a higher cross-validation ROC-AUC and a higher test accuracy. Therefore, the three selected features did not fully replace the information contained in the remaining measurements.

The relatively low standard deviations across the cross-validation folds suggest that performance was reasonably consistent across the five training and validation splits. Nevertheless, five folds from one dataset do not establish that the model will perform equally well on other populations.

Several limitations should be considered.

First, the dataset is relatively small and comes from a particular source and collection period. Its results may not generalise to different hospitals, populations or measurement procedures.

Second, only one train-test split was used for the final evaluation. Although a fixed random seed improves reproducibility, another split could produce somewhat different test results.

Third, the three features were selected in advance rather than through a systematic feature-selection procedure. Other combinations of three features might perform differently.

Fourth, accuracy depends on the classification threshold. In a medical context, false negatives and false positives have different consequences. Sensitivity and specificity should therefore also be considered when evaluating a diagnostic model. The current results should not be interpreted as sufficient evidence for clinical use.

Fifth, permutation importance describes how much a fitted model relies on a feature in this dataset. Correlated features can share information, so importance values should not be interpreted as proof of biological or clinical causation.

Finally, logistic regression is a relatively simple model. Other approaches might perform differently, but comparing many algorithms was outside the scope of this project.

Overall, the findings answer the research question: the model using all 30 features performed best, while the three-feature model still achieved strong classification performance. This demonstrates a possible trade-off between model simplicity and predictive performance.

## Reproducibility

The analysis was performed using Python 3.15.3.

The following packages were used:

- pandas
- matplotlib
- seaborn
- scikit-learn

Install the packages with:

`python3 -m pip install pandas matplotlib seaborn scikit-learn`

Run the analysis from the project root directory with:

`python3 scripts/analysis.py`

The random seed was fixed at 42. The script creates the figures in `figures/` and the result tables in `results/`.

## AI use

ChatGPT was used as an assistant during this project. It helped explain Python concepts, support the development of the analysis script, explain errors and assist with interpreting the model results.

The generated code was run locally in Python. The resulting output files and numerical results were inspected. The project author remains responsible for checking the correctness of the code, analysis and conclusions.

## References

1. Wolberg, W. H., Mangasarian, O. L., Street, W. N. and Street, W. H. (1993). Breast Cancer Wisconsin (Diagnostic) dataset. UCI Machine Learning Repository. https://doi.org/10.24432/C5DW2B

2. UCI Machine Learning Repository. Breast Cancer Wisconsin (Diagnostic). https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic

3. scikit-learn developers. `load_breast_cancer` documentation. https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html

4. scikit-learn developers. Logistic regression documentation. https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression
