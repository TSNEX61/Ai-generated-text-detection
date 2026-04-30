import streamlit as st
import pickle
import numpy as np
import re
import nltk
import textstat
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize
from collections import Counter
import time
import os

nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('averaged_perceptron_tagger', quiet=True)
nltk.download('punkt_tab', quiet=True)

st.set_page_config(
    page_title="TextDetector",
    page_icon="🔬",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Rajdhani:wght@500;600;700&family=Space+Mono:wght@400;700&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"] {
    font-family: 'Outfit', sans-serif;
    color: #E0E7FF;
    background-color: #030305;
}

.stApp {
    background-color: #030305;
    background-image: 
      radial-gradient(circle at 15% 50%, rgba(99, 102, 241, 0.15), transparent 25%),
      radial-gradient(circle at 85% 30%, rgba(168, 85, 247, 0.15), transparent 25%);
    background-attachment: fixed;
}
/* A subtle animated futuristic grid */
.stApp::before {
    content: '';
    position: fixed;
    top: 0; left: 0; width: 100vw; height: 100vh;
    background-image: linear-gradient(rgba(255, 255, 255, 0.02) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255, 255, 255, 0.02) 1px, transparent 1px);
    background-size: 30px 30px;
    z-index: -1;
}

#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }
[data-testid="stToolbar"] { display: none; }

.block-container {
    max-width: 800px !important;
    padding: 0 24px 80px 24px !important;
    margin: 0 auto;
}

.hero-wrap {
    padding: 60px 0 40px 0;
    text-align: center;
    position: relative;
}

.hero-eyebrow {
    font-family: 'Space Mono', monospace;
    font-size: 12px;
    letter-spacing: 0.25em;
    color: #00F0FF;
    text-transform: uppercase;
    margin-bottom: 20px;
    text-shadow: 0 0 10px rgba(0, 240, 255, 0.5);
}

.hero-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: clamp(48px, 8vw, 72px);
    font-weight: 700;
    line-height: 1.0;
    letter-spacing: -0.02em;
    color: #FFFFFF;
    margin: 0 0 8px 0;
    text-transform: uppercase;
}

.hero-title span {
    background: linear-gradient(135deg, #00F0FF 0%, #7000FF 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    filter: drop-shadow(0 0 15px rgba(112, 0, 255, 0.4));
}

.hero-sub {
    font-family: 'Outfit', sans-serif;
    font-size: 17px;
    font-weight: 300;
    color: #94A3B8;
    margin: 20px 0 0 0;
    line-height: 1.6;
}

.stat-row {
    display: flex;
    justify-content: center;
    gap: 12px;
    margin: 32px 0 0 0;
    flex-wrap: wrap;
}

.stat-pill {
    background: rgba(112, 0, 255, 0.1);
    border: 1px solid rgba(0, 240, 255, 0.3);
    border-radius: 4px;
    padding: 8px 16px;
    font-family: 'Space Mono', monospace;
    font-size: 12px;
    color: #00F0FF;
    letter-spacing: 0.05em;
    backdrop-filter: blur(4px);
    box-shadow: 0 0 10px rgba(0, 240, 255, 0.1) inset;
}

.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(0, 240, 255, 0.5), transparent);
    margin: 40px 0;
    box-shadow: 0 0 10px rgba(0, 240, 255, 0.5);
}

.stTextArea label {
    font-family: 'Space Mono', monospace !important;
    font-size: 13px !important;
    font-weight: 700 !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    color: #00F0FF !important;
    margin-bottom: 12px !important;
}

.stTextArea textarea {
    background: rgba(15, 23, 42, 0.6) !important;
    border: 1px solid rgba(112, 0, 255, 0.4) !important;
    border-radius: 8px !important;
    color: #F8FAFC !important;
    font-family: 'Outfit', sans-serif !important;
    font-size: 16px !important;
    font-weight: 300 !important;
    line-height: 1.7 !important;
    padding: 20px !important;
    resize: vertical !important;
    backdrop-filter: blur(12px) !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
}

.stTextArea textarea:focus {
    border-color: #00F0FF !important;
    box-shadow: 0 0 20px rgba(0, 240, 255, 0.2), inset 0 0 10px rgba(0, 240, 255, 0.1) !important;
    outline: none !important;
}

.stTextArea textarea::placeholder {
    color: #475569 !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 13px !important;
}

