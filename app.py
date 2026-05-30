import streamlit as st
from deep_translator import GoogleTranslator
import pyttsx3

# ---------------- PAGE SETUP ----------------
st.set_page_config(page_title="Language Translator", page_icon="🌐", layout="centered")

st.title("🌐 Smart Language Translator")
st.write("Translate text instantly between languages")

# ---------------- TEXT TO SPEECH ----------------
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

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
if "source_lang" not in st.session_state:
    st.session_state.source_lang = "English"

if "target_lang" not in st.session_state:
    st.session_state.target_lang = "Hindi"

if "translated" not in st.session_state:
    st.session_state.translated = ""

# ---------------- INPUT ----------------
text = st.text_area("✍️ Enter Text")

# ---------------- UI COLUMNS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.session_state.source_lang = st.selectbox(
        "From",
        list(languages.keys()),
        index=list(languages.keys()).index(st.session_state.source_lang)
    )

with col2:
    if st.button("🔄 Swap"):
        temp = st.session_state.source_lang
        st.session_state.source_lang = st.session_state.target_lang
        st.session_state.target_lang = temp

with col3:
    st.session_state.target_lang = st.selectbox(
        "To",
        list(languages.keys()),
        index=list(languages.keys()).index(st.session_state.target_lang)
    )

# ---------------- TRANSLATE ----------------
if st.button("Translate"):
    if text.strip() != "":
        st.session_state.translated = GoogleTranslator(
            source=languages[st.session_state.source_lang],
            target=languages[st.session_state.target_lang]
        ).translate(text)

# ---------------- OUTPUT ----------------
if st.session_state.translated:
    st.markdown("### 🌍 Translated Text")
    st.success(st.session_state.translated)

    # COPY OPTION
    st.text_area("📋 Copy Text", st.session_state.translated)

    # SPEAK BUTTON
    if st.button("🔊 Speak"):
        speak(st.session_state.translated)