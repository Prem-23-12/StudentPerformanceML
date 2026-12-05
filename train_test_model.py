import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

data = pd.read_csv("data/student_data.csv")

X = data[["study_hours"]]
Y = data["marks"]

# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, Y, test_size=0.25, random_state=42
)

print("Training records: ", len(X_train))
print("Testing records:", len(X_test))

model = LinearRegression()

# Train model
model.fit(X_train , y_train)

# Predict testing data
y_pred = model.predict(X_test)

# Calculate MAE
mae = mean_absolute_error(y_test, y_pred)

# Calculate MSE
mse = mean_squared_error(y_test, y_pred)

# Calculate R2 Score
r2 = r2_score(y_test, y_pred)

print("R2 Score:", r2)

print("Mean Squared Error:", mse)

print("Mean Absolute Error:", mae)

print("\nActual Marks:", y_test.values)
print("Predicted Marks:", y_pred)

