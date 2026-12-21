import os
import joblib
import numpy as np
import pandas as pd

from xgboost import XGBClassifier

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    GridSearchCV
)

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from sklearn.utils.class_weight import compute_sample_weight

# Load dataset

df = pd.read_csv("classification.csv")

df = df.drop(
    columns=["Unnamed: 0", "umap_1", "umap_2"],
    errors="ignore"
)

X = df.drop("cluster", axis=1)
y = df["cluster"]

X.columns = X.columns.astype(str)

print(f"Samples : {len(df)}")
print(f"Features: {X.shape[1]}")
print(f"Classes : {len(np.unique(y))}")


# Train / Test split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

print("\nTrain shape:", X_train.shape)
print("Test shape :", X_test.shape)

# Sample weights (class imbalance handling)

sample_weights = compute_sample_weight(
    class_weight="balanced",
    y=y_train
)


# XGBoost model (stable + SHAP compatible)

xgb = XGBClassifier(
    objective="multi:softprob",
    eval_metric="mlogloss",
    tree_method="hist",
    random_state=42,
    n_jobs=-1
)


# Grid Search 

param_grid = {
    "n_estimators": [200, 400],
    "max_depth": [3, 5, 7],
    "learning_rate": [0.01, 0.05, 0.1],
    "subsample": [0.8, 1.0],
    "colsample_bytree": [0.8, 1.0],
    "gamma": [0, 0.1],
    "reg_alpha": [0, 0.01],
    "reg_lambda": [1, 5],
    "min_child_weight": [1, 3]
}


cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)


grid = GridSearchCV(
    estimator=xgb,
    param_grid=param_grid,
    scoring="f1_macro",
    cv=cv,
    n_jobs=-1,          # full parallelization
    verbose=2,
    refit=True
)

# Train model

print("\nStarting Grid Search...")

grid.fit(
    X_train,
    y_train,
    sample_weight=sample_weights
)

print("\nGrid Search complete")

# Best model

best_model = grid.best_estimator_

print("\nBest parameters:")
print(grid.best_params_)

print("\nBest CV score:")
print(grid.best_score_)

# Evaluation

y_pred = best_model.predict(X_test)
y_prob = best_model.predict_proba(X_test)

acc = accuracy_score(y_test, y_pred)

report = classification_report(
    y_test,
    y_pred,
    output_dict=True
)

cm = confusion_matrix(y_test, y_pred)

print("\nTest Accuracy:", acc)


# Save ONLY stable objects (IMPORTANT FIX)

os.makedirs("xgb_results", exist_ok=True)

joblib.dump(best_model, "xgb_results/best_xgb_model.pkl")

joblib.dump(X_train, "xgb_results/X_train.pkl")
joblib.dump(X_test, "xgb_results/X_test.pkl")
joblib.dump(y_train, "xgb_results/y_train.pkl")
joblib.dump(y_test, "xgb_results/y_test.pkl")
joblib.dump(y_pred, "xgb_results/y_pred.pkl")
joblib.dump(y_prob, "xgb_results/y_prob.pkl")

joblib.dump(report, "xgb_results/classification_report.pkl")
joblib.dump(cm, "xgb_results/confusion_matrix.pkl")

pd.DataFrame(grid.cv_results_).to_csv(
    "xgb_results/cv_results.csv",
    index=False
)

print("\nAll files saved in xgb_results/")
