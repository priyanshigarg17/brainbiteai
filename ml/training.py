import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import joblib
import pandas as pd

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, ExtraTreesClassifier
from sklearn.metrics import f1_score

from ml.data_fetching import load_training_data
from ml.feature_engineering import engineer_features
from ml.preprocessing import build_preprocessor

MODELS = {
    "random_forest": RandomForestClassifier(
        n_estimators=300,
        max_depth=10,
        min_samples_leaf=10,
        random_state=42
    ),
    "extra_trees": ExtraTreesClassifier(
        n_estimators=300,
        max_depth=10,
        min_samples_leaf=10,
        random_state=42
    )
}

PARAMS = {
    "random_forest": {
        "clf__n_estimators": [100, 200],
        "clf__max_depth": [None, 10]
    },
    "extra_trees": {
        "clf__n_estimators": [100, 200],
        "clf__max_depth": [None, 10]
    }
}


def train():

    os.makedirs("models", exist_ok=True)

    df = load_training_data()
    df = engineer_features(df)
    
    target_col = "actual_food" if "actual_food" in df.columns else "food_category"

    y = df[target_col]
    X = df.drop(target_col, axis=1)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    best_score = 0
    best_model = None
    best_name = None

    for name, clf in MODELS.items():

        print(f"\nTraining {name}...")

        pipe = Pipeline([
            ("preprocess", build_preprocessor()),
            ("clf", clf)
        ])
        
        pipe.fit(X_train, y_train)

        score = pipe.score(X_test, y_test)

        print(f"{name} accuracy:", score)

        joblib.dump(pipe, f"models/{name}.pkl")

        if score > best_score:
            best_score = score
            best_model = pipe
            best_name = name

        # # skip models giving perfect accuracy (likely overfitting)
        # if score == 1.0:
        #     print(f"{name} skipped (accuracy = 1.0, possible overfitting)")
        #     continue

            
    if best_model is None:
        raise ValueError("No suitable model found (all models returned 1.0 accuracy)")

    # save best model separately
    joblib.dump(best_model, "ml_model.pkl")

    print("\n==============================")
    print("BEST MODEL:", best_name)
    print("BEST ACCURACY:", best_score)
    print("==============================")
    print("All models saved in /models")
    print("Best model saved as ml_model.pkl")


if __name__ == "__main__":
    train()
