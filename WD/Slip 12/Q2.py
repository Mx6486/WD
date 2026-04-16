# Slip 12
# Q. 2) Create ‘heights-and-weights’ Data set . Build a linear regression model by identifying independent
# and target variable. Split the variables into training and testing sets and print them. Build a simple linear
# regression model for predicting purchases. [Marks 15]

# Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# 1. Create heights-and-weights dataset
data = {
    "Height": [140, 145, 150, 155, 160, 165, 170, 175, 180, 185],
    "Weight": [35, 40, 45, 50, 55, 60, 65, 70, 75, 80]
}

df = pd.DataFrame(data)
print("Dataset:\n", df)

# 2. Independent and target variable
X = df[["Height"]]
y = df["Weight"]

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
