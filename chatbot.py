# """Moteur RAG de RadiologyBot AI (version cloud : Google Gemini).

# Aucun serveur local : tout passe par l'API Gemini. La base de
# connaissances est construite en mémoire à partir de radiologie.txt.
# """

# import os
# import re
# import time
# from pathlib import Path

# import streamlit as st
# from langchain_core.vectorstores import InMemoryVectorStore
# from langchain_google_genai import (
#     ChatGoogleGenerativeAI,
#     GoogleGenerativeAIEmbeddings,
# )
# from langchain_text_splitters import (
#     MarkdownHeaderTextSplitter,
#     RecursiveCharacterTextSplitter,
# )

# FICHE = Path(__file__).parent / "radiologie.txt"


# def _secret(nom: str, defaut: str = "") -> str:
#     """Lit un secret Streamlit, sinon une variable d'environnement."""
#     try:
#         valeur = st.secrets.get(nom)
#     except Exception:
#         valeur = None
#     return str(valeur or os.environ.get(nom, defaut))


# def service_pret() -> bool:
#     """True si la clé API et la fiche du service sont disponibles."""
#     return bool(_secret("GOOGLE_API_KEY")) and FICHE.exists()


# def _gemini_recent(nom: str) -> bool:
#     """True pour les modèles Gemini 3 et plus (pas pour Gemini 2, Gemma...)."""
#     m = re.match(r"(?:models/)?gemini-(\d+)", nom or "")
#     return bool(m) and int(m.group(1)) >= 3


# @st.cache_resource(show_spinner=False)
# def _moteur():
#     """Construit (une seule fois) la recherche et le modèle."""
#     cle = _secret("GOOGLE_API_KEY")
#     if not cle:
#         raise RuntimeError(
#             "Clé GOOGLE_API_KEY absente : ajoutez-la dans les Secrets de l'application."
#         )

#     embeddings = GoogleGenerativeAIEmbeddings(
#         model=_secret("MODELE_EMBEDDINGS", "gemini-embedding-001"),
#         google_api_key=cle,
#     )

#     # Un passage par section "## ...", puis découpe des sections trop longues
#     texte = FICHE.read_text(encoding="utf-8")
#     sections = MarkdownHeaderTextSplitter(
#         headers_to_split_on=[("##", "section")],
#         strip_headers=False,
#     ).split_text(texte)
#     passages = RecursiveCharacterTextSplitter(
#         chunk_size=900, chunk_overlap=100
#     ).split_documents(sections)

#     base = InMemoryVectorStore.from_documents(passages, embeddings)
#     retriever = base.as_retriever(search_kwargs={"k": 4})

#     modele = _secret("MODELE_LLM", "gemini-3.8-flash")

#     # Gemini 3 et plus récent : température par défaut (recommandé).
#     # Autres modèles (Gemma, Gemini 2...) : température basse.
#     options = {}
#     if not _gemini_recent(modele):
#         options["temperature"] = 0.1

#     llm_standard = ChatGoogleGenerativeAI(
#         model=modele,
#         google_api_key=cle,
#         max_retries=1,      # chaque nouvelle tentative consomme du quota
#         **options,
#     )

#     # Réponses plus rapides : on limite la "réflexion" du modèle (Gemini 3+).
#     # Pour désactiver, ajoutez REFLEXION = "" dans les Secrets.
#     effort = _secret("REFLEXION", "low")
#     if effort and _gemini_recent(modele):
#         try:
#             llm_rapide = ChatGoogleGenerativeAI(
#                 model=modele,
#                 google_api_key=cle,
#                 max_retries=1,
#                 reasoning_effort=effort,
#             )
#         except Exception:
#             llm_rapide = llm_standard
#     else:
#         llm_rapide = llm_standard

#     modeles = [llm_rapide]
#     if llm_standard is not llm_rapide:
#         modeles.append(llm_standard)       # secours si le réglage rapide est refusé

#     # Modèle de secours facultatif (autre nom de modèle), utilisé si le 1er est surchargé
#     secours = _secret("MODELE_SECOURS")
#     if secours and secours != modele:
#         options_secours = {}
#         if not _gemini_recent(secours):
#             options_secours["temperature"] = 0.1
#         modeles.append(
#             ChatGoogleGenerativeAI(
#                 model=secours,
#                 google_api_key=cle,
#                 max_retries=1,
#                 **options_secours,
#             )
#         )

#     return retriever, modeles


# def prechauffer():
#     """Prépare le moteur au démarrage (le 1er visiteur n'attend pas)."""
#     _moteur()


# @st.cache_resource(show_spinner=False)
# def _cache_reponses():
#     """Mémoire des réponses déjà données (questions fréquentes instantanées)."""
#     return {}


# def _texte(reponse) -> str:
#     """Extrait le texte de la réponse, quelle que soit la version de LangChain."""
#     texte = getattr(reponse, "text", None)
#     if not isinstance(texte, str) and callable(texte):
#         texte = texte()          # anciennes versions : text() est une méthode
#     if isinstance(texte, str) and texte.strip():
#         return str(texte)
#     contenu = reponse.content
#     if isinstance(contenu, list):
#         return "".join(
#             bloc.get("text", "") if isinstance(bloc, dict) else str(bloc)
#             for bloc in contenu
#         )
#     return str(contenu)


# def ask_ai(question: str) -> str:

#     retriever, modeles = _moteur()
#     llm = modeles[0]

#     documents = retriever.invoke(question)

#     if not documents:
#         return (
#             "Je ne trouve pas cette information dans "
#             "les documents du service de radiologie. "
#             "Veuillez contacter l'accueil de l'hôpital."
#         )

#     contexte = "\n\n".join(d.page_content for d in documents)

#     prompt = f"""
# Tu es RadiologyBot AI, un assistant d'information
# du service de radiologie de l'hôpital régional de Thiès.

# Ta mission est de répondre aux questions des patients.

# RÈGLES IMPORTANTES :
# - Utilise uniquement les informations du contexte.
# - N'invente jamais d'horaires, de tarifs ou de prestations.
# - Si la réponse n'est pas dans le contexte, dis-le clairement.
# - Ne donne pas de diagnostic médical.
# - Oriente le patient vers le personnel hospitalier
#   pour toute question médicale personnelle.
# - Réponds en français simple et compréhensible.

# CONTEXTE :
# {contexte}

# QUESTION DU PATIENT :
# {question}

# RÉPONSE :
# """

#     return _texte(llm.invoke(prompt))


# def _construire_prompt(contexte: str, question: str) -> str:
#     return f"""
# Tu es RadiologyBot AI, un assistant d'information
# du service de radiologie de l'hôpital régional de Thiès.

# Ta mission est de répondre aux questions des patients.

# RÈGLES IMPORTANTES :
# - Utilise uniquement les informations du contexte.
# - N'invente jamais d'horaires, de tarifs ou de prestations.
# - Si la réponse n'est pas dans le contexte, dis-le clairement.
# - Ne donne pas de diagnostic médical.
# - Oriente le patient vers le personnel hospitalier
#   pour toute question médicale personnelle.
# - Réponds en français simple et compréhensible.

# CONTEXTE :
# {contexte}

# QUESTION DU PATIENT :
# {question}

# RÉPONSE :
# """


# def _est_quota(erreur) -> bool:
#     texte = str(erreur).upper()
#     return any(m in texte for m in ("429", "RESOURCE_EXHAUSTED", "QUOTA"))


# def _est_surcharge(erreur) -> bool:
#     texte = str(erreur).upper()
#     return any(m in texte for m in ("503", "UNAVAILABLE", "OVERLOADED", "HIGH DEMAND"))


# def ask_ai_stream(question: str):
#     """Version rapide : renvoie la réponse morceau par morceau (streaming)."""
#     cle = " ".join(question.lower().split())
#     memoire = _cache_reponses()

#     # Question déjà posée : réponse immédiate
#     if cle in memoire:
#         for morceau in re.split(r"(\s+)", memoire[cle]):
#             yield morceau
#             time.sleep(0.004)
#         return

#     retriever, modeles = _moteur()

#     documents = retriever.invoke(question)

#     if not documents:
#         yield (
#             "Je ne trouve pas cette information dans "
#             "les documents du service de radiologie. "
#             "Veuillez contacter l'accueil de l'hôpital."
#         )
#         return

#     contexte = "\n\n".join(d.page_content for d in documents)
#     prompt = _construire_prompt(contexte, question)

#     texte = ""
#     derniere = None
#     reussi = False
#     modeles_ecartes = set()

#     for modele in modeles:
#         nom = getattr(modele, "model", None)
#         if nom in modeles_ecartes:
#             continue                      # même modèle déjà en échec : inutile

#         for tentative in (1, 2):
#             try:
#                 for morceau in modele.stream(prompt):
#                     extrait = _texte(morceau)
#                     if extrait:
#                         texte += extrait
#                         yield extrait
#                 reussi = True
#                 break
#             except Exception as erreur:
#                 if texte:
#                     raise                 # déjà commencé à écrire
#                 derniere = erreur
#                 if _est_quota(erreur):
#                     modeles_ecartes.add(nom)   # passer à un autre modèle s'il existe
#                     break
#                 if _est_surcharge(erreur):
#                     # Surcharge temporaire de Google : une seule nouvelle tentative
#                     if tentative == 1:
#                         time.sleep(3)
#                         continue
#                     modeles_ecartes.add(nom)
#                 break
#         if reussi:
#             break

#     if not reussi and derniere is not None:
#         raise derniere

#     if texte.strip():
#         memoire[cle] = texte
# Fin 

# """
# Moteur RAG de RadiologyBot AI
# Architecture cloud : Google Gemini + LangChain + Streamlit.

# Base de connaissances : radiologie.txt
# Langues : français, anglais et wolof.
# """

# import os
# import re
# import time
# from pathlib import Path

# import streamlit as st

# from langchain_core.vectorstores import InMemoryVectorStore
# from langchain_google_genai import (
#     ChatGoogleGenerativeAI,
#     GoogleGenerativeAIEmbeddings,
# )
# from langchain_text_splitters import (
#     MarkdownHeaderTextSplitter,
#     RecursiveCharacterTextSplitter,
# )


# # ==========================================================
# # 1. CONFIGURATION
# # ==========================================================

# FICHE = Path(__file__).parent / "radiologie.txt"

# LANGUES = {
#     "fr": "français",
#     "français": "français",
#     "french": "français",
#     "en": "anglais",
#     "anglais": "anglais",
#     "english": "anglais",
#     "wo": "wolof",
#     "wolof": "wolof",
# }


# # ==========================================================
# # 2. GESTION DES SECRETS
# # ==========================================================

# def _secret(nom: str, defaut: str = "") -> str:
#     """Lit un secret Streamlit ou une variable d'environnement."""

#     try:
#         valeur = st.secrets.get(nom)
#     except Exception:
#         valeur = None

#     return str(valeur or os.environ.get(nom, defaut))


