import numpy as np
from sklearn.ensemble import RandomForestClassifier
import joblib

# Dummy training data (for now)
X = np.random.rand(100, 15)
y = np.random.randint(0, 2, 100)

model = RandomForestClassifier()
model.fit(X, y)

joblib.dump(model, 'rf_model.joblib')

print("Model trained and saved!")