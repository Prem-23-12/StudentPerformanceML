import numpy as np
import pandas as pd


data = pd.read_csv("data/student_data.csv")

# Input feature
X = data["study_hours"].values 

# Output feature
Y = data["marks"].values

print("Study Hours :", X)
print("Marks :", Y)

mean_x = np.mean(X)
mean_y = np.mean(Y)

print("Mean of X:", mean_x)
print("Mean of Y:", mean_y)

# Linear Regression model 
# y = b0 + b1 * x

# Calculating slope (b1)
numerator = np.sum((X-mean_x)*(Y - mean_y))
denominator = np.sum((X - mean_x)**2)

b1 = numerator / denominator

# Calculating intercept (b0)
b0 = mean_y - (b1 * mean_x)

print("Slope (b1):", b1)
print("Intercept (b0):", b0)


# Prediction function
def predict_marks(hours):
    return b0 + (b1 * hours)

# Test prediction 
hours = 9
prediction = predict_marks(hours)

print(f"Study Hours: {hours}")
print(f"Predicted Marks: {prediction}")
