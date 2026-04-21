import streamlit as st
import requests
import json

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="The Merchant of Venice · Q&A",
    page_icon="⚖️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Crimson+Pro:ital,wght@0,300;0,400;1,300&display=swap');

  /* ── Global reset & theme ── */
  html, body, [class*="css"] {
    font-family: 'Crimson Pro', Georgia, serif;
    background-color: #0d0a06;
    color: #e8dcc8;
  }

  /* Hide Streamlit chrome */
  #MainMenu, footer, header { visibility: hidden; }
  .block-container { padding-top: 0 !important; max-width: 780px; margin: auto; }

  /* ── Hero banner ── */
  .hero {
    position: relative;
    width: 100%;
    min-height: 320px;
    background:
      linear-gradient(160deg, rgba(13,10,6,0) 40%, #0d0a06 100%),
      url('https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Portia_and_Shylock_%281835%29_by_Gilbert_Stuart_Newton.jpg/1280px-Portia_and_Shylock_%281835%29_by_Gilbert_Stuart_Newton.jpg')
      center/cover no-repeat;
    border-radius: 0 0 24px 24px;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    padding: 2rem 2.2rem 2.2rem;
    margin-bottom: 2rem;
    box-shadow: 0 16px 48px rgba(0,0,0,0.7);
  }
  .hero::before {
    content: '';
    position: absolute; inset: 0;
    background: linear-gradient(to bottom, rgba(13,10,6,0.15) 0%, rgba(13,10,6,0.82) 100%);
    border-radius: 0 0 24px 24px;
  }
  .hero-content { position: relative; z-index: 1; }
  .hero-eyebrow {
    font-family: 'Crimson Pro', serif;
    font-style: italic;
    font-size: 0.85rem;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: #c9a96e;
    margin-bottom: 0.4rem;
  }
  .hero-title {
    font-family: 'Playfair Display', Georgia, serif;
    font-size: clamp(1.9rem, 6vw, 3.1rem);
    font-weight: 700;
    line-height: 1.12;
    color: #f5ead4;
    margin: 0 0 0.5rem;
    text-shadow: 0 2px 18px rgba(0,0,0,0.7);
  }
  .hero-sub {
    font-family: 'Crimson Pro', serif;
    font-size: clamp(0.95rem, 2.5vw, 1.1rem);
    color: #bfae93;
    font-style: italic;
    margin: 0;
  }

  /* ── Question input area ── */
  .question-label {
    font-family: 'Playfair Display', serif;
    font-size: 1.05rem;
    color: #c9a96e;
    margin-bottom: 0.5rem;
    display: block;
    letter-spacing: 0.04em;
  }
  .stTextArea textarea {
    background: #1a1510 !important;
    border: 1.5px solid #3a2f1e !important;
    border-radius: 10px !important;
    color: #e8dcc8 !important;
    font-family: 'Crimson Pro', serif !important;
    font-size: 1.05rem !important;
    padding: 0.9rem 1rem !important;
    resize: none;
    transition: border-color 0.2s;
  }
  .stTextArea textarea:focus {
    border-color: #c9a96e !important;
    box-shadow: 0 0 0 2px rgba(201,169,110,0.18) !important;
  }
  .stTextArea textarea::placeholder { color: #6b5c3e !important; }

  /* ── Ask button ── */
  .stButton > button {
    background: linear-gradient(135deg, #8b6914 0%, #c9a96e 60%, #a07820 100%) !important;
    color: #0d0a06 !important;
    font-family: 'Playfair Display', serif !important;
    font-size: 1rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.65rem 2.2rem !important;
    cursor: pointer !important;
    transition: opacity 0.2s, transform 0.1s !important;
    width: 100% !important;
  }
  .stButton > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
  }
  .stButton > button:active { transform: translateY(0) !important; }

  /* ── Divider ── */
  hr {
    border: none;
    border-top: 1px solid #2a2010;
    margin: 1.6rem 0;
  }

  /* ── Answer card ── */
  .answer-card {
    background: #141009;
    border: 1px solid #2e2416;
    border-left: 4px solid #c9a96e;
    border-radius: 12px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1.5rem;
    animation: fadeUp 0.4s ease;
  }
  .answer-card-title {
    font-family: 'Playfair Display', serif;
    font-size: 0.8rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #c9a96e;
    margin-bottom: 0.8rem;
  }
  .answer-text {
    font-size: 1.08rem;
    line-height: 1.72;
    color: #e0d3bb;
  }

  /* ── Citations ── */
  .citations-title {
    font-family: 'Playfair Display', serif;
    font-size: 0.78rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #7a6540;
    margin: 1.4rem 0 0.75rem;
  }
  .citation-chip {
    background: #1e1810;
    border: 1px solid #3a2e1a;
    border-radius: 8px;
    padding: 0.75rem 1rem;
    margin-bottom: 0.6rem;
    font-size: 0.93rem;
    color: #bfae93;
    line-height: 1.58;
    position: relative;
  }
  .citation-num {
    display: inline-block;
    background: #c9a96e;
    color: #0d0a06;
    font-family: 'Playfair Display', serif;
    font-weight: 700;
    font-size: 0.7rem;
    border-radius: 50%;
    width: 20px; height: 20px;
    text-align: center; line-height: 20px;
    margin-right: 0.55rem;
    vertical-align: middle;
    flex-shrink: 0;
  }

  /* ── Example queries ── */
  .examples-row {
    display: flex; flex-wrap: wrap; gap: 0.45rem;
    margin-bottom: 1.2rem;
  }
  .example-pill {
    background: #1a1510;
    border: 1px solid #3a2f1e;
    border-radius: 20px;
    padding: 0.38rem 0.9rem;
    font-size: 0.83rem;
    color: #a08860;
    cursor: pointer;
    transition: border-color 0.2s, color 0.2s;
    white-space: nowrap;
    font-style: italic;
  }
  .example-pill:hover { border-color: #c9a96e; color: #c9a96e; }

  /* ── Error ── */
  .error-box {
    background: #1a0e0e;
    border: 1px solid #5a2020;
    border-radius: 10px;
    padding: 1rem 1.2rem;
    color: #e07070;
    font-size: 0.95rem;
  }

  /* ── Spinner override ── */
  .stSpinner > div { border-top-color: #c9a96e !important; }

  /* ── Fade animation ── */
  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
  }

  /* ── Responsive tweaks ── */
  @media (max-width: 600px) {
    .hero { min-height: 220px; padding: 1.2rem 1.2rem 1.5rem; }
    .answer-card { padding: 1rem 1.1rem; }
  }
</style>
""", unsafe_allow_html=True)

# ── API Config ────────────────────────────────────────────────────────────────
API_URL = "https://rag-app-186872486441.asia-south1.run.app/ask"

EXAMPLE_QUESTIONS = [
    "Who is Shylock?",
    "What is the casket test?",
    "How does Portia save Antonio?",
    "What happens to Jessica?",
    "What is the bond Shylock demands?",
]

# ── Hero Banner ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-content">
    <p class="hero-eyebrow">William Shakespeare · 1596–1598</p>
    <h1 class="hero-title">The Merchant<br>of Venice</h1>
    <p class="hero-sub">Ask anything about the play — answers drawn from the text.</p>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
if "question" not in st.session_state:
    st.session_state.question = ""
if "result" not in st.session_state:
    st.session_state.result = None
if "error" not in st.session_state:
    st.session_state.error = None

# ── Example pills (using buttons in columns) ──────────────────────────────────
st.markdown('<p class="question-label">Try an example question</p>', unsafe_allow_html=True)
cols = st.columns(len(EXAMPLE_QUESTIONS))
for i, (col, q) in enumerate(zip(cols, EXAMPLE_QUESTIONS)):
    with col:
        if st.button(q, key=f"ex_{i}", use_container_width=True):
            st.session_state.question = q

# ── Question textarea ─────────────────────────────────────────────────────────
st.markdown('<p class="question-label" style="margin-top:1rem">Your question</p>', unsafe_allow_html=True)
question = st.text_area(
    label="question_input",
    value=st.session_state.question,
    placeholder="e.g. How does Portia trick Shylock in the courtroom?",
    height=110,
    label_visibility="collapsed",
    key="question_input",
)

ask_clicked = st.button("⚖️  Ask the Play", use_container_width=True)

# ── API call ──────────────────────────────────────────────────────────────────
if ask_clicked:
    if not question.strip():
        st.warning("Please enter a question first.")
    else:
        st.session_state.error = None
        st.session_state.result = None
        with st.spinner("Consulting the text…"):
            try:
                resp = requests.post(
                    API_URL,
                    headers={"accept": "application/json", "Content-Type": "application/json"},
                    json={"question": question.strip()},
                    timeout=30,
                )
                resp.raise_for_status()
                st.session_state.result = resp.json()
            except requests.exceptions.Timeout:
                st.session_state.error = "The request timed out. Please try again."
            except requests.exceptions.ConnectionError:
                st.session_state.error = "Could not reach the API. Check your connection or API URL."
            except requests.exceptions.HTTPError as e:
                st.session_state.error = f"API returned an error: {e.response.status_code}"
            except Exception as e:
                st.session_state.error = f"Unexpected error: {str(e)}"

# ── Display results ───────────────────────────────────────────────────────────
if st.session_state.error:
    st.markdown(f'<div class="error-box">⚠️ {st.session_state.error}</div>', unsafe_allow_html=True)

if st.session_state.result:
    data = st.session_state.result
    answer = data.get("answer", "No answer returned.")
    contexts = data.get("contexts", [])

    st.markdown(f"""
    <div class="answer-card">
      <p class="answer-card-title">Answer</p>
      <p class="answer-text">{answer}</p>
    </div>
    """, unsafe_allow_html=True)

    if contexts:
        st.markdown('<p class="citations-title">📜 Source Citations from the PDF</p>', unsafe_allow_html=True)
        for idx, ctx in enumerate(contexts, 1):
            # Truncate long contexts for readability
            preview = ctx.strip()
            if len(preview) > 420:
                preview = preview[:420] + "…"
            # Escape any HTML in the context
            preview = preview.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            st.markdown(f"""
            <div class="citation-chip">
              <span class="citation-num">{idx}</span>{preview}
            </div>
            """, unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown('<hr>', unsafe_allow_html=True)
st.markdown("""
<p style="text-align:center; font-family:'Crimson Pro',serif; font-style:italic;
   color:#4a3d26; font-size:0.88rem; margin-top:0.5rem;">
  "The quality of mercy is not strained." — Portia, Act IV
</p>
""", unsafe_allow_html=True)
