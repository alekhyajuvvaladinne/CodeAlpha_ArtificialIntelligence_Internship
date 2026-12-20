import streamlit as st
from deep_translator import MyMemoryTranslator

st.set_page_config(
    page_title="Language Translator",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 Language Translation Tool")
st.write("Translate text easily between different languages.")

languages = {
    "English": "english",
    "Telugu": "telugu",
    "Hindi": "hindi",
    "French": "french",
    "Spanish": "spanish",
    "German": "german",
    "Japanese": "japanese",
    "Arabic": "arabic",
    "Chinese": "chinese"
}

text = st.text_area(
    "Enter your text:",
    placeholder="Type something here..."
)

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "Source Language",
        list(languages.keys())
    )

with col2:
    target = st.selectbox(
        "Target Language",
        list(languages.keys()),
        index=1
    )

if st.button("🌐 Translate", use_container_width=True):

    if not text.strip():
        st.warning("Please enter some text.")

    elif source == target:
        st.warning("Please select different languages.")

    else:
        try:
            translator = MyMemoryTranslator(
                source=languages[source],
                target=languages[target]
            )

            result = translator.translate(text)

            st.subheader("Translated Text")
            st.success(result)

            st.caption("Click the copy icon below to copy your translation.")
            st.code(result, language=None)

        except Exception as e:
            st.error(
                "Translation failed. Please try again later."
            )

st.divider()

st.caption("Built with Python, Streamlit and MyMemory Translator")