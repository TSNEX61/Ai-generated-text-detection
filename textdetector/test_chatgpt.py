import pickle
import pandas as pd
import numpy as np

import sys
import app

with open('data/best_model.pkl', 'rb') as f:
    s = pickle.load(f)

model = s['model']
scaler = s['scaler']
uses_scaling = s.get('uses_scaling', True)

chatgpt_text = """
The rapid advancement of technology in the 21th century has fundamentally transformed how we live, work, and interact.
One of the most profound changes has been the rise of artificial intelligence, which now permeates almost every aspect of daily life.
From intelligent virtual assistants to complex algorithms driving financial markets, AI has proven itself to be an indispensable tool for efficiency.
However, alongside these benefits come significant ethical concerns regarding privacy, job displacement, and systemic bias.
It is imperative that policy makers and technologists work together to establish robust frameworks.
These frameworks must ensure that artificial intelligence is developed and deployed responsibly.
Failure to do so could result in exacerbated inequalities and unforeseen societal consequences.
Therefore, a balanced approach combining innovation with strict regulatory oversight is essential for our future.
"""

fs = app.extract_features(chatgpt_text)[0]
prob = model.predict_proba(fs)[0]
pred = model.predict(fs)[0]

print("ChatGPT Pred:", pred, "Prob:", prob)