# def service_pret() -> bool:
#     """Vérifie la présence de la clé API et du document."""

#     return (
#         bool(_secret("GOOGLE_API_KEY"))
#         and FICHE.exists()
#         and FICHE.stat().st_size > 0
#     )


# def normaliser_langue(langue: str = "français") -> str:
#     """Convertit les différentes écritures vers une langue reconnue."""

#     valeur = str(langue or "français").strip().lower()

#     return LANGUES.get(valeur, "français")


# # ==========================================================
# # 3. CONSTRUCTION DU MOTEUR RAG
# # ==========================================================

# @st.cache_resource(show_spinner=False)
# def _moteur():
#     """Construit les embeddings, la base vectorielle et Gemini."""

#     cle = _secret("GOOGLE_API_KEY")

#     if not cle:
#         raise RuntimeError(
#             "La clé GOOGLE_API_KEY est absente. "
#             "Configure-la dans les Secrets Streamlit."
#         )

#     if not FICHE.exists():
#         raise FileNotFoundError(
#             f"Le fichier {FICHE.name} est introuvable."
#         )

#     texte = FICHE.read_text(encoding="utf-8").strip()

#     if not texte:
#         raise ValueError(
#             "Le fichier radiologie.txt est vide."
#         )

#     # Embeddings Google
#     embeddings = GoogleGenerativeAIEmbeddings(
#         model=_secret(
#             "MODELE_EMBEDDINGS",
#             "gemini-embedding-001"
#         ),
#         google_api_key=cle,
#     )

#     # Découpage par sections Markdown
#     sections = MarkdownHeaderTextSplitter(
#         headers_to_split_on=[
#             ("##", "section")
#         ],
#         strip_headers=False,
#     ).split_text(texte)

#     # Découpage des sections en petits passages
#     passages = RecursiveCharacterTextSplitter(
#         chunk_size=900,
#         chunk_overlap=100,
#     ).split_documents(sections)

#     if not passages:
#         raise ValueError(
#             "Aucun passage exploitable dans radiologie.txt."
#         )

#     # Création de la base vectorielle
#     base = InMemoryVectorStore.from_documents(
#         passages,
#         embeddings,
#     )

#     retriever = base.as_retriever(
#         search_kwargs={"k": 4}
#     )

#     # Modèle principal
#     modele_principal = _secret(
#         "MODELE_LLM",
#         "gemini-2.5-flash"
#     )

#     llm_principal = ChatGoogleGenerativeAI(
#         model=modele_principal,
#         google_api_key=cle,
#         temperature=0.1,
#         max_retries=1,
#     )

#     modeles = [llm_principal]

#     # Modèle de secours facultatif
#     modele_secours = _secret("MODELE_SECOURS")

#     if modele_secours and modele_secours != modele_principal:

#         llm_secours = ChatGoogleGenerativeAI(
#             model=modele_secours,
#             google_api_key=cle,
#             temperature=0.1,
#             max_retries=1,
#         )

#         modeles.append(llm_secours)

#     return retriever, modeles


# # ==========================================================
# # 4. PRÉCHAUFFAGE
# # ==========================================================

# def prechauffer():
#     """Prépare le moteur au démarrage."""

#     _moteur()


# # ==========================================================
# # 5. CACHE DES RÉPONSES
# # ==========================================================

# @st.cache_resource(show_spinner=False)
# def _cache_reponses():
#     """Conserve les réponses fréquentes."""

#     return {}


# # ==========================================================
# # 6. EXTRACTION DU TEXTE
# # ==========================================================

# def _texte(reponse) -> str:
#     """Extrait le texte d'une réponse LangChain."""

#     contenu = getattr(reponse, "content", None)

#     if contenu is None:
#         valeur = getattr(reponse, "text", "")
#         if callable(valeur):
#             valeur = valeur()
#         return str(valeur or "")

#     if isinstance(contenu, str):
#         return contenu

#     if isinstance(contenu, list):
#         morceaux = []

#         for bloc in contenu:
#             if isinstance(bloc, dict):
#                 morceaux.append(str(bloc.get("text", "")))
#             else:
#                 morceaux.append(str(bloc))

#         return "".join(morceaux)

#     return str(contenu)


# # ==========================================================
# # 7. MESSAGES DE SECOURS
# # ==========================================================

# def _message_indisponible(langue: str) -> str:
#     """Retourne un message lorsque l'information est absente."""

#     messages = {
#         "français": (
#             "Je ne trouve pas cette information dans les "
#             "documents du service de radiologie. "
#             "Veuillez contacter l'accueil de l'hôpital."
#         ),
#         "anglais": (
#             "I cannot find this information in the radiology "
#             "department documents. Please contact the hospital reception."
#         ),
#         "wolof": (
#             "Xibaar bii gisuma ko ci kayiti departema radiologie bi. "
#             "Jëfandikool accueil bu lopitaal bi ngir am leeral."
#         ),
#     }

#     return messages[langue]


# # ==========================================================
# # 8. CONSTRUCTION DU PROMPT MULTILINGUE
# # ==========================================================

# def _construire_prompt(
#     contexte: str,
#     question: str,
#     langue: str = "français",
# ) -> str:

#     langue = normaliser_langue(langue)

#     return f"""
# Tu es RadiologyBot AI, un assistant d'information
# du service de radiologie de l'hôpital régional de Thiès.

# MISSION :
# Répondre clairement aux questions des patients
# concernant le fonctionnement du service.

# LANGUE OBLIGATOIRE :
# La réponse doit être entièrement rédigée en {langue}.

# RÈGLES IMPORTANTES :

# 1. Utilise uniquement les informations présentes dans le contexte.
# 2. N'invente jamais d'horaires, de tarifs ou de prestations.
# 3. Si une information est absente, indique-le clairement.
# 4. Ne donne jamais de diagnostic médical.
# 5. Ne prescris aucun médicament.
# 6. Pour une question médicale personnelle, oriente le patient
#    vers un professionnel de santé.
# 7. Utilise des phrases simples et compréhensibles.
# 8. Ne présente jamais une information inventée comme une
#    information officielle de l'hôpital.
# 9. Si le contexte ne permet pas de répondre, dis-le dans
#    la langue demandée.

# CONTEXTE DOCUMENTAIRE :

# {contexte}

# QUESTION DU PATIENT :

# {question}

# RÉPONSE EN {langue.upper()} :
# """


# # ==========================================================
# # 9. GESTION DES ERREURS GEMINI
# # ==========================================================

# def _est_quota(erreur) -> bool:

#     texte = str(erreur).upper()

#     return any(
#         mot in texte
#         for mot in (
#             "429",
#             "RESOURCE_EXHAUSTED",
#             "QUOTA",
#         )
#     )


# def _est_surcharge(erreur) -> bool:

#     texte = str(erreur).upper()

#     return any(
#         mot in texte
#         for mot in (
#             "503",
#             "UNAVAILABLE",
#             "OVERLOADED",
#             "HIGH DEMAND",
#         )
#     )


# # ==========================================================
# # 10. RECHERCHE DOCUMENTAIRE
# # ==========================================================

# def _rechercher(question: str):
#     """Recherche les passages les plus pertinents."""

#     retriever, modeles = _moteur()

#     documents = retriever.invoke(question)

#     return documents, modeles


# # ==========================================================
# # 11. GÉNÉRATION CLASSIQUE
# # ==========================================================

# def ask_ai(
#     question: str,
#     langue: str = "français",
# ) -> str:
#     """Génère une réponse complète."""

#     question = str(question or "").strip()
#     langue = normaliser_langue(langue)

#     if not question:
#         return "Veuillez saisir une question."

#     documents, modeles = _rechercher(question)

#     if not documents:
#         return _message_indisponible(langue)

#     contexte = "\n\n".join(
#         document.page_content
#         for document in documents
#     )

#     prompt = _construire_prompt(
#         contexte,
#         question,
#         langue,
#     )

#     derniere_erreur = None

#     for modele in modeles:
#         try:
#             reponse = modele.invoke(prompt)
#             resultat = _texte(reponse).strip()

#             if resultat:
#                 return resultat

#         except Exception as erreur:
#             derniere_erreur = erreur

#             if _est_quota(erreur) or _est_surcharge(erreur):
#                 continue

#             continue

#     if derniere_erreur:
#         raise RuntimeError(
#             "Impossible de générer une réponse avec Gemini. "
#             "Vérifie la clé API, le modèle et ton quota."
#         ) from derniere_erreur

#     return _message_indisponible(langue)


# # ==========================================================
# # 12. GÉNÉRATION AVEC STREAMING
# # ==========================================================

# def ask_ai_stream(
#     question: str,
#     langue: str = "français",
# ):
#     """
#     Génère une réponse progressivement.

#     Exemple :
#     for morceau in ask_ai_stream(question, langue):
#         st.write(morceau)
#     """

#     question = str(question or "").strip()
#     langue = normaliser_langue(langue)

#     if not question:
#         yield "Veuillez saisir une question."
#         return

#     memoire = _cache_reponses()

#     # La langue fait partie de la clé du cache
#     cle = (
#         langue,
#         " ".join(question.lower().split()),
#     )

#     # Réponse déjà disponible
#     if cle in memoire:

#         for morceau in re.split(
#             r"(\s+)",
#             memoire[cle],
#         ):
#             if morceau:
#                 yield morceau

#         return

#     documents, modeles = _rechercher(question)

#     if not documents:
#         yield _message_indisponible(langue)
#         return

#     contexte = "\n\n".join(
#         document.page_content
#         for document in documents
#     )

#     prompt = _construire_prompt(
#         contexte,
#         question,
#         langue,
#     )

#     texte_complet = ""
#     derniere_erreur = None

#     # Essai des modèles disponibles
#     for modele in modeles:

#         reussi = False

#         for tentative in range(2):

#             try:

#                 for morceau in modele.stream(prompt):

#                     extrait = _texte(morceau)

#                     if extrait:
#                         texte_complet += extrait
#                         yield extrait

#                 reussi = True
#                 break

#             except Exception as erreur:

#                 derniere_erreur = erreur

#                 # Si des morceaux ont déjà été envoyés,
#                 # on ne peut plus recommencer sans dupliquer.
#                 if texte_complet:
#                     raise

#                 # Quota : passer directement au modèle suivant
#                 if _est_quota(erreur):
#                     break

#                 # Surcharge : une seule nouvelle tentative
#                 if _est_surcharge(erreur) and tentative == 0:
#                     time.sleep(2)
#                     continue

#                 break

#         if reussi:
#             break

#     # Tous les modèles ont échoué
#     if not texte_complet.strip():

#         if derniere_erreur:
#             raise RuntimeError(
#                 "Les modèles Gemini ne sont pas disponibles. "
#                 "Vérifie ta clé API, ton quota et les noms des modèles."
#             ) from derniere_erreur

#         yield _message_indisponible(langue)
#         return

