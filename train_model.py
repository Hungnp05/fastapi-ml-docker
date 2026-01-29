import pickle
from sklearn.linear_model import LinearRegression
import numpy as np

# Dummy dataset
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([2, 4, 6, 8, 10])

model = LinearRegression()
model.fit(X, y)

# Save model
with open("app/model/model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained & saved")
