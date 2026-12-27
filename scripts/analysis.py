"""Independent project: Introduction to Python.

Your analysis, from raw data to figures and results. Run it from the top
folder of your copy, so that the paths below work. Replace every TODO with
your own code; delete the steps your route does not need, and add any it does.

You may work in a Jupyter notebook in scripts/ instead. If you do, restart it
and run every cell from the top before you push.
"""
from pathlib import Path

# TODO: import what you need, for example:
# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
FIGURES = ROOT / "figures"
RESULTS = ROOT / "results"

SEED = 42  # fix every random seed, and give it in your report


def load_data():
    """Step 1 · Load.

    TODO: read your data from DATA (or DATA / "raw" if get_data.py fetched it).
    Print the number of rows and columns, so you can quote them in the report.
    Lessons 3 and 4.
    """


def clean(df):
    """Step 2 · Clean.

    TODO: count missing values, fix types and codes (for example "?" for
    missing), and drop or impute with a reason. Print how many rows each
    step removes, and note it in data/README.md under Processing.
    Lesson 4.
    """


def explore(df):
    """Step 3 · Explore.

    TODO: describe the data and make your first figure, for example the
    distribution of the outcome. Save it to FIGURES, not just on screen.
    Lessons 5, 9, 10 and 13.
    """


def split_and_baseline(df):
    """Step 4 · Split and set a baseline.

    TODO: if you predict anything, hold out a test set now (fixed seed,
    stratified for a class) and lock it away until step 6. Score a simple
    baseline: the training mean, the most common class, or a simple rule.
    Lessons 28, 29 and 30.
    """


def compare(train):
    """Step 5 · Compare methods on the training set only.

    TODO: cross-validate two to four models (or analyses) with the same folds,
    scaling inside a pipeline. Record the mean and spread of the score.
    Choose one, and write down why, before you touch the test set.
    Lessons 30, 31, 32 and 34.
    """


def test_once(model, train, test):
    """Step 6 · Test once.

    TODO: fit the chosen model on the whole training set and score it once on
    the test set, next to the baseline. Make a figure of the result.
    Lessons 29, 32 and 34.
    """


def interpret(model, test):
    """Step 7 · Interpret.

    TODO: what did the model use (for example permutation importance), and can
    its outputs be trusted (for example calibration)? Make a figure.
    Lessons 33 and 34.
    """


def save_results():
    """Step 8 · Save.

    TODO: write the numbers your report quotes to RESULTS (CSV or JSON), so
    every number in report.md can be traced to a file. Figures go to FIGURES:
    labelled axes, units, accessible colours, 300 dpi. Lessons 12 and 16.
    """


def main():
    FIGURES.mkdir(exist_ok=True)
    RESULTS.mkdir(exist_ok=True)
    # TODO: call your steps in order, passing each one's output to the next.


if __name__ == "__main__":
    main()
