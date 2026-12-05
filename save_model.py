import pandas as pd
import joblib

from sklearn.linear_model import LinearRegression

data = pd.read_csv("data/student_data.csv")

X = data[["study_hours"]]
y = data["marks"]

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, "models/student_model.pkl")

print("Model saved successfully!")