# Slip 21
# Q. 2) Build a simple linear regression model for User Data. [Marks 15]

# Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# 1. Create User Data
data = {
    "Age": [20, 25, 30, 35, 40, 45, 50, 55, 60, 65],
    "Salary": [20000, 25000, 30000, 35000, 40000, 45000, 50000, 55000, 60000, 65000]
}

df = pd.DataFrame(data)
print("Dataset:\n", df)

# 2. Independent and target variable
X = df[["Age"]]
y = df["Salary"]

# 3. Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# 4. Print training and testing sets
print("\nX_train:\n", X_train)
print("\nX_test:\n", X_test)
print("\ny_train:\n", y_train)
print("\ny_test:\n", y_test)

# 5. Build simple linear regression model
model = LinearRegression()
model.fit(X_train, y_train)

# 6. Predictions
y_pred = model.predict(X_test)
print("\nPredicted Values:\n", y_pred)

# 7. Model parameters
print("\nCoefficient:", model.coef_[0])
print("Intercept:", model.intercept_)
