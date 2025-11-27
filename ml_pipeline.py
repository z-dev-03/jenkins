import pickle, sys, numpy as np
from sklearn.linear_model import LinearRegression

# 1. Train (y = 2x)
X = np.array([[1], [2], [3]])
y = np.array([2, 4, 6])
model = LinearRegression().fit(X, y)

# 2. Save
pickle.dump(model, open('model.pkl', 'wb'))

# 3. Test (Input 4 -> Expect 8)
pred = model.predict([[4]])[0]
print(f"Pred: {pred:.1f}, Expect: 8.0")

# 4. Validate
if abs(pred - 8.0) < 0.1:
    print("PASS"); sys.exit(0)
else:
    print("FAIL"); sys.exit(1)
