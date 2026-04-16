/*
Q2) Create ‘Position_Salaries’ Data set. Build a linear regression model by identifying independent and target variable. Split the variables into training and testing sets. then divide the training and testing sets into a 7:3 ratio, respectively and print them. Build a simple linear regression model.
*/

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Create dataset
data = {
    'Level': [1, 2, 3, 4, 5, 6, 7],
    'Salary': [30000, 40000, 60000, 80000, 110000, 150000, 200000]
}

df = pd.DataFrame(data)

print("Position_Salaries Dataset:")
print(df)

# Independent and target variable
X = df[['Level']]
y = df['Salary']

print("\nIndependent Variable (X):")
print(X)

print("\nTarget Variable (y):")
print(y)

# Split data into 70:30 ratio
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)

print("\nX_train:")
print(X_train)

print("\nX_test:")
print(X_test)

print("\ny_train:")
print(y_train)

print("\ny_test:")
print(y_test)

# Build Simple Linear Regression Model
regressor = LinearRegression()
regressor.fit(X_train, y_train)

print("\nCoefficient:", regressor.coef_[0])
print("Intercept:", regressor.intercept_)
