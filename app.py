import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import tempfile
import os

st.set_page_config(page_title="Language Translator", page_icon="🌍")

st.title("🌍 Voice-Enabled Language Translation Assistant")

languages = {
    "English": "en",
    "Urdu": "ur",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Hindi": "hi",
    "Arabic": "ar"
}

text = st.text_area("Enter Text")

source = st.selectbox("Source Language", list(languages.keys()))
target = st.selectbox("Target Language", list(languages.keys()))

if st.button("Translate"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        try:
            translated = GoogleTranslator(
                source=languages[source],
                target=languages[target]
            ).translate(text)

            st.success("Translation Completed")
            st.subheader("Translated Text")
            st.write(translated)

            tts = gTTS(text=translated, lang=languages[target], slow=False)
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
                tts.save(f.name)
                audio_path = f.name

            st.subheader("🔊 Listen")
            audio_file = open(audio_path, "rb")
            st.audio(audio_file.read(), format="audio/mp3")
            audio_file.close()
            os.remove(audio_path)

        except Exception as e:
            st.error(f"Translation Failed!\n{e}")

st.info("🎤 Speech-to-Text can be added later using streamlit-mic-recorder. This version includes translation + text-to-speech.")

