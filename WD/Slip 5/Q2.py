# Slip 5
# Q. 2) Use the iris dataset. Write a Python program to view some basic statistical details like percentile,
# mean, std etc. of the species of 'Iris-setosa', 'Iris-versicolor' and 'Iris-virginica'. Apply logistic regression
# on the dataset to identify different species (setosa, versicolor, verginica) of Iris flowers given just 4
# features: sepal and petal lengths and widths.. Find the accuracy of the model. [Marks 15]

# Import libraries
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# 1. Load iris dataset
iris = load_iris()

df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['species'] = iris.target
df['species'] = df['species'].map({0:'Iris-setosa', 1:'Iris-versicolor', 2:'Iris-virginica'})

print("Dataset:\n", df.head())

# 2. Statistical details of each species
print("\nIris-setosa Statistics:\n", df[df['species']=='Iris-setosa'].describe())
print("\nIris-versicolor Statistics:\n", df[df['species']=='Iris-versicolor'].describe())
print("\nIris-virginica Statistics:\n", df[df['species']=='Iris-virginica'].describe())

# 3. Independent and target variables
X = df.iloc[:, 0:4]
y = df['species']

# 4. Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# 5. Apply logistic regression
model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)

# 6. Predictions
y_pred = model.predict(X_test)
print("\nPredicted Values:\n", y_pred)

# 7. Accuracy
print("\nAccuracy:", accuracy_score(y_test, y_pred))
