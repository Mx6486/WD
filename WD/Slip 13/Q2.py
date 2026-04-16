# Slip 13
# Q. 2) Download nursery dataset from UCI. Build a linear regression model by identifying independent
# and target variable. Split the variables into training and testing sets and print them. Build a simple linear
# regression model for predicting purchases. [Marks 15]

# Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LinearRegression

# 1. Read nursery dataset
df = pd.read_csv("nursery.csv")
print("Dataset:\n", df.head())

# 2. Convert categorical values into numeric format
le = LabelEncoder()
for col in df.columns:
    df[col] = le.fit_transform(df[col])

# 3. Independent and target variable
X = df.iloc[:, :-1]
y = df.iloc[:, -1]

# 4. Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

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
print("\nCoefficient:\n", model.coef_)
print("Intercept:", model.intercept_)
