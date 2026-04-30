import pickle
import numpy as np

with open('data/best_model.pkl', 'rb') as f:
    s = pickle.load(f)

model = s['model']
scaler = s['scaler']
uses_scaling = s.get('uses_scaling', True)

print("Classes:", model.classes_)

# I'll just manually use the features extracted for AI text that we did in retrain_model.py
# Wait, I don't need textstat if I just use a sample from X_test_s where y_test is 1 (AI) and 0 (Human)

with open('data/train_test_split.pkl', 'rb') as f:
    X_train, X_test, y_train, y_test, X_train_s, X_test_s, scaler, FEATURE_COLS = pickle.load(f)

# Find one human sample and one AI sample
y_test = np.array(y_test)
if isinstance(X_test, pd.DataFrame):
  X_test = X_test.values

human_idx = np.where(y_test == 0)[0][0]
ai_idx = np.where(y_test == 1)[0][0]

human_sample = X_test.iloc[human_idx:human_idx+1] if hasattr(X_test, 'iloc') else [X_test[human_idx]]
ai_sample = X_test.iloc[ai_idx:ai_idx+1] if hasattr(X_test, 'iloc') else [X_test[ai_idx]]

print("Human prediction:", model.predict(human_sample)[0], "Proba:", model.predict_proba(human_sample)[0])
print("AI prediction:", model.predict(ai_sample)[0], "Proba:", model.predict_proba(ai_sample)[0])
