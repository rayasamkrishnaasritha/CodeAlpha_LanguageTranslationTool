import streamlit as st
from deep_translator import GoogleTranslator
import requests
import urllib.parse

# ---------------- PAGE SETUP ----------------
st.set_page_config(page_title="Language Translator", page_icon="🌐", layout="centered")

st.title("🌐 Smart Language Translator")
st.write("Translate and listen to text in multiple languages")

# ---------------- LANGUAGES ----------------
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "Spanish": "es",
    "German": "de"
}

# ---------------- SESSION STATE ----------------
if "translated" not in st.session_state:
    st.session_state.translated = ""

# ---------------- INPUT ----------------
text = st.text_area("✍️ Enter Text")

# ---------------- LANGUAGE SELECT ----------------
col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox("From", list(languages.keys()))

with col2:
    target_lang = st.selectbox("To", list(languages.keys()), index=1)

# ---------------- TRANSLATE ----------------
if st.button("Translate"):
    if text.strip():
        st.session_state.translated = GoogleTranslator(
            source=languages[source_lang],
            target=languages[target_lang]
        ).translate(text)

# ---------------- OUTPUT ----------------
if st.session_state.translated:
    st.markdown("### 🌍 Translated Text")
    st.success(st.session_state.translated)

    st.text_area("📋 Copy Text", st.session_state.translated)

    # ---------------- SPEAK FUNCTION (FINAL FIX) ----------------
    def speak(text, lang):
        encoded_text = urllib.parse.quote(text)
        audio_url = f"https://translate.google.com/translate_tts?ie=UTF-8&q={encoded_text}&tl={lang}&client=tw-ob"

        audio_data = requests.get(audio_url).content
        st.audio(audio_data, format="audio/mp3")

    if st.button("🔊 Speak"):
        speak(st.session_state.translated, languages[target_lang])