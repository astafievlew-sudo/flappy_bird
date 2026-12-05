from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "flappy_data.csv"
MODEL_FILE = BASE_DIR / "flappy_model.joblib"

FEATURE_COLUMNS = [
    "bird_y",
    "bird_speed",
    "distance_to_pipe",
    "distance_to_gap",
]

TARGET_COLUMN = "action"

def load_data():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            "File flappy_data.csv not found. Play flappy bird to collect data."
        )

    df = pd.read_csv(DATA_FILE)

    print("Dataset")
    print(df.head())

    print("Rows count:")
    print(len(df))

    print("Examples count for every action:")
    print(df[TARGET_COLUMN].value_counts())

    return df

def prepare_data(df):
    required_columns = FEATURE_COLUMNS + [TARGET_COLUMN]

    df = df[required_columns].copy()
    df = df.dropna()

    x = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    return x, y

def split_data(x, y):
    if len(x) < 30:
        raise ValueError("Not enought data in dataset. Play a little bit more.")

    if y.nunique() < 2:
        raise ValueError("In dataset should be both actions. Jump and Wait")

    action_counts = y.value_counts()

    if action_counts.min() < 2:
        raise ValueError("Every action should be at least 2 times in game")

    return train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

def train_model(x_train, y_train):
    model = DecisionTreeClassifier(
        max_depth=5,
        class_weight="balanced",
        random_state=42,
    )

    model.fit(
        x_train,
        y_train,
    )

    return model

def evaluate_model(model, x_train, x_test, y_train, y_test):
    predictions = model.predict(x_test)

    accuracy = accuracy_score(y_test, predictions)
    train_accuracy = model.score(x_train, y_train)

    print("Train result")
    print("---------------------")
    print("Trains examples:", len(x_train))
    print("Test examples:", len(x_test))
    print("Accuracy on train:", round(train_accuracy, 2))
    print("Accuracy on test:", round(accuracy, 2))

    results = pd.DataFrame(
        {
            "read_action": y_test,
            "predicted_action": predictions,
        }
    )

    print("First predictions:")
    print(results.head(10))

    print("Table of errors:")
    print(pd.crosstab(results["read_action"], results["predicted_action"]))

def test_new_state(model):
    new_state = pd.DataFrame(
        [
            {
                "bird_y": 300,
                "bird_speed": 4.5,
                "distance_to_pipe": 120,
                "distance_to_gap": -70,
            }
        ]
    )

    predicted_action = model.predict(new_state)[0]

    print("New state")
    print(new_state)
    print("Predicted action:", predicted_action)


def save_mode(model):
    model_data = {
        "model": model,
        "feature_columns": FEATURE_COLUMNS,
    }

    joblib.dump(
        model_data,
        MODEL_FILE,
    )

    print("Model saved in file:", MODEL_FILE)


def main():
    df = load_data()

    x, y = prepare_data(df)

    x_train, x_test, y_train, y_test = split_data(x, y)

    model = train_model(x_train, y_train)

    evaluate_model(model, x_train, x_test, y_train, y_test)

    test_new_state(model)

    save_mode(model)

main()


