import pickle
import pandas as pd
import numpy as np
import textstat
import collections

# Fake extract features to see if the feature values are correct.
# Wait, I don't need to rewrite it, I just need to use the one from app.py.

import sys
import app

with open('data/best_model.pkl', 'rb') as f:
    s = pickle.load(f)

model = s['model']
scaler = s['scaler']
uses_scaling = s.get('uses_scaling', True)

ai_text = """Artificial intelligence has emerged as a transformative technology with significant
implications across multiple domains of human endeavor. The systematic implementation of
machine learning algorithms enables organizations to optimize their operational efficiency
while simultaneously reducing costs. Furthermore, the integration of neural network
architectures facilitates enhanced pattern recognition capabilities, leading to improved
decision-making processes across various sectors of the economy."""

human_text = """I remember the first time I tried to cook for myself after moving out.
I burned the pasta somehow, I don't even know how that's possible, but I did.
The smoke alarm went off and my neighbor knocked on the door to check if everything was okay.
We ended up ordering pizza together and he became one of my closest friends.
It's funny how accidents bring people together sometimes. Life works in weird ways like that."""

df = pd.DataFrame([app.extract_features(ai_text)[0][0]], columns=s['feature_cols'])
print("\nDataFrame features (AI):")
print(df)
pred_df = model.predict(df)[0]
prob_df = model.predict_proba(df)[0]

fs = app.extract_features(ai_text)[0]
pred_list = model.predict(fs)[0]
prob_list = model.predict_proba(fs)[0]

print("\nAI text results:")
print("DataFrame Pred:", pred_df, "Prob:", prob_df)
print("List Pred:", pred_list, "Prob:", prob_list)

df2 = pd.DataFrame([app.extract_features(human_text)[0][0]], columns=s['feature_cols'])
fs2 = app.extract_features(human_text)[0]
print("\nHuman text results:")
print("DataFrame Pred:", model.predict(df2)[0], "Prob:", model.predict_proba(df2)[0])
print("List Pred:", model.predict(fs2)[0], "Prob:", model.predict_proba(fs2)[0])
