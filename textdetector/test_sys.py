import app
import pickle

ai_text_1 = """Artificial intelligence has emerged as a transformative technology with significant
implications across multiple domains of human endeavor. The systematic implementation of
machine learning algorithms enables organizations to optimize their operational efficiency
while simultaneously reducing costs. Furthermore, the integration of neural network
architectures facilitates enhanced pattern recognition capabilities, leading to improved
decision-making processes across various sectors of the economy."""

human_text_1 = """I remember the first time I tried to cook for myself after moving out.
I burned the pasta somehow, I don't even know how that's possible, but I did.
The smoke alarm went off and my neighbor knocked on the door to check if everything was okay.
We ended up ordering pizza together and he became one of my closest friends.
It's funny how accidents bring people together sometimes. Life works in weird ways like that."""

for idx, txt in enumerate([ai_text_1, human_text_1, "Hello this is a short test.", "What is going on with the text detector?"]):
    features, stats = app.extract_features(txt)
    with open("data/best_model.pkl", "rb") as f:
        saved = pickle.load(f)
    print(f"Text {idx} (len {len(txt)}):")
    model = saved['model']
    scaler = saved['scaler']
    fs = scaler.transform(features)
    prob = model.predict_proba(fs)[0]
    pred = model.predict(fs)[0]
    print(f"Pred: {pred} | Prob: {prob}")

print("\nDeep model test:")
dl = app.load_deep_model()
try:
    print(dl(ai_text_1, truncation=True, max_length=512))
except Exception as e:
    print(e)
