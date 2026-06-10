import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

data = pd.read_csv("loan data.csv")

X = data[['Age', 'Income', 'LoanAmount', 'CreditScore']]
y = data['Approved']

model = RandomForestClassifier()

model.fit(X, y)

joblib.dump(model, "model.pkl")

print("Model Saved Successfully")
