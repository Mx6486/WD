# Slip 2
# Q. 2) Create ‘Salary’ Data set . Build a linear regression model by identifying independent and target
# variable. Split the variables into training and testing sets and print them. Build a simple linear regression
# model for predicting purchases. [Marks 15]

# Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# 1. Create Salary Dataset
data = {
    "YearsExperience": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Salary": [30000, 35000, 40000, 50000, 60000, 70000, 80000, 90000, 100000, 120000]
}

df = pd.DataFrame(data)
print("Dataset:\n", df)

# 2. Independent and Target Variables
X = df[["YearsExperience"]]
y = df["Salary"]

# 3. Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# 4. Print Training and Testing Sets
print("\nX_train:\n", X_train)
print("\nX_test:\n", X_test)
print("\ny_train:\n", y_train)
print("\ny_test:\n", y_test)

# 5. Build Linear Regression Model
model = LinearRegression()
model.fit(X_train, y_train)

# 6. Predictions
y_pred = model.predict(X_test)
print("\nPredicted Values:\n", y_pred)

# 7. Model Parameters
print("\nCoefficient:", model.coef_[0])
print("Intercept:", model.intercept_)
