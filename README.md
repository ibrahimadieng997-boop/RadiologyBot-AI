# RadiologyAI Premium — interface Streamlit

## Lancer localement

```bash
python -m venv .venv
# Windows : .venv\\Scripts\\activate
# Linux/macOS : source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Configuration

Créer `.streamlit/secrets.toml` à partir de `.streamlit_config_example.toml` et renseigner les vraies clés/URL. Ne jamais publier les secrets sur GitHub.

- Gemini : génération des réponses et transcription audio.
- Ollama + BGE-M3 : embeddings pour la recherche vectorielle.
- Qdrant : collection documentaire existante (par défaut `radiologiehospital`).
- LangChain Qdrant : récupération des passages les plus proches.

## Important

- La collection Qdrant existante est réutilisée ; ce code ne supprime ni ne réindexe les vecteurs.
- L’interface affiche l’état RAG selon les vérifications réelles. La génération Gemini peut fonctionner indépendamment du RAG, mais sans documents l’application ne doit pas inventer les informations propres à l’établissement.
- L’entrée vocale utilise `st.audio_input` et Gemini pour la transcription.
- La lecture audio de réponse utilise gTTS en français et en anglais. gTTS ne fournit pas de voix Wolof native ; la synthèse vocale Wolof nécessite un fournisseur/modèle TTS compatible.
- Ce prototype fournit des informations générales et ne pose pas de diagnostic médical.


## Correctif audio et photo de profil
- Le champ de transcription utilise une clé versionnée pour éviter `StreamlitWidgetAlreadyInstantiatedError` lors de l’envoi.
- La photo fournie est intégrée en avatar circulaire dans la barre latérale (`assets/profile.webp`).
