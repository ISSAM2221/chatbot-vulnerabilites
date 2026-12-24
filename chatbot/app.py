import streamlit as st

from generation import repondre

st.title("Assistant vulnérabilités")

# L'historique est conservé entre deux questions
if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    st.chat_message(m["role"]).write(m["content"])

question = st.chat_input("Posez votre question")

if question:
    st.chat_message("user").write(question)

    try:
        with st.spinner("Recherche en cours..."):
            texte, sources = repondre(question)
    except Exception as e:
        st.error(f"Erreur : {e}")
        st.stop()

    if sources:
        texte += "\n\nSources : " + ", ".join(sources)

    st.chat_message("assistant").write(texte)
    st.session_state.messages.append({"role": "user", "content": question})
    st.session_state.messages.append({"role": "assistant", "content": texte})