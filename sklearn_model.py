import pandas as pd 
from sklearn.linear_model import LinearRegression

data = pd.read_csv("data/student_data.csv")

# Separate features and target 
X = data[["study_hours"]]
Y = data["marks"]

# Create model
model = LinearRegression()

# Train model 
model.fit(X,Y)

# Display model parameters
print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)

# Predict marks for a new student
new_student = pd.DataFrame({"study_hours": [6]})

prediction = model.predict(new_student)

print("Predicted Marks:", prediction[0])
