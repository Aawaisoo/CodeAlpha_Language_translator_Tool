import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import io

st.set_page_config(page_title="Language Translator", page_icon="🌐")
st.title("🌐 Language Translation Tool")
st.write("Enter text, pick a source and target language, and get an instant translation.")


languages = GoogleTranslator().get_supported_languages(as_dict=True)
lang_names = list(languages.keys())

input_text = st.text_area("Enter text to translate:", height=150)

col1, col2 = st.columns(2)
with col1:
    source_lang = st.selectbox("Source language", ["auto"] + lang_names, index=0)
with col2:
    target_lang = st.selectbox("Target language", lang_names, index=lang_names.index("english"))

if st.button("Translate", type="primary"):
    if not input_text.strip():
        st.warning("Please enter some text first.")
    else:
        try:
            src_code = "auto" if source_lang == "auto" else languages[source_lang]
            tgt_code = languages[target_lang]

            translated = GoogleTranslator(source=src_code, target=tgt_code).translate(input_text)

            st.session_state["translated_text"] = translated
        except Exception as e:
            st.error(f"Translation failed: {e}")

if "translated_text" in st.session_state:
    st.subheader("Translated Text")
    # st.code gives a built-in copy icon in the corner
    st.code(st.session_state["translated_text"], language=None)

    
    if st.button("🔊 Listen to translation"):
        try:
            tgt_code = languages[target_lang]
            tts = gTTS(text=st.session_state["translated_text"], lang=tgt_code)
            audio_bytes = io.BytesIO()
            tts.write_to_fp(audio_bytes)
            audio_bytes.seek(0)
            st.audio(audio_bytes, format="audio/mp3")
        except Exception as e:
            st.error(f"Text-to-speech not available for this language: {e}")
