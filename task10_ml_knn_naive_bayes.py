"""
Task 10: Machine Learning - K-Nearest Neighbors (KNN) & Naïve Bayes
File: task10_ml_knn_naive_bayes.py
"""

import sklearn
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier


def main():
    # a. Verify library installation
    print("==========================================")
    print(f"Scikit-Learn Version: {sklearn.__version__}")
    print("==========================================\n")

    # b. Load dataset
    iris = load_iris(as_frame=True)
    df = iris.frame
    print("--- First 5 Rows of Iris Dataset ---")
    print(df.head())
    print("\nTarget Species:", list(iris.target_names))
    print("-" * 45)

    # c. Prepare features (X) and labels (y), then perform train-test split (70/30)
    X = iris.data
    y = iris.target
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )

    # d & e. K-Nearest Neighbors Classifier
    print("\n1. K-NEAREST NEIGHBORS (KNN)")
    knn = KNeighborsClassifier(n_neighbors=3)
    knn.fit(X_train, y_train)
    knn_preds = knn.predict(X_test)

    # f. KNN Evaluation
    knn_acc = accuracy_score(y_test, knn_preds)
    print(f"KNN Accuracy: {knn_acc * 100:.2f}%\n")
    print("KNN Classification Report:")
    print(classification_report(y_test, knn_preds, target_names=iris.target_names))
    print("-" * 45)

    # g. Naïve Bayes Classifier
    print("\n2. GAUSSIAN NAÏVE BAYES")
    gnb = GaussianNB()
    gnb.fit(X_train, y_train)
    gnb_preds = gnb.predict(X_test)

    # h. Naïve Bayes Evaluation
    gnb_acc = accuracy_score(y_test, gnb_preds)
    print(f"Naïve Bayes Accuracy: {gnb_acc * 100:.2f}%\n")
    print("Naïve Bayes Confusion Matrix:")
    print(confusion_matrix(y_test, gnb_preds))
    print("=" * 45)


if __name__ == "__main__":
    main()