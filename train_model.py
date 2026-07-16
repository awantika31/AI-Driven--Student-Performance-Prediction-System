import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load Dataset
df = pd.read_csv("student_performance.csv")

print("First 5 Rows:")
print(df.head())

# -------------------------
# Encode Categorical Columns
# -------------------------
label_encoders = {}

categorical_columns = [
    "Gender",
    "Parental_Education",
    "Lunch",
    "Test_Preparation",
    "Performance"
]

for col in categorical_columns:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

# -------------------------
# Features and Target
# -------------------------
X = df.drop("Performance", axis=1)
y = df["Performance"]

# -------------------------
# Train-Test Split
# -------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# -------------------------
# Train Model
# -------------------------
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

# -------------------------
# Accuracy
# -------------------------
pred = model.predict(X_test)

accuracy = accuracy_score(y_test, pred)

print(f"\nModel Accuracy : {accuracy*100:.2f}%")

# -------------------------
# Save Model
# -------------------------
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("label_encoders.pkl", "wb") as f:
    pickle.dump(label_encoders, f)

print("\nModel Saved Successfully!")
print("Files Created:")
print("✔ model.pkl")
print("✔ label_encoders.pkl")