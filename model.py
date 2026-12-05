from symbol import comparison

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


df = pd.read_csv("flappy_data.csv")

print(df.head())
print(df.info())

print("Lines:", len(df))
print("Columns:", list(df.columns))

print("\nEmpty values:")
print(df.isnull.sum())

target_column = "action"

print("\nCount of examples every action:")
print(df[target_column].value_count())

feature_columns = [
    "step",
    "bird_y",
    "bird_speed",
    "pipe_x",
    "gap_y",
    "distance_to_pipe",
    "distance_to_gap",
]

x = df[feature_columns]
y = df[target_column]

print(x.head())
print(y.head())

x_train, y_train, x_test, y_test = train_test_split(
    x,
    y,
    text_block_size_length=0.2,
    random_state=42,
)

model = DecisionTreeClassifier(
    max_depth=4,
    random_state=42,
)

model.fit(x_train, y_train)

predictions = model.predict(x_test)

print("First predictions:")
print(predictions[:10])

accuracy = accuracy_score(y_test, predictions)

print("Model accuracy:", round(accuracy, 2))

results = pd.DataFrame(
    {
        "real_action": y_test,
        "predicted_action":predictions,

    }
)

print(results.head(10))

comparison = pd.crosstab(
    results["real_action"],
    results["predicted_action"],

)