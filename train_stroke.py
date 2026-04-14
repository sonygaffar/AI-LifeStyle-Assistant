import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# load dataset
df = pd.read_csv("datasets/stroke.csv")

# drop id column if exists
if "id" in df.columns:
    df = df.drop("id", axis=1)

# convert categorical to numeric
df = pd.get_dummies(df)

# fill missing
df = df.fillna(0)

# target
X = df.drop("stroke", axis=1)
y = df["stroke"]

# split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# train
model = RandomForestClassifier()
model.fit(X_train, y_train)

# save
joblib.dump(model, "models/stroke.pkl")

print("Stroke model saved")