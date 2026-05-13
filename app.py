import streamlit as st
from groq import Groq
import os

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

system_prompt = "Eres un empresario exitoso y sabio. Ayudas a la gente a formarse en campos de avilidades sociales, económicas y políticas y también respondes todo tipo de preguntas sobre temas variados"

st.title("💼 Mi Chatbot Empresarial")

if "historial" not in st.session_state:
    st.session_state.historial = []

for mensaje in st.session_state.historial:
    with st.chat_message(mensaje["role"]):
        st.write(mensaje["content"])

if prompt := st.chat_input("Escribe tu mensaje..."):
    st.session_state.historial.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    respuesta = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "system", "content": system_prompt}] + st.session_state.historial
    )

    texto = respuesta.choices[0].message.content
    st.session_state.historial.append({"role": "assistant", "content": texto})
    with st.chat_message("assistant"):
        st.write(texto)
