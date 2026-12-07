import json
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

from features import CodePreprocessor, HandcraftedFeatureExtractor

BASE_DIR = Path(__file__).resolve().parent
DATASET_DIR = BASE_DIR / "dataset"
MODEL_PATH = BASE_DIR / "model.pkl"
METRICS_PATH = BASE_DIR / "metrics.json"

FOLDER_TO_LABEL = {
    "bubble_sort": "Bubble Sort",
    "selection_sort": "Selection Sort",
    "insertion_sort": "Insertion Sort",
    "merge_sort": "Merge Sort",
    "quick_sort": "Quick Sort",
    "linear_search": "Linear Search",
    "binary_search": "Binary Search",
    "bfs": "BFS",
    "dfs": "DFS",
}


def load_dataset():
    samples = []
    labels = []
    for folder_name, display_label in sorted(FOLDER_TO_LABEL.items()):
        algo_dir = DATASET_DIR / folder_name
        if not algo_dir.is_dir():
            raise FileNotFoundError(f"Missing dataset folder: {algo_dir}")
        files = sorted(list(algo_dir.glob("*.py")) + list(algo_dir.glob("*.cpp")))
        for file_path in files:
            lang = "python" if file_path.suffix == ".py" else "cpp"
            code = file_path.read_text(encoding="utf-8")
            samples.append((code, lang))
            labels.append(display_label)
    return samples, labels


def build_feature_union():
    return FeatureUnion(
        [
            (
                "tfidf",
                Pipeline(
                    [
                        ("preprocess", CodePreprocessor()),
                        (
                            "vectorizer",
                            TfidfVectorizer(
                                token_pattern=r"\S+",
                                ngram_range=(1, 3),
                                max_features=2000,
                                sublinear_tf=True,
                                lowercase=False,
                            ),
                        ),
                    ]
                ),
            ),
            (
                "handcrafted",
                Pipeline(
                    [
                        ("extract", HandcraftedFeatureExtractor()),
                        ("scale", StandardScaler()),
                    ]
                ),
            ),
        ]
    )


def main():
    X, y = load_dataset()
    class_labels = sorted(set(y))
    print(f"Loaded {len(X)} samples across {len(class_labels)} algorithms.")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"Train size: {len(X_train)} | Test size: {len(X_test)}\n")

    classifiers = {
        "Logistic Regression": LogisticRegression(max_iter=2000, C=2.0, random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=150, random_state=42),
        "SVM": CalibratedClassifierCV(
            SVC(kernel="linear", C=1.5, random_state=42),
            cv=3,
            ensemble=False,
        ),
    }

    best_name = None
    best_pipeline = None
    best_acc = -1.0
    all_results = {}

    for name, clf in classifiers.items():
        pipe = Pipeline(
            [
                ("features", build_feature_union()),
                ("clf", clf),
            ]
        )
        pipe.fit(X_train, y_train)
        y_pred = pipe.predict(X_test)

        acc = float(accuracy_score(y_test, y_pred))
        prec = float(precision_score(y_test, y_pred, average="weighted", zero_division=0))
        rec = float(recall_score(y_test, y_pred, average="weighted", zero_division=0))
        f1 = float(f1_score(y_test, y_pred, average="weighted", zero_division=0))
        cm = confusion_matrix(y_test, y_pred, labels=class_labels)

        print(f"=== {name} ===")
        print(f"Accuracy : {acc:.4f}")
        print(f"Precision: {prec:.4f}")
        print(f"Recall   : {rec:.4f}")
        print(f"F1-score : {f1:.4f}")
        print("Confusion Matrix:")
        cm_df = pd.DataFrame(cm, index=class_labels, columns=class_labels)
        print(cm_df.to_string())
        print()

        all_results[name] = {
            "accuracy": round(acc, 4),
            "precision": round(prec, 4),
            "recall": round(rec, 4),
            "f1": round(f1, 4),
            "confusion_matrix": cm.tolist(),
        }

        if acc > best_acc:
            best_acc = acc
            best_name = name
            best_pipeline = pipe

    joblib.dump(best_pipeline, MODEL_PATH, compress=3)
    size_kb = MODEL_PATH.stat().st_size / 1024.0
    print(f"Best model: {best_name} (Test Accuracy: {best_acc:.4f})")
    print(f"Saved model to {MODEL_PATH} ({size_kb:.1f} KB)")

    best_metrics = all_results[best_name]
    metrics_payload = {
        "best_model": best_name,
        "accuracy": best_metrics["accuracy"],
        "precision": best_metrics["precision"],
        "recall": best_metrics["recall"],
        "f1": best_metrics["f1"],
        "labels": class_labels,
        "confusion_matrix": best_metrics["confusion_matrix"],
        "dataset_size": len(X),
        "train_size": len(X_train),
        "test_size": len(X_test),
        "models": all_results,
    }
    METRICS_PATH.write_text(json.dumps(metrics_payload, indent=2), encoding="utf-8")
    print(f"Saved metrics to {METRICS_PATH}")


if __name__ == "__main__":
    main()
