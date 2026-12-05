import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression


data = pd.read_csv("data/student_data.csv")

X = data[["study_hours"]]
y = data["marks"]

# Create and train model
model = LinearRegression()
model.fit(X, y)

y_pred = model.predict(X)

plt.scatter(X, y, label="Actual Marks")

# Draw regression line
plt.plot(X, y_pred, color="red", label="Regression Line")

# Add labels and title
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Linear Regression: Study Hours vs Marks")

plt.legend()
plt.show()

# Actual vs Predicted Graph

plt.scatter(y, y_pred, color="blue", label="Predictions")

# Perfect prediction reference line
plt.plot([y.min(), y.max()], [y.min(), y.max()],
         color="red", label="Perfect Prediction")

plt.xlabel("Actual Marks")
plt.ylabel("Predicted Marks")
plt.title("Actual vs Predicted Marks")

plt.legend()
plt.show()