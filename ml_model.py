import pandas as pd
from sklearn.linear_model import LinearRegression

# Sample Student Data
data = {
    "Attendance": [60, 70, 75, 80, 85, 90, 95],
    "Previous_Marks": [45, 50, 55, 65, 70, 80, 90],
    "Final_Marks": [48, 55, 60, 68, 75, 85, 95]
}

df = pd.DataFrame(data)

# Input and Output
X = df[["Attendance", "Previous_Marks"]]
y = df["Final_Marks"]

# Train Machine Learning Model
model = LinearRegression()
model.fit(X, y)

def predict_performance(attendance, previous_marks):
    prediction = model.predict(
        pd.DataFrame({
            "Attendance": [attendance],
            "Previous_Marks": [previous_marks]
        })
    )

    return round(float(prediction[0]), 2)
result = predict_performance(85, 75)

print("Predicted Student Marks:", result)