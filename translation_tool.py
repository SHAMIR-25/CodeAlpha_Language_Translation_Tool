import streamlit as st
from deep_translator import GoogleTranslator

# UI Setup
st.set_page_config(page_title="AI Language Translator", page_icon="🌐", layout="centered")
st.title("🌐 AI Language Translation Tool")
st.write("Translate text instantly between multiple languages.")

# Supported languages dictionary
languages_dict = {
    'English': 'en',
    'Urdu': 'ur',
    'Spanish': 'es',
    'French': 'fr',
    'German': 'de',
    'Arabic': 'ar',
    'Chinese': 'zh-CN',
    'Hindi': 'hi'
}

# User Input
text_to_translate = st.text_area("Enter Text:", placeholder="Type your text here...", height=150)

# Language Selection
col1, col2 = st.columns(2)
with col1:
    source_lang = st.selectbox("Source Language:", list(languages_dict.keys()), index=0)
with col2:
    target_lang = st.selectbox("Target Language:", list(languages_dict.keys()), index=1)

# Translation Logic
if st.button("Translate Text"):
    if text_to_translate.strip() == "":
        st.warning("Please enter some text to translate.")
    else:
        try:
            with st.spinner("Translating..."):
                src_code = languages_dict[source_lang]
                tgt_code = languages_dict[target_lang]
                
                # Perform Translation
                translated = GoogleTranslator(source=src_code, target=tgt_code).translate(text_to_translate)
                
                # Display Result
                st.success("Translation Completed!")
                st.subheader("Translated Output:")
                st.code(translated, language="")
                
        except Exception as e:
            st.error(f"An error occurred: {e}")