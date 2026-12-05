import pandas as pd
import joblib

# Load saved model
model = joblib.load("models/student_model.pkl")

hours = float(input("Enter study hours: "))

new_student = pd.DataFrame({"study_hours": [hours]})

# Predict marks
prediction = model.predict(new_student)

print("Predicted Marks:", prediction[0])