import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# load dataset
df = pd.read_csv("datasets/kidney.csv")

# simple preprocessing (replace missing values)
df = df.fillna(0)

# target column
X = df.drop("classification", axis=1)
y = df["classification"]

# convert target to 0/1 if needed
y = y.replace({"ckd":1, "notckd":0})

# split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# save model
joblib.dump(model, "models/kidney.pkl")

print("Kidney model saved")