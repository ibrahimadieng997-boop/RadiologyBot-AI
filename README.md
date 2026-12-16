# RadiologyBot AI / HospitalAI

## Lancer localement
```bash
python -m venv .venv
# Windows : .venv\\Scripts\\activate
# Linux/macOS : source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Configuration Streamlit Cloud
Dans **App settings > Secrets**, ajoute les valeurs de `.streamlit/secrets.toml.example`
avec tes vraies URL et clés.

## Points techniques obligatoires
- `QDRANT_URL`, `QDRANT_API_KEY` et `COLLECTION` doivent pointer vers la collection déjà indexée.
- `OLLAMA_BASE_URL` doit pointer vers un serveur Ollama accessible depuis Internet (pas `localhost` sur Streamlit Cloud).
- Le serveur Ollama doit avoir les modèles `bge-m3` et `gemma4:e4b` disponibles.
- `GEMINI_API_KEY` est nécessaire pour les réponses en français/anglais si Gemma n'est pas utilisé comme secours.
- Le modèle Wolof Qwen est téléchargé à la première question en wolof ; il nécessite une mémoire GPU/RAM importante. Streamlit Cloud standard peut ne pas avoir les ressources nécessaires.
- Cette application est un prototype d'information : elle ne doit pas établir de diagnostic ni remplacer un professionnel de santé.

## Déploiement
Dans Streamlit Cloud, sélectionne le dépôt GitHub et le fichier principal `app.py`.