#     # Enregistrer uniquement les réponses complètes
#     memoire[cle] = texte_complet.strip()
#Fin 
# nouveau
# """
# Moteur RAG de RadiologyBot AI  (version fiable, connectée à ChromaDB)
# LLM : Google Gemini  |  Base : ChromaDB (collection "radiologie")  |  UI : Streamlit

# Stratégie de connexion (automatique) :
#   1. Ouvre votre base existante  ./chroma_db  (créée par create_base.ipynb).
#   2. Lit la dimension des vecteurs stockés et choisit les embeddings compatibles
#      (bge-m3 via Ollama = 1024 dim, sinon embeddings Gemini).
#   3. Si aucun embedding compatible n'est disponible (ex. Streamlit Cloud sans Ollama),
#      reconstruit une base  ./chroma_db_gemini  depuis radiologie.txt avec Gemini.
#      Votre dossier chroma_db n'est JAMAIS modifié.

# L'API publique est inchangée : service_pret, prechauffer, ask_ai, ask_ai_stream,
# normaliser_langue.  Nouveau : diagnostic() pour afficher l'état dans l'interface.
# """

# # --- sqlite3 récent requis par ChromaDB (Streamlit Cloud / Linux anciens) ---
# import sys
# try:
#     __import__("pysqlite3")
#     sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")
# except Exception:
#     pass

# import os
# import re
# import time
# from pathlib import Path

# import streamlit as st
# from langchain_chroma import Chroma
# from langchain_core.documents import Document
# from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
# from langchain_text_splitters import RecursiveCharacterTextSplitter

# # ==========================================================
# # 1. CONFIGURATION
# # ==========================================================
# RACINE = Path(__file__).parent
# FICHE = RACINE / "radiologie.txt"

# LANGUES = {
#     "fr": "français", "français": "français", "francais": "français", "french": "français",
#     "en": "anglais", "anglais": "anglais", "english": "anglais",
#     "wo": "wolof", "wolof": "wolof",
# }

# MOTS_CLES_THEME = {
#     "waxtu": "horaires ouverture fermeture heures", "ubbeeku": "horaires ouverture ouvert heures",
#     "ubbi": "horaires ouverture ouvert heures", "kayit": "documents dossier ordonnance carte identité",
#     "indi": "apporter documents ordonnance", "ekografi": "échographie préparation examen",
#     "scanner": "scanner tomodensitométrie préparation examen", "irm": "irm préparation examen",
#     "radio": "radiographie rayon x examen", "examen": "examens prestations imagerie",
#     "laaj": "rendez-vous prise de rendez-vous", "randez": "rendez-vous prise de rendez-vous",
#     "wute": "rendez-vous prise de rendez-vous", "barab": "adresse localisation accès où se trouve",
#     "fan": "où localisation adresse accès", "foo": "où localisation adresse accès",
#     "ana": "où localisation adresse accès", "njëg": "tarif prix coût paiement",
#     "alël": "tarif prix coût paiement", "hours": "horaires ouverture heures",
#     "open": "horaires ouverture ouvert", "bring": "documents dossier ordonnance apporter",
#     "documents": "documents dossier ordonnance", "appointment": "rendez-vous prise de rendez-vous",
#     "ultrasound": "échographie préparation examen", "prepare": "préparation examen",
#     "preparation": "préparation examen", "results": "résultats compte rendu",
#     "where": "adresse localisation accès où se trouve", "cost": "tarif prix coût",
#     "price": "tarif prix coût",
# }


# # ==========================================================
# # 2. SECRETS & CHEMINS
# # ==========================================================
# def _secret(nom: str, defaut: str = "") -> str:
#     try:
#         valeur = st.secrets.get(nom)
#     except Exception:
#         valeur = None
#     return str(valeur or os.environ.get(nom, defaut))


# def _chemin(valeur: str) -> Path:
#     p = Path(valeur)
#     return p if p.is_absolute() else RACINE / p


# def _dossier_chroma() -> Path:
#     return _chemin(_secret("CHROMA_DIR", "chroma_db"))


# def _dossier_gemini() -> Path:
#     return _chemin(_secret("CHROMA_DIR_GEMINI", "chroma_db_gemini"))


# def _collection() -> str:
#     return _secret("CHROMA_COLLECTION", "radiologie")


# def _base_utilisateur_presente() -> bool:
#     return (_dossier_chroma() / "chroma.sqlite3").exists()


# def service_pret() -> bool:
#     """Clé API présente ET (base Chroma trouvée OU radiologie.txt disponible pour la reconstruire)."""
#     base_ok = _base_utilisateur_presente() or (FICHE.exists() and FICHE.stat().st_size > 0)
#     return bool(_secret("GOOGLE_API_KEY")) and base_ok


# def normaliser_langue(langue: str = "français") -> str:
#     return LANGUES.get(str(langue or "français").strip().lower(), "français")


# # ==========================================================
# # 3. EMBEDDINGS CANDIDATS
# # ==========================================================
# def _emb_ollama():
#     from langchain_ollama import OllamaEmbeddings
#     return OllamaEmbeddings(
#         model=_secret("MODELE_EMBEDDINGS_OLLAMA", "bge-m3"),
#         base_url=_secret("OLLAMA_BASE_URL", "http://localhost:11434"),
#     )


# def _emb_gemini():
#     return GoogleGenerativeAIEmbeddings(
#         model=_secret("MODELE_EMBEDDINGS", "gemini-embedding-001"),
#         google_api_key=_secret("GOOGLE_API_KEY"),
#     )


# def _dimension_base(base: Chroma):
#     """Dimension des vecteurs stockés dans la collection (None si introuvable)."""
#     try:
#         res = base._collection.get(limit=1, include=["embeddings"])
#         emb = res.get("embeddings")
#         if emb is None or len(emb) == 0:
#             return None
#         return len(emb[0])
#     except Exception:
#         return None


# # ==========================================================
# # 4. OUVERTURE / RECONSTRUCTION DE LA BASE
# # ==========================================================
# def _ouvrir_base_utilisateur(problemes: list):
#     """Ouvre ./chroma_db et trouve les embeddings dont la dimension correspond."""
#     if not _base_utilisateur_presente():
#         problemes.append(f"Dossier ChromaDB introuvable : {_dossier_chroma()}")
#         return None

#     try:
#         lecture = Chroma(collection_name=_collection(), persist_directory=str(_dossier_chroma()))
#         nb = lecture._collection.count()
#     except Exception as e:
#         problemes.append(f"Ouverture de ChromaDB impossible : {e}")
#         return None

#     if nb == 0:
#         problemes.append(f"La collection « {_collection()} » est vide ou introuvable.")
#         return None

#     dim = _dimension_base(lecture)
#     for nom, fabrique in (("bge-m3 (Ollama)", _emb_ollama), ("Gemini", _emb_gemini)):
#         try:
#             emb = fabrique()
#             if dim is None or len(emb.embed_query("test")) == dim:
#                 base = Chroma(collection_name=_collection(),
#                               persist_directory=str(_dossier_chroma()),
#                               embedding_function=emb)
#                 return base, f"chroma_db existante · embeddings {nom}", nb
#             problemes.append(f"Embeddings {nom} incompatibles avec la base ({dim} dimensions).")
#         except Exception as e:
#             problemes.append(f"Embeddings {nom} indisponibles : {str(e)[:120]}")
#     return None


# def _reconstruire_gemini(problemes: list):
#     """Construit chroma_db_gemini depuis radiologie.txt (dossier séparé)."""
#     if not (FICHE.exists() and FICHE.stat().st_size > 0):
#         raise FileNotFoundError(
#             "Aucune base utilisable : chroma_db incompatible/absente et radiologie.txt introuvable. "
#             "Placez radiologie.txt à côté du fichier, ou fournissez chroma_db."
#         )
#     emb = _emb_gemini()
#     dossier = _dossier_gemini()

#     # Réutilise la base Gemini déjà construite si elle existe et n'est pas vide
#     if (dossier / "chroma.sqlite3").exists():
#         try:
#             base = Chroma(collection_name=_collection(), persist_directory=str(dossier),
#                           embedding_function=emb)
#             nb = base._collection.count()
#             if nb > 0:
#                 return base, "base reconstruite · embeddings Gemini", nb
#         except Exception as e:
#             problemes.append(f"Base Gemini existante illisible, reconstruction : {e}")

#     texte = FICHE.read_text(encoding="utf-8").strip()
#     doc = Document(page_content=texte,
#                    metadata={"source": FICHE.name, "service": "Radiologie"})
#     passages = RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=50).split_documents([doc])
#     if not passages:
#         raise ValueError("Aucun passage exploitable dans radiologie.txt.")
#     base = Chroma.from_documents(passages, emb, collection_name=_collection(),
#                                  persist_directory=str(dossier))
#     return base, "base reconstruite · embeddings Gemini", base._collection.count()


# # ==========================================================
# # 5. MOTEUR (mis en cache)
# # ==========================================================
# @st.cache_resource(show_spinner=False)
# def _moteur():
#     cle = _secret("GOOGLE_API_KEY")
#     if not cle:
#         raise RuntimeError("La clé GOOGLE_API_KEY est absente (Secrets Streamlit ou variable d'environnement).")

#     problemes: list = []
#     ouverture = _ouvrir_base_utilisateur(problemes) or _reconstruire_gemini(problemes)
#     base, mode, nb = ouverture

#     retriever = base.as_retriever(search_kwargs={"k": 4})

#     principal = _secret("MODELE_LLM", "gemini-2.5-flash")
#     modeles = [ChatGoogleGenerativeAI(model=principal, google_api_key=cle,
#                                       temperature=0.1, max_retries=1)]
#     secours = _secret("MODELE_SECOURS")
#     if secours and secours != principal:
#         modeles.append(ChatGoogleGenerativeAI(model=secours, google_api_key=cle,
#                                               temperature=0.1, max_retries=1))

#     info = {"mode": mode, "passages": nb, "collection": _collection(), "avertissements": problemes}
#     return retriever, modeles, info


# def prechauffer():
#     """Prépare le moteur au démarrage et retourne le diagnostic."""
#     return _moteur()[2]


# def diagnostic() -> dict:
#     """État de la connexion (pour la barre latérale ou le débogage)."""
#     try:
#         return {"ok": True, **_moteur()[2]}
#     except Exception as e:
#         return {"ok": False, "erreur": str(e)}


# @st.cache_resource(show_spinner=False)
# def _cache_reponses():
#     return {}


# # ==========================================================
# # 6. OUTILS
# # ==========================================================
# def _texte(reponse) -> str:
#     contenu = getattr(reponse, "content", None)
#     if contenu is None:
#         valeur = getattr(reponse, "text", "")
#         if callable(valeur):
#             valeur = valeur()
#         return str(valeur or "")
#     if isinstance(contenu, str):
#         return contenu
#     if isinstance(contenu, list):
#         return "".join(str(b.get("text", "")) if isinstance(b, dict) else str(b) for b in contenu)
#     return str(contenu)


