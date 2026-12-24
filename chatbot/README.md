# Chatbot RAG : vulnérabilités

## Installation (depuis la racine du projet)
    python -m venv .venv
    .venv\Scripts\python.exe -m pip install -r chatbot/requirements.txt
    ollama pull bge-m3
    ollama pull llama3.2:3b

## Lancement
    .venv\Scripts\python.exe chatbot/indexation.py
    .venv\Scripts\python.exe -m streamlit run chatbot/app.py

## Limites
- Pas de mémoire entre deux questions.
- Pas d'authentification.
- Filtre de sécurité par mots-clés, contournable.
- Clusters non intégrés.