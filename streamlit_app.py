import streamlit as st
import os

from Text_to_speech import Generate_tts
from create_voice import clone_voice

st.set_page_config(page_title="AI Voice Studio", layout="centered")
st.title(" AI Voice Studio")


# Tabs

tab_clone, tab_tts = st.tabs([" Voice Cloning", " Text to Speech"])


# TAB 1 — VOICE CLONING

with tab_clone:
    st.subheader("Clone a Voice")

    voice_name = st.text_input(
        "Voice name",
        placeholder="e.g. My Custom Voice"
    )

    uploaded_file = st.file_uploader(
        "Upload voice sample (WAV)",
        type=["wav", "mp3"]
    )

    if st.button("Clone Voice"):
        if not voice_name:
            st.error("Please enter a voice name.")
        elif not uploaded_file:
            st.error("Please upload a voice sample.")
        else:
            # Save uploaded file temporarily
            os.makedirs("samples", exist_ok=True)
            temp_path = os.path.join("samples", uploaded_file.name)

            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            with st.spinner("Cloning voice..."):
                try:
                    voice_id = clone_voice(voice_name, temp_path)
                    st.success("Voice cloned successfully!")
                    st.code(voice_id, language="text")
                except Exception as e:
                    st.error(str(e))

# TAB 2 — TEXT TO SPEECH

with tab_tts:
    st.subheader("Generate Speech")

    voice_id = st.text_input(
        "Voice ID",
        value="21m00Tcm4TlvDq8ikWAM"
    )

    text = st.text_area(
        "Text input",
        height=200,
        placeholder="Enter text to convert to speech..."
    )

    if st.button("Generate Audio"):
        if not text.strip():
            st.error("Please enter some text.")
        else:
            with st.spinner("Generating audio..."):
                try:
                    audio_bytes = Generate_tts(
                        text=text,
                        voice_id=voice_id
                    )

                    st.success("Audio generated!")

                    st.audio(audio_bytes, format="audio/mp3")

                    st.download_button(
                        "Download audio",
                        audio_bytes,
                        file_name="tts_output.mp3",
                        mime="audio/mpeg"
                    )
                except Exception as e:
                    st.error(str(e))