# def _message_indisponible(langue: str) -> str:
#     return {
#         "français": ("Je ne trouve pas cette information dans les documents du service de "
#                      "radiologie. Veuillez contacter l'accueil de l'hôpital."),
#         "anglais": ("I cannot find this information in the radiology department documents. "
#                     "Please contact the hospital reception."),
#         "wolof": ("Xibaar bii gisuma ko ci kayiti departema radiologie bi. "
#                   "Jëfandikool accueil bu lopitaal bi ngir am leeral."),
#     }[langue]


# def _construire_prompt(contexte: str, question: str, langue: str = "français") -> str:
#     langue = normaliser_langue(langue)
#     style = ("Utilise un wolof courant, naturel, clair et poli, compréhensible par tous les patients."
#              if langue == "wolof" else "Utilise des phrases simples, claires et compréhensibles.")
#     return f"""
# Tu es RadiologyBot AI, un assistant d'information
# du service de radiologie de l'hôpital régional de Thiès.

# MISSION :
# Répondre clairement aux questions des patients concernant le fonctionnement du service.

# LANGUE OBLIGATOIRE :
# La réponse doit être entièrement rédigée en {langue}.
# {style}

# RÈGLES IMPORTANTES :
# 1. Utilise uniquement les informations présentes dans le contexte.
# 2. N'invente jamais d'horaires, de tarifs ou de prestations.
# 3. Si une information est absente, indique-le clairement.
# 4. Ne donne jamais de diagnostic médical.
# 5. Ne prescris aucun médicament.
# 6. Pour une question médicale personnelle, oriente le patient vers un professionnel de santé.
# 7. {style}
# 8. Ne présente jamais une information inventée comme une information officielle de l'hôpital.
# 9. Si le contexte ne permet pas de répondre, dis-le dans la langue demandée.

# CONTEXTE DOCUMENTAIRE :

# {contexte}

# QUESTION DU PATIENT :

# {question}

# RÉPONSE EN {langue.upper()} :
# """


# def _est_quota(e) -> bool:
#     t = str(e).upper()
#     return any(m in t for m in ("429", "RESOURCE_EXHAUSTED", "QUOTA"))


# def _est_surcharge(e) -> bool:
#     t = str(e).upper()
#     return any(m in t for m in ("503", "UNAVAILABLE", "OVERLOADED", "HIGH DEMAND"))


# # ==========================================================
# # 7. RECHERCHE
# # ==========================================================
# def _requete_recherche(question: str, langue: str) -> str:
#     tokens = re.findall(r"[\w'’\-àâäçéèêëîïôöùûüÿñœ]+", question.lower())
#     ajouts = [MOTS_CLES_THEME[t] for t in tokens if t in MOTS_CLES_THEME]
#     if langue in ("wolof", "anglais"):
#         ajouts.append("service de radiologie examens préparation horaires documents")
#     return f"{question} — {' '.join(ajouts)}" if ajouts else question


# def _rechercher(question: str, langue: str = "français"):
#     retriever, modeles, _ = _moteur()
#     requete = _requete_recherche(question, langue)
#     documents = retriever.invoke(requete)
#     if not documents and requete != question:
#         documents = retriever.invoke(question)
#     uniques, vus = [], set()
#     for d in documents:
#         c = d.page_content.strip()
#         if c and c not in vus:
#             vus.add(c)
#             uniques.append(d)
#     return uniques, modeles


# def _preparer(question: str, langue: str):
#     documents, modeles = _rechercher(question, langue)
#     if not documents:
#         return None, modeles
#     contexte = "\n\n".join(d.page_content for d in documents)
#     return _construire_prompt(contexte, question, langue), modeles


# # ==========================================================
# # 8. GÉNÉRATION
# # ==========================================================
# def ask_ai(question: str, langue: str = "français") -> str:
#     question = str(question or "").strip()
#     langue = normaliser_langue(langue)
#     if not question:
#         return "Veuillez saisir une question."

#     prompt, modeles = _preparer(question, langue)
#     if prompt is None:
#         return _message_indisponible(langue)

#     derniere_erreur = None
#     for modele in modeles:
#         try:
#             resultat = _texte(modele.invoke(prompt)).strip()
#             if resultat:
#                 return resultat
#         except Exception as e:
#             derniere_erreur = e
#     if derniere_erreur:
#         raise RuntimeError("Impossible de générer une réponse avec Gemini. "
#                            "Vérifie la clé API, le modèle et ton quota.") from derniere_erreur
#     return _message_indisponible(langue)


# def ask_ai_stream(question: str, langue: str = "français"):
#     question = str(question or "").strip()
#     langue = normaliser_langue(langue)
#     if not question:
#         yield "Veuillez saisir une question."
#         return

#     memoire = _cache_reponses()
#     cle = (langue, " ".join(question.lower().split()))
#     if cle in memoire:
#         for morceau in re.split(r"(\s+)", memoire[cle]):
#             if morceau:
#                 yield morceau
#         return

#     prompt, modeles = _preparer(question, langue)
#     if prompt is None:
#         yield _message_indisponible(langue)
#         return

#     texte_complet, derniere_erreur = "", None
#     for modele in modeles:
#         reussi = False
#         for tentative in range(2):
#             try:
#                 for morceau in modele.stream(prompt):
#                     extrait = _texte(morceau)
#                     if extrait:
#                         texte_complet += extrait
#                         yield extrait
#                 reussi = True
#                 break
#             except Exception as e:
#                 derniere_erreur = e
#                 if texte_complet:
#                     raise
#                 if _est_quota(e):
#                     break
#                 if _est_surcharge(e) and tentative == 0:
#                     time.sleep(2)
#                     continue
#                 break
#         if reussi:
#             break

#     if not texte_complet.strip():
#         if derniere_erreur:
#             raise RuntimeError("Les modèles Gemini ne sont pas disponibles. "
#                                "Vérifie ta clé API, ton quota et les noms des modèles.") from derniere_erreur
#         yield _message_indisponible(langue)
#         return

#     memoire[cle] = texte_complet.strip()
# ============================================================
# HOSPITALAI — STREAMLIT + LANGGRAPH + IA MULTILINGUE (Version Pro)
# Hôpital Régional de Thiès | Orange Qwen3-14B + Gemini 3.8 Flash + BGE-M3 + Qdrant
# ============================================================
import os, sys, time, subprocess, requests
from getpass import getpass

print("📦 Installation des dépendances...")
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "streamlit", "langchain",
    "langchain-core", "langchain-ollama", "langchain-qdrant", "langgraph",
    "qdrant-client", "pypdf", "requests",
    "google-genai", "transformers", "accelerate"], check=True)
print("✅ Dépendances installées.")

NOM_APP = "HospitalAI"

# Modèle Ollama conservé comme solution de secours.
MODELE_CHAT = "gemma4:e4b"

# Nouveaux modèles multilingues.
MODELE_WOLOF = "Orange/Wolof-Qwen3-14B-v2610"
MODELE_GEMINI = "gemini-3.8-flash"

# Clé Gemini : la saisir dans la variable d'environnement GEMINI_API_KEY
# ou la fournir de façon masquée ci-dessous.
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
if not GEMINI_API_KEY:
    GEMINI_API_KEY = getpass("Clé API Gemini (saisie masquée) : ").strip()
if GEMINI_API_KEY:
    os.environ["GEMINI_API_KEY"] = GEMINI_API_KEY

MODELE_EMBED = "bge-m3"
QDRANT_COLLECTION = "radiologiehospital"
OLLAMA_BASE_URL = "http://127.0.0.1:11434"
os.environ["OLLAMA_BASE_URL"] = OLLAMA_BASE_URL

QDRANT_URL = os.environ.get("QDRANT_URL", "").strip()
QDRANT_API_KEY = os.environ.get("QDRANT_API_KEY", "").strip()
if not QDRANT_URL:
    QDRANT_URL = input("URL de ton cluster Qdrant : ").strip()
if not QDRANT_API_KEY:
    QDRANT_API_KEY = getpass("Clé API Qdrant (saisie masquée) : ").strip()
os.environ["QDRANT_URL"] = QDRANT_URL
os.environ["QDRANT_API_KEY"] = QDRANT_API_KEY

# ---------------- OLLAMA ----------------
print("\n🦙 Vérification d'Ollama...")
try:
    requests.get(OLLAMA_BASE_URL + "/api/tags", timeout=3)
    print("✅ Ollama est déjà démarré.")