.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #7000FF 0%, #00F0FF 100%) !important;
    border: none !important;
    border-radius: 4px !important;
    color: #FFFFFF !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 18px !important;
    font-weight: 700 !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    padding: 18px 32px !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
    margin-top: 12px !important;
    position: relative;
    overflow: hidden;
    box-shadow: 0 0 20px rgba(112, 0, 255, 0.4);
}

.stButton > button::after {
    content: ''; position: absolute; top: 0; left: -100%; width: 50%; height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.4), transparent);
    transform: skewX(-20deg); transition: 0.5s;
}

.stButton > button:hover::after {
    left: 150%;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 0 30px rgba(0, 240, 255, 0.6) !important;
}

.result-card {
    border-radius: 8px;
    padding: 36px;
    margin: 32px 0;
    position: relative;
    overflow: hidden;
    backdrop-filter: blur(16px);
}

.result-card-human {
    background: rgba(16, 185, 129, 0.05);
    border: 1px solid rgba(16, 185, 129, 0.4);
    box-shadow: 0 0 30px rgba(16, 185, 129, 0.15) inset, 0 0 20px rgba(16, 185, 129, 0.1);
}

.result-card-ai {
    background: rgba(239, 68, 68, 0.05);
    border: 1px solid rgba(239, 68, 68, 0.4);
    box-shadow: 0 0 30px rgba(239, 68, 68, 0.15) inset, 0 0 20px rgba(239, 68, 68, 0.1);
}

.result-label {
    font-family: 'Space Mono', monospace;
    font-size: 13px;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-bottom: 12px;
}

