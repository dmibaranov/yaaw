import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder


def solve():
    # 1. Load the datasets
    # Note: Ensure these files are in your working directory
    try:
        train = pd.read_csv("train_runes.csv")
        test = pd.read_csv("test_runes.csv")
    except FileNotFoundError:
        print(
            "CSV files not found. Please ensure train_runes.csv and test_runes.csv exist."
        )
        return

    # 2. Preprocess strings into features
    # We split each 5-character string into 5 separate columns
    def extract_features(df):
        features = df["rune"].apply(lambda x: pd.Series(list(x)))
        features.columns = [f"pos_{i}" for i in range(5)]
        return features

    X_train_raw = extract_features(train)
    X_test_raw = extract_features(test)
    y_train = train["spell"]

    # 3. Encode categorical characters (F, W, E) to integers
    # We fit on all possible data to ensure consistent mapping
    all_chars = pd.concat([X_train_raw, X_test_raw])
    le = LabelEncoder()
    le.fit(["F", "W", "E"])

    X_train = X_train_raw.apply(lambda col: le.transform(col))
    X_test = X_test_raw.apply(lambda col: le.transform(col))

    # 4. Train a Random Forest Classifier
    # This model is excellent at picking up "balance" rules between positions
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # 5. Predict and format output
    predictions = model.predict(X_test)

    # Create the submission dataframe
    submission = pd.DataFrame({"rune": test["rune"], "spell": predictions})

    # Save to answers.csv
    submission.to_csv("answers.csv", index=False)
    print("Predictions saved to answers.csv")


if __name__ == "__main__":
    solve()
