import streamlit as st
import google.generativeai as genai

# Sayfa Başlığı
st.title("🤖 Benim AI Asistanım")

# API Anahtarı Girişi
api_key = st.sidebar.text_input("Google API Anahtarınızı Girin", type="password")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-pro')

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Bir şeyler sorun..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        try:
            response = model.generate_content(prompt)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
            with st.chat_message("assistant"):
                st.markdown(response.text)
        except Exception as e:
            st.error(f"Hata oluştu: {e}")
else:
    st.warning("Lütfen sol taraftan API anahtarınızı girin.")