except Exception:
    print("Démarrage d'Ollama...")
    try:
        subprocess.run(["bash", "-lc", "apt-get update -qq && apt-get install -y -qq zstd pciutils lshw && curl -fsSL https://ollama.com/install.sh | sh"], check=True)
    except Exception as e:
        print("Installation Ollama :", str(e))
    OLLAMA_PROCESS = subprocess.Popen(["ollama", "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    for _ in range(30):
        try:
            requests.get(OLLAMA_BASE_URL + "/api/tags", timeout=3)
            print("✅ Serveur Ollama démarré.")
            break
        except Exception:
            time.sleep(2)
    else:
        raise RuntimeError("Impossible de démarrer Ollama.")

def modeles_ollama():
    r = requests.get(OLLAMA_BASE_URL + "/api/tags", timeout=20)
    r.raise_for_status()
    return [m.get("name", "") for m in r.json().get("models", [])]

modeles = modeles_ollama()
for modele in [MODELE_CHAT, MODELE_EMBED]:
    if not any(n == modele or n.startswith(modele + ":") for n in modeles):
        print(f"⬇️ Téléchargement de {modele}...")
        subprocess.run(["ollama", "pull", modele], check=True)
print("✅ Modèles Ollama disponibles :", modeles_ollama())

print(subprocess.run("nvidia-smi -L || echo '⚠️ AUCUN GPU : active GPU T4 (Exécution > Modifier le type)'",
                     shell=True, capture_output=True, text=True).stdout)
print("🔥 Préchargement des modèles en mémoire (1 à 3 minutes la première fois)...")
try:
    requests.post(OLLAMA_BASE_URL + "/api/generate", timeout=900,
                  json={"model": MODELE_CHAT, "prompt": "OK", "stream": False,
                        "keep_alive": "60m", "options": {"num_predict": 5}})
    requests.post(OLLAMA_BASE_URL + "/api/embed", timeout=300,
                  json={"model": MODELE_EMBED, "input": "test", "keep_alive": "60m"})
    print("✅ Modèles chargés en mémoire.")
except Exception as e:
    print("⚠️ Préchargement :", e)

# ============================================================
# APPLICATION STREAMLIT
# ============================================================
APP_CODE = r'''
import os, re, json, uuid, html, textwrap
from datetime import datetime
import streamlit as st
import requests

st.set_page_config(page_title="HospitalAI | Hôpital Régional de Thiès", page_icon="🏥",
                   layout="wide", initial_sidebar_state="expanded")

NOM_HOPITAL = "Hôpital Régional de Thiès"
OLLAMA_URL = os.environ.get("OLLAMA_BASE_URL", "http://127.0.0.1:11434")

# Modèles disponibles : Wolof via Orange, français/anglais via Gemini.
MODELE_CHAT = "gemma4:e4b"  # secours conservé
MODELE_WOLOF = "Orange/Wolof-Qwen3-14B-v2610"
MODELE_GEMINI = "gemini-3.8-flash"
MODELE_EMBED = "bge-m3"
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()

COLLECTION = "radiologiehospital"
K = 4
QDRANT_URL = os.environ.get("QDRANT_URL", "")
QDRANT_API_KEY = os.environ.get("QDRANT_API_KEY", "")

# ============================================================
# ROBOT SVG (yeux qui clignotent + stéthoscope)
# ============================================================
ROBOT_SVG = """
<svg viewBox="0 0 240 300" xmlns="http://www.w3.org/2000/svg" class="robot-svg">
 <defs>
  <linearGradient id="gh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfe2f7"/></linearGradient>
  <linearGradient id="gb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dbe9f8"/></linearGradient>
  <linearGradient id="gv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e3a8a"/><stop offset="1" stop-color="#0b1f4d"/></linearGradient>
 </defs>
 <ellipse cx="120" cy="290" rx="70" ry="8" fill="#0b1f4d" opacity=".15"/>
 <g class="float">
  <line x1="120" y1="18" x2="120" y2="40" stroke="#1d4ed8" stroke-width="5" stroke-linecap="round"/>
  <circle cx="120" cy="14" r="8" fill="#22c55e" class="pulse"/>
  <!-- casque -->
  <rect x="34" y="78" width="16" height="44" rx="8" fill="#1d4ed8"/>
  <rect x="190" y="78" width="16" height="44" rx="8" fill="#1d4ed8"/>
  <path d="M42 80 Q120 -5 198 80" fill="none" stroke="#1d4ed8" stroke-width="6"/>
  <!-- tête -->
  <rect x="46" y="40" width="148" height="110" rx="48" fill="url(#gh)" stroke="#b6cdea" stroke-width="2"/>
  <rect x="62" y="58" width="116" height="74" rx="34" fill="url(#gv)"/>
  <!-- yeux -->
  <ellipse class="eye" cx="96" cy="92" rx="13" ry="15" fill="#38bdf8"/>
  <ellipse class="eye" cx="144" cy="92" rx="13" ry="15" fill="#38bdf8"/>
  <circle cx="100" cy="86" r="4" fill="#fff"/><circle cx="148" cy="86" r="4" fill="#fff"/>
  <path d="M104 116 Q120 128 136 116" fill="none" stroke="#38bdf8" stroke-width="4" stroke-linecap="round"/>
  <circle cx="72" cy="112" r="6" fill="#f9a8d4" opacity=".55"/><circle cx="168" cy="112" r="6" fill="#f9a8d4" opacity=".55"/>
  <!-- corps (blouse) -->
  <path d="M64 168 Q120 150 176 168 L186 270 Q120 285 54 270 Z" fill="url(#gb)" stroke="#b6cdea" stroke-width="2"/>
  <path d="M104 160 L120 200 L136 160" fill="#1d4ed8"/>
  <rect x="140" y="222" width="26" height="22" rx="4" fill="#fff" stroke="#b6cdea"/>
  <path d="M146 233 h14 M153 226 v14" stroke="#ef4444" stroke-width="3" stroke-linecap="round"/>
  <!-- stéthoscope -->
  <path d="M84 160 C70 210 92 240 112 232 C130 226 134 206 124 192" fill="none" stroke="#334155" stroke-width="5" stroke-linecap="round"/>
  <path d="M156 160 C170 200 150 228 130 224" fill="none" stroke="#334155" stroke-width="5" stroke-linecap="round"/>
  <circle cx="118" cy="236" r="13" fill="#94a3b8" stroke="#334155" stroke-width="4"/>
  <circle cx="118" cy="236" r="5" fill="#e2e8f0"/>
  <!-- bras -->
  <rect x="30" y="178" width="28" height="70" rx="14" fill="url(#gb)" stroke="#b6cdea" stroke-width="2"/>
  <g class="wave"><rect x="182" y="170" width="28" height="64" rx="14" fill="url(#gb)" stroke="#b6cdea" stroke-width="2"/>
  <circle cx="196" cy="168" r="13" fill="#e8f1fb" stroke="#b6cdea" stroke-width="2"/></g>
 </g>
</svg>
"""

MINI_SVG = """
<svg viewBox="0 0 60 60" xmlns="http://www.w3.org/2000/svg">
 <circle cx="30" cy="30" r="30" fill="#dbeafe"/>
 <rect x="10" y="12" width="40" height="34" rx="14" fill="#fff" stroke="#1d4ed8" stroke-width="2"/>
 <rect x="15" y="18" width="30" height="21" rx="9" fill="#0b1f4d"/>
 <ellipse class="eye" cx="24" cy="28" rx="3.5" ry="4.5" fill="#38bdf8"/>
 <ellipse class="eye" cx="36" cy="28" rx="3.5" ry="4.5" fill="#38bdf8"/>
 <path d="M26 34 Q30 37 34 34" stroke="#38bdf8" stroke-width="1.8" fill="none" stroke-linecap="round"/>
 <path d="M14 50 Q30 42 46 50" stroke="#475569" stroke-width="2.5" fill="none"/>
</svg>
"""

HEART_SVG = """
<svg viewBox="0 0 48 48" width="46" height="46" xmlns="http://www.w3.org/2000/svg">
 <path d="M24 42S6 31 6 18c0-6 4.5-10 10-10 4 0 6.500 2 8 4.500C25.500 10 28 8 32 8c5.500 0 10 4 10 10 0 13-18 24-18 24z" fill="#fff" stroke="#1d4ed8" stroke-width="3"/>
 <polyline points="9,24 18,24 21,17 26,31 29,24 39,24" fill="none" stroke="#1d4ed8" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] { display:none !important; }
header[data-testid="stHeader"] { background: transparent; }
.stApp { background: linear-gradient(160deg,#eaf2ff 0%,#f6faff 45%,#e6f0fb 100%); color:#0b1f4d; }
.block-container { padding-top: 1.2rem; padding-bottom: 5rem; max-width: 1180px; }
[data-testid="stSidebar"] { background: linear-gradient(180deg,#0b2a6b,#0a2058 60%,#071a45); }
[data-testid="stSidebar"] * { color:#fff !important; }
[data-testid="stSidebar"] .stButton>button { background:transparent; border:0; text-align:left; justify-content:flex-start;
   box-shadow:none; border-radius:10px; padding:.65rem .9rem; font-weight:600; }
[data-testid="stSidebar"] .stButton>button:hover { background:rgba(255,255,255,.14); }
[data-testid="stSidebar"] .stButton>button[kind="primary"] { background:#1d4ed8; }

.brand { display:flex; align-items:center; gap:12px; }
.brand b { font-size:26px; font-weight:800; letter-spacing:-.5px; }
.brand b span { color:#38bdf8; }
.brand small { display:block; font-size:12px; opacity:.85; font-weight:500; }

.hero { background: linear-gradient(120deg,#0b2a6b,#1d4ed8 60%,#0ea5e9); color:#fff; border-radius:22px;
   padding:22px 26px; display:flex; align-items:center; justify-content:space-between; gap:16px;
   box-shadow:0 14px 34px rgba(11,42,107,.25); margin-bottom:16px; flex-wrap:wrap; }
.hero .brand b { color:#fff; font-size:32px; } .hero .brand b span{color:#7dd3fc;}
.badge-on { background:#dcfce7; color:#166534; padding:7px 14px; border-radius:99px; font-weight:700; font-size:13px; }
.badge-off { background:#fee2e2; color:#991b1b; padding:7px 14px; border-radius:99px; font-weight:700; font-size:13px; }
.dot-on{display:inline-block;width:9px;height:9px;border-radius:50%;background:#22c55e;margin-right:6px;animation:pulse 1.6s infinite}

.chips { display:grid; grid-template-columns:repeat(5,1fr); gap:12px; margin-bottom:18px; }
.chip { background:#fff; border:1px solid #dbe7f5; border-radius:16px; padding:14px 8px; text-align:center;
   font-weight:600; font-size:13px; color:#0b2a6b; box-shadow:0 6px 16px rgba(11,42,107,.07); transition:.2s; }
.chip:hover { transform:translateY(-3px); box-shadow:0 12px 24px rgba(11,42,107,.14); }
.chip i { font-style:normal; display:block; font-size:26px; margin-bottom:4px; }

.stage { display:grid; grid-template-columns: 300px 1fr; gap:26px; align-items:center;
   background:rgba(255,255,255,.65); border:1px solid #d6e5f7; border-radius:24px; padding:22px;
   box-shadow:0 10px 30px rgba(11,42,107,.08); margin-bottom:14px; }
.robot-svg { width:100%; max-width:280px; margin:auto; display:block; }
.eye { animation: blink 4s infinite; transform-box: fill-box; transform-origin:center; }
.float { animation: float 3.5s ease-in-out infinite; }
.wave { animation: wave 2.2s ease-in-out infinite; transform-box: fill-box; transform-origin:50% 85%; }
.pulse { animation: pulse 1.4s infinite; }
@keyframes blink { 0%,90%,100%{transform:scaleY(1)} 94%{transform:scaleY(.08)} }
@keyframes float { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-8px)} }
@keyframes wave { 0%,100%{transform:rotate(0)} 50%{transform:rotate(-14deg)} }
@keyframes pulse { 0%,100%{opacity:1} 50%{opacity:.35} }

.bubble-bot { background:#e3efff; border:1px solid #c9ddf7; padding:16px 18px; border-radius:6px 20px 20px 20px;
   color:#0b2a6b; font-size:16px; line-height:1.5; margin-bottom:12px; animation:pop .5s ease; }
.ask { font-weight:700; color:#0b2a6b; margin:14px 0 8px; }
@keyframes pop { from{opacity:0;transform:translateY(8px) scale(.97)} to{opacity:1;transform:none} }

/* boutons d'action (cartes) */
.main .stButton>button { background:#fff; color:#0b2a6b; border:1px solid #c9ddf7; border-radius:14px; font-weight:600;
   padding:.8rem 1rem; width:100%; justify-content:flex-start; box-shadow:0 4px 12px rgba(11,42,107,.07); transition:.2s; }
.main .stButton>button:hover { border-color:#1d4ed8; color:#1d4ed8; transform:translateY(-2px); box-shadow:0 10px 20px rgba(29,78,216,.18); }
.main .stButton>button[kind="primary"] { background:linear-gradient(120deg,#1d4ed8,#0ea5e9); color:#fff; border:0; justify-content:center; }

.trust { display:grid; grid-template-columns:repeat(3,1fr); gap:10px; background:linear-gradient(120deg,#0b2a6b,#1d4ed8);
   color:#fff; border-radius:18px; padding:16px 20px; margin-top:16px; font-weight:600; }
.trust div { text-align:center; }

/* chat */
.chat-head { display:flex; align-items:center; gap:12px; background:#fff; border:1px solid #d6e5f7; border-radius:18px;
   padding:12px 16px; margin-bottom:12px; box-shadow:0 6px 18px rgba(11,42,107,.07); }
.av { width:44px; height:44px; flex:none; } .av svg{width:100%;height:100%}
.row { display:flex; gap:10px; margin:10px 0; align-items:flex-end; animation:pop .35s ease; }
.row.user { justify-content:flex-end; }
.msg { max-width:78%; padding:12px 16px; line-height:1.5; font-size:15px; box-shadow:0 2px 8px rgba(11,42,107,.08); word-wrap:break-word; }
.msg.bot { background:#fff; border:1px solid #dbe7f5; border-radius:18px 18px 18px 4px; color:#0b1f4d; }
.msg.user { background:#d7e9ff; border-radius:18px 18px 4px 18px; color:#0b1f4d; }
.msg time { display:block; font-size:10px; color:#6b7f99; text-align:right; margin-top:4px; }
.typing { display:inline-flex; gap:5px; padding:6px 2px; }
.typing span { width:9px; height:9px; border-radius:50%; background:#8aa4c8; animation:bounce 1.2s infinite; }
.typing span:nth-child(2){animation-delay:.18s} .typing span:nth-child(3){animation-delay:.36s}
@keyframes bounce { 0%,60%,100%{transform:translateY(0);opacity:.5} 30%{transform:translateY(-7px);opacity:1} }

.card { background:#fff; border:1px solid #dbe7f5; border-radius:16px; padding:18px; box-shadow:0 6px 16px rgba(11,42,107,.06); }
.footer { text-align:center; color:#64748b; font-size:12px; padding:22px 0 6px; }

/* barre mobile / hamburger : cachée sur ordinateur */
.st-key-topbar, .st-key-mobilenav { display:none; }

/* ----- TABLETTE ET TÉLÉPHONE ----- */
@media (max-width: 900px) {
  [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="stSidebarCollapseButton"] { display:none !important; }
  .st-key-topbar { display:block; background:linear-gradient(120deg,#0b2a6b,#1d4ed8); border-radius:16px; padding:8px 10px; margin-bottom:12px; }
  .st-key-topbar [data-testid="stHorizontalBlock"] { flex-direction:row !important; flex-wrap:nowrap !important; align-items:center; gap:8px; }
  .st-key-topbar [data-testid="stColumn"] { min-width:0 !important; }
  .st-key-topbar .stButton>button { background:rgba(255,255,255,.15) !important; color:#fff !important; border:0 !important;
     font-size:24px; width:48px; justify-content:center; padding:.2rem; box-shadow:none; }
  .st-key-topbar .brand { color:#fff; } .st-key-topbar .brand b{font-size:22px} .st-key-topbar .brand b span{color:#7dd3fc}
  .st-key-mobilenav { display:block; background:#0b2a6b; border-radius:16px; padding:8px; margin-bottom:12px; }
  .st-key-mobilenav .stButton>button { background:transparent; color:#fff; border:0; box-shadow:none; }
  .st-key-mobilenav .stButton>button:hover { background:rgba(255,255,255,.15); color:#fff; }
  .hero { display:none; }
  .chips { grid-template-columns:repeat(3,1fr); }
  .stage { grid-template-columns:1fr; text-align:center; padding:16px; }
  .robot-svg { max-width:190px; }
  .bubble-bot { text-align:left; }
  .msg { max-width:88%; }
  .block-container { padding-left:.8rem; padding-right:.8rem; }
}
@media (max-width: 560px) {
  .chips { grid-template-columns:repeat(2,1fr); }
  .trust { grid-template-columns:1fr; }
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

import streamlit.components.v1 as components
components.html("<script>try{const d=window.parent.document;d.documentElement.setAttribute('translate','no');d.documentElement.classList.add('notranslate');d.documentElement.lang='fr';if(!d.querySelector('meta[name=google]')){const m=d.createElement('meta');m.name='google';m.content='notranslate';d.head.appendChild(m);}}catch(e){}</script>", height=0)

def afficher_html(contenu):
    contenu = textwrap.dedent(contenu).strip()
    st.markdown(contenu, unsafe_allow_html=True)

def fmt(texte):
    t = html.escape(texte)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return t.replace("\n", "<br>")

# ============================================================
# SERVICES IA MULTILINGUES
# ============================================================

def verifier_ollama():
    """Vérifie Ollama et les modèles utilisés pour le secours et les embeddings."""
    try:
        r = requests.get(OLLAMA_URL + "/api/tags", timeout=5)
        r.raise_for_status()
        noms = [m.get("name", "") for m in r.json().get("models", [])]
        ok = lambda modele: any(n == modele or n.startswith(modele + ":") for n in noms)
        return True, ok(MODELE_CHAT), ok(MODELE_EMBED), noms
    except Exception as e:
        return False, False, False, str(e)


@st.cache_resource(show_spinner="Chargement du modèle Orange Wolof-Qwen3-14B...")
def charger_qwen_wolof():
    """
    Charge Orange Wolof-Qwen3-14B une seule fois dans le processus Streamlit.
    Le chargement est différé jusqu'à la première question en wolof.
    device_map='auto' répartit les poids entre GPU et RAM si nécessaire.
    """
    import torch
    from transformers import AutoTokenizer, AutoModelForCausalLM

    tokenizer = AutoTokenizer.from_pretrained(MODELE_WOLOF)
    modele = AutoModelForCausalLM.from_pretrained(
        MODELE_WOLOF,
        dtype=torch.float16,
        device_map="auto",
        low_cpu_mem_usage=True
    )
    modele.eval()
    return tokenizer, modele


def generer_avec_qwen(question, contexte, historique):
    """Génère une réponse en wolof avec le modèle Orange."""
    tokenizer, modele = charger_qwen_wolof()

    systeme = f"""
Yaay HospitalAI, ab assistant numérique bu Hôpital Régional de Thiès.
Tontu ci wolof bu leer te yomb. Bul joxe diagnostic, médicament walla terapi.
Ci mbirum hôpital, jëfandikoo rekk xibaar yi nekk ci dokument yi ci suuf.
Bu xibaar bi amul ci dokument yi, wax ko ci leer. Bul sos dara.
Bul wone chain-of-thought walla xalaat yu biir.
Dokument yi (source documentaire) :
{contexte if contexte else "Amul benn dokument bu jëm ci laaj bi."}
"""

    messages = [{"role": "system", "content": systeme}]
    # Conserver les derniers échanges pour le contexte conversationnel.
    for element in historique[-6:]:
        role = "assistant" if element.get("role") == "assistant" else "user"
        messages.append({"role": role, "content": element.get("content", "")})
    messages.append({"role": "user", "content": question})

    inputs = tokenizer.apply_chat_template(
        messages,
        tokenize=True,
        add_generation_prompt=True,
        return_tensors="pt"
    ).to(modele.device)

    with __import__("torch").inference_mode():
        sorties = modele.generate(
            inputs,
            max_new_tokens=512,
            do_sample=True,
            temperature=0.4,
            top_p=0.9,
            pad_token_id=tokenizer.eos_token_id
        )

    texte = tokenizer.decode(
        sorties[0][inputs.shape[-1]:],
        skip_special_tokens=True
    )
    # Ne jamais afficher les éventuels blocs de raisonnement internes.
    texte = re.sub(r"<think>.*?</think>", "", texte, flags=re.DOTALL).strip()
    return texte or "Maangi laajaat ndimbal. Mën nga waxaat laaj bi ci yeneen anam?"


def generer_avec_gemini(question, contexte, historique, langue):
    """Génère une réponse française ou anglaise avec Gemini 3.8 Flash."""
    # Gemini est le moteur principal pour le français et l'anglais.
    # Si la clé est absente, Gemma peut dépanner, à condition d'être installé.
    if not GEMINI_API_KEY:
        if S.get("GEMMA_LLM") is not None:
            prompt_secours = (
                "Réponds dans la langue suivante : " + langue + ".\n"
                + "Contexte documentaire :\n" + contexte + "\n"
                + "Question : " + question
            )
            resultat_secours = S["GEMMA_LLM"].invoke(prompt_secours)
            return getattr(resultat_secours, "content", str(resultat_secours))
        raise RuntimeError("GEMINI_API_KEY est absente. Ajoute ta clé API Gemini.")

    from google import genai
    from google.genai import types

    client = genai.Client(api_key=GEMINI_API_KEY)

    langue_instruction = (
        "Réponds exclusivement en français."
        if langue == "Français"
        else "Answer exclusively in English."
    )

    systeme = f"""
Tu es HospitalAI, assistant numérique d'information de {NOM_HOPITAL}.
{langue_instruction}

RÈGLES DE SÉCURITÉ :
- Pour les informations propres à l'hôpital, utilise uniquement les extraits documentaires fournis.
- Ne fabrique jamais d'horaires, de tarifs, de coordonnées ou de procédures.
- Si les documents ne contiennent pas la réponse, dis-le clairement.
- Ne pose jamais de diagnostic médical.
- Ne prescris aucun médicament et ne recommande aucun traitement.
- Rappelle que tu ne remplaces pas un professionnel de santé.
- En cas de symptômes graves ou d'urgence, recommande de contacter immédiatement les services d'urgence ou de se rendre à l'hôpital.
- Sois clair, professionnel, concis et bienveillant.
- Ne révèle pas de raisonnement interne.

EXTRAITS DOCUMENTAIRES :
{contexte if contexte else "Aucun document pertinent n'a été retrouvé."}
"""

    historique_texte = "\n".join(
        f"{'Patient' if e.get('role') == 'user' else 'HospitalAI'} : {e.get('content', '')}"
        for e in historique[-6:]
    )

    prompt = f"""
HISTORIQUE RÉCENT :
{historique_texte if historique_texte else "Début de la conversation."}

QUESTION DU PATIENT :
{question}
"""

    try:
        resultat = client.models.generate_content(
            model=MODELE_GEMINI,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=systeme
            )
        )
        return (resultat.text or "").strip() or "Je n'ai pas pu générer de réponse."
    except Exception:
        if S.get("GEMMA_LLM") is not None:
            prompt_secours = systeme + "\n\n" + prompt
            resultat_secours = S["GEMMA_LLM"].invoke(prompt_secours)
            return getattr(resultat_secours, "content", str(resultat_secours))
        raise


@st.cache_resource(show_spinner="Connexion aux services HospitalAI...")
def initialiser_services():
    """Initialise Ollama, BGE-M3, Qdrant et le graphe LangGraph."""
    S = {
        "AGENT": None,
        "VECTORSTORE": None,
        "GEMMA_LLM": None,
        "OLLAMA_OK": False,
        "GEMMA_OK": False,
        "BGE_OK": False,
        "GEMINI_OK": bool(GEMINI_API_KEY),
        "QWEN_OK": False,  # chargé à la demande lors du premier échange en wolof
        "QDRANT_OK": False,
        "AGENT_OK": False,
        "POINTS": 0,
        "OLLAMA_ERREUR": None,
        "QDRANT_ERREUR": None,
        "AGENT_ERREUR": None
    }

    # 1. Vérifier Ollama, utilisé pour BGE-M3 et comme modèle de secours.
    try:
        o, g, b, modeles = verifier_ollama()
        S.update(OLLAMA_OK=o, GEMMA_OK=g, BGE_OK=b)
        if not o:
            raise RuntimeError("Serveur Ollama indisponible.")
        if g:
            from langchain_ollama import ChatOllama
            S["GEMMA_LLM"] = ChatOllama(
                model=MODELE_CHAT,
                base_url=OLLAMA_URL,
                temperature=0
            )
        if not b:
            raise RuntimeError(f"Modèle d'embeddings {MODELE_EMBED} absent. Modèles : {modeles}")
    except Exception as e:
        S["OLLAMA_ERREUR"] = str(e)

    # 2. Connexion à Qdrant et chargement de la collection existante.
    try:
        from qdrant_client import QdrantClient
        from langchain_ollama import OllamaEmbeddings
        from langchain_qdrant import QdrantVectorStore

        if not QDRANT_URL or not QDRANT_API_KEY:
            raise RuntimeError("URL ou clé API Qdrant manquante.")

        client = QdrantClient(
            url=QDRANT_URL,
            api_key=QDRANT_API_KEY,
            timeout=30,
            check_compatibility=False
        )
        collections = [c.name for c in client.get_collections().collections]
        if COLLECTION not in collections:
            raise RuntimeError(
                f"La collection {COLLECTION} n'existe pas. Collections : {collections}"
            )

        S["POINTS"] = client.get_collection(COLLECTION).points_count or 0
        embeddings = OllamaEmbeddings(model=MODELE_EMBED, base_url=OLLAMA_URL)
        S["VECTORSTORE"] = QdrantVectorStore.from_existing_collection(
            embedding=embeddings,
            collection_name=COLLECTION,
            url=QDRANT_URL,
            api_key=QDRANT_API_KEY
        )
        S["QDRANT_OK"] = True
    except Exception as e:
        S["QDRANT_ERREUR"] = str(e)

    # 3. Construire un graphe LangGraph :
    #    récupération documentaire -> génération dans la langue sélectionnée.
    try:
        if not S["QDRANT_OK"]:
            raise RuntimeError("Qdrant n'est pas disponible.")

        from typing import TypedDict
        from langgraph.graph import StateGraph, START, END

        class EtatHospitalAI(TypedDict):
            question: str
            langue: str
            historique: list
            contexte: str
            reponse: str

        def recuperer_documents(etat):
            docs = S["VECTORSTORE"].similarity_search(etat["question"], k=K)
            contexte = "\n\n".join(
                f"DOCUMENT {i}\n{doc.page_content}"
                for i, doc in enumerate(docs, 1)
            )
            return {"contexte": contexte}

        def generer_reponse(etat):
            langue = etat["langue"]
            if langue == "Wolof":
                reponse = generer_avec_qwen(
                    etat["question"], etat["contexte"], etat["historique"]
                )
                S["QWEN_OK"] = True
            else:
                reponse = generer_avec_gemini(
                    etat["question"], etat["contexte"],
                    etat["historique"], langue
                )
            return {"reponse": reponse}

        graphe = StateGraph(EtatHospitalAI)
        graphe.add_node("recuperer_documents", recuperer_documents)
        graphe.add_node("generer_reponse", generer_reponse)
        graphe.add_edge(START, "recuperer_documents")
        graphe.add_edge("recuperer_documents", "generer_reponse")
        graphe.add_edge("generer_reponse", END)
        S["AGENT"] = graphe.compile()
        S["AGENT_OK"] = True

    except Exception as e:
        S["AGENT_ERREUR"] = repr(e)

    return S


def enregistrer_demande(nom, telephone, motif):
    d = {"date": datetime.now().isoformat(), "nom": nom, "telephone": telephone, "motif": motif}
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "demandes_rappel.jsonl")
    with open(chemin, "a", encoding="utf-8") as f:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")

S = initialiser_services()
# Le service est en ligne si Qdrant, BGE-M3 et le graphe sont disponibles,
# et si Gemini est configuré ou si Gemma peut servir de secours.
EN_LIGNE = S["BGE_OK"] and S["QDRANT_OK"] and S["AGENT_OK"]
if not EN_LIGNE:
    st.cache_resource.clear()

# ============================================================
# ÉTAT ET NAVIGATION
# ============================================================
PAGES = [("Accueil","🏠"),("Assistant IA","🤖"),("Mes rendez-vous","📅"),("Services","🩻"),
         ("FAQ","❓"),("Diagnostic","🔧"),("À propos","ℹ️"),("Contact","✉️")]

for cle, val in [("page","Accueil"),("historique",[]),("thread_id",str(uuid.uuid4())),("menu_open",False),("pending",None)]:
    if cle not in st.session_state: st.session_state[cle] = val

def aller(page):
    st.session_state.page = page
    st.session_state.menu_open = False

with st.sidebar:
    afficher_html(f'<div class="brand" style="padding:8px 4px 14px">{HEART_SVG}<div><b>Hospital<span>AI</span></b><small>{NOM_HOPITAL}</small></div></div>')
    for nom, ic in PAGES:
        st.button(f"{ic}  {nom}", key=f"menu_{nom}", use_container_width=True,
                  type="primary" if st.session_state.page == nom else "secondary", on_click=aller, args=(nom,))
    st.divider()
    (st.success if EN_LIGNE else st.error)("Moteur IA disponible" if EN_LIGNE else "Moteur IA indisponible")
    st.caption("Ensemble pour une meilleure santé")

# Barre mobile avec les 3 traits ☰
def barre_mobile():
    with st.container(key="topbar"):
        c1, c2 = st.columns([1, 5])
        with c1:
            if st.button("☰", key="burger"):
                st.session_state.menu_open = not st.session_state.menu_open
                st.rerun()
        with c2:
            afficher_html(f'<div class="brand">{HEART_SVG}<div><b>Hospital<span>AI</span></b></div></div>')
    if st.session_state.menu_open:
        with st.container(key="mobilenav"):
            for nom, ic in PAGES:
                st.button(f"{ic}  {nom}", key=f"mob_{nom}", use_container_width=True, on_click=aller, args=(nom,))

def entete():
    barre_mobile()
    statut = ('<span class="badge-on"><span class="dot-on"></span>En ligne</span>' if EN_LIGNE
              else '<span class="badge-off">● Indisponible</span>')
    afficher_html(f"""
    <div class="hero">
      <div class="brand">{HEART_SVG}<div><b>Hospital<span>AI</span></b><small>Votre assistant intelligent à l'hôpital · {NOM_HOPITAL}</small></div></div>
      <div>{statut}</div>
    </div>""")

def poser(question):
    st.session_state.pending = question
    aller("Assistant IA")

# ============================================================
# ACCUEIL
# ============================================================
def page_accueil():
    entete()
    afficher_html("""
    <div class="chips">
      <div class="chip"><i>🕐</i>Informations<br>24h/24 – 7j/7</div>
      <div class="chip"><i>📅</i>Prise de<br>rendez-vous</div>
      <div class="chip"><i>📍</i>Orientation<br>des services</div>
      <div class="chip"><i>📄</i>Réponses<br>instantanées</div>
      <div class="chip"><i>🌍</i>Assistant<br>multilingue</div>
    </div>""")
    afficher_html(f"""
    <div class="stage">
      <div>{ROBOT_SVG}</div>
      <div>
        <div class="bubble-bot">Bonjour ! 👋<br>Je suis HospitalAI, votre assistant intelligent de l'{NOM_HOPITAL}.<br>
        Je suis là pour vous informer, vous orienter et répondre à vos questions sur nos services.</div>
        <div class="ask">Que souhaitez-vous faire aujourd'hui ?</div>
      </div>
    </div>""")
    actions = [("🏢  Informations sur l'hôpital", "Présente-moi l'hôpital et ses informations générales."),
               ("🕐  Horaires et contacts", "Quels sont les horaires et les contacts de l'hôpital ?"),
               ("📅  Prendre un rendez-vous", None),
               ("🩻  Services disponibles", "Quels sont les services disponibles dans l'hôpital ?"),
               ("❓  Questions fréquentes", "Quelles sont les questions fréquentes des patients ?"),
               ("💬  Autre question", "Bonjour, j'ai une autre question.")]
    c1, c2 = st.columns(2)
    for i, (lib, q) in enumerate(actions):
        with (c1 if i % 2 == 0 else c2):
            if q is None:
                st.button(lib, key=f"act{i}", on_click=aller, args=("Mes rendez-vous",))
            else:
                st.button(lib, key=f"act{i}", on_click=poser, args=(q,))
    st.button("🤖  Ouvrir l'assistant IA", key="open_chat", type="primary", use_container_width=True, on_click=aller, args=("Assistant IA",))
    afficher_html("""
    <div class="trust"><div>🛡️ Accès facile et sécurisé</div><div>⚡ Réponses rapides et fiables</div><div>🤝 Un service pour tous</div></div>""")

# ============================================================
# ASSISTANT IA (style WhatsApp)
# ============================================================
def extraire_reponse(resultat):
    for m in reversed(resultat.get("messages", [])):
        if getattr(m, "type", "") == "ai":
            c = getattr(m, "content", "")
            if isinstance(c, str) and c.strip(): return c
            if isinstance(c, list):
                txt = [e.get("text", "") for e in c if isinstance(e, dict) and e.get("type") == "text"]
                if txt: return "\n".join(txt)
    return "Je n'ai pas réussi à produire une réponse."

def bulle(role, contenu, heure=""):
    h = f"<time>{heure}</time>" if heure else ""
    if role == "user":
        return f'<div class="row user"><div class="msg user">{fmt(contenu)}{h}</div></div>'
    return f'<div class="row"><div class="av">{MINI_SVG}</div><div class="msg bot">{fmt(contenu)}{h}</div></div>'

DOTS = f'<div class="row"><div class="av">{MINI_SVG}</div><div class="msg bot"><div class="typing"><span></span><span></span><span></span></div></div></div>'

def page_assistant():
    barre_mobile()
    statut = "● En ligne" if EN_LIGNE else "● Indisponible"
    afficher_html(f"""
    <div class="chat-head"><div class="av">{MINI_SVG}</div>
      <div><b style="font-size:17px">HospitalAI</b><br><small style="color:{'#16a34a' if EN_LIGNE else '#dc2626'};font-weight:600">{statut}</small></div></div>""")
    if not EN_LIGNE:
        st.error("L'agent IA n'est pas disponible. Consultez la page Diagnostic.")
        return

    if not st.session_state.historique:
        afficher_html(bulle("bot", "Bonjour ! 👋\nJe suis HospitalAI, votre assistant de l'" + NOM_HOPITAL + ".\nComment puis-je vous aider ?"))
    for el in st.session_state.historique:
        afficher_html(bulle(el["role"], el["content"], el.get("heure", "")))

    if st.session_state.get("a_repondre"):
        afficher_html(DOTS)                                # les 3 points

    # Sélection de la langue : wolof -> Orange Qwen3-14B ;
    # français et anglais -> Gemini 3.8 Flash.
    langues = ["Français", "Wolof", "English"]
    if "langue_chat" not in st.session_state:
        st.session_state.langue_chat = "Français"

    st.selectbox(
        "🌍 Langue de conversation",
        langues,
        key="langue_chat",
        help="Wolof : Orange Qwen3-14B | Français/English : Gemini 3.8 Flash"
    )
    modele_affiche = (
        MODELE_WOLOF if st.session_state.langue_chat == "Wolof"
        else MODELE_GEMINI
    )
    st.caption(f"Modèle actif : **{modele_affiche}**")

    question = st.chat_input("Posez votre question ici...")
    if not question and st.session_state.pending:
        question, st.session_state.pending = st.session_state.pending, None

    if question and question.strip():
        st.session_state.historique.append({"role": "user", "content": question, "heure": datetime.now().strftime("%H:%M")})
        st.session_state.a_repondre = question
        st.rerun()

    if st.session_state.get("a_repondre"):
        q = st.session_state.a_repondre
        try:
            # Le graphe LangGraph récupère les documents Qdrant,
            # puis choisit le modèle selon la langue sélectionnée.
            historique_precedent = st.session_state.historique[:-1]
            res = S["AGENT"].invoke({
                "question": q,
                "langue": st.session_state.langue_chat,
                "historique": historique_precedent,
                "contexte": "",
                "reponse": ""
            })
            reponse = res.get("reponse", "Je n'ai pas réussi à produire une réponse.")
        except Exception as e:
            reponse = "Désolé, une erreur est survenue pendant la génération de la réponse."
            st.session_state.erreur_chat = repr(e)
        st.session_state.historique.append({"role": "assistant", "content": reponse, "heure": datetime.now().strftime("%H:%M")})
        st.session_state.a_repondre = None
        st.rerun()

    if st.session_state.historique:
        if st.button("🗑️ Effacer la conversation"):
            st.session_state.historique = []
            st.session_state.thread_id = str(uuid.uuid4())
            st.rerun()

# ============================================================
# AUTRES PAGES
# ============================================================
def page_rendezvous():
    entete()
    st.subheader("📅 Demande de rappel / rendez-vous")
    st.info("Ce formulaire enregistre une demande localement. Il ne confirme pas un rendez-vous et n'envoie pas automatiquement une notification au personnel.")
    with st.form("form_rdv"):
        nom = st.text_input("Nom et prénom")
        tel = st.text_input("Téléphone")
        motif = st.text_area("Motif de la demande")
        ok = st.form_submit_button("Enregistrer ma demande", use_container_width=True)
    if ok:
        if not nom.strip() or not tel.strip() or not motif.strip():
            st.warning("Veuillez renseigner tous les champs.")
        else:
            enregistrer_demande(nom, tel, motif)
            st.success("Votre demande a été enregistrée localement. Elle devra être consultée par le personnel.")

def page_services():
    entete()
    st.subheader("🩻 Services hospitaliers")
    st.write("Retrouvez les services décrits dans la documentation de l'établissement.")
    st.button("Interroger l'assistant sur les services", on_click=poser, args=("Quels sont les services disponibles dans l'hôpital ?",))

def page_faq():
    entete()
    st.subheader("❓ Questions fréquentes")
    for q in ["Quels sont les services de l'hôpital ?", "Comment préparer une demande de rendez-vous ?",
              "Comment contacter l'hôpital ?", "Quels documents dois-je apporter lors d'une consultation ?"]:
        with st.expander(q):
            st.write("Pour une réponse adaptée aux informations disponibles, utilisez l'assistant HospitalAI.")
            st.button("Demander à l'assistant", key="faq_" + q, on_click=poser, args=(q,))

def page_diagnostic():
    entete()
    st.subheader("🔧 Diagnostic technique")
    def ligne(nom, ok, detail=""):
        (st.success if ok else st.error)(f"{'✅' if ok else '❌'} {nom} — {'opérationnel' if ok else 'indisponible'}")
        if detail: st.caption(str(detail))
    ligne("Serveur Ollama", S["OLLAMA_OK"], S["OLLAMA_ERREUR"])
    ligne("Modèle Gemini 3.8 Flash", S["GEMINI_OK"], MODELE_GEMINI)
    ligne("Modèle Orange Qwen3-14B", S["QWEN_OK"], MODELE_WOLOF + " (chargé à la première question en wolof)")
    ligne("Modèle Gemma (secours)", S["GEMMA_OK"], MODELE_CHAT)
    ligne("Modèle BGE-M3", S["BGE_OK"], MODELE_EMBED)
    ligne("Connexion Qdrant", S["QDRANT_OK"], S["QDRANT_ERREUR"])
    ligne("Graphe LangGraph", S["AGENT_OK"], S["AGENT_ERREUR"])
    st.divider()
    st.write("Collection :", COLLECTION)
    st.write("Nombre de vecteurs :", S["POINTS"])
    st.write("Modèle d'embedding :", MODELE_EMBED)
    q = st.text_input("Question de test", value="Quels services sont disponibles dans l'hôpital ?")
    if st.button("Tester Qdrant", use_container_width=True):
        if not S["QDRANT_OK"]:
            st.error("Qdrant n'est pas connecté.")
        else:
            try:
                docs = S["VECTORSTORE"].similarity_search(q, k=K)
                st.success(f"{len(docs)} document(s) retrouvé(s).")
                for i, d in enumerate(docs, 1):
                    with st.expander(f"Document {i}"):
                        st.write(d.page_content[:2500]); st.json(d.metadata)
            except Exception as e:
                st.error("Échec de la recherche vectorielle."); st.code(repr(e))
    if st.button("🔄 Réinitialiser les services"):
        st.cache_resource.clear(); st.rerun()

def page_apropos():
    entete()
    st.subheader("ℹ️ À propos de HospitalAI")
    st.write("HospitalAI est un prototype d'assistant numérique destiné à faciliter l'accès aux informations hospitalières.")
    st.markdown("- **Streamlit** : interface utilisateur\n- **Orange Wolof-Qwen3-14B** : réponses en wolof\n- **Gemini 3.8 Flash** : réponses en français et en anglais\n- **Gemma 4** : modèle de secours\n- **BGE-M3** : embeddings multilingues\n- **Qdrant** : base vectorielle\n- **LangGraph** : orchestration RAG")
    st.warning("Prototype d'information : pas de diagnostic médical, ne remplace pas l'avis d'un professionnel de santé.")

def page_contact():
    entete()
    st.subheader("✉️ Contact")
    st.write(NOM_HOPITAL)
    st.info("Les coordonnées officielles doivent être renseignées et vérifiées par l'établissement avant la mise en production.")

PAGES_FONCTIONS = {"Accueil": page_accueil, "Assistant IA": page_assistant, "Mes rendez-vous": page_rendezvous,
                   "Services": page_services, "FAQ": page_faq, "Diagnostic": page_diagnostic,
                   "À propos": page_apropos, "Contact": page_contact}
PAGES_FONCTIONS.get(st.session_state.page, page_accueil)()

afficher_html("""<div class="footer">HospitalAI — Prototype d'assistance numérique hospitalière<br>
Les réponses générées doivent être vérifiées par le personnel compétent.</div>""")
'''

with open("app_streamlit.py", "w", encoding="utf-8") as f:
    f.write(APP_CODE)

print("\n🔍 Vérification de la syntaxe Python...")
subprocess.run([sys.executable, "-m", "py_compile", "app_streamlit.py"], check=True)
print("✅ Syntaxe Python correcte.")

print("\n🚀 Lancement de HospitalAI...")
subprocess.run(["bash", "-lc", "pkill -f 'streamlit run app_streamlit.py' || true"],
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(2)

LOG_FILE = open("hospitalai_streamlit.log", "w")
STREAMLIT_PROCESS = subprocess.Popen(
    [sys.executable, "-m", "streamlit", "run", "app_streamlit.py",
     "--server.port=8501", "--server.address=0.0.0.0", "--server.headless=true",
     "--server.enableCORS=false", "--server.enableXsrfProtection=false",
     "--server.enableWebsocketCompression=false", "--browser.gatherUsageStats=false"],
    stdout=LOG_FILE, stderr=subprocess.STDOUT)
time.sleep(10)

print("\n" + "=" * 55)
print("🏥 HOSPITALAI — HÔPITAL RÉGIONAL DE THIÈS")
print("=" * 55)
print("Modèle wolof :", MODELE_WOLOF)
print("Modèle français/anglais :", MODELE_GEMINI)
print("Modèle de secours :", MODELE_CHAT)
print("Modèle embeddings :", MODELE_EMBED)
print("Collection Qdrant :", QDRANT_COLLECTION)
try:
    requests.get(OLLAMA_BASE_URL + "/api/tags", timeout=10).raise_for_status()
    print("Serveur Ollama : ✅ CONNECTÉ")
except Exception as e:
    print("Serveur Ollama : ❌", str(e))
try:
    r = requests.get("http://127.0.0.1:8501/_stcore/health", timeout=10)
    print("Streamlit :", "✅ OPÉRATIONNEL" if r.status_code == 200 else f"⚠️ Code {r.status_code}")
except Exception as e:
    print("Streamlit : ❌", str(e)); print("Consulte hospitalai_streamlit.log")

import re
print("\n🌐 Création du lien public...")
if not os.path.exists("cloudflared"):
    subprocess.run("wget -q https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64 -O cloudflared && chmod +x cloudflared",
                   shell=True, check=True)
subprocess.run("pkill -f cloudflared || true", shell=True)
subprocess.Popen(["./cloudflared", "tunnel", "--url", "http://127.0.0.1:8501"],
                 stdout=open("tunnel.log", "w"), stderr=subprocess.STDOUT, start_new_session=True)
LIEN = None
for _ in range(40):
    time.sleep(2)
    m = re.search(r"https://[-a-z0-9]+\.trycloudflare\.com", open("tunnel.log").read())
    if m:
        LIEN = m.group(0)
        break
print("\n" + "=" * 55)
if LIEN:
    print("✅ HOSPITALAI EST PRÊT. OUVREZ CE LIEN (PC ou téléphone) :")
    print("👉", LIEN)
else:
    print("❌ Lien non créé. Consultez tunnel.log")
print("=" * 55)