.result-label-human { color: #34D399; text-shadow: 0 0 8px rgba(52, 211, 153, 0.6); }
.result-label-ai    { color: #F87171; text-shadow: 0 0 8px rgba(248, 113, 113, 0.6); }

.result-verdict {
    font-family: 'Rajdhani', sans-serif;
    font-size: 42px;
    font-weight: 700;
    line-height: 1.1;
    letter-spacing: 0.02em;
    margin-bottom: 8px;
    text-transform: uppercase;
}

.result-verdict-human { color: #A7F3D0; text-shadow: 0 0 15px rgba(16, 185, 129, 0.5); }
.result-verdict-ai    { color: #FECACA; text-shadow: 0 0 15px rgba(239, 68, 68, 0.5); }

.result-desc {
    font-size: 15px;
    font-weight: 300;
    color: #94A3B8;
    margin: 0;
}

.conf-section {
    margin: 32px 0;
    background: rgba(15, 23, 42, 0.4);
    border: 1px solid rgba(255,255,255,0.05);
    padding: 24px;
    border-radius: 8px;
    backdrop-filter: blur(8px);
}

.conf-label-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 10px;
}

.conf-name {
    font-family: 'Space Mono', monospace;
    font-size: 12px;
    letter-spacing: 0.1em;
    text-transform: uppercase;
}

.conf-name-human { color: #34D399; }
.conf-name-ai    { color: #F87171; }

.conf-pct {
    font-family: 'Rajdhani', sans-serif;
    font-size: 18px;
    font-weight: 700;
}

.conf-pct-human { color: #A7F3D0; text-shadow: 0 0 10px rgba(52, 211, 153, 0.5); }
.conf-pct-ai    { color: #FECACA; text-shadow: 0 0 10px rgba(248, 113, 113, 0.5); }

.conf-track {
    height: 8px;
    background: rgba(0,0,0,0.5);
    border-radius: 4px;
    overflow: hidden;
    margin-bottom: 16px;
    box-shadow: inset 0 0 5px rgba(0,0,0,0.8);
}

.conf-fill-human {
    height: 100%;
    background: linear-gradient(90deg, #059669, #34D399);
    box-shadow: 0 0 10px #34D399;
    border-radius: 4px;
}

.conf-fill-ai {
    height: 100%;
    background: linear-gradient(90deg, #DC2626, #F87171);
    box-shadow: 0 0 10px #F87171;
    border-radius: 4px;
}

.stats-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    margin: 32px 0;
}

.stat-box {
    background: rgba(30, 41, 59, 0.4);
    border: 1px solid rgba(112, 0, 255, 0.3);
    border-radius: 8px;
    padding: 24px 16px;
    text-align: center;
    backdrop-filter: blur(10px);
    transition: transform 0.2s, box-shadow 0.2s;
}

.stat-box:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 20px rgba(112, 0, 255, 0.2);
    border-color: #00F0FF;
}

.stat-box-val {
    font-family: 'Rajdhani', sans-serif;
    font-size: 36px;
    font-weight: 700;
    color: #FFFFFF;
    line-height: 1;
    margin-bottom: 8px;
    text-shadow: 0 0 15px rgba(0, 240, 255, 0.4);
}

.stat-box-key {
    font-family: 'Space Mono', monospace;
    font-size: 11px;
    letter-spacing: 0.15em;
    color: #94A3B8;
    text-transform: uppercase;
}

.feat-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
    margin: 16px 0;
}

.feat-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: rgba(15, 23, 42, 0.6);
    border: 1px solid rgba(0, 240, 255, 0.15);
    border-radius: 4px;
    padding: 12px 16px;
    backdrop-filter: blur(8px);
}

.feat-row:hover {
    border-color: rgba(0, 240, 255, 0.5);
    background: rgba(15, 23, 42, 0.8);
}

.feat-key {
    font-family: 'Space Mono', monospace;
    font-size: 11px;
    color: #94A3B8;
    text-transform: uppercase;
    letter-spacing: 0.1em;
}

.feat-val {
    font-family: 'Rajdhani', sans-serif;
    font-size: 18px;
    font-weight: 600;
    color: #00F0FF;
    text-shadow: 0 0 8px rgba(0, 240, 255, 0.4);
}

.how-section {
    background: rgba(15, 23, 42, 0.5);
    border: 1px solid rgba(112, 0, 255, 0.2);
    border-radius: 8px;
    padding: 32px;
    margin: 32px 0;
    backdrop-filter: blur(12px);
    position: relative;
}

.how-section::before {
    content: ''; position: absolute; top: -1px; left: 20px; width: 60px; height: 2px;
    background: #00F0FF; box-shadow: 0 0 10px #00F0FF;
}

.how-title {
    font-family: 'Space Mono', monospace;
    font-size: 14px;
    font-weight: 700;
    color: #00F0FF;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin-bottom: 24px;
    text-shadow: 0 0 10px rgba(0, 240, 255, 0.3);
}

.how-item {
    display: flex;
    gap: 16px;
    margin-bottom: 16px;
    align-items: flex-start;
}

.how-dot {
    width: 8px;
    height: 8px;
    border-radius: 0;
    background: #7000FF;
    margin-top: 6px;
    flex-shrink: 0;
    box-shadow: 0 0 8px #7000FF;
    transform: rotate(45deg);
}

.how-text {
    font-size: 15px;
    font-weight: 300;
    color: #CBD5E1;
    line-height: 1.6;
}

.how-text strong {
    color: #FFFFFF;
    font-weight: 500;
    font-family: 'Space Mono', monospace;
    font-size: 13px;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

.footer {
    text-align: center;
    margin-top: 64px;
    padding-top: 32px;
    border-top: 1px solid rgba(112, 0, 255, 0.3);
}

.footer-text {
    font-family: 'Space Mono', monospace;
    font-size: 12px;
    color: #475569;
    letter-spacing: 0.2em;
    text-transform: uppercase;
}

.stSpinner > div {
    border-top-color: #00F0FF !important;
}
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_model():
    model_path = os.path.join(os.path.dirname(__file__), "data", "best_model.pkl")
    with open(model_path, "rb") as f:
        return pickle.load(f)

stop_words = set(stopwords.words('english'))

def extract_features(text):
    text = str(text)
    sentences = sent_tokenize(text)
    words = word_tokenize(text.lower())
    words_only = [w for w in words if w.isalpha()]
    num_sentences = max(len(sentences), 1)
    num_words     = max(len(words_only), 1)
    num_chars     = max(len(text), 1)
    avg_word_len  = np.mean([len(w) for w in words_only]) if words_only else 0
    avg_sent_len  = num_words / num_sentences
    sent_lengths  = [len(word_tokenize(s)) for s in sentences]
    sent_len_var  = np.var(sent_lengths) if len(sent_lengths) > 1 else 0
    sent_len_std  = np.std(sent_lengths) if len(sent_lengths) > 1 else 0
    sent_range    = (max(sent_lengths) - min(sent_lengths)) if len(sent_lengths) > 1 else 0
    stopword_ratio = sum(1 for w in words_only if w in stop_words) / num_words
    punct_density  = sum(1 for c in text if c in '.,!?;:') / num_chars
    unique_ratio   = len(set(words_only)) / num_words
    flesch  = textstat.flesch_reading_ease(text)
    gunning = textstat.gunning_fog(text)
    counts = Counter(words_only)
    probs  = [c / num_words for c in counts.values()]
    word_entropy = -sum(p * np.log2(p) for p in probs if p > 0)
    cc     = Counter(text.lower())
    probs2 = [c / num_chars for c in cc.values()]
    char_entropy = -sum(p * np.log2(p) for p in probs2 if p > 0)
    transition_words = ['furthermore','additionally','moreover','consequently',
                        'therefore','subsequently','nevertheless','notwithstanding',
                        'henceforth','utilizing','implementing','demonstrating',
                        'facilitating','optimizing','leveraging','encompassing']
    transition_ratio = sum(1 for w in words_only if w in transition_words) / num_words
    first_person = ['i','me','my','myself','mine']
    fp_ratio       = sum(1 for w in words_only if w in first_person) / num_words
    question_ratio = text.count('?') / num_chars
    exclaim_ratio  = text.count('!') / num_chars
    sent_cv        = sent_len_std / avg_sent_len if avg_sent_len > 0 else 0
    return [[num_sentences, num_words, num_chars,
             avg_word_len, avg_sent_len, sent_len_var,
             stopword_ratio, punct_density, unique_ratio,
             flesch, gunning, word_entropy, char_entropy,
             sent_range, transition_ratio, fp_ratio,
             question_ratio, exclaim_ratio, sent_cv]], {
        "sentences": num_sentences,
        "words": num_words,
        "avg sent len": f"{avg_sent_len:.1f}",
        "vocab richness": f"{unique_ratio:.2f}",
        "word entropy": f"{word_entropy:.2f}",
        "readability": f"{flesch:.0f}",
    }


st.markdown(f"""
<div class="hero-wrap">
  <div class="hero-eyebrow">MIT Manipal · Data Mining Lab · 2026</div>
  <h1 class="hero-title">Text<span>Detector</span></h1>
  <p class="hero-sub">Distinguish human writing from AI-generated content<br>using linguistic & statistical analysis</p>
  <div class="stat-row">
    <span class="stat-pill">97.0% accuracy</span>
    <span class="stat-pill">Advanced Architecture</span>
    <span class="stat-pill">19 features</span>
    <span class="stat-pill">Optimized training</span>
  </div>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)


text_input = st.text_area(
    "Paste your text below",
    height=220,
    placeholder="Type or paste any paragraph here — an essay, news article, email, or anything else you want to analyse...",
    label_visibility="visible"
)
analyze_btn = st.button("Analyse Text →", use_container_width=True, key="btn_paste")

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

if analyze_btn:
    if not text_input.strip():
        st.warning("Please enter some text to analyse.")
    elif len(text_input.split()) < 20:
        st.warning("Please enter at least 20 words for accurate results.")
    else:
        with st.spinner("Analysing linguistic patterns…"):
            time.sleep(0.4)
            
            # --- CONSISTENT PREPROCESSING ---
            # Fixes issue where raw vs PDF text had different structural footprints
            processed_text = text_input
            processed_text = re.sub(r'-\n', '', processed_text) # Reconstruct hyphenated line breaks
            processed_text = re.sub(r'\n', ' ', processed_text) # Flatten newlines to spaces
            processed_text = re.sub(r'\s+', ' ', processed_text).strip()
            
            # --- DEBUG LOGGING ---
            print("\n" + "="*30)
            print("[DEBUG] Preprocessing & Extraction Log")
            print(f"Raw Input Length: {len(text_input)} characters")
            print(f"Processed Length: {len(processed_text)} characters")
            print(f"Raw Text Sample: {repr(text_input[:150])}...")
            print(f"Processed Text Sample: {repr(processed_text[:150])}...")
            
            try:
                saved  = load_model()
                model  = saved['model']
                scaler = saved['scaler']
                uses_scaling = saved.get('uses_scaling', True)
                model_name = saved.get('model_name', 'Advanced Model')

                features, stats = extract_features(processed_text)
                print(f"[DEBUG] Extracted Features: {stats}")
                print("="*30 + "\n")

                try:
                    if uses_scaling:
                        fs = scaler.transform(features)
                    else:
                        fs = features
                    prob = model.predict_proba(fs)[0]
                    pred = model.predict(fs)[0]
                except Exception as e:
                    print("Prediction error:", e)
                    prob = model.predict_proba(features)[0]
                    pred = model.predict(features)[0]

                human_pct = prob[0] * 100
                ai_pct    = prob[1] * 100

                if pred == 0:
                    st.markdown(f"""
                    <div class="result-card result-card-human">
                      <div class="result-label result-label-human">VERDICT</div>
                      <div class="result-verdict result-verdict-human">Human Written</div>
                      <p class="result-desc">This text shows natural, varied linguistic patterns consistent with human authorship.</p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="result-card result-card-ai">
                      <div class="result-label result-label-ai">VERDICT</div>
                      <div class="result-verdict result-verdict-ai">AI Generated</div>
                      <p class="result-desc">This text exhibits uniform structure and statistical patterns typical of AI language models.</p>
                    </div>
                    """, unsafe_allow_html=True)

                st.markdown(f"""
                <div class="conf-section">
                  <div class="conf-label-row">
                    <span class="conf-name">Human probability</span>
                    <span class="conf-pct conf-pct-human">{human_pct:.1f}%</span>
                  </div>
                  <div class="conf-track">
                    <div class="conf-fill-human" style="width:{human_pct:.1f}%"></div>
                  </div>
                  <div class="conf-label-row">
                    <span class="conf-name">AI probability</span>
                    <span class="conf-pct conf-pct-ai">{ai_pct:.1f}%</span>
                  </div>
                  <div class="conf-track">
                    <div class="conf-fill-ai" style="width:{ai_pct:.1f}%"></div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

                st.markdown(f"""
                <div class="stats-grid">
                  <div class="stat-box">
                    <div class="stat-box-val">{stats['words']}</div>
                    <div class="stat-box-key">Words</div>
                  </div>
                  <div class="stat-box">
                    <div class="stat-box-val">{stats['sentences']}</div>
                    <div class="stat-box-key">Sentences</div>
                  </div>
                  <div class="stat-box">
                    <div class="stat-box-val">{stats['avg sent len']}</div>
                    <div class="stat-box-key">Avg words / sent</div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

                st.markdown(f"""
                <div class="feat-grid">
                  <div class="feat-row">
                    <span class="feat-key">Vocab richness</span>
                    <span class="feat-val">{stats['vocab richness']}</span>
                  </div>
                  <div class="feat-row">
                    <span class="feat-key">Word entropy</span>
                    <span class="feat-val">{stats['word entropy']}</span>
                  </div>
                  <div class="feat-row">
                    <span class="feat-key">Readability</span>
                    <span class="feat-val">{stats['readability']}</span>
                  </div>
                  <div class="feat-row">
                    <span class="feat-key">Model</span>
                    <span class="feat-val">{model_name}</span>
                  </div>
                </div>
                """, unsafe_allow_html=True)
            except Exception as e:
                st.error(f"Error analyzing text: {e}")

else:
    st.markdown("""
    <div class="how-section">
      <div class="how-title">How it works</div>
      <div class="how-item">
        <div class="how-dot"></div>
        <div class="how-text"><strong>Linguistic features</strong> — Sentence length variance (burstiness), unique word ratio, punctuation density, and stopword patterns are extracted from the text.</div>
      </div>
      <div class="how-item">
        <div class="how-dot"></div>
        <div class="how-text"><strong>Entropy analysis</strong> — Word and character entropy measure randomness. Human text is naturally more unpredictable; AI text follows tighter statistical distributions.</div>
      </div>
      <div class="how-item">
        <div class="how-dot"></div>
        <div class="how-text"><strong>Readability scoring</strong> — Flesch Reading Ease and Gunning Fog Index capture how AI tends to write in more uniformly complex sentences compared to humans.</div>
      </div>
      <div class="how-item">
        <div class="how-dot"></div>
        <div class="how-text"><strong>Advanced classification</strong> — All 19 features are fed into a machine learning model, trained to achieve optimal accuracy without manual data preparation.</div>
      </div>
    </div>
    """, unsafe_allow_html=True)


st.markdown("""
<div class="footer">
  <div class="footer-text">TEXTDETECTOR · MIT MANIPAL · DATA MINING LAB · SEMESTER VI · IT-B</div>
</div>
""", unsafe_allow_html=True)
