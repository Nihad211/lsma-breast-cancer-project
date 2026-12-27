# Data

Record every data source you use here, one block per source. Copy the block below for each extra source.

Small files (a few MB) can go in this folder. Files over 50 MB must not be committed: download them with `scripts/get_data.py` into `data/raw/`, which git ignores, and say so here.

## Source 1

- Name:Breast Cancer Wisconsin (Diagnostic)
- Link:https://archive.ics.uci.edu/dataset/17/breast%2Bcancer%2Bwisconsin%2Bdiagnostic
  
- Licence:Creative Commons Attribution 4.0 International (CC BY 4.0)
- Date accessed:27 December 2026
- Files in this repository (or "downloaded by scripts/get_data.py"):No separate dataset file is stored in this repository. The dataset is loaded using scikit-learn's load_breast_cancer function.
- Processing: The dataset is loaded from the scikit-learn package. The features and target labels are separated for analysis. No personal identifiers are used.
- Citation: Wolberg, W., Mangasarian, O., Street, N., & Street, W. (1993). Breast Cancer Wisconsin (Diagnostic) [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5DW2B.

## Personal data

This project uses only public, openly licensed or synthetic data. It contains no personal data: no names, contact details, dates of birth, NHS numbers or anything else that could identify a person.
