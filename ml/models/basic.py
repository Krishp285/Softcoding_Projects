from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pandas as pd
import numpy as np  

x = np.array([[1, 1], [1, 2], [2, 2], [2, 3]])
y = np.dot(x, np.array([1, 2])) + 3
model = LinearRegression().fit(x, y)
y_pred = model.predict(x)
print("Accuracy:", accuracy_score(y, y_pred.round()))  