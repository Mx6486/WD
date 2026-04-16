# Slip 3
# Q. 2) Create ‘User’ Data set having 5 columns namely: User ID, Gender, Age, Estimated Salary and
# Purchased. Build a logistic regression model that can predict whether on the given parameter a person
# will buy a car or not. [Marks 15]

# Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

# 1. Create dataset
data = {
    "UserID": [1,2,3,4,5,6,7,8,9,10],
    "Gender": ["Male","Female","Female","Male","Male","Female","Male","Female","Male","Female"],
    "Age": [22,25,47,52,46,56,55,23,40,60],
    "EstimatedSalary": [20000,30000,50000,60000,58000,70000,80000,25000,65000,90000],
    "Purchased": [0,0,1,1,1,1,1,0,1,1]
}

df = pd.DataFrame(data)
print("Dataset:\n", df)

# 2. Convert categorical values into numeric format
le = LabelEncoder()
df["Gender"] = le.fit_transform(df["Gender"])

# 3. Independent and target variables
X = df[["Gender", "Age", "EstimatedSalary"]]
y = df["Purchased"]

# 4. Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

print("\nX_train:\n", X_train)
print("\nX_test:\n", X_test)
print("\ny_train:\n", y_train)
print("\ny_test:\n", y_test)

# 5. Build logistic regression model
model = LogisticRegression()
model.fit(X_train, y_train)

# 6. Predictions
y_pred = model.predict(X_test)
print("\nPredictions:\n", y_pred)

# 7. Accuracy and confusion matrix
print("\nAccuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# 8. New prediction
new_data = [[1, 35, 60000]]
prediction = model.predict(new_data)
print("\nPurchase Prediction:", prediction[0])
