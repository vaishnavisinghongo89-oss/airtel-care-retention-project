from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, classification_report

source = Path("data/clean/subscribers.csv")
output = Path("outputs")
output.mkdir(exist_ok=True)

if not source.exists():
    print("Subscriber data not found. Source data is still needed.")
    raise SystemExit(1)

df = pd.read_csv(source)

target = "churned"
if target not in df.columns:
    raise ValueError("The subscribers file must contain a churned column.")

X = df.drop(columns=[target])
y = df[target]

numeric = X.select_dtypes(include="number").columns.tolist()
categorical = X.select_dtypes(exclude="number").columns.tolist()

preprocessor = ColumnTransformer([
    ("numeric", Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ]), numeric),
    ("categorical", Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ]), categorical)
])

model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced"))
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model.fit(X_train, y_train)
probabilities = model.predict_proba(X_test)[:, 1]

print("ROC AUC:", round(roc_auc_score(y_test, probabilities), 3))
print(classification_report(y_test, model.predict(X_test)))

scores = pd.DataFrame({
    "churn_probability": probabilities
})
scores.to_csv(output / "churn_scores.csv", index=False)
print("Saved outputs/churn_scores.csv")