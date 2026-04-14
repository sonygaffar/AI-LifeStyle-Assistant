import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# load dataset
df = pd.read_csv("datasets/liver.csv")

# fill missing
df = df.fillna(0)

# target
X = df.drop("Dataset", axis=1)
y = df["Dataset"]

# convert (1 = disease , 2 = no disease)
y = y.replace({2:0})

# split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# train
model = RandomForestClassifier()
model.fit(X_train, y_train)

# save
joblib.dump(model, "models/liver.pkl")

print("Liver model saved")