
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from sklearn.datasets import load_breast_cancer
from sklearn.dummy import DummyClassifier
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import (
    StratifiedKFold,
    cross_val_score,
    train_test_split,
)
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


SEED = 42

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "figures"
RESULTS = ROOT / "results"

FIGURES.mkdir(exist_ok=True)
RESULTS.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

THREE_FEATURES = [
    "mean radius",
    "mean texture",
    "mean concavity",
]


def load_data():
    """Load the public breast cancer dataset."""
    dataset = load_breast_cancer(as_frame=True)
    df = dataset.frame.copy()

    # In the original sklearn dataset:
    # 0 = malignant, 1 = benign.
    df["malignant"] = (dataset.target == 0).astype(int)

    print("Dataset loaded.")
    print("Rows:", len(df))
    print("Features:", len(dataset.feature_names))

    return df, list(dataset.feature_names)


def clean(df):
    """Remove rows with missing values."""
    cleaned = df.dropna().copy()
    print("Rows after cleaning:", len(cleaned))
    return cleaned


def explore(df):
    """Create exploratory figures."""
    plt.figure(figsize=(6, 4))
    sns.countplot(data=df, x="malignant")
    plt.xticks([0, 1], ["Benign", "Malignant"])
    plt.title("Distribution of tumour classes")
    plt.xlabel("Tumour class")
    plt.ylabel("Number of samples")
    plt.tight_layout()
    plt.savefig(FIGURES / "class_distribution.png", dpi=300)
    plt.close()

    plt.figure(figsize=(7, 5))
    sns.boxplot(data=df, x="malignant", y="mean radius")
    plt.xticks([0, 1], ["Benign", "Malignant"])
    plt.title("Mean radius by tumour class")
    plt.xlabel("Tumour class")
    plt.ylabel("Mean radius")
    plt.tight_layout()
    plt.savefig(FIGURES / "mean_radius_boxplot.png", dpi=300)
    plt.close()

    print("Exploratory figures saved.")


def split_and_baseline(df, features):
    """Split data and create a baseline classifier."""
    X = df[features]
    y = df["malignant"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        stratify=y,
        random_state=SEED,
    )

    baseline = DummyClassifier(strategy="most_frequent")
    baseline.fit(X_train, y_train)

    return X_train, X_test, y_train, y_test, baseline


def make_model():
    """Create a logistic regression pipeline."""
    return make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=5000, random_state=SEED),
    )


def compare(X_train, y_train, features):
    """Compare all features with the three selected features."""
    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=SEED,
    )

    results = []

    for name, selected_features in [
        ("All features", features),
        ("Three features", THREE_FEATURES),
    ]:
        model = make_model()

        scores = cross_val_score(
            model,
            X_train[selected_features],
            y_train,
            cv=cv,
            scoring="roc_auc",
        )

        results.append({
            "model": name,
            "mean_cv_auc": scores.mean(),
            "std_cv_auc": scores.std(),
        })

        print(
            f"{name}: mean CV AUC = "
            f"{scores.mean():.3f} "
            f"(SD = {scores.std():.3f})"
        )

    results_df = pd.DataFrame(results)
    results_df.to_csv(
        RESULTS / "cross_validation_results.csv",
        index=False,
    )

    return results_df


def test_once(X_train, X_test, y_train, y_test, features):
    """Evaluate both models and the baseline on the held-out test set."""
    models = {
        "All features": features,
        "Three features": THREE_FEATURES,
    }

    fitted_models = {}
    predictions = {}
    rows = []

    baseline = DummyClassifier(strategy="most_frequent")
    baseline.fit(X_train, y_train)

    baseline_prob = baseline.predict_proba(X_test)[:, 1]
    baseline_pred = baseline.predict(X_test)

    rows.append({
        "model": "Baseline",
        "test_auc": roc_auc_score(y_test, baseline_prob),
        "accuracy": accuracy_score(y_test, baseline_pred),
    })

    for name, selected_features in models.items():
        model = make_model()
        model.fit(X_train[selected_features], y_train)

        prob = model.predict_proba(X_test[selected_features])[:, 1]
        pred = model.predict(X_test[selected_features])

        fitted_models[name] = model
        predictions[name] = (prob, pred)

        rows.append({
            "model": name,
            "test_auc": roc_auc_score(y_test, prob),
            "accuracy": accuracy_score(y_test, pred),
        })

    results_df = pd.DataFrame(rows)
    results_df.to_csv(RESULTS / "test_results.csv", index=False)

    # ROC curves for all three approaches.
    plt.figure(figsize=(7, 5))

    for name, (prob, _) in predictions.items():
        fpr, tpr, _ = roc_curve(y_test, prob)
        auc = roc_auc_score(y_test, prob)
        plt.plot(fpr, tpr, label=f"{name} (AUC = {auc:.3f})")

    plt.plot([0, 1], [0, 1], "k--", label="Random classifier")
    plt.xlabel("False positive rate")
    plt.ylabel("True positive rate")
    plt.title("ROC curves on the test set")
    plt.legend()
    plt.tight_layout()
    plt.savefig(FIGURES / "roc_curves.png", dpi=300)
    plt.close()

    # Confusion matrix for the all-feature model.
    all_pred = predictions["All features"][1]
    cm = confusion_matrix(y_test, all_pred)

    plt.figure(figsize=(5, 4))
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["Benign", "Malignant"],
        yticklabels=["Benign", "Malignant"],
    )
    plt.xlabel("Predicted class")
    plt.ylabel("True class")
    plt.title("Confusion matrix: all features")
    plt.tight_layout()
    plt.savefig(FIGURES / "confusion_matrix.png", dpi=300)
    plt.close()

    print("\nTest results:")
    print(results_df.to_string(index=False))

    return fitted_models


def save_importance(model, X_test, y_test):
    """Calculate permutation importance for the all-feature model."""
    result = permutation_importance(
        model,
        X_test,
        y_test,
        scoring="roc_auc",
        n_repeats=20,
        random_state=SEED,
    )

    importance_df = pd.DataFrame({
        "feature": X_test.columns,
        "importance_mean": result.importances_mean,
        "importance_std": result.importances_std,
    }).sort_values("importance_mean", ascending=False)

    importance_df.to_csv(
        RESULTS / "feature_importance.csv",
        index=False,
    )

    top = importance_df.head(10).sort_values("importance_mean")

    plt.figure(figsize=(8, 6))
    plt.barh(top["feature"], top["importance_mean"])
    plt.xlabel("Decrease in ROC AUC after permutation")
    plt.title("Top 10 permutation importances")
    plt.tight_layout()
    plt.savefig(FIGURES / "feature_importance.png", dpi=300)
    plt.close()

    print("Feature importance saved.")


def main():
    df, features = load_data()
    df = clean(df)

    explore(df)

    X_train, X_test, y_train, y_test, baseline = split_and_baseline(
        df,
        features,
    )

    print("\nCross-validation comparison:")
    compare(X_train, y_train, features)

    print("\nFinal test-set comparison:")
    fitted_models = test_once(
        X_train,
        X_test,
        y_train,
        y_test,
        features,
    )

    save_importance(
        fitted_models["All features"],
        X_test,
        y_test,
    )

    print("\nAnalysis completed.")
    print("Figures saved in:", FIGURES)
    print("Results saved in:", RESULTS)


if __name__ == "__main__":
    main()
