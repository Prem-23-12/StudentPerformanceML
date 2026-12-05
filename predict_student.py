import pandas as pd 

from sklearn.linear_model import LinearRegression

data = pd.read_csv("data/student_data.csv")

X = data[["study_hours"]]
y = data["marks"]

model = LinearRegression()
model.fit(X, y)

hours = float(input("Enter study hours: "))

new_student = pd.DataFrame({
    "study_hours": [hours]
})

prediction = model.predict(new_student)

print("Predicted Marks:", prediction[0])
