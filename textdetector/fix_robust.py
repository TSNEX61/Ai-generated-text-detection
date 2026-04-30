import pickle
import pandas as pd
import numpy as np
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, f1_score

print("Loading data...")
with open("data/train_test_split.pkl", "rb") as f:
    X_train, X_test, y_train, y_test, X_train_s, X_test_s, _, FEATURE_COLS = pickle.load(f)

if isinstance(X_train, np.ndarray):
    X_train = pd.DataFrame(X_train, columns=FEATURE_COLS)
    X_test  = pd.DataFrame(X_test,  columns=FEATURE_COLS)

bad_cols = ['num_sentences', 'num_words', 'num_chars', 'sent_range']
keep_cols = [c for c in FEATURE_COLS if c not in bad_cols]
print("New robust features (", len(keep_cols), "):", keep_cols)

X_train_r = X_train[keep_cols]
X_test_r  = X_test[keep_cols]

scaler = StandardScaler()
X_train_rs = scaler.fit_transform(X_train_r)
X_test_rs  = scaler.transform(X_test_r)

print("Training SVM...")
svm = SVC(probability=True, kernel='rbf', C=2.0, gamma='scale', random_state=42)
svm.fit(X_train_rs, y_train)

pred = svm.predict(X_test_rs)
print("SVM Acc:", accuracy_score(y_test, pred))
print("SVM F1:", f1_score(y_test, pred))

# Save this new robust model
with open("data/best_model.pkl", "wb") as f:
    pickle.dump({
        'model': svm,
        'scaler': scaler,
        'model_name': 'SVM',
        'feature_cols': keep_cols,
        'uses_scaling': True
    }, f)

print("Robust model saved!")
