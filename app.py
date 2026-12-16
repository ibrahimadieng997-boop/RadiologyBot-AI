
# import streamlit as st
# from datetime import datetime

# # =====================================================
# # 1. CONNEXION AU MOTEUR RAG
# # =====================================================
# try:
#     from chatbot import ask_ai_stream, service_pret
#     ERREUR_IMPORT = None

# except Exception as erreur:
#     ask_ai_stream = None
#     ERREUR_IMPORT = erreur

#     def service_pret():
#         return False


# # =====================================================
# # 2. CONFIGURATION DE LA PAGE
# # =====================================================
# st.set_page_config(
#     page_title="RadiologyBot AI",
#     page_icon="🤖",
#     layout="wide",
#     initial_sidebar_state="collapsed"
# )


# # =====================================================
# # 3. LANGUES DISPONIBLES
# # =====================================================
# LANGUES = {
#     "Français": "français",
#     "English": "anglais",
#     "Wolof": "wolof"
# }


# # =====================================================
# # 4. TEXTES DE L'INTERFACE
# # =====================================================
# TEXTES = {

#     "Français": {
#         "welcome": "Bonjour ! Je suis RadiologyBot AI.",
#         "intro": "Je vous accompagne pour trouver les informations pratiques du service de radiologie.",
#         "placeholder": "Écrivez votre question à RadiologyBot AI...",
#         "chat": "Conversation avec RadiologyBot AI",
#         "empty": "Votre conversation commencera ici. Posez une question ou choisissez une suggestion.",
#         "suggestions": "✨ Questions fréquentes",
#         "clear": "Effacer la conversation",
#         "download": "Télécharger la conversation",
#         "disclaimer": "Informations générales uniquement. Ce chatbot ne remplace pas un professionnel de santé et ne réalise aucun diagnostic.",
#         "thinking": "Recherche dans les documents du service...",
#         "offline": "Le service est momentanément indisponible. Veuillez réessayer plus tard ou contacter l'accueil.",
#         "no_answer": "Je n'ai pas pu produire une réponse. Veuillez reformuler votre question.",
#         "online": "Assistant disponible",
#         "offline_short": "Assistant indisponible",

#         "quick": [
#             "Quels sont les horaires du service ?",
#             "Quels documents dois-je apporter ?",
#             "Où se trouve le service ?",
#             "Quels examens sont disponibles ?"
#         ]
#     },

#     "English": {
#         "welcome": "Hello! I am RadiologyBot AI.",
#         "intro": "I can help you find practical information about the radiology department.",
#         "placeholder": "Type your question to RadiologyBot AI...",
#         "chat": "Conversation with RadiologyBot AI",
#         "empty": "Your conversation will appear here. Ask a question or choose a suggestion.",
#         "suggestions": "✨ Frequently asked questions",
#         "clear": "Clear conversation",
#         "download": "Download conversation",
#         "disclaimer": "General information only. This chatbot does not replace a healthcare professional and does not provide diagnoses.",
#         "thinking": "Searching the department documents...",
#         "offline": "The service is temporarily unavailable. Please try again later or contact reception.",
#         "no_answer": "I could not generate an answer. Please rephrase your question.",
#         "online": "Assistant available",
#         "offline_short": "Assistant unavailable",

#         "quick": [
#             "What are the department opening hours?",
#             "Which documents should I bring?",
#             "Where is the department located?",
#             "Which examinations are available?"
#         ]
#     },

#     "Wolof": {
#         "welcome": "Asalaamaalekum ! Maa ngi tudd RadiologyBot AI.",
#         "intro": "Mën naa la jàppale ci xibaar yi jëm ci serwiisu radiologie.",
#         "placeholder": "Bindal sa laaj ci fii...",
#         "chat": "Waxtaan ak RadiologyBot AI",
#         "empty": "Bindal sa laaj walla tànnal benn laaj ci suuf.",
#         "suggestions": "✨ Laaj yi ñu faral di laaj",
#         "clear": "Far waxtaan wi",
#         "download": "Yebbi waxtaan wi",
#         "disclaimer": "Xibaar yu umum rekk. Chatbot bii du wuutu doktoor te du joxe diagnoos.",
#         "thinking": "Maa ngi seet ci kayit yi...",
#         "offline": "Serwiis bi nekkul ci jëfandikoo léegi. Jéemaatal walla laajal accueil bi.",
#         "no_answer": "Manul naa tontu ci sa laaj. Jéemaatal beneen yoon.",
#         "online": "Assistant bi am na",
#         "offline_short": "Assistant bi nekkul ci jëfandikoo",

#         "quick": [
#             "Ban waxtu la serwiis bi ubbeeku ?",
#             "Yan kayit laa war a indi ?",
#             "Ana la serwiisu radiologie nekk ?",
#             "Yan examen lañuy def fii ?"
#         ]
#     }
# }


# # =====================================================
# # 5. DESIGN ET STYLE
# # =====================================================
# st.markdown(
#     """
#     <style>

#     .stApp {
#         background: linear-gradient(
#             180deg,
#             #f5f8fc 0%,
#             #edf3fa 100%
#         );
#     }

#     .main .block-container {
#         max-width: 1100px;
#         padding-top: 2rem;
#         padding-bottom: 3rem;
#     }

#     .hero {
#         background: linear-gradient(
#             120deg,
#             #082b52,
#             #12649a
#         );
#         color: white;
#         padding: 30px;
#         border-radius: 18px;
#         margin-bottom: 20px;
#         box-shadow: 0 8px 24px rgba(8,43,82,0.15);
#     }

#     .hero h1 {
#         color: white;
#         margin-bottom: 8px;
#         font-size: 2rem;
#     }

#     .hero p {
#         color: #e5f2ff;
#         margin-bottom: 0;
#         font-size: 1rem;
#     }

#     .notice {
#         background: #fff8e7;
#         border-left: 4px solid #d6a53b;
#         color: #5d4a1d;
#         padding: 13px 16px;
#         border-radius: 8px;
#         margin: 16px 0;
#         font-size: 0.9rem;
#     }

#     div.stButton > button {
#         border-radius: 10px;
#         min-height: 44px;
#     }

#     </style>
#     """,
#     unsafe_allow_html=True
# )


# # =====================================================
# # 6. INITIALISATION DE LA SESSION
# # =====================================================
# if "messages" not in st.session_state:
#     st.session_state.messages = []

# if "suggestion_selectionnee" not in st.session_state:
#     st.session_state.suggestion_selectionnee = None


# # =====================================================
# # 7. EN-TÊTE DE L'APPLICATION
# # =====================================================
# col_titre, col_langue = st.columns([4, 1])

# with col_titre:

#     st.markdown(
#         """
#         <div class="hero">
#             <h1>🤖 RadiologyBot AI</h1>
#             <p>
#                 Assistant intelligent d'information
#                 du service de radiologie
#             </p>
#         </div>
#         """,
#         unsafe_allow_html=True
#     )

# with col_langue:

#     langue_affichee = st.selectbox(
#         "🌐 Langue",
#         options=list(LANGUES.keys()),
#         index=0,
#         key="choix_langue"
#     )

# langue = LANGUES[langue_affichee]
# t = TEXTES[langue_affichee]


# # =====================================================
# # 8. VÉRIFICATION DU MOTEUR RAG
# # =====================================================
# if ERREUR_IMPORT is not None:

#     st.error(
#         "Impossible de charger chatbot.py. "
#         "Vérifiez que ce fichier est présent dans le même dossier que app.py."
#     )

#     with st.expander("Détails de l'erreur"):
#         st.code(str(ERREUR_IMPORT))

# else:

#     try:
#         moteur_disponible = bool(service_pret())

#     except Exception:
#         moteur_disponible = False

#     if moteur_disponible:
#         st.success("🟢 " + t["online"])

#     else:
#         st.warning("🟠 " + t["offline_short"])


# # =====================================================
# # 9. ACCUEIL ET AVERTISSEMENT
# # =====================================================
# st.subheader(t["welcome"])

# st.write(t["intro"])

# st.markdown(
#     f'<div class="notice">⚠️ {t["disclaimer"]}</div>',
#     unsafe_allow_html=True
# )


# # =====================================================
# # 10. QUESTIONS FRÉQUENTES
# # =====================================================
# st.subheader(t["suggestions"])

# colonnes = st.columns(2)

# for index, suggestion in enumerate(t["quick"]):

#     with colonnes[index % 2]:

#         if st.button(
#             suggestion,
#             key=f"suggestion_{langue_affichee}_{index}",
#             use_container_width=True
#         ):

#             st.session_state.suggestion_selectionnee = suggestion


# # =====================================================
# # 11. EFFACER ET TÉLÉCHARGER LA CONVERSATION
# # =====================================================
# col_effacer, col_telecharger = st.columns(2)

# with col_effacer:

#     if st.button(
#         t["clear"],
#         use_container_width=True
#     ):

#         st.session_state.messages = []
#         st.session_state.suggestion_selectionnee = None

#         st.rerun()


# with col_telecharger:

#     contenu = []

#     for message in st.session_state.messages:

#         if message["role"] == "user":
#             role = "Utilisateur"
#         else:
#             role = "RadiologyBot AI"

#         contenu.append(
#             f"{role} :\n{message['content']}"
#         )

#     texte_conversation = "\n\n".join(contenu)

#     st.download_button(
#         label=t["download"],
#         data=texte_conversation or "Aucune conversation.",
#         file_name=(
#             f"radiologybot_conversation_"
#             f"{datetime.now():%Y%m%d_%H%M}.txt"
#         ),
#         mime="text/plain",
#         use_container_width=True,
#         disabled=not bool(st.session_state.messages)
#     )


# # =====================================================
# # 12. AFFICHAGE DE L'HISTORIQUE
# # =====================================================
# st.divider()

# st.subheader(t["chat"])

# if not st.session_state.messages:

#     st.info(t["empty"])


# for message in st.session_state.messages:

#     with st.chat_message(message["role"]):

#         st.markdown(message["content"])


# # =====================================================
# # 13. SAISIE DE LA QUESTION
# # =====================================================
# question_saisie = st.chat_input(
#     t["placeholder"]
# )

# # Priorité à la question saisie dans le champ de chat.
# if question_saisie is not None:
#     question = question_saisie
# else:
#     question = st.session_state.suggestion_selectionnee

# # Réinitialisation de la suggestion.
# st.session_state.suggestion_selectionnee = None


# # =====================================================
# # 14. TRAITEMENT DE LA QUESTION PAR LE RAG
# # =====================================================
# if question:

#     # Affichage de la question utilisateur.
#     st.session_state.messages.append(
#         {
#             "role": "user",
#             "content": question
#         }
#     )

#     with st.chat_message("user"):
#         st.markdown(question)

#     # Génération de la réponse.
#     with st.chat_message("assistant"):

#         if ask_ai_stream is None:

#             reponse = t["offline"]
#             st.error(reponse)

#         else:

#             try:

#                 with st.spinner(t["thinking"]):

#                     resultat = st.write_stream(
#                         ask_ai_stream(
#                             question,
#                             langue=langue
#                         )
#                     )

#                 if isinstance(resultat, str) and resultat.strip():

#                     reponse = resultat

#                 else:

#                     reponse = t["no_answer"]
#                     st.warning(reponse)

#             except Exception as erreur:

#                 reponse = t["offline"]

#                 st.error(reponse)

#                 with st.expander("Détails techniques"):

#                     st.code(str(erreur))

#     # Enregistrement de la réponse dans l'historique.
#     st.session_state.messages.append(
#         {
#             "role": "assistant",
#             "content": reponse
#         }
#     )


# # #import re
# from datetime import datetime
# from pathlib import Path

# import streamlit as st

# # =====================================================
# # 1. CONNEXION AU MOTEUR RAG
# # =====================================================
# try:
#     from chatbot import ask_ai_stream, service_pret
#     ERREUR_IMPORT = None
# except Exception as erreur:
#     ask_ai_stream = None
#     ERREUR_IMPORT = erreur

#     def service_pret():
#         return False


# # =====================================================
# # 2. CONFIGURATION DE LA PAGE
# # =====================================================
# st.set_page_config(
#     page_title="RadiologyAi",
#     page_icon="🤖",
#     layout="wide",
#     initial_sidebar_state="collapsed",
# )


# # =====================================================
# # 3. LANGUES (détection automatique, plus de liste)
# # =====================================================
# LANGUES = {"Français": "français", "English": "anglais", "Wolof": "wolof"}

# # Mots qui permettent de reconnaître chaque langue
# MOTS_WOLOF = {
#     "wolof", "nanga", "naka", "jàmm", "jamm", "jërëjëf", "jerejef", "jërejëf",
#     "dama", "bëgg", "begg", "laaj", "laajal", "serwiis", "kayit", "yan", "ban",
#     "waxtu", "lañuy", "lanuy", "fii", "ubbeeku", "ubbi", "tontu", "waaw",
#     "deedeet", "déedéet", "ñu", "dëkk", "toog", "jàppale", "jappale", "yoon",
#     "fekk", "nekk", "nekkul", "ndax", "léegi", "legi", "asalaamaalekum",
#     "salaam", "maalekum", "lii", "loolu", "lan", "walla", "mbaa", "rekk",
#     "mën", "dafa", "amul", "xam", "xamul", "ngi", "maa", "kaay", "dem",
#     "indi", "xibaar", "doktoor", "jëm", "fan", "foo", "lu", "dinaa", "dina",
# }
# MOTS_FR = {
#     "le", "la", "les", "des", "du", "de", "un", "une", "est", "sont", "je",
#     "vous", "nous", "quel", "quels", "quelle", "quelles", "où", "ou", "et",
#     "pour", "dans", "avec", "sur", "que", "qui", "quoi", "comment", "combien",
#     "puis", "peut", "bonjour", "salut", "merci", "horaires", "service",
#     "examens", "examen", "documents", "apporter", "rendez-vous", "faut",
#     "dois", "il", "elle", "au", "aux", "ce", "cette", "mon", "ma", "mes",
#     "radiologie", "est-ce", "ai", "suis", "veux", "voudrais", "besoin",
# }
# MOTS_EN = {
#     "the", "is", "are", "what", "where", "how", "do", "does", "can", "i",
#     "you", "my", "your", "which", "when", "who", "with", "for", "and", "of",
#     "to", "hello", "hi", "thanks", "thank", "please", "hours", "appointment",
#     "need", "want", "should", "bring", "open", "available", "department",
#     "examinations", "exam", "exams", "it", "there", "this", "that", "me",
# }

# # Commande explicite : l'utilisateur tape juste le nom de la langue
# COMMANDES_LANGUE = {
#     "wolof": "Wolof",
#     "français": "Français", "francais": "Français", "french": "Français",
#     "anglais": "English", "english": "English",
# }

# CONFIRMATIONS = {
#     "Français": "D'accord, je vous répondrai en **français**. Posez votre question.",
#     "English": "Sure, I will answer in **English**. Ask your question.",
#     "Wolof": "Waaw, dinaa la tontu ci **wolof**. Laajal sa laaj.",
# }


# def mots(texte):
#     return re.findall(r"[\w'’\-àâäçéèêëîïôöùûüÿñœ]+", texte.lower())


# def commande_langue(texte):
#     """Retourne la langue demandée si le message est juste un nom de langue."""
#     tokens = mots(texte)
#     if 0 < len(tokens) <= 3:
#         for tok in tokens:
#             if tok in COMMANDES_LANGUE:
#                 return COMMANDES_LANGUE[tok]
#     return None


# def detecter_langue(texte, langue_precedente="Français"):
#     """Détecte Français / English / Wolof à partir du texte tapé."""
#     tokens = mots(texte)
#     sw = sum(1 for m in tokens if m in MOTS_WOLOF)
#     sf = sum(1 for m in tokens if m in MOTS_FR)
#     se = sum(1 for m in tokens if m in MOTS_EN)
#     if re.search(r"[çèùêô]", texte.lower()):
#         sf += 1

#     if sw >= 1 and sw >= sf and sw >= se:
#         return "Wolof"
#     if se > sf:
#         return "English"
#     if sf > se:
#         return "Français"
#     return langue_precedente


# # =====================================================
# # 4. TEXTES DE L'INTERFACE
# # =====================================================
# TEXTES = {
#     "Français": {
#         "welcome": "Bonjour ! Je suis RadiologyAi.",
#         "intro": "Je vous accompagne pour trouver les informations pratiques du service de radiologie.",
#         "chat": "Conversation avec RadiologyAi",
#         "suggestions": "✨ Questions fréquentes",
#         "clear": "🗑️ Effacer la conversation",
#         "download": "⬇️ Télécharger la conversation",
#         "disclaimer": "Informations générales uniquement. Ce chatbot ne remplace pas un professionnel de santé et ne réalise aucun diagnostic.",
#         "thinking": "Recherche dans les documents du service...",
#         "offline": "Le service est momentanément indisponible. Veuillez réessayer plus tard ou contacter l'accueil.",
#         "no_answer": "Je n'ai pas pu produire une réponse. Veuillez reformuler votre question.",
#         "online": "Assistant disponible",
#         "offline_short": "Assistant indisponible",
#         "quick": [
#             "Quels sont les horaires du service ?",
#             "Quels documents dois-je apporter ?",
#             "Où se trouve le service ?",
#             "Quels examens sont disponibles ?",
#         ],
#     },
#     "English": {
#         "welcome": "Hello! I am RadiologyAi.",
#         "intro": "I can help you find practical information about the radiology department.",
#         "chat": "Conversation with RadiologyAi",
#         "suggestions": "✨ Frequently asked questions",
#         "clear": "🗑️ Clear conversation",
#         "download": "⬇️ Download conversation",
#         "disclaimer": "General information only. This chatbot does not replace a healthcare professional and does not provide diagnoses.",
#         "thinking": "Searching the department documents...",
#         "offline": "The service is temporarily unavailable. Please try again later or contact reception.",
#         "no_answer": "I could not generate an answer. Please rephrase your question.",
#         "online": "Assistant available",
#         "offline_short": "Assistant unavailable",
#         "quick": [
#             "What are the department opening hours?",
#             "Which documents should I bring?",
#             "Where is the department located?",
#             "Which examinations are available?",
#         ],
#     },
#     "Wolof": {
#         "welcome": "Asalaamaalekum ! Maa ngi tudd RadiologyAi.",
#         "intro": "Mën naa la jàppale ci xibaar yi jëm ci serwiisu radiologie.",
#         "chat": "Waxtaan ak RadiologyAi",
#         "suggestions": "✨ Laaj yi ñu faral di laaj",
#         "clear": "🗑️ Far waxtaan wi",
#         "download": "⬇️ Yebbi waxtaan wi",
#         "disclaimer": "Xibaar yu umum rekk. Chatbot bii du wuutu doktoor te du joxe diagnoos.",
#         "thinking": "Maa ngi seet ci kayit yi...",
#         "offline": "Serwiis bi nekkul ci jëfandikoo léegi. Jéemaatal walla laajal accueil bi.",
#         "no_answer": "Manul naa tontu ci sa laaj. Jéemaatal beneen yoon.",
#         "online": "Assistant bi am na",
#         "offline_short": "Assistant bi nekkul ci jëfandikoo",
#         "quick": [
#             "Ban waxtu la serwiis bi ubbeeku ?",
#             "Yan kayit laa war a indi ?",
#             "Ana la serwiisu radiologie nekk ?",
#             "Yan examen lañuy def fii ?",
#         ],
#     },
# }

# PLACEHOLDER = "Écrivez en Français, English ou Wolof...  ✍️"

# MESSAGE_ACCUEIL = (
#     "👋 **Bonjour !** Je suis **RadiologyAi**. Écrivez-moi en **français**.\n\n"
#     "👋 **Hello!** I am **RadiologyAi**. Write to me in **English**.\n\n"
#     "👋 **Asalaamaalekum !** Maa ngi tudd **RadiologyAi**. Bindal ma ci **wolof**."
# )


# # =====================================================
# # 5. LE ROBOT (SVG animé : yeux qui clignotent, main qui salue)
# # =====================================================
# ROBOT_SVG = """
# <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 270" width="{size}" height="{size}">
#   <style>
#     .rb-eye {{ transform-box: fill-box; transform-origin: center; animation: rb-blink 4s infinite; }}
#     .rb-eye2 {{ animation-delay: 0.02s; }}
#     .rb-ant {{ animation: rb-pulse 1.6s ease-in-out infinite; }}
#     .rb-bot {{ {float_anim} }}
#     .rb-scan {{ animation: rb-scan 3s ease-in-out infinite; }}
#     .rb-wave {{ transform-origin: 176px 178px; animation: rb-wave 2.4s ease-in-out infinite; }}
#     .rb-shadow {{ transform-box: fill-box; transform-origin: center; animation: rb-shadow 3.5s ease-in-out infinite; }}
#     .rb-core {{ animation: rb-pulse 2s ease-in-out infinite; }}
#     @keyframes rb-blink {{ 0%,90%,100% {{ transform: scaleY(1); }} 94% {{ transform: scaleY(0.07); }} }}
#     @keyframes rb-pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
#     @keyframes rb-float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-8px); }} }}
#     @keyframes rb-scan {{ 0%,100% {{ opacity: 0.1; }} 50% {{ opacity: 0.55; }} }}
#     @keyframes rb-wave {{ 0%,100% {{ transform: rotate(-8deg); }} 50% {{ transform: rotate(22deg); }} }}
#     @keyframes rb-shadow {{ 0%,100% {{ transform: scale(1); opacity: 0.35; }} 50% {{ transform: scale(0.85); opacity: 0.2; }} }}
#   </style>
#   <defs>
#     <linearGradient id="rbHead" x1="0" y1="0" x2="0" y2="1">
#       <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#c9f5de"/>
#     </linearGradient>
#     <linearGradient id="rbBody" x1="0" y1="0" x2="0" y2="1">
#       <stop offset="0" stop-color="#1fbf83"/><stop offset="1" stop-color="#075c3d"/>
#     </linearGradient>
#     <radialGradient id="rbEye" cx="0.5" cy="0.4" r="0.6">
#       <stop offset="0" stop-color="#f2fff8"/><stop offset="0.5" stop-color="#5dffb0"/><stop offset="1" stop-color="#0fae6b"/>
#     </radialGradient>
#   </defs>
#   <ellipse class="rb-shadow" cx="120" cy="256" rx="52" ry="8" fill="#000000"/>
#   <g class="rb-bot">
#     <line x1="120" y1="30" x2="120" y2="54" stroke="#34d399" stroke-width="6" stroke-linecap="round"/>
#     <circle class="rb-ant" cx="120" cy="22" r="10" fill="#5dffb0"/>
#     <rect x="36" y="86" width="14" height="46" rx="7" fill="#10b981"/>
#     <rect x="190" y="86" width="14" height="46" rx="7" fill="#10b981"/>
#     <rect x="50" y="54" width="140" height="108" rx="38" fill="url(#rbHead)" stroke="#10b981" stroke-width="4"/>
#     <rect x="66" y="74" width="108" height="68" rx="26" fill="#02261a"/>
#     <rect class="rb-scan" x="74" y="80" width="92" height="9" rx="4" fill="#5dffb0"/>
#     <ellipse class="rb-eye" cx="98" cy="106" rx="14" ry="17" fill="url(#rbEye)"/>
#     <ellipse class="rb-eye rb-eye2" cx="142" cy="106" rx="14" ry="17" fill="url(#rbEye)"/>
#     <path d="M104 128 Q120 140 136 128" fill="none" stroke="#5dffb0" stroke-width="5" stroke-linecap="round"/>
#     <rect x="80" y="168" width="80" height="70" rx="22" fill="url(#rbBody)"/>
#     <rect x="114" y="180" width="12" height="32" rx="3" fill="#ffffff"/>
#     <rect x="104" y="190" width="32" height="12" rx="3" fill="#ffffff"/>
#     <circle class="rb-core" cx="120" cy="224" r="5" fill="#5dffb0"/>
#     <rect x="58" y="176" width="14" height="46" rx="7" fill="#10b981"/>
#     <g class="rb-wave">
#       <rect x="168" y="172" width="14" height="48" rx="7" fill="#10b981"/>
#       <circle cx="175" cy="224" r="10" fill="#c9f5de" stroke="#10b981" stroke-width="3"/>
#     </g>
#   </g>
# </svg>
# """


# def robot_html(size=120, flotte=True):
#     anim = "animation: rb-float 3.5s ease-in-out infinite;" if flotte else ""
#     svg = ROBOT_SVG.format(size=size, float_anim=anim)
#     return " ".join(svg.split())  # sur une seule ligne pour Markdown


# def avatar_robot():
#     """Crée le fichier image du robot pour les bulles de conversation."""
#     try:
#         chemin = Path(__file__).parent / "robot_avatar.svg"
#         chemin.write_text(robot_html(160, flotte=False), encoding="utf-8")
#         return str(chemin)
#     except Exception:
#         return "🤖"


# AVATAR_BOT = avatar_robot()


# # =====================================================
# # 6. DESIGN VERT FONCÉ
# # =====================================================
# st.markdown(
#     """
#     <style>
#     #MainMenu, footer { visibility: hidden; }

#     .stApp {
#         background:
#             radial-gradient(circle at 12% 8%, rgba(16,185,129,0.30) 0%, transparent 38%),
#             radial-gradient(circle at 92% 18%, rgba(110,231,183,0.16) 0%, transparent 34%),
#             linear-gradient(rgba(110,231,183,0.045) 1px, transparent 1px),
#             linear-gradient(90deg, rgba(110,231,183,0.045) 1px, transparent 1px),
#             linear-gradient(180deg, #021510 0%, #05281c 55%, #08402b 100%);
#         background-size: auto, auto, 42px 42px, 42px 42px, auto;
#         background-attachment: fixed;
#     }

#     .main .block-container {
#         max-width: 1100px;
#         padding-top: 1.5rem;
#         padding-bottom: 6rem;
#     }

#     .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label,
#     .stApp span, .stApp li { color: #e8fff3; }

#     /* ---------- Héros ---------- */
#     .hero {
#         position: relative; overflow: hidden;
#         display: flex; align-items: center; gap: 40px;
#         background: linear-gradient(135deg, rgba(8,90,60,0.75), rgba(3,35,25,0.80));
#         border: 1px solid rgba(110,231,183,0.45);
#         border-radius: 30px;
#         padding: 34px 44px;
#         margin-bottom: 22px;
#         box-shadow: 0 22px 60px rgba(0,0,0,0.55),
#                     0 0 50px rgba(16,185,129,0.25),
#                     inset 0 0 60px rgba(52,211,153,0.10);
#     }
#     .hero::before {
#         content: ""; position: absolute; width: 420px; height: 420px; right: -120px; top: -160px;
#         background: radial-gradient(circle, rgba(93,255,176,0.30), transparent 65%);
#         animation: glow 6s ease-in-out infinite;
#     }
#     @keyframes glow { 0%,100% {opacity:0.5; transform:scale(1);} 50% {opacity:1; transform:scale(1.15);} }
#     .hero-robot {
#         position: relative; flex: 0 0 auto; line-height: 0;
#         filter: drop-shadow(0 0 28px rgba(93,255,176,0.55));
#     }
#     .hero-text { position: relative; }
#     .hero h1 {
#         margin: 0 0 8px 0; font-size: 3.4rem; font-weight: 800; letter-spacing: 0.5px; line-height: 1.05;
#         background: linear-gradient(90deg, #ffffff, #86efc0 60%, #34d399);
#         -webkit-background-clip: text; -webkit-text-fill-color: transparent;
#     }
#     .hero p { margin: 0 0 16px 0; color: #b9f3d6; font-size: 1.2rem; }
#     .badges span {
#         display: inline-block; margin: 0 8px 6px 0; padding: 6px 16px;
#         border-radius: 999px; font-size: 0.9rem; font-weight: 600;
#         background: rgba(110,231,183,0.12); border: 1px solid rgba(110,231,183,0.50);
#         color: #e8fff3;
#     }
#     .status {
#         display: inline-block; margin-top: 10px; padding: 6px 16px; border-radius: 999px;
#         font-size: 0.9rem; font-weight: 600;
#         background: rgba(0,0,0,0.35); border: 1px solid rgba(110,231,183,0.35);
#     }
#     .dot { display:inline-block; width:10px; height:10px; border-radius:50%; margin-right:8px;
#            animation: dotpulse 1.5s infinite; }
#     .dot.on  { background:#5dffb0; box-shadow:0 0 12px #5dffb0; }
#     .dot.off { background:#ffb020; box-shadow:0 0 12px #ffb020; }
#     @keyframes dotpulse { 0%,100% {opacity:1;} 50% {opacity:0.35;} }

#     @media (max-width: 760px) {
#         .hero { flex-direction: column; text-align: center; padding: 26px 20px; gap: 14px; }
#         .hero h1 { font-size: 2.4rem; }
#     }

#     /* ---------- Avertissement ---------- */
#     .notice {
#         background: rgba(255,247,222,0.96); border-left: 5px solid #d9a21f;
#         color: #4d3b0f !important; padding: 13px 18px; border-radius: 12px;
#         margin: 14px 0 20px 0; font-size: 0.92rem;
#     }

#     /* ---------- Boutons ---------- */
#     div.stButton > button, div.stDownloadButton > button {
#         border-radius: 14px; min-height: 50px; font-weight: 600;
#         color: #ffffff; background: linear-gradient(135deg, #0c7a53, #14b378);
#         border: 1px solid rgba(110,231,183,0.55);
#         box-shadow: 0 6px 18px rgba(0,0,0,0.35);
#         transition: all 0.2s ease;
#     }
#     div.stButton > button:hover, div.stDownloadButton > button:hover {
#         transform: translateY(-2px);
#         box-shadow: 0 10px 28px rgba(52,211,153,0.50);
#         border-color: #ffffff; color: #ffffff;
#     }
#     div.stDownloadButton > button:disabled { opacity: 0.4; }

#     /* ---------- Conversation ---------- */
#     [data-testid="stChatMessage"] {
#         background: rgba(8,70,48,0.55);
#         border: 1px solid rgba(110,231,183,0.30);
#         border-radius: 20px; padding: 16px 20px; margin-bottom: 14px;
#         box-shadow: 0 6px 20px rgba(0,0,0,0.25);
#     }
#     [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
#         background: rgba(20,179,120,0.28);
#         border-color: rgba(134,239,192,0.55);
#     }
#     [data-testid="stChatMessage"] p,
#     [data-testid="stChatMessage"] li { color: #f0fff7; font-size: 1.04rem; line-height: 1.6; }
#     [data-testid="stChatMessage"] img { border-radius: 50%; background: #d9fbe9; padding: 2px; }

#     /* ---------- Champ de saisie ---------- */
#     [data-testid="stChatInput"] {
#         background: #eafff4;
#         border-radius: 18px; border: 2px solid #34d399;
#         box-shadow: 0 0 26px rgba(52,211,153,0.50);
#     }
#     [data-testid="stChatInput"] textarea { color: #053a27 !important; }
#     [data-testid="stChatInput"] textarea::placeholder { color: #3f7a63 !important; }
#     [data-testid="stBottom"] > div { background: transparent; }

#     hr { border-color: rgba(110,231,183,0.25) !important; }
#     .stAlert { border-radius: 14px; }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )


# # =====================================================
# # 7. SESSION
# # =====================================================
# if "messages" not in st.session_state:
#     st.session_state.messages = []
# if "suggestion_selectionnee" not in st.session_state:
#     st.session_state.suggestion_selectionnee = None
# if "langue_courante" not in st.session_state:
#     st.session_state.langue_courante = "Français"

# langue_affichee = st.session_state.langue_courante
# t = TEXTES[langue_affichee]


# # =====================================================
# # 8. EN-TÊTE AVEC ROBOT ANIMÉ
# # =====================================================
# if ERREUR_IMPORT is not None:
#     moteur_disponible = False
# else:
#     try:
#         moteur_disponible = bool(service_pret())
#     except Exception:
#         moteur_disponible = False

# etat_classe = "on" if moteur_disponible else "off"
# etat_texte = t["online"] if moteur_disponible else t["offline_short"]

# st.markdown(
#     f"""<div class="hero">
#     <div class="hero-robot">{robot_html(250)}</div>
#     <div class="hero-text">
#         <h1>RadiologyAi</h1>
#         <p>Assistant intelligent du service de radiologie</p>
#         <div class="badges"><span>🇫🇷 Français</span><span>🇬🇧 English</span><span>🇸🇳 Wolof</span></div>
#         <div class="status"><span class="dot {etat_classe}"></span>{etat_texte}</div>
#     </div>
# </div>""",
#     unsafe_allow_html=True,
# )

# if ERREUR_IMPORT is not None:
#     st.error(
#         "Impossible de charger chatbot.py. "
#         "Vérifiez que ce fichier est présent dans le même dossier que app.py."
#     )
#     with st.expander("Détails de l'erreur"):
#         st.code(str(ERREUR_IMPORT))


# # =====================================================
# # 9. ACCUEIL ET AVERTISSEMENT
# # =====================================================
# st.subheader(t["welcome"])
# st.write(t["intro"])
# st.markdown(f'<div class="notice">⚠️ {t["disclaimer"]}</div>', unsafe_allow_html=True)


# # =====================================================
# # 10. QUESTIONS FRÉQUENTES (dans la langue détectée)
# # =====================================================
# st.subheader(t["suggestions"])
# colonnes = st.columns(2)
# for index, suggestion in enumerate(t["quick"]):
#     with colonnes[index % 2]:
#         if st.button(
#             suggestion,
#             key=f"suggestion_{langue_affichee}_{index}",
#             use_container_width=True,
#         ):
#             st.session_state.suggestion_selectionnee = suggestion


# # =====================================================
# # 11. EFFACER ET TÉLÉCHARGER
# # =====================================================
# col_effacer, col_telecharger = st.columns(2)

# with col_effacer:
#     if st.button(t["clear"], use_container_width=True):
#         st.session_state.messages = []
#         st.session_state.suggestion_selectionnee = None
#         st.rerun()

# with col_telecharger:
#     contenu = []
#     for message in st.session_state.messages:
#         role = "Utilisateur" if message["role"] == "user" else "RadiologyAi"
#         contenu.append(f"{role} :\n{message['content']}")
#     st.download_button(
#         label=t["download"],
#         data="\n\n".join(contenu) or "Aucune conversation.",
#         file_name=f"radiologyai_conversation_{datetime.now():%Y%m%d_%H%M}.txt",
#         mime="text/plain",
#         use_container_width=True,
#         disabled=not bool(st.session_state.messages),
#     )


# # =====================================================
# # 12. HISTORIQUE (robot = avatar des réponses)
# # =====================================================
# st.divider()
# st.subheader(t["chat"])

# if not st.session_state.messages:
#     with st.chat_message("assistant", avatar=AVATAR_BOT):
#         st.markdown(MESSAGE_ACCUEIL)

# for message in st.session_state.messages:
#     avatar = AVATAR_BOT if message["role"] == "assistant" else "🧑"
#     with st.chat_message(message["role"], avatar=avatar):
#         st.markdown(message["content"])


# # =====================================================
# # 13. SAISIE
# # =====================================================
# question_saisie = st.chat_input(PLACEHOLDER)

# question = question_saisie if question_saisie is not None else st.session_state.suggestion_selectionnee
# st.session_state.suggestion_selectionnee = None


# # =====================================================
# # 14. TRAITEMENT : détection de langue + RAG
# # =====================================================
# if question:
#     st.session_state.messages.append({"role": "user", "content": question})
#     with st.chat_message("user", avatar="🧑"):
#         st.markdown(question)

#     # Commande directe : l'utilisateur tape "wolof", "français" ou "english"
#     langue_demandee = commande_langue(question)

#     if langue_demandee:
#         st.session_state.langue_courante = langue_demandee
#         reponse = CONFIRMATIONS[langue_demandee]
#         with st.chat_message("assistant", avatar=AVATAR_BOT):
#             st.markdown(reponse)
#     else:
#         # Détection automatique de la langue de la question
#         langue_detectee = detecter_langue(question, st.session_state.langue_courante)
#         st.session_state.langue_courante = langue_detectee
#         td = TEXTES[langue_detectee]
#         langue_rag = LANGUES[langue_detectee]

#         with st.chat_message("assistant", avatar=AVATAR_BOT):
#             if ask_ai_stream is None:
#                 reponse = td["offline"]
#                 st.error(reponse)
#             else:
#                 try:
#                     with st.spinner(td["thinking"]):
#                         resultat = st.write_stream(
#                             ask_ai_stream(question, langue=langue_rag)
#                         )
#                     if isinstance(resultat, str) and resultat.strip():
#                         reponse = resultat
#                     else:
#                         reponse = td["no_answer"]
#                         st.warning(reponse)
#                 except Exception as erreur:
#                     reponse = td["offline"]
#                     st.error(reponse)
#                     with st.expander("Détails techniques"):
#                         st.code(str(erreur))

#     st.session_state.messages.append({"role": "assistant", "content": reponse})

#     # Rafraîchit l'interface (suggestions, textes) dans la langue détectée
#     st.rerun()


# # =====================================================
# # 15. PIED DE PAGE
# # =====================================================
# st.divider()
# st.caption(
#     "RadiologyAi — Prototype de démonstration. "
#     "Les informations doivent être vérifiées et validées par le personnel hospitalier."
# ) =====================================================
# # # 15. PIED DE PAGE
# # # =====================================================
# # st.divider()

# # st.caption(
# #     "RadiologyBot AI — Prototype de démonstration. "
# #     "Les informations doivent être vérifiées et validées "
# #     "par le personnel hospitalier."
# # )
# Fin coe
# nouveau

# import re
# from datetime import datetime
# from pathlib import Path

# import streamlit as st

# # =====================================================
# # 1. CONNEXION AU MOTEUR RAG
# # =====================================================
# try:
#     from chatbot import ask_ai_stream, service_pret
#     ERREUR_IMPORT = None
# except Exception as erreur:
#     ask_ai_stream = None
#     ERREUR_IMPORT = erreur

#     def service_pret():
#         return False


# # =====================================================
# # 2. CONFIGURATION DE LA PAGE
# # =====================================================
# st.set_page_config(
#     page_title="RadiologyAi — Assistant Service de Radiologie",
#     page_icon="🤖",
#     layout="wide",
#     initial_sidebar_state="collapsed",
# )


# # =====================================================
# # 3. LANGUES (détection directe Français / Wolof / English)
# # =====================================================
# LANGUES = {
#     "Français": "français",
#     "English": "anglais",
#     "Wolof": "wolof",
# }

# MOTS_WOLOF = {
#     "wolof", "nanga", "naka", "def", "jàmm", "jamm", "jërëjëf", "jerejef",
#     "jërejëf", "dama", "bëgg", "begg", "laaj", "laajal", "serwiis", "kayit",
#     "yan", "ban", "waxtu", "lañuy", "lanuy", "fii", "ubbeeku", "ubbi", "tontu",
#     "waaw", "deedeet", "déedéet", "ñu", "dëkk", "toog", "jàppale", "jappale",
#     "yoon", "fekk", "nekk", "nekkul", "ndax", "léegi", "legi", "asalaamaalekum",
#     "salaam", "maalekum", "lii", "loolu", "lan", "walla", "mbaa", "rekk",
#     "mën", "men", "dafa", "amul", "xam", "xamul", "ngi", "maa", "kaay", "dem",
#     "indi", "xibaar", "doktoor", "jëm", "fan", "foo", "lu", "dinaa", "dina",
#     "ekografi", "radio", "scanner", "irm", "randez", "wute", "sante",
# }

# MOTS_FR = {
#     "le", "la", "les", "des", "du", "de", "un", "une", "est", "sont", "je",
#     "vous", "nous", "quel", "quels", "quelle", "quelles", "où", "ou", "et",
#     "pour", "dans", "avec", "sur", "que", "qui", "quoi", "comment", "combien",
#     "puis", "peut", "bonjour", "salut", "merci", "horaires", "service",
#     "examens", "examen", "documents", "apporter", "rendez-vous", "faut",
#     "dois", "il", "elle", "au", "aux", "ce", "cette", "mon", "ma", "mes",
#     "radiologie", "est-ce", "ai", "suis", "veux", "voudrais", "besoin",
#     "échographie", "scanner", "irm", "préparation", "résultats",
# }

# MOTS_EN = {
#     "the", "is", "are", "what", "where", "how", "do", "does", "can", "i",
#     "you", "my", "your", "which", "when", "who", "with", "for", "and", "of",
#     "to", "hello", "hi", "thanks", "thank", "please", "hours", "appointment",
#     "need", "want", "should", "bring", "open", "available", "department",
#     "examinations", "exam", "exams", "it", "there", "this", "that", "me",
#     "ultrasound", "ct", "mri", "xray", "x-ray", "results", "preparation",
# }

# COMMANDES_LANGUE = {
#     "wolof": "Wolof",
#     "français": "Français",
#     "francais": "Français",
#     "french": "Français",
#     "anglais": "English",
#     "english": "English",
# }

# CONFIRMATIONS = {
#     "Français": "Parfait, je vous répondrai directement en **français**. Posez votre question sur le service de radiologie.",
#     "English": "Understood, I will answer directly in **English**. Ask your question about the radiology department.",
#     "Wolof": "Waaw, dinaa la tontu ci **wolof** ci saa si. Laajal sa laaj ci serwiisu radiologie.",
# }


# def mots(texte: str) -> list[str]:
#     return re.findall(r"[\w'’\-àâäçéèêëîïôöùûüÿñœ]+", texte.lower())


# def commande_langue(texte: str) -> str | None:
#     tokens = mots(texte)
#     if 0 < len(tokens) <= 3:
#         for tok in tokens:
#             if tok in COMMANDES_LANGUE:
#                 return COMMANDES_LANGUE[tok]
#     return None


# def detecter_langue(texte: str, langue_precedente: str = "Français") -> str:
#     tokens = mots(texte)
#     sw = sum(1 for m in tokens if m in MOTS_WOLOF)
#     sf = sum(1 for m in tokens if m in MOTS_FR)
#     se = sum(1 for m in tokens if m in MOTS_EN)

#     if re.search(r"[çèùêôàéîï]", texte.lower()):
#         sf += 1

#     scores = {"Wolof": sw, "Français": sf, "English": se}
#     meilleure = max(scores, key=scores.get)
#     if scores[meilleure] > 0:
#         return meilleure
#     return langue_precedente


# # =====================================================
# # 4. TEXTES DE L'INTERFACE
# # =====================================================
# TEXTES = {
#     "Français": {
#         "welcome": "Bienvenue au service de radiologie — RadiologyAi",
#         "intro": "Orientation rapide, préparation aux examens, horaires et documents à prévoir.",
#         "chat": "Échange en direct avec RadiologyAi",
#         "suggestions": "✨ Questions fréquentes des patients",
#         "clear": "🗑️ Nouvelle discussion",
#         "download": "⬇️ Exporter l'échange",
#         "disclaimer": "Information d'orientation uniquement. RadiologyAi ne remplace pas un médecin radiologue et n'établit aucun diagnostic médical.",
#         "thinking": "Consultation de la base documentaire de radiologie...",
#         "offline": "Le moteur d'assistance est momentanément indisponible. Veuillez réessayer ou vous adresser à l'accueil de la radiologie.",
#         "no_answer": "Aucune réponse n'a pu être générée. Merci de reformuler votre question.",
#         "online": "Moteur RAG opérationnel",
#         "offline_short": "Moteur RAG hors ligne",
#         "lang_badge": "Langue active : Français",
#         "quick": [
#             "Quels sont les horaires d'ouverture de la radiologie ?",
#             "Quels documents dois-je apporter pour mon examen ?",
#             "Comment se préparer à une échographie ou un scanner ?",
#             "Où se situe le service de radiologie ?",
#         ],
#     },
#     "English": {
#         "welcome": "Welcome to Radiology — RadiologyAi",
#         "intro": "Instant guidance on opening hours, exam preparation, required documents, and location.",
#         "chat": "Live conversation with RadiologyAi",
#         "suggestions": "✨ Frequent patient questions",
#         "clear": "🗑️ New chat",
#         "download": "⬇️ Export transcript",
#         "disclaimer": "General guidance only. RadiologyAi does not replace a radiologist or healthcare professional and does not provide medical diagnoses.",
#         "thinking": "Searching radiology department knowledge base...",
#         "offline": "The assistant service is temporarily unavailable. Please try again later or contact the radiology front desk.",
#         "no_answer": "I could not generate a response. Please rephrase your question.",
#         "online": "RAG engine online",
#         "offline_short": "RAG engine offline",
#         "lang_badge": "Active language: English",
#         "quick": [
#             "What are the radiology department opening hours?",
#             "Which documents should I bring for my exam?",
#             "How do I prepare for an ultrasound or CT scan?",
#             "Where is the radiology department located?",
#         ],
#     },
#     "Wolof": {
#         "welcome": "Dalal ak jàmm ci serwiisu radiologie — RadiologyAi",
#         "intro": "Jàppale bu gaaw ci waxtuy ubbiku, waajtaayoo examen, kayit yi ak barab bi.",
#         "chat": "Waxtaan ak RadiologyAi",
#         "suggestions": "✨ Laaj yi ñu gëna faral di laaj",
#         "clear": "🗑️ Waxtaan bu bees",
#         "download": "⬇️ Yebbi waxtaan wi",
#         "disclaimer": "Xibaar ngir gindi rekk. RadiologyAi du wuutu doktoor te du def diagnoos.",
#         "thinking": "Maa ngi seet ci xibaar yi jëm ci radiologie...",
#         "offline": "Serwiis bi amul léegi. Jéemaatal ci kanam tuuti walla nga dem ci accueil radiologie.",
#         "no_answer": "Manul naa tontu. Jéemaatal di laaj ci beneen anam.",
#         "online": "Moteur RAG dafa ubbiku",
#         "offline_short": "Moteur RAG dafa tëju",
#         "lang_badge": "Làkk wi : Wolof",
#         "quick": [
#             "Ban waxtu la serwiisu radiologie di ubbeeku ?",
#             "Yan kayit laa war a indi ngir sama examen ?",
#             "Naka laay waajtaayoo ngir ekografi walla scanner ?",
#             "Ana la serwiisu radiologie nekk ?",
#         ],
#     },
# }

# PLACEHOLDER = "Posez votre question en Français, Wolof ou English...  ✍️"

# MESSAGE_ACCUEIL = (
#     "👋 **Bonjour !** Je suis **RadiologyAi**. Écrivez directement en **français**.\n\n"
#     "👋 **Asalaamaalekum !** Maa ngi tudd **RadiologyAi**. Bindal ci **wolof** ci saa si.\n\n"
#     "👋 **Hello!** I am **RadiologyAi**. Write directly in **English**."
# )


# # =====================================================
# # 5. GRAND ROBOT BLEU DE NUIT FONCÉ (YEUX QUI CLIGNOTENT)
# # =====================================================
# ROBOT_SVG = """
# <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 295" width="{size}" height="{size}" role="img" aria-label="Grand robot bleu de nuit foncé RadiologyAi">
#   <style>
#     .rb-eye {{ transform-box: fill-box; transform-origin: center; animation: rb-blink 3.6s infinite; }}
#     .rb-eye2 {{ animation-delay: 0.03s; }}
#     .rb-pupil {{ animation: rb-glint 3.6s infinite; }}
#     .rb-ant {{ animation: rb-pulse 1.8s ease-in-out infinite; }}
#     .rb-bot {{ {float_anim} }}
#     .rb-scan {{ animation: rb-scan 3.2s ease-in-out infinite; }}
#     .rb-wave {{ transform-origin: 188px 186px; animation: rb-wave 2.5s ease-in-out infinite; }}
#     .rb-shadow {{ transform-box: fill-box; transform-origin: center; animation: rb-shadow 3.5s ease-in-out infinite; }}
#     .rb-core {{ animation: rb-pulse 2s ease-in-out infinite; }}
#     @keyframes rb-blink {{ 0%,88%,100% {{ transform: scaleY(1); }} 92%,95% {{ transform: scaleY(0.06); }} }}
#     @keyframes rb-glint {{ 0%,88%,100% {{ opacity: 1; }} 92%,95% {{ opacity: 0; }} }}
#     @keyframes rb-pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
#     @keyframes rb-float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-7px); }} }}
#     @keyframes rb-scan {{ 0%,100% {{ opacity: 0.12; }} 50% {{ opacity: 0.65; }} }}
#     @keyframes rb-wave {{ 0%,100% {{ transform: rotate(-6deg); }} 50% {{ transform: rotate(20deg); }} }}
#     @keyframes rb-shadow {{ 0%,100% {{ transform: scale(1); opacity: 0.42; }} 50% {{ transform: scale(0.86); opacity: 0.24; }} }}
#   </style>
#   <defs>
#     <linearGradient id="rbNightHead" x1="0" y1="0" x2="0" y2="1">
#       <stop offset="0" stop-color="#132952"/><stop offset="0.55" stop-color="#091630"/><stop offset="1" stop-color="#040b1a"/>
#     </linearGradient>
#     <linearGradient id="rbNightBody" x1="0" y1="0" x2="0" y2="1">
#       <stop offset="0" stop-color="#0f2347"/><stop offset="1" stop-color="#030917"/>
#     </linearGradient>
#     <radialGradient id="rbEyeGlow" cx="0.45" cy="0.38" r="0.62">
#       <stop offset="0" stop-color="#ffffff"/><stop offset="0.42" stop-color="#7dd3fc"/><stop offset="1" stop-color="#0284c7"/>
#     </radialGradient>
#   </defs>
#   <ellipse class="rb-shadow" cx="130" cy="280" rx="58" ry="9" fill="#000000"/>
#   <g class="rb-bot">
#     <line x1="130" y1="26" x2="130" y2="54" stroke="#38bdf8" stroke-width="6" stroke-linecap="round"/>
#     <circle class="rb-ant" cx="130" cy="19" r="10" fill="#7dd3fc"/>
#     <rect x="38" y="88" width="15" height="50" rx="7.5" fill="#0c1e3e" stroke="#38bdf8" stroke-width="2"/>
#     <rect x="207" y="88" width="15" height="50" rx="7.5" fill="#0c1e3e" stroke="#38bdf8" stroke-width="2"/>
#     <rect x="54" y="54" width="152" height="114" rx="40" fill="url(#rbNightHead)" stroke="#38bdf8" stroke-width="3.5"/>
#     <rect x="72" y="74" width="116" height="72" rx="26" fill="#020712" stroke="#1e3a8a" stroke-width="2"/>
#     <rect class="rb-scan" x="80" y="80" width="100" height="8" rx="4" fill="#38bdf8"/>
#     <g class="rb-eye">
#       <ellipse cx="105" cy="108" rx="15" ry="18" fill="url(#rbEyeGlow)"/>
#       <circle class="rb-pupil" cx="100" cy="102" r="4.5" fill="#ffffff"/>
#     </g>
#     <g class="rb-eye rb-eye2">
#       <ellipse cx="155" cy="108" rx="15" ry="18" fill="url(#rbEyeGlow)"/>
#       <circle class="rb-pupil" cx="150" cy="102" r="4.5" fill="#ffffff"/>
#     </g>
#     <path d="M111 132 Q130 144 149 132" fill="none" stroke="#7dd3fc" stroke-width="4.5" stroke-linecap="round"/>
#     <rect x="84" y="174" width="92" height="76" rx="24" fill="url(#rbNightBody)" stroke="#38bdf8" stroke-width="3"/>
#     <rect x="124" y="188" width="12" height="34" rx="3" fill="#ffffff"/>
#     <rect x="113" y="199" width="34" height="12" rx="3" fill="#ffffff"/>
#     <circle class="rb-core" cx="130" cy="234" r="5.5" fill="#38bdf8"/>
#     <rect x="60" y="182" width="15" height="50" rx="7.5" fill="#0c1e3e" stroke="#38bdf8" stroke-width="2"/>
#     <g class="rb-wave">
#       <rect x="181" y="178" width="15" height="52" rx="7.5" fill="#0c1e3e" stroke="#38bdf8" stroke-width="2"/>
#       <circle cx="188.5" cy="234" r="10.5" fill="#091630" stroke="#7dd3fc" stroke-width="3"/>
#     </g>
#   </g>
# </svg>
# """


# def robot_html(size: int = 160, flotte: bool = True) -> str:
#     anim = "animation: rb-float 3.5s ease-in-out infinite;" if flotte else ""
#     svg = ROBOT_SVG.format(size=size, float_anim=anim)
#     return " ".join(svg.split())


# def avatar_robot() -> str:
#     try:
#         chemin = Path(__file__).parent / "robot_night_avatar.svg"
#         chemin.write_text(robot_html(160, flotte=False), encoding="utf-8")
#         return str(chemin)
#     except Exception:
#         return "🤖"


# AVATAR_BOT = avatar_robot()


# # =====================================================
# # 6. DESIGN BLEU DE NUIT FONCÉ + VERT FONCÉ + BLANC
# # =====================================================
# st.markdown(
#     """
#     <style>
#     #MainMenu, footer { visibility: hidden; }

#     .stApp {
#         background:
#             radial-gradient(circle at 14% 10%, rgba(56,189,248,0.16) 0%, transparent 40%),
#             radial-gradient(circle at 88% 16%, rgba(6,95,70,0.28) 0%, transparent 38%),
#             linear-gradient(rgba(148,163,184,0.035) 1px, transparent 1px),
#             linear-gradient(90deg, rgba(148,163,184,0.035) 1px, transparent 1px),
#             linear-gradient(180deg, #020611 0%, #050f24 55%, #071936 100%);
#         background-size: auto, auto, 44px 44px, 44px 44px, auto;
#         background-attachment: fixed;
#     }

#     .main .block-container {
#         max-width: 1140px;
#         padding-top: 1.4rem;
#         padding-bottom: 6rem;
#     }

#     .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label,
#     .stApp span, .stApp li, .stApp div {
#         color: #ffffff;
#     }

#     [data-testid="stSidebar"] {
#         background: linear-gradient(180deg, #030917 0%, #052e22 100%);
#         border-right: 1px solid rgba(110,231,183,0.28);
#     }

#     /* ---------- Héros Bleu de Nuit Foncé & Vert Foncé ---------- */
#     .hero {
#         position: relative;
#         overflow: hidden;
#         display: flex;
#         align-items: center;
#         gap: 42px;
#         background: linear-gradient(135deg, rgba(3,11,28,0.95) 0%, rgba(6,54,40,0.88) 100%);
#         border: 1px solid rgba(125,211,252,0.38);
#         border-radius: 28px;
#         padding: 32px 42px;
#         margin-bottom: 22px;
#         box-shadow: 0 24px 64px rgba(0,0,0,0.68),
#                     0 0 44px rgba(14,165,233,0.16),
#                     inset 0 0 48px rgba(6,95,70,0.22);
#     }
#     .hero::before {
#         content: "";
#         position: absolute;
#         width: 440px;
#         height: 440px;
#         right: -130px;
#         top: -170px;
#         background: radial-gradient(circle, rgba(56,189,248,0.22), transparent 68%);
#         animation: glow 6s ease-in-out infinite;
#     }
#     @keyframes glow {
#         0%,100% { opacity: 0.45; transform: scale(1); }
#         50% { opacity: 0.95; transform: scale(1.12); }
#     }
#     .hero-robot {
#         position: relative;
#         flex: 0 0 auto;
#         line-height: 0;
#         background: radial-gradient(circle, rgba(2,132,199,0.20) 0%, rgba(3,10,24,0.85) 72%);
#         border: 1px solid rgba(125,211,252,0.30);
#         border-radius: 26px;
#         padding: 12px;
#         filter: drop-shadow(0 0 26px rgba(56,189,248,0.38));
#     }
#     .hero-text { position: relative; }
#     .hero-kicker {
#         display: inline-block;
#         font-size: 0.82rem;
#         font-weight: 700;
#         letter-spacing: 1.1px;
#         text-transform: uppercase;
#         color: #a7f3d0 !important;
#         background: rgba(5,56,40,0.85);
#         border: 1px solid rgba(110,231,183,0.40);
#         padding: 5px 14px;
#         border-radius: 999px;
#         margin-bottom: 12px;
#     }
#     .hero h1 {
#         margin: 0 0 8px 0;
#         font-size: 3.3rem;
#         font-weight: 800;
#         letter-spacing: 0.4px;
#         line-height: 1.06;
#         color: #ffffff !important;
#     }
#     .hero p {
#         margin: 0 0 16px 0;
#         color: #e2e8f0 !important;
#         font-size: 1.15rem;
#     }
#     .badges span {
#         display: inline-block;
#         margin: 0 8px 6px 0;
#         padding: 6px 16px;
#         border-radius: 999px;
#         font-size: 0.9rem;
#         font-weight: 600;
#         background: #053828;
#         border: 1px solid rgba(110,231,183,0.45);
#         color: #ffffff !important;
#     }
#     .status {
#         display: inline-block;
#         margin-top: 10px;
#         padding: 6px 16px;
#         border-radius: 999px;
#         font-size: 0.9rem;
#         font-weight: 600;
#         background: #020817;
#         border: 1px solid rgba(125,211,252,0.35);
#         color: #ffffff !important;
#     }
#     .dot {
#         display: inline-block;
#         width: 10px;
#         height: 10px;
#         border-radius: 50%;
#         margin-right: 8px;
#         animation: dotpulse 1.5s infinite;
#     }
#     .dot.on { background: #34d399; box-shadow: 0 0 12px #34d399; }
#     .dot.off { background: #f59e0b; box-shadow: 0 0 12px #f59e0b; }
#     @keyframes dotpulse {
#         0%,100% { opacity: 1; }
#         50% { opacity: 0.35; }
#     }

#     @media (max-width: 820px) {
#         .hero { flex-direction: column; text-align: center; padding: 26px 20px; gap: 18px; }
#         .hero h1 { font-size: 2.4rem; }
#     }

#     /* ---------- Bandeau Avertissement Vert Foncé ---------- */
#     .notice {
#         background: #042f22;
#         border: 1px solid rgba(110,231,183,0.40);
#         border-left: 5px solid #10b981;
#         color: #ffffff !important;
#         padding: 13px 18px;
#         border-radius: 12px;
#         margin: 14px 0 22px 0;
#         font-size: 0.95rem;
#     }

#     /* ---------- Boutons Vert Foncé / Bleu Nuit ---------- */
#     div.stButton > button, div.stDownloadButton > button {
#         border-radius: 14px;
#         min-height: 50px;
#         font-weight: 600;
#         color: #ffffff !important;
#         background: linear-gradient(135deg, #042f22 0%, #064e3b 100%);
#         border: 1px solid rgba(110,231,183,0.48);
#         box-shadow: 0 6px 18px rgba(0,0,0,0.42);
#         transition: all 0.2s ease;
#     }
#     div.stButton > button:hover, div.stDownloadButton > button:hover {
#         transform: translateY(-2px);
#         background: linear-gradient(135deg, #064e3b 0%, #047857 100%);
#         box-shadow: 0 10px 26px rgba(16,185,129,0.28);
#         border-color: #ffffff;
#         color: #ffffff !important;
#     }
#     div.stDownloadButton > button:disabled { opacity: 0.42; }

#     /* ---------- Bulles de Conversation ---------- */
#     [data-testid="stChatMessage"] {
#         background: rgba(4, 15, 36, 0.90);
#         border: 1px solid rgba(125,211,252,0.26);
#         border-radius: 20px;
#         padding: 16px 20px;
#         margin-bottom: 14px;
#         box-shadow: 0 8px 24px rgba(0,0,0,0.35);
#     }
#     [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
#         background: rgba(5, 56, 40, 0.85);
#         border-color: rgba(110,231,183,0.48);
#     }
#     [data-testid="stChatMessage"] p,
#     [data-testid="stChatMessage"] li,
#     [data-testid="stChatMessage"] strong {
#         color: #ffffff !important;
#         font-size: 1.04rem;
#         line-height: 1.62;
#     }
#     [data-testid="stChatMessage"] img {
#         border-radius: 50%;
#         background: #030b1c;
#         border: 1px solid rgba(125,211,252,0.55);
#         padding: 2px;
#     }

#     /* ---------- Zone de Saisie : écriture noir foncé bien visible ---------- */
#     [data-testid="stChatInput"],
#     [data-testid="stChatInput"] > div,
#     [data-testid="stChatInput"] > div > div {
#         background: #f8fafc !important;
#         border-radius: 18px !important;
#         border: 2px solid #10b981 !important;
#         box-shadow: 0 0 28px rgba(6, 95, 70, 0.42) !important;
#     }
#     [data-testid="stChatInput"] textarea,
#     [data-testid="stChatInput"] textarea:focus,
#     [data-testid="stChatInput"] input {
#         color: #050811 !important;
#         -webkit-text-fill-color: #050811 !important;
#         caret-color: #050811 !important;
#         background: transparent !important;
#         font-weight: 600 !important;
#     }
#     [data-testid="stChatInput"] textarea::placeholder,
#     [data-testid="stChatInput"] input::placeholder {
#         color: #334155 !important;
#         -webkit-text-fill-color: #334155 !important;
#         opacity: 1 !important;
#     }
#     [data-testid="stChatInput"] button {
#         color: #050811 !important;
#         background: transparent !important;
#     }
#     [data-testid="stBottom"] > div {
#         background: transparent !important;
#     }

#     hr { border-color: rgba(148,163,184,0.22) !important; }
#     .stAlert { border-radius: 14px; }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )


# # =====================================================
# # 7. SESSION
# # =====================================================
# if "messages" not in st.session_state:
#     st.session_state.messages = []
# if "suggestion_selectionnee" not in st.session_state:
#     st.session_state.suggestion_selectionnee = None
# if "langue_courante" not in st.session_state:
#     st.session_state.langue_courante = "Français"

# langue_affichee = st.session_state.langue_courante
# t = TEXTES[langue_affichee]

# if ERREUR_IMPORT is not None:
#     moteur_disponible = False
# else:
#     try:
#         moteur_disponible = bool(service_pret())
#     except Exception:
#         moteur_disponible = False

# etat_classe = "on" if moteur_disponible else "off"
# etat_texte = t["online"] if moteur_disponible else t["offline_short"]


# # =====================================================
# # 8. BARRE LATÉRALE (VUE DIRECTION / SUPERVISION)
# # =====================================================
# with st.sidebar:
#     st.markdown("### 🏥 Pôle Radiologie")
#     st.markdown(f"**{t['lang_badge']}**")
#     st.markdown(f"**Statut :** {etat_texte}")
#     st.markdown(f"**Messages échangés :** {len(st.session_state.messages)}")
#     st.divider()
#     st.caption(
#         "Détection automatique activée pour le Français, le Wolof et l'English. "
#         "Chaque question est transmise directement au moteur RAG dans la langue détectée."
#     )


# # =====================================================
# # 9. EN-TÊTE AVEC GRAND ROBOT BLEU DE NUIT FONCÉ
# # =====================================================
# st.markdown(
#     f"""<div class="hero">
#     <div class="hero-robot">{robot_html(270)}</div>
#     <div class="hero-text">
#         <div class="hero-kicker">SERVICE D'IMAGERIE MÉDICALE • ASSISTANT RAG</div>
#         <h1>RadiologyAi</h1>
#         <p>Assistant conversationnel multilingue du service de radiologie</p>
#         <div class="badges"><span>🇫🇷 Français</span><span>🇸🇳 Wolof</span><span>🇬🇧 English</span></div>
#         <div class="status"><span class="dot {etat_classe}"></span>{etat_texte}</div>
#     </div>
# </div>""",
#     unsafe_allow_html=True,
# )

# if ERREUR_IMPORT is not None:
#     st.error(
#         "Impossible de charger chatbot.py. "
#         "Vérifiez que ce fichier est présent dans le même dossier que l'application."
#     )
#     with st.expander("Détails techniques de l'import"):
#         st.code(str(ERREUR_IMPORT))


# # =====================================================
# # 10. ACCUEIL ET AVERTISSEMENT
# # =====================================================
# st.subheader(t["welcome"])
# st.write(t["intro"])
# st.markdown(f'<div class="notice">ℹ️ {t["disclaimer"]}</div>', unsafe_allow_html=True)


# # =====================================================
# # 11. QUESTIONS FRÉQUENTES
# # =====================================================
# st.subheader(t["suggestions"])
# colonnes = st.columns(2)
# for index, suggestion in enumerate(t["quick"]):
#     with colonnes[index % 2]:
#         if st.button(
#             suggestion,
#             key=f"suggestion_{langue_affichee}_{index}",
#             use_container_width=True,
#         ):
#             st.session_state.suggestion_selectionnee = suggestion


# # =====================================================
# # 12. ACTIONS (EFFACER / EXPORTER)
# # =====================================================
# col_effacer, col_telecharger = st.columns(2)

# with col_effacer:
#     if st.button(t["clear"], use_container_width=True):
#         st.session_state.messages = []
#         st.session_state.suggestion_selectionnee = None
#         st.rerun()

# with col_telecharger:
#     contenu = []
#     for message in st.session_state.messages:
#         role = "Patient" if message["role"] == "user" else "RadiologyAi"
#         contenu.append(f"[{role}]\n{message['content']}")
#     st.download_button(
#         label=t["download"],
#         data="\n\n".join(contenu) or "Aucun échange enregistré.",
#         file_name=f"radiologyai_conversation_{datetime.now():%Y%m%d_%H%M}.txt",
#         mime="text/plain",
#         use_container_width=True,
#         disabled=not bool(st.session_state.messages),
#     )


# # =====================================================
# # 13. HISTORIQUE DE CONVERSATION
# # =====================================================
# st.divider()
# st.subheader(t["chat"])

# if not st.session_state.messages:
#     with st.chat_message("assistant", avatar=AVATAR_BOT):
#         st.markdown(MESSAGE_ACCUEIL)

# for message in st.session_state.messages:
#     avatar = AVATAR_BOT if message["role"] == "assistant" else "🧑"
#     with st.chat_message(message["role"], avatar=avatar):
#         st.markdown(message["content"])


# # =====================================================
# # 14. SAISIE ET RÉPONSE DIRECTE DANS LA LANGUE DU PATIENT
# # =====================================================
# question_saisie = st.chat_input(PLACEHOLDER)
# question = question_saisie if question_saisie is not None else st.session_state.suggestion_selectionnee
# st.session_state.suggestion_selectionnee = None

# if question:
#     st.session_state.messages.append({"role": "user", "content": question})
#     with st.chat_message("user", avatar="🧑"):
#         st.markdown(question)

#     langue_demandee = commande_langue(question)

#     if langue_demandee:
#         st.session_state.langue_courante = langue_demandee
#         reponse = CONFIRMATIONS[langue_demandee]
#         with st.chat_message("assistant", avatar=AVATAR_BOT):
#             st.markdown(reponse)
#     else:
#         langue_detectee = detecter_langue(question, st.session_state.langue_courante)
#         st.session_state.langue_courante = langue_detectee
#         td = TEXTES[langue_detectee]
#         langue_rag = LANGUES[langue_detectee]

#         with st.chat_message("assistant", avatar=AVATAR_BOT):
#             if ask_ai_stream is None:
#                 reponse = td["offline"]
#                 st.error(reponse)
#             else:
#                 try:
#                     with st.spinner(td["thinking"]):
#                         resultat = st.write_stream(
#                             ask_ai_stream(question, langue=langue_rag)
#                         )
#                     if isinstance(resultat, str) and resultat.strip():
#                         reponse = resultat
#                     else:
#                         reponse = td["no_answer"]
#                         st.warning(reponse)
#                 except Exception as erreur:
#                     reponse = td["offline"]
#                     st.error(reponse)
#                     with st.expander("Détails techniques"):
#                         st.code(str(erreur))

#     st.session_state.messages.append({"role": "assistant", "content": reponse})
#     st.rerun()


# # =====================================================
# # 15. PIED DE PAGE
# # =====================================================
# st.divider()
# st.caption(
#     "RadiologyAi — Assistant d'orientation pour le service de radiologie. "
#     "Les informations affichées doivent être validées par l'équipe médicale et d'accueil."
# )
# Fin 
# Nouveau
# import re
# from datetime import datetime
# from pathlib import Path

# import streamlit as st

# # =====================================================
# # 1. CONNEXION AU MOTEUR RAG (chatbot.py)
# # =====================================================
# try:
#     from chatbot import ask_ai_stream, prechauffer, service_pret
#     ERREUR_IMPORT = None
# except Exception as erreur:
#     ask_ai_stream = None
#     prechauffer = None
#     ERREUR_IMPORT = erreur

#     def service_pret():
#         return False


# # =====================================================
# # 2. CONFIGURATION DE LA PAGE
# # =====================================================
# st.set_page_config(
#     page_title="RadiologyAi — Assistant Service de Radiologie",
#     page_icon="🤖",
#     layout="wide",
#     initial_sidebar_state="collapsed",
# )


# # =====================================================
# # 3. LANGUES (Wolof normal, Français, English)
# # =====================================================
# LANGUES = {
#     "Wolof": "wolof",
#     "Français": "français",
#     "English": "anglais",
# }

# # Mots et particules très fréquents en wolof parlé (avec ou sans accents)
# MOTS_WOLOF_FORTS = {
#     "wolof", "nanga", "def", "naka", "jàmm", "jamm", "jërëjëf", "jerejef",
#     "jërejëf", "dama", "bëgg", "begg", "laaj", "laajal", "serwiis", "kayit",
#     "yan", "ban", "waxtu", "lañuy", "lanuy", "fii", "ubbeeku", "ubbi", "tontu",
#     "waaw", "deedeet", "déedéet", "ñu", "dëkk", "toog", "jàppale", "jappale",
#     "yoon", "fekk", "nekk", "nekkul", "ndax", "léegi", "legi", "asalaamaalekum",
#     "salaam", "maalekum", "lii", "loolu", "lan", "walla", "mbaa", "rekk",
#     "mën", "men", "dafa", "amul", "xam", "xamul", "ngi", "maa", "kaay", "dem",
#     "indi", "xibaar", "doktoor", "jëm", "fan", "foo", "lu", "dinaa", "dina",
#     "ekografi", "lopitaal", "ana", "ngir", "sama", "suñu", "sunu", "am na",
#     "nan", "nuyoo", "nuyo", "sant", "sante",
# }

# MOTS_WOLOF_FAIBLES = {
#     "bi", "yi", "ci", "ak", "sa", "am", "la", "na", "di", "du", "bu", "su",
# }

# MOTS_FR = {
#     "le", "la", "les", "des", "du", "de", "un", "une", "est", "sont", "je",
#     "vous", "nous", "quel", "quels", "quelle", "quelles", "où", "ou", "et",
#     "pour", "dans", "avec", "sur", "que", "qui", "quoi", "comment", "combien",
#     "puis", "peut", "bonjour", "salut", "bonsoir", "merci", "horaires", "service",
#     "examens", "examen", "documents", "apporter", "rendez-vous", "faut",
#     "dois", "il", "elle", "au", "aux", "ce", "cette", "mon", "ma", "mes",
#     "radiologie", "est-ce", "ai", "suis", "veux", "voudrais", "besoin",
#     "échographie", "echographie", "scanner", "irm", "préparation", "preparation",
#     "résultats", "resultats", "hôpital", "hopital", "faire", "tarif", "tarifs",
#     "ouvert", "ouverture", "fermeture", "svp", "s'il", "plaît",
# }

# MOTS_EN = {
#     "the", "is", "are", "what", "where", "how", "do", "does", "can", "i",
#     "you", "my", "your", "which", "when", "who", "with", "for", "and", "of",
#     "to", "hello", "hi", "thanks", "thank", "please", "hours", "appointment",
#     "need", "want", "should", "bring", "open", "available", "department",
#     "examinations", "exam", "exams", "it", "there", "this", "that", "me",
#     "ultrasound", "ct", "mri", "xray", "x-ray", "results", "preparation",
#     "cost", "price", "hospital", "radiology",
# }

# COMMANDES_LANGUE = {
#     "wolof": "Wolof",
#     "français": "Français",
#     "francais": "Français",
#     "french": "Français",
#     "anglais": "English",
#     "english": "English",
# }

# CONFIRMATIONS = {
#     "Wolof": "Waaw, dinaa la tontu ci **wolof** ci saa si. Laajal sa laaj ci serwiisu radiologie.",
#     "Français": "Parfait, je vous répondrai directement en **français**. Posez votre question sur le service de radiologie.",
#     "English": "Understood, I will answer directly in **English**. Ask your question about the radiology department.",
# }


# def mots(texte: str) -> list[str]:
#     return re.findall(r"[\w'’\-àâäçéèêëîïôöùûüÿñœ]+", texte.lower())


# def commande_langue(texte: str) -> str | None:
#     tokens = mots(texte)
#     if 0 < len(tokens) <= 3:
#         for tok in tokens:
#             if tok in COMMANDES_LANGUE:
#                 return COMMANDES_LANGUE[tok]
#     return None


# def detecter_langue(texte: str, langue_precedente: str = "Français") -> str:
#     """
#     Détecte le Wolof normal (même avec mots français/anglais courants),
#     le Français ou l'English.
#     """
#     texte_min = texte.lower().strip()
#     tokens = mots(texte_min)

#     if not tokens:
#         return langue_precedente

#     # Indices très clairs de wolof parlé
#     if re.search(
#         r"[ñëà]|jàmm|jërëjëf|asalaamaalekum|ubbeeku|laajal|serwiis|"
#         r"\b(dama|bëgg|begg|nanga|naka|waxtu|kayit|ekografi|lopitaal|"
#         r"waaw|deedeet|déedéet|mën|men|lañuy|lanuy|dinaa|ana)\b",
#         texte_min,
#     ):
#         return "Wolof"

#     sw = sum(2.5 for m in tokens if m in MOTS_WOLOF_FORTS) + sum(
#         0.6 for m in tokens if m in MOTS_WOLOF_FAIBLES
#     )
#     sf = sum(1.0 for m in tokens if m in MOTS_FR)
#     se = sum(1.0 for m in tokens if m in MOTS_EN)

#     if re.search(r"[çèùêôéîï]", texte_min):
#         sf += 1.5

#     if re.search(r"\b(i'm|i am|can i|do you|what is|where is|how do)\b", texte_min):
#         se += 2.0

#     # Le wolof parlé intègre souvent des noms français (scanner, radio, rendez-vous...)
#     if sw >= 1.5 and sw >= sf * 0.75 and sw >= se:
#         return "Wolof"

#     scores = {"Wolof": sw, "Français": sf, "English": se}
#     meilleure = max(scores, key=scores.get)

#     if scores[meilleure] > 0:
#         return meilleure

#     return langue_precedente


# # =====================================================
# # 4. TEXTES DE L'INTERFACE
# # =====================================================
# TEXTES = {
#     "Français": {
#         "welcome": "Bienvenue au service de radiologie — RadiologyAi",
#         "intro": "Orientation rapide, préparation aux examens, horaires et documents à prévoir.",
#         "chat": "Échange en direct avec RadiologyAi",
#         "suggestions": "✨ Questions fréquentes des patients",
#         "clear": "🗑️ Nouvelle discussion",
#         "download": "⬇️ Exporter l'échange",
#         "disclaimer": "Information d'orientation uniquement. RadiologyAi ne remplace pas un médecin radiologue et n'établit aucun diagnostic médical.",
#         "thinking": "Consultation des documents du service de radiologie...",
#         "offline": "Le moteur d'assistance est momentanément indisponible. Veuillez réessayer ou vous adresser à l'accueil de la radiologie.",
#         "no_answer": "Aucune réponse n'a pu être générée. Merci de reformuler votre question.",
#         "online": "Moteur RAG opérationnel",
#         "offline_short": "Moteur RAG hors ligne",
#         "lang_badge": "Langue détectée : Français",
#         "quick": [
#             "Quels sont les horaires d'ouverture de la radiologie ?",
#             "Quels documents dois-je apporter pour mon examen ?",
#             "Comment se préparer à une échographie ou un scanner ?",
#             "Où se situe le service de radiologie ?",
#         ],
#     },
#     "Wolof": {
#         "welcome": "Dalal ak jàmm ci serwiisu radiologie — RadiologyAi",
#         "intro": "Jàppale bu gaaw ci waxtuy ubbiku, waajtaayoo examen, kayit yi ak barab bi.",
#         "chat": "Waxtaan ak RadiologyAi",
#         "suggestions": "✨ Laaj yi ñu gëna faral di laaj",
#         "clear": "🗑️ Waxtaan bu bees",
#         "download": "⬇️ Yebbi waxtaan wi",
#         "disclaimer": "Xibaar ngir gindi rekk. RadiologyAi du wuutu doktoor te du def diagnoos.",
#         "thinking": "Maa ngi seet ci kayiti serwiisu radiologie bi...",
#         "offline": "Serwiis bi amul léegi. Jéemaatal ci kanam tuuti walla nga dem ci accueil radiologie.",
#         "no_answer": "Manul naa tontu. Jéemaatal di laaj ci beneen anam.",
#         "online": "Moteur RAG dafa ubbiku",
#         "offline_short": "Moteur RAG dafa tëju",
#         "lang_badge": "Làkk wi : Wolof",
#         "quick": [
#             "Ban waxtu la serwiisu radiologie di ubbeeku ?",
#             "Yan kayit laa war a indi ngir sama examen ?",
#             "Naka laay waajtaayoo ngir ekografi walla scanner ?",
#             "Ana la serwiisu radiologie nekk ?",
#         ],
#     },
#     "English": {
#         "welcome": "Welcome to Radiology — RadiologyAi",
#         "intro": "Instant guidance on opening hours, exam preparation, required documents, and location.",
#         "chat": "Live conversation with RadiologyAi",
#         "suggestions": "✨ Frequent patient questions",
#         "clear": "🗑️ New chat",
#         "download": "⬇️ Export transcript",
#         "disclaimer": "General guidance only. RadiologyAi does not replace a radiologist or healthcare professional and does not provide medical diagnoses.",
#         "thinking": "Searching radiology department knowledge base...",
#         "offline": "The assistant service is temporarily unavailable. Please try again later or contact the radiology front desk.",
#         "no_answer": "I could not generate a response. Please rephrase your question.",
#         "online": "RAG engine online",
#         "offline_short": "RAG engine offline",
#         "lang_badge": "Detected language: English",
#         "quick": [
#             "What are the radiology department opening hours?",
#             "Which documents should I bring for my exam?",
#             "How do I prepare for an ultrasound or CT scan?",
#             "Where is the radiology department located?",
#         ],
#     },
# }

# PLACEHOLDER = "Bindal ci Wolof, écrivez en Français ou write in English...  ✍️"

# MESSAGE_ACCUEIL = (
#     "👋 **Asalaamaalekum !** Maa ngi tudd **RadiologyAi**. Bindal ci **wolof** ci saa si.\n\n"
#     "👋 **Bonjour !** Je suis **RadiologyAi**. Écrivez directement en **français**.\n\n"
#     "👋 **Hello!** I am **RadiologyAi**. Write directly in **English**."
# )


# # =====================================================
# # 5. GRAND ROBOT BLEU DE NUIT FONCÉ (YEUX QUI CLIGNOTENT)
# # =====================================================
# ROBOT_SVG = """
# <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 295" width="{size}" height="{size}" role="img" aria-label="Grand robot bleu de nuit foncé RadiologyAi">
#   <style>
#     .rb-eye {{ transform-box: fill-box; transform-origin: center; animation: rb-blink 3.6s infinite; }}
#     .rb-eye2 {{ animation-delay: 0.03s; }}
#     .rb-pupil {{ animation: rb-glint 3.6s infinite; }}
#     .rb-ant {{ animation: rb-pulse 1.8s ease-in-out infinite; }}
#     .rb-bot {{ {float_anim} }}
#     .rb-scan {{ animation: rb-scan 3.2s ease-in-out infinite; }}
#     .rb-wave {{ transform-origin: 188px 186px; animation: rb-wave 2.5s ease-in-out infinite; }}
#     .rb-shadow {{ transform-box: fill-box; transform-origin: center; animation: rb-shadow 3.5s ease-in-out infinite; }}
#     .rb-core {{ animation: rb-pulse 2s ease-in-out infinite; }}
#     @keyframes rb-blink {{ 0%,88%,100% {{ transform: scaleY(1); }} 92%,95% {{ transform: scaleY(0.06); }} }}
#     @keyframes rb-glint {{ 0%,88%,100% {{ opacity: 1; }} 92%,95% {{ opacity: 0; }} }}
#     @keyframes rb-pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
#     @keyframes rb-float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-7px); }} }}
#     @keyframes rb-scan {{ 0%,100% {{ opacity: 0.12; }} 50% {{ opacity: 0.65; }} }}
#     @keyframes rb-wave {{ 0%,100% {{ transform: rotate(-6deg); }} 50% {{ transform: rotate(20deg); }} }}
#     @keyframes rb-shadow {{ 0%,100% {{ transform: scale(1); opacity: 0.42; }} 50% {{ transform: scale(0.86); opacity: 0.24; }} }}
#   </style>
#   <defs>
#     <linearGradient id="rbNightHead" x1="0" y1="0" x2="0" y2="1">
#       <stop offset="0" stop-color="#132952"/><stop offset="0.55" stop-color="#091630"/><stop offset="1" stop-color="#040b1a"/>
#     </linearGradient>
#     <linearGradient id="rbNightBody" x1="0" y1="0" x2="0" y2="1">
#       <stop offset="0" stop-color="#0f2347"/><stop offset="1" stop-color="#030917"/>
#     </linearGradient>
#     <radialGradient id="rbEyeGlow" cx="0.45" cy="0.38" r="0.62">
#       <stop offset="0" stop-color="#ffffff"/><stop offset="0.42" stop-color="#7dd3fc"/><stop offset="1" stop-color="#0284c7"/>
#     </radialGradient>
#   </defs>
#   <ellipse class="rb-shadow" cx="130" cy="280" rx="58" ry="9" fill="#000000"/>
#   <g class="rb-bot">
#     <line x1="130" y1="26" x2="130" y2="54" stroke="#38bdf8" stroke-width="6" stroke-linecap="round"/>
#     <circle class="rb-ant" cx="130" cy="19" r="10" fill="#7dd3fc"/>
#     <rect x="38" y="88" width="15" height="50" rx="7.5" fill="#0c1e3e" stroke="#38bdf8" stroke-width="2"/>
#     <rect x="207" y="88" width="15" height="50" rx="7.5" fill="#0c1e3e" stroke="#38bdf8" stroke-width="2"/>
#     <rect x="54" y="54" width="152" height="114" rx="40" fill="url(#rbNightHead)" stroke="#38bdf8" stroke-width="3.5"/>
#     <rect x="72" y="74" width="116" height="72" rx="26" fill="#020712" stroke="#1e3a8a" stroke-width="2"/>
#     <rect class="rb-scan" x="80" y="80" width="100" height="8" rx="4" fill="#38bdf8"/>
#     <g class="rb-eye">
#       <ellipse cx="105" cy="108" rx="15" ry="18" fill="url(#rbEyeGlow)"/>
#       <circle class="rb-pupil" cx="100" cy="102" r="4.5" fill="#ffffff"/>
#     </g>
#     <g class="rb-eye rb-eye2">
#       <ellipse cx="155" cy="108" rx="15" ry="18" fill="url(#rbEyeGlow)"/>
#       <circle class="rb-pupil" cx="150" cy="102" r="4.5" fill="#ffffff"/>
#     </g>
#     <path d="M111 132 Q130 144 149 132" fill="none" stroke="#7dd3fc" stroke-width="4.5" stroke-linecap="round"/>
#     <rect x="84" y="174" width="92" height="76" rx="24" fill="url(#rbNightBody)" stroke="#38bdf8" stroke-width="3"/>
#     <rect x="124" y="188" width="12" height="34" rx="3" fill="#ffffff"/>
#     <rect x="113" y="199" width="34" height="12" rx="3" fill="#ffffff"/>
#     <circle class="rb-core" cx="130" cy="234" r="5.5" fill="#38bdf8"/>
#     <rect x="60" y="182" width="15" height="50" rx="7.5" fill="#0c1e3e" stroke="#38bdf8" stroke-width="2"/>
#     <g class="rb-wave">
#       <rect x="181" y="178" width="15" height="52" rx="7.5" fill="#0c1e3e" stroke="#38bdf8" stroke-width="2"/>
#       <circle cx="188.5" cy="234" r="10.5" fill="#091630" stroke="#7dd3fc" stroke-width="3"/>
#     </g>
#   </g>
# </svg>
# """


# def robot_html(size: int = 160, flotte: bool = True) -> str:
#     anim = "animation: rb-float 3.5s ease-in-out infinite;" if flotte else ""
#     svg = ROBOT_SVG.format(size=size, float_anim=anim)
#     return " ".join(svg.split())


# def avatar_robot() -> str:
#     try:
#         chemin = Path(__file__).parent / "robot_night_avatar.svg"
#         chemin.write_text(robot_html(160, flotte=False), encoding="utf-8")
#         return str(chemin)
#     except Exception:
#         return "🤖"


# AVATAR_BOT = avatar_robot()


# # =====================================================
# # 6. DESIGN BLEU DE NUIT FONCÉ + VERT FONCÉ + BLANC
# # =====================================================
# st.markdown(
#     """
#     <style>
#     #MainMenu, footer { visibility: hidden; }

#     .stApp {
#         background:
#             radial-gradient(circle at 14% 10%, rgba(56,189,248,0.16) 0%, transparent 40%),
#             radial-gradient(circle at 88% 16%, rgba(6,95,70,0.28) 0%, transparent 38%),
#             linear-gradient(rgba(148,163,184,0.035) 1px, transparent 1px),
#             linear-gradient(90deg, rgba(148,163,184,0.035) 1px, transparent 1px),
#             linear-gradient(180deg, #020611 0%, #050f24 55%, #071936 100%);
#         background-size: auto, auto, 44px 44px, 44px 44px, auto;
#         background-attachment: fixed;
#     }

#     .main .block-container {
#         max-width: 1140px;
#         padding-top: 1.4rem;
#         padding-bottom: 6rem;
#     }

#     .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label,
#     .stApp span, .stApp li, .stApp div {
#         color: #ffffff;
#     }

#     [data-testid="stSidebar"] {
#         background: linear-gradient(180deg, #030917 0%, #052e22 100%);
#         border-right: 1px solid rgba(110,231,183,0.28);
#     }

#     /* ---------- Héros Bleu de Nuit Foncé & Vert Foncé ---------- */
#     .hero {
#         position: relative;
#         overflow: hidden;
#         display: flex;
#         align-items: center;
#         gap: 42px;
#         background: linear-gradient(135deg, rgba(3,11,28,0.95) 0%, rgba(6,54,40,0.88) 100%);
#         border: 1px solid rgba(125,211,252,0.38);
#         border-radius: 28px;
#         padding: 32px 42px;
#         margin-bottom: 22px;
#         box-shadow: 0 24px 64px rgba(0,0,0,0.68),
#                     0 0 44px rgba(14,165,233,0.16),
#                     inset 0 0 48px rgba(6,95,70,0.22);
#     }
#     .hero::before {
#         content: "";
#         position: absolute;
#         width: 440px;
#         height: 440px;
#         right: -130px;
#         top: -170px;
#         background: radial-gradient(circle, rgba(56,189,248,0.22), transparent 68%);
#         animation: glow 6s ease-in-out infinite;
#     }
#     @keyframes glow {
#         0%,100% { opacity: 0.45; transform: scale(1); }
#         50% { opacity: 0.95; transform: scale(1.12); }
#     }
#     .hero-robot {
#         position: relative;
#         flex: 0 0 auto;
#         line-height: 0;
#         background: radial-gradient(circle, rgba(2,132,199,0.20) 0%, rgba(3,10,24,0.85) 72%);
#         border: 1px solid rgba(125,211,252,0.30);
#         border-radius: 26px;
#         padding: 12px;
#         filter: drop-shadow(0 0 26px rgba(56,189,248,0.38));
#     }
#     .hero-text { position: relative; }
#     .hero-kicker {
#         display: inline-block;
#         font-size: 0.82rem;
#         font-weight: 700;
#         letter-spacing: 1.1px;
#         text-transform: uppercase;
#         color: #a7f3d0 !important;
#         background: rgba(5,56,40,0.85);
#         border: 1px solid rgba(110,231,183,0.40);
#         padding: 5px 14px;
#         border-radius: 999px;
#         margin-bottom: 12px;
#     }
#     .hero h1 {
#         margin: 0 0 8px 0;
#         font-size: 3.3rem;
#         font-weight: 800;
#         letter-spacing: 0.4px;
#         line-height: 1.06;
#         color: #ffffff !important;
#     }
#     .hero p {
#         margin: 0 0 16px 0;
#         color: #e2e8f0 !important;
#         font-size: 1.15rem;
#     }
#     .badges span {
#         display: inline-block;
#         margin: 0 8px 6px 0;
#         padding: 6px 16px;
#         border-radius: 999px;
#         font-size: 0.9rem;
#         font-weight: 600;
#         background: #053828;
#         border: 1px solid rgba(110,231,183,0.45);
#         color: #ffffff !important;
#     }
#     .status {
#         display: inline-block;
#         margin-top: 10px;
#         padding: 6px 16px;
#         border-radius: 999px;
#         font-size: 0.9rem;
#         font-weight: 600;
#         background: #020817;
#         border: 1px solid rgba(125,211,252,0.35);
#         color: #ffffff !important;
#     }
#     .dot {
#         display: inline-block;
#         width: 10px;
#         height: 10px;
#         border-radius: 50%;
#         margin-right: 8px;
#         animation: dotpulse 1.5s infinite;
#     }
#     .dot.on { background: #34d399; box-shadow: 0 0 12px #34d399; }
#     .dot.off { background: #f59e0b; box-shadow: 0 0 12px #f59e0b; }
#     @keyframes dotpulse {
#         0%,100% { opacity: 1; }
#         50% { opacity: 0.35; }
#     }

#     @media (max-width: 820px) {
#         .hero { flex-direction: column; text-align: center; padding: 26px 20px; gap: 18px; }
#         .hero h1 { font-size: 2.4rem; }
#     }

#     /* ---------- Bandeau Avertissement Vert Foncé ---------- */
#     .notice {
#         background: #042f22;
#         border: 1px solid rgba(110,231,183,0.40);
#         border-left: 5px solid #10b981;
#         color: #ffffff !important;
#         padding: 13px 18px;
#         border-radius: 12px;
#         margin: 14px 0 22px 0;
#         font-size: 0.95rem;
#     }

#     /* ---------- Boutons Vert Foncé / Bleu Nuit ---------- */
#     div.stButton > button, div.stDownloadButton > button {
#         border-radius: 14px;
#         min-height: 50px;
#         font-weight: 600;
#         color: #ffffff !important;
#         background: linear-gradient(135deg, #042f22 0%, #064e3b 100%);
#         border: 1px solid rgba(110,231,183,0.48);
#         box-shadow: 0 6px 18px rgba(0,0,0,0.42);
#         transition: all 0.2s ease;
#     }
#     div.stButton > button:hover, div.stDownloadButton > button:hover {
#         transform: translateY(-2px);
#         background: linear-gradient(135deg, #064e3b 0%, #047857 100%);
#         box-shadow: 0 10px 26px rgba(16,185,129,0.28);
#         border-color: #ffffff;
#         color: #ffffff !important;
#     }
#     div.stDownloadButton > button:disabled { opacity: 0.42; }

#     /* ---------- Bulles de Conversation ---------- */
#     [data-testid="stChatMessage"] {
#         background: rgba(4, 15, 36, 0.90);
#         border: 1px solid rgba(125,211,252,0.26);
#         border-radius: 20px;
#         padding: 16px 20px;
#         margin-bottom: 14px;
#         box-shadow: 0 8px 24px rgba(0,0,0,0.35);
#     }
#     [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
#         background: rgba(5, 56, 40, 0.85);
#         border-color: rgba(110,231,183,0.48);
#     }
#     [data-testid="stChatMessage"] p,
#     [data-testid="stChatMessage"] li,
#     [data-testid="stChatMessage"] strong {
#         color: #ffffff !important;
#         font-size: 1.04rem;
#         line-height: 1.62;
#     }
#     [data-testid="stChatMessage"] img {
#         border-radius: 50%;
#         background: #030b1c;
#         border: 1px solid rgba(125,211,252,0.55);
#         padding: 2px;
#     }

#     /* ---------- Zone de Saisie : écriture noir foncé bien visible ---------- */
#     [data-testid="stChatInput"],
#     [data-testid="stChatInput"] > div,
#     [data-testid="stChatInput"] > div > div {
#         background: #f8fafc !important;
#         border-radius: 18px !important;
#         border: 2px solid #10b981 !important;
#         box-shadow: 0 0 28px rgba(6, 95, 70, 0.42) !important;
#     }
#     [data-testid="stChatInput"] textarea,
#     [data-testid="stChatInput"] textarea:focus,
#     [data-testid="stChatInput"] input {
#         color: #050811 !important;
#         -webkit-text-fill-color: #050811 !important;
#         caret-color: #050811 !important;
#         background: transparent !important;
#         font-weight: 600 !important;
#     }
#     [data-testid="stChatInput"] textarea::placeholder,
#     [data-testid="stChatInput"] input::placeholder {
#         color: #334155 !important;
#         -webkit-text-fill-color: #334155 !important;
#         opacity: 1 !important;
#     }
#     [data-testid="stChatInput"] button {
#         color: #050811 !important;
#         background: transparent !important;
#     }
#     [data-testid="stBottom"] > div {
#         background: transparent !important;
#     }

#     hr { border-color: rgba(148,163,184,0.22) !important; }
#     .stAlert { border-radius: 14px; }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )


# # =====================================================
# # 7. SESSION & PRÉCHAUFFAGE
# # =====================================================
# if "messages" not in st.session_state:
#     st.session_state.messages = []
# if "suggestion_selectionnee" not in st.session_state:
#     st.session_state.suggestion_selectionnee = None
# if "langue_courante" not in st.session_state:
#     st.session_state.langue_courante = "Français"
# if "mode_langue" not in st.session_state:
#     st.session_state.mode_langue = "Auto"

# if ERREUR_IMPORT is None:
#     try:
#         moteur_disponible = bool(service_pret())
#         if moteur_disponible and callable(prechauffer):
#             prechauffer()
#     except Exception:
#         moteur_disponible = False
# else:
#     moteur_disponible = False

# langue_affichee = st.session_state.langue_courante
# t = TEXTES[langue_affichee]
# etat_classe = "on" if moteur_disponible else "off"
# etat_texte = t["online"] if moteur_disponible else t["offline_short"]


# # =====================================================
# # 8. BARRE LATÉRALE
# # =====================================================
# with st.sidebar:
#     st.markdown("### 🏥 Pôle Radiologie")
#     choix_langue = st.selectbox(
#         "Langue de réponse",
#         options=["Auto", "Wolof", "Français", "English"],
#         index=["Auto", "Wolof", "Français", "English"].index(st.session_state.mode_langue),
#     )
#     st.session_state.mode_langue = choix_langue
#     if choix_langue != "Auto":
#         st.session_state.langue_courante = choix_langue
#         langue_affichee = choix_langue
#         t = TEXTES[langue_affichee]

#     st.markdown(f"**{t['lang_badge']}**")
#     st.markdown(f"**Statut :** {etat_texte}")
#     st.markdown(f"**Messages échangés :** {len(st.session_state.messages)}")


# # =====================================================
# # 9. EN-TÊTE AVEC GRAND ROBOT BLEU DE NUIT FONCÉ
# # =====================================================
# st.markdown(
#     f"""<div class="hero">
#     <div class="hero-robot">{robot_html(270)}</div>
#     <div class="hero-text">
#         <div class="hero-kicker">SERVICE DE RADIOLOGIE • HÔPITAL RÉGIONAL DE THIÈS</div>
#         <h1>RadiologyAi</h1>
#         <p>Assistant conversationnel multilingue du service de radiologie</p>
#         <div class="badges"><span>🇸🇳 Wolof</span><span>🇫🇷 Français</span><span>🇬🇧 English</span></div>
#         <div class="status"><span class="dot {etat_classe}"></span>{etat_texte}</div>
#     </div>
# </div>""",
#     unsafe_allow_html=True,
# )

# if ERREUR_IMPORT is not None:
#     st.error(
#         "Impossible de charger chatbot.py. "
#         "Vérifiez que ce fichier est présent dans le même dossier que l'application."
#     )
#     with st.expander("Détails techniques de l'import"):
#         st.code(str(ERREUR_IMPORT))


# # =====================================================
# # 10. ACCUEIL ET AVERTISSEMENT
# # =====================================================
# st.subheader(t["welcome"])
# st.write(t["intro"])
# st.markdown(f'<div class="notice">ℹ️ {t["disclaimer"]}</div>', unsafe_allow_html=True)


# # =====================================================
# # 11. QUESTIONS FRÉQUENTES
# # =====================================================
# st.subheader(t["suggestions"])
# colonnes = st.columns(2)
# for index, suggestion in enumerate(t["quick"]):
#     with colonnes[index % 2]:
#         if st.button(
#             suggestion,
#             key=f"suggestion_{langue_affichee}_{index}",
#             use_container_width=True,
#         ):
#             st.session_state.suggestion_selectionnee = suggestion


# # =====================================================
# # 12. ACTIONS (EFFACER / EXPORTER)
# # =====================================================
# col_effacer, col_telecharger = st.columns(2)

# with col_effacer:
#     if st.button(t["clear"], use_container_width=True):
#         st.session_state.messages = []
#         st.session_state.suggestion_selectionnee = None
#         st.rerun()

# with col_telecharger:
#     contenu = []
#     for message in st.session_state.messages:
#         role = "Patient" if message["role"] == "user" else "RadiologyAi"
#         contenu.append(f"[{role}]\n{message['content']}")
#     st.download_button(
#         label=t["download"],
#         data="\n\n".join(contenu) or "Aucun échange enregistré.",
#         file_name=f"radiologyai_conversation_{datetime.now():%Y%m%d_%H%M}.txt",
#         mime="text/plain",
#         use_container_width=True,
#         disabled=not bool(st.session_state.messages),
#     )


# # =====================================================
# # 13. HISTORIQUE DE CONVERSATION
# # =====================================================
# st.divider()
# st.subheader(t["chat"])

# if not st.session_state.messages:
#     with st.chat_message("assistant", avatar=AVATAR_BOT):
#         st.markdown(MESSAGE_ACCUEIL)

# for message in st.session_state.messages:
#     avatar = AVATAR_BOT if message["role"] == "assistant" else "🧑"
#     with st.chat_message(message["role"], avatar=avatar):
#         st.markdown(message["content"])


# # =====================================================
# # 14. SAISIE ET RÉPONSE DIRECTE DANS LA LANGUE DU PATIENT
# # =====================================================
# question_saisie = st.chat_input(PLACEHOLDER)
# question = question_saisie if question_saisie is not None else st.session_state.suggestion_selectionnee
# st.session_state.suggestion_selectionnee = None

# if question:
#     st.session_state.messages.append({"role": "user", "content": question})
#     with st.chat_message("user", avatar="🧑"):
#         st.markdown(question)

#     langue_demandee = commande_langue(question)

#     if langue_demandee:
#         st.session_state.langue_courante = langue_demandee
#         st.session_state.mode_langue = langue_demandee
#         reponse = CONFIRMATIONS[langue_demandee]
#         with st.chat_message("assistant", avatar=AVATAR_BOT):
#             st.markdown(reponse)
#     else:
#         if st.session_state.mode_langue == "Auto":
#             langue_detectee = detecter_langue(question, st.session_state.langue_courante)
#         else:
#             langue_detectee = st.session_state.mode_langue

#         st.session_state.langue_courante = langue_detectee
#         td = TEXTES[langue_detectee]
#         langue_rag = LANGUES[langue_detectee]

#         with st.chat_message("assistant", avatar=AVATAR_BOT):
#             if ask_ai_stream is None:
#                 reponse = td["offline"]
#                 st.error(reponse)
#             else:
#                 try:
#                     with st.spinner(td["thinking"]):
#                         resultat = st.write_stream(
#                             ask_ai_stream(question, langue=langue_rag)
#                         )
#                     if isinstance(resultat, str) and resultat.strip():
#                         reponse = resultat
#                     else:
#                         reponse = td["no_answer"]
#                         st.warning(reponse)
#                 except Exception as erreur:
#                     reponse = td["offline"]
#                     st.error(reponse)
#                     with st.expander("Détails techniques"):
#                         st.code(str(erreur))

#     st.session_state.messages.append({"role": "assistant", "content": reponse})
#     st.rerun()


# # =====================================================
# # 15. PIED DE PAGE
# # =====================================================
# st.divider()
# st.caption(
#     "RadiologyAi — Assistant d'orientation pour le service de radiologie de l'hôpital régional de Thiès. "
#     "Les informations affichées doivent être validées par l'équipe médicale et d'accueil."
# )
# Fin 
# Nouveau
# import base64
# import re
# from datetime import datetime
# from pathlib import Path

# import streamlit as st

# # =====================================================
# # 1. MOTEUR RAG (chatbot.py)  — inchangé
# # =====================================================
# try:
#     from chatbot import ask_ai_stream, prechauffer, service_pret
#     ERREUR_IMPORT = None
# except Exception as erreur:
#     ask_ai_stream = None
#     prechauffer = None
#     ERREUR_IMPORT = erreur

#     def service_pret():
#         return False


# # =====================================================
# # 2. CONFIGURATION
# # =====================================================
# NOM_BOT = "MediBot"
# NOM_HOPITAL = "Hôpital Régional de Thiès"
# NOM_UTILISATEUR = "Ibrahima Dieng"   # affiché en haut à droite
# DOSSIER = Path(__file__).parent

# st.set_page_config(
#     page_title=f"{NOM_BOT} — {NOM_HOPITAL}",
#     page_icon="🩺",
#     layout="wide",
#     initial_sidebar_state="expanded",
# )

# LANGUES = {"Wolof": "wolof", "Français": "français", "English": "anglais"}

# # =====================================================
# # 3. DÉTECTION DE LANGUE (Wolof / Français / English)
# # =====================================================
# MOTS_WOLOF_FORTS = {
#     "wolof", "nanga", "def", "naka", "jàmm", "jamm", "jërëjëf", "jerejef", "dama", "bëgg",
#     "begg", "laaj", "laajal", "serwiis", "kayit", "yan", "ban", "waxtu", "lañuy", "lanuy",
#     "fii", "ubbeeku", "ubbi", "tontu", "waaw", "deedeet", "déedéet", "ñu", "dëkk", "toog",
#     "jàppale", "jappale", "yoon", "fekk", "nekk", "nekkul", "ndax", "léegi", "legi",
#     "asalaamaalekum", "salaam", "maalekum", "lii", "loolu", "lan", "walla", "mbaa", "rekk",
#     "mën", "men", "dafa", "amul", "xam", "xamul", "ngi", "maa", "kaay", "dem", "indi",
#     "xibaar", "doktoor", "jëm", "fan", "foo", "lu", "dinaa", "dina", "ekografi", "lopitaal",
#     "ana", "ngir", "sama", "suñu", "sunu", "nan", "nuyoo", "nuyo", "sant", "sante",
# }
# MOTS_WOLOF_FAIBLES = {"bi", "yi", "ci", "ak", "sa", "am", "la", "na", "di", "du", "bu", "su"}
# MOTS_FR = {
#     "le", "la", "les", "des", "du", "de", "un", "une", "est", "sont", "je", "vous", "nous",
#     "quel", "quels", "quelle", "quelles", "où", "ou", "et", "pour", "dans", "avec", "sur",
#     "que", "qui", "quoi", "comment", "combien", "puis", "peut", "bonjour", "salut", "bonsoir",
#     "merci", "horaires", "service", "services", "examens", "examen", "documents", "apporter",
#     "rendez-vous", "faut", "dois", "il", "elle", "au", "aux", "ce", "cette", "mon", "ma",
#     "mes", "radiologie", "est-ce", "ai", "suis", "veux", "voudrais", "besoin", "échographie",
#     "echographie", "scanner", "irm", "préparation", "preparation", "résultats", "resultats",
#     "hôpital", "hopital", "faire", "tarif", "tarifs", "ouvert", "ouverture", "fermeture",
#     "svp", "s'il", "plaît", "conseils", "santé", "nos",
# }
# MOTS_EN = {
#     "the", "is", "are", "what", "where", "how", "do", "does", "can", "i", "you", "my", "your",
#     "which", "when", "who", "with", "for", "and", "of", "to", "hello", "hi", "thanks", "thank",
#     "please", "hours", "appointment", "need", "want", "should", "bring", "open", "available",
#     "department", "examinations", "exam", "exams", "it", "there", "this", "that", "me",
#     "ultrasound", "ct", "mri", "xray", "x-ray", "results", "preparation", "cost", "price",
#     "hospital", "radiology",
# }
# COMMANDES_LANGUE = {
#     "wolof": "Wolof", "français": "Français", "francais": "Français", "french": "Français",
#     "anglais": "English", "english": "English",
# }
# CONFIRMATIONS = {
#     "Wolof": "Waaw, dinaa la tontu ci **wolof** ci saa si. Laajal sa laaj ci serwiisu radiologie.",
#     "Français": "Parfait, je vous répondrai directement en **français**. Posez votre question sur le service de radiologie.",
#     "English": "Understood, I will answer directly in **English**. Ask your question about the radiology department.",
# }
# MESSAGES_ERREUR = {
#     "Français": {
#         "offline": "Le moteur d'assistance est momentanément indisponible. Veuillez réessayer ou vous adresser à l'accueil de la radiologie.",
#         "no_answer": "Aucune réponse n'a pu être générée. Merci de reformuler votre question.",
#         "thinking": "Consultation des documents du service de radiologie...",
#     },
#     "Wolof": {
#         "offline": "Serwiis bi amul léegi. Jéemaatal ci kanam tuuti walla nga dem ci accueil radiologie.",
#         "no_answer": "Manul naa tontu. Jéemaatal di laaj ci beneen anam.",
#         "thinking": "Maa ngi seet ci kayiti serwiisu radiologie bi...",
#     },
#     "English": {
#         "offline": "The assistant service is temporarily unavailable. Please try again later or contact the radiology front desk.",
#         "no_answer": "I could not generate a response. Please rephrase your question.",
#         "thinking": "Searching radiology department knowledge base...",
#     },
# }


# def mots(texte: str) -> list[str]:
#     return re.findall(r"[\w'’\-àâäçéèêëîïôöùûüÿñœ]+", texte.lower())


# def commande_langue(texte: str) -> str | None:
#     tokens = mots(texte)
#     if 0 < len(tokens) <= 3:
#         for tok in tokens:
#             if tok in COMMANDES_LANGUE:
#                 return COMMANDES_LANGUE[tok]
#     return None


# def detecter_langue(texte: str, langue_precedente: str = "Français") -> str:
#     texte_min = texte.lower().strip()
#     tokens = mots(texte_min)
#     if not tokens:
#         return langue_precedente

#     if re.search(
#         r"[ñëà]|jàmm|jërëjëf|asalaamaalekum|ubbeeku|laajal|serwiis|"
#         r"\b(dama|bëgg|begg|nanga|naka|waxtu|kayit|ekografi|lopitaal|"
#         r"waaw|deedeet|déedéet|mën|men|lañuy|lanuy|dinaa|ana)\b",
#         texte_min,
#     ):
#         return "Wolof"

#     sw = sum(2.5 for m in tokens if m in MOTS_WOLOF_FORTS) + sum(0.6 for m in tokens if m in MOTS_WOLOF_FAIBLES)
#     sf = sum(1.0 for m in tokens if m in MOTS_FR)
#     se = sum(1.0 for m in tokens if m in MOTS_EN)
#     if re.search(r"[çèùêôéîï]", texte_min):
#         sf += 1.5
#     if re.search(r"\b(i'm|i am|can i|do you|what is|where is|how do)\b", texte_min):
#         se += 2.0
#     if sw >= 1.5 and sw >= sf * 0.75 and sw >= se:
#         return "Wolof"

#     scores = {"Wolof": sw, "Français": sf, "English": se}
#     meilleure = max(scores, key=scores.get)
#     return meilleure if scores[meilleure] > 0 else langue_precedente


# # =====================================================
# # 4. IMAGES (robot, utilisateur, logo, photo de l'hôpital)
# # =====================================================
# ROBOT_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120">
# <style>.oeil{transform-box:fill-box;transform-origin:center;animation:cl 3s infinite}@keyframes cl{0%,86%,100%{transform:scaleY(1)}90%,94%{transform:scaleY(0.05)}}</style>
# <circle cx="60" cy="60" r="60" fill="#d6e8fb"/>
# <line x1="60" y1="22" x2="60" y2="32" stroke="#4b8fe2" stroke-width="3" stroke-linecap="round"/>
# <circle cx="60" cy="20" r="4" fill="#4b8fe2"/>
# <rect x="28" y="32" width="64" height="48" rx="22" fill="#ffffff" stroke="#b9d3f2" stroke-width="2"/>
# <rect x="36" y="40" width="48" height="32" rx="14" fill="#101a33"/>
# <g class="oeil"><ellipse cx="49" cy="55" rx="9" ry="11.5" fill="#38bdf8"/><circle cx="46" cy="50" r="3.4" fill="#ffffff"/></g>
# <g class="oeil"><ellipse cx="71" cy="55" rx="9" ry="11.5" fill="#38bdf8"/><circle cx="68" cy="50" r="3.4" fill="#ffffff"/></g>
# <path d="M54 68 Q60 71.5 66 68" fill="none" stroke="#38bdf8" stroke-width="2.4" stroke-linecap="round"/>
# <path d="M38 86 Q60 80 82 86 L86 112 Q60 120 34 112 Z" fill="#ffffff" stroke="#b9d3f2" stroke-width="2"/>
# <path d="M50 88 Q60 104 70 88" fill="none" stroke="#4b8fe2" stroke-width="2.5"/>
# </svg>"""

# USER_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120">
# <circle cx="60" cy="60" r="60" fill="#d6e8fb"/>
# <circle cx="60" cy="48" r="16" fill="#1d5fd0"/>
# <path d="M28 94 Q60 58 92 94 Q60 108 28 94 Z" fill="#1d5fd0"/>
# </svg>"""


# def ecrire_avatar(nom: str, svg: str, defaut: str) -> str:
#     try:
#         chemin = DOSSIER / nom
#         chemin.write_text(" ".join(svg.split()), encoding="utf-8")
#         return str(chemin)
#     except Exception:
#         return defaut


# AVATAR_BOT = ecrire_avatar("medibot_avatar.svg", ROBOT_SVG, "🤖")
# AVATAR_USER = (str(DOSSIER / "ibrahima.jpg") if (DOSSIER / "ibrahima.jpg").exists()
#                else ecrire_avatar("user_avatar.svg", USER_SVG, "🧑"))


# def image_b64(*noms: str) -> str | None:
#     """Cherche une image (hopital.jpg, logo.png...) à côté d'app.py."""
#     for nom in noms:
#         chemin = DOSSIER / nom
#         if chemin.exists():
#             mime = "png" if chemin.suffix.lower() == ".png" else "jpeg"
#             return f"data:image/{mime};base64," + base64.b64encode(chemin.read_bytes()).decode()
#     return None


# PHOTO = image_b64("hopital.jpg", "hopital.jpeg", "hopital.png")
# LOGO = image_b64("logo.png", "logo.jpg")
# PHOTO_USER = image_b64("ibrahima.jpg", "ibrahima.png")

# LOGO_SVG = """<svg viewBox="0 0 100 100" width="84" height="84" xmlns="http://www.w3.org/2000/svg">
# <circle cx="50" cy="50" r="47" fill="#ffffff" stroke="#f5c518" stroke-width="5"/>
# <text x="50" y="52" text-anchor="middle" font-family="Arial" font-weight="800" font-size="32" fill="#0a3a82">H+</text>
# <path d="M18 62 Q34 52 50 62 T82 62 L82 70 Q66 80 50 70 T18 70 Z" fill="#1d7fd6"/></svg>"""

# CROIX_SVG = """<svg viewBox="0 0 64 64" width="62" height="62" xmlns="http://www.w3.org/2000/svg">
# <rect x="4" y="4" width="56" height="56" rx="14" fill="#0f3f87"/>
# <rect x="12" y="24" width="40" height="16" fill="#0f3f87"/>
# <path d="M12 33 H24 L28 22 L34 44 L39 30 L42 33 H52" fill="none" stroke="#ffffff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>"""

# COEUR_SVG = """<svg viewBox="0 0 64 64" width="52" height="52" xmlns="http://www.w3.org/2000/svg">
# <path d="M32 56 C8 38 6 22 16 15 C24 10 30 16 32 21 C34 16 40 10 48 15 C58 22 56 38 32 56 Z" fill="none" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"/>
# <path d="M12 32 H24 L28 24 L34 40 L38 30 H52" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>"""


# # =====================================================
# # 5. STYLE (thème clair, barre latérale bleu marine)
# # =====================================================
# fond_banniere = (
#     f"background-image: url('{PHOTO}'); background-size: cover; background-position: left center;"
#     if PHOTO else "background: linear-gradient(135deg,#cfe3fa,#a9c9f1);"
# )
# fond_carte = (
#     f"background-image: linear-gradient(180deg, rgba(8,44,99,0.80) 0%, rgba(8,44,99,0.15) 55%, rgba(8,44,99,0) 100%), url('{PHOTO}');"
#     if PHOTO else "background-image: linear-gradient(160deg,#2f6fd6,#0a3a82);"
# )

# st.markdown(
#     f"""
# <style>
# #MainMenu, footer {{ visibility: hidden; }}
# header[data-testid="stHeader"] {{ background: transparent; }}
# .stApp {{ background: #f4f7fc; }}
# .stApp, .stApp p, .stApp li, .stApp span, .stApp label, .stApp div {{ color: #1e293b; }}
# .main .block-container {{ max-width: 1000px; padding: 0.6rem 1.6rem 6rem 1.6rem; }}

# /* ---------- Barre latérale ---------- */
# [data-testid="stSidebar"] {{ background: linear-gradient(180deg,#0b3a7e 0%,#082c63 100%); }}
# [data-testid="stSidebar"] * {{ color: #ffffff; }}
# [data-testid="stSidebar"] .brand {{ text-align: center; padding: 8px 0 18px 0; line-height: 1.2; }}
# [data-testid="stSidebar"] .brand img {{ width: 84px; height: 84px; border-radius: 50%; }}
# [data-testid="stSidebar"] .brand div {{ font-size: 1.28rem; font-weight: 700; margin-top: 10px; }}
# [data-testid="stSidebar"] div.stButton > button {{
#     justify-content: flex-start; width: 100%; min-height: 46px; border-radius: 12px;
#     background: transparent; border: none; box-shadow: none; font-size: 1rem; font-weight: 500;
# }}
# [data-testid="stSidebar"] div.stButton > button:hover {{ background: rgba(255,255,255,0.10); }}
# [data-testid="stSidebar"] div.stButton > button[kind="primary"],
# [data-testid="stSidebar"] button[data-testid="stBaseButton-primary"] {{
#     background: linear-gradient(90deg,#2f6fd6,#4a86e8); font-weight: 600;
#     box-shadow: 0 4px 14px rgba(0,0,0,0.25);
# }}
# [data-testid="stSidebar"] div.stButton > button p {{ color: #ffffff !important; }}
# [data-testid="stSidebar"] div.stDownloadButton > button {{
#     width: 100%; border-radius: 12px; background: rgba(255,255,255,0.10);
#     border: 1px solid rgba(255,255,255,0.25); color: #ffffff;
# }}
# [data-testid="stSidebar"] div.stDownloadButton > button p {{ color: #ffffff !important; }}
# .side-card {{
#     {fond_carte} background-size: cover; background-position: center;
#     border-radius: 16px; padding: 18px 16px; margin-top: 18px; height: 240px; background-color: #0a3a82;
#     display: flex; align-items: flex-start; gap: 12px; font-weight: 600; font-size: 1.05rem; line-height: 1.25;
# }}
# .side-card, .side-card * {{ color: #ffffff !important; }}

# /* ---------- Barre du haut + bannière ---------- */
# .topbar {{ display: flex; justify-content: space-between; align-items: center; padding: 8px 4px 14px 4px; }}
# .topbar .slogan {{ border-left: 2px solid #94a3b8; padding-left: 14px; font-style: italic; font-weight: 600; color: #1e3a6e !important; }}
# .topbar .user {{ display: flex; align-items: center; gap: 10px; font-weight: 500; }}
# .topbar .user .pic {{
#     width: 44px; height: 44px; border-radius: 50%; background: #d6e8fb; border: 2px solid #ffffff; box-shadow: 0 2px 8px rgba(15,63,135,0.25);
#     display: flex; align-items: center; justify-content: center; overflow: hidden;
# }}
# .topbar .user .pic img {{ width: 100%; height: 100%; object-fit: cover; }}
# .banner {{
#     display: flex; overflow: hidden; border-radius: 18px; min-height: 150px; margin-bottom: 18px;
#     background: linear-gradient(100deg,#e4effc 0%,#cfe2f9 60%,#b4d2f5 100%);
#     border: 1px solid #dbe6f5; box-shadow: 0 4px 14px rgba(15,63,135,0.08);
# }}
# .banner .photo {{ flex: 0 0 36%; min-height: 150px; {fond_banniere} }}
# .banner .txt {{ flex: 1; display: flex; flex-direction: column; justify-content: center; padding: 14px 24px; }}
# .banner .titre {{ display: flex; align-items: center; gap: 14px; }}
# .banner h1 {{ margin: 0; font-size: 2.5rem; font-weight: 800; color: #0f3f87 !important; line-height: 1; padding: 0; }}
# .banner .sous {{ font-size: 1.25rem; font-weight: 500; color: #1e3a6e !important; margin: 4px 0 8px 0; }}
# .banner .acc {{ font-style: italic; font-size: 0.98rem; color: #1e293b !important; }}
# @media (max-width: 760px) {{
#     .banner .photo {{ display: none; }}
#     .banner h1 {{ font-size: 1.9rem; }}
#     .topbar .slogan {{ font-size: 0.85rem; }}
# }}

# /* ---------- Conversation ---------- */
# [data-testid="stChatMessage"] {{ background: transparent; border: none; box-shadow: none; padding: 6px 0; gap: 14px; align-items: flex-start; }}
# [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {{ flex-direction: row-reverse; }}
# [data-testid^="stChatMessageAvatar"] {{ width: 56px; height: 56px; border-radius: 50%; background: #d6e8fb; }}
# [data-testid^="stChatMessageAvatar"] img {{ border-radius: 50%; object-fit: cover; width: 100%; height: 100%; }}
# [data-testid="stChatMessageContent"] {{
#     background: #e9eff8; border: 1px solid #dde6f3; border-radius: 6px 18px 18px 18px;
#     padding: 14px 20px; width: fit-content; max-width: 78%;
# }}
# [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] {{
#     background: #1560c7; border-color: #1560c7; border-radius: 18px 6px 18px 18px; margin-left: auto;
# }}
# [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] * {{ color: #ffffff !important; }}
# [data-testid="stChatMessageContent"] p, [data-testid="stChatMessageContent"] li {{ font-size: 1.02rem; line-height: 1.6; }}
# .heure {{ text-align: right; font-size: 0.78rem; color: #8a97ab !important; margin-top: 4px; }}

# /* ---------- Boutons de la zone principale (puces) ---------- */
# [data-testid="stMain"] div.stButton > button {{
#     border-radius: 999px; min-height: 38px; padding: 4px 14px; font-size: 0.92rem; font-weight: 600;
#     background: #ffffff; border: 1px solid #7aa7e8; color: #1d4f9f; box-shadow: none; transition: all .15s ease;
# }}
# [data-testid="stMain"] div.stButton > button p {{ color: #1d4f9f !important; }}
# [data-testid="stMain"] div.stButton > button:hover {{ background: #eaf2fe; border-color: #1d5fd0; }}

# /* ---------- Cartes des pages ---------- */
# .carte {{ background: #ffffff; border: 1px solid #dbe6f5; border-radius: 16px; padding: 22px 26px; margin-bottom: 14px; box-shadow: 0 4px 14px rgba(15,63,135,0.06); }}
# .carte h3 {{ margin: 0 0 10px 0; color: #0f3f87 !important; }}
# .avis {{ font-size: 0.9rem; color: #475569 !important; background: #fff8e6; border: 1px solid #f3dd9a; border-radius: 12px; padding: 10px 14px; margin: 6px 0 14px 0; }}

# /* ---------- Zone de saisie ---------- */
# [data-testid="stBottom"], [data-testid="stBottom"] > div {{ background: #f4f7fc !important; }}
# [data-testid="stChatInput"], [data-testid="stChatInput"] > div, [data-testid="stChatInput"] > div > div {{
#     background: #ffffff !important; border-radius: 999px !important; border-color: #dbe6f5 !important;
# }}
# [data-testid="stChatInput"] {{ border: 1px solid #dbe6f5 !important; box-shadow: 0 2px 10px rgba(15,63,135,0.08) !important; }}
# [data-testid="stChatInput"] textarea {{ color: #1e293b !important; -webkit-text-fill-color: #1e293b !important; caret-color: #1d5fd0 !important; background: transparent !important; }}
# [data-testid="stChatInput"] textarea::placeholder {{ color: #64748b !important; -webkit-text-fill-color: #64748b !important; opacity: 1 !important; }}
# [data-testid="stChatInput"] button {{ background: #1560c7 !important; border-radius: 14px !important; color: #ffffff !important; }}
# [data-testid="stChatInput"] button svg {{ fill: #ffffff !important; color: #ffffff !important; }}
# /* ====== VISIBILITÉ : texte blanc éclatant sur bleu de nuit ====== */
# [data-testid="stSidebar"], [data-testid="stSidebar"] * {{ color: #ffffff !important; }}
# [data-testid="stSidebar"] .brand div {{ color: #ffffff !important; font-weight: 800; font-size: 1.3rem; text-shadow: 0 1px 8px rgba(0,0,0,0.5); }}
# [data-testid="stSidebar"] div.stButton > button {{ justify-content: flex-start !important; padding-left: 16px !important; }}
# [data-testid="stSidebar"] div.stButton > button > div {{ justify-content: flex-start !important; width: 100%; }}
# [data-testid="stSidebar"] div.stButton > button p {{ text-align: left; font-weight: 600; font-size: 1.02rem; color: #ffffff !important; }}
# [data-testid="stSidebarCollapseButton"] svg, [data-testid="stSidebarCollapseButton"] button {{ color: #ffffff !important; fill: #ffffff !important; }}
# [data-testid="stSidebar"] [data-testid="stCaptionContainer"] * {{ color: #dbeafe !important; font-weight: 600; }}

# /* ====== CHAMP DE LANGUE : bleu de nuit, texte blanc ====== */
# [data-testid="stSidebar"] [data-testid="stSelectbox"] label p {{ font-weight: 700; font-size: 0.98rem; color: #ffffff !important; }}
# [data-testid="stSidebar"] [data-baseweb="select"] > div {{
#     background: #04122e !important; border: 2px solid #5eb4ff !important; border-radius: 14px !important;
#     min-height: 50px; box-shadow: 0 0 0 3px rgba(94,180,255,0.18), 0 6px 18px rgba(0,0,0,0.45);
# }}
# [data-testid="stSidebar"] [data-baseweb="select"] * {{ color: #ffffff !important; -webkit-text-fill-color: #ffffff !important; font-weight: 700; font-size: 1.05rem; }}
# [data-testid="stSidebar"] [data-baseweb="select"] svg {{ fill: #7dd3fc !important; }}
# [data-baseweb="popover"] [data-baseweb="menu"], [data-baseweb="popover"] ul {{ background: #04122e !important; border: 1px solid #5eb4ff; border-radius: 12px; }}
# [data-baseweb="popover"] li {{ background: #04122e !important; }}
# [data-baseweb="popover"] li, [data-baseweb="popover"] li * {{ color: #ffffff !important; font-weight: 600; font-size: 1.02rem; }}
# [data-baseweb="popover"] li:hover, [data-baseweb="popover"] li[aria-selected="true"] {{ background: #0f3f87 !important; }}

# /* ====== CHAMP DE SAISIE DU MESSAGE : bleu de nuit, texte blanc ====== */
# [data-testid="stChatInput"], [data-testid="stChatInput"] > div, [data-testid="stChatInput"] > div > div {{ background: #071a3d !important; border-color: #5eb4ff !important; }}
# [data-testid="stChatInput"] {{ border: 2px solid #5eb4ff !important; box-shadow: 0 0 22px rgba(56,189,248,0.28) !important; }}
# [data-testid="stChatInput"] textarea {{ color: #ffffff !important; -webkit-text-fill-color: #ffffff !important; caret-color: #7dd3fc !important; font-weight: 600 !important; font-size: 1.05rem !important; }}
# [data-testid="stChatInput"] textarea::placeholder {{ color: #cfe6ff !important; -webkit-text-fill-color: #cfe6ff !important; opacity: 1 !important; }}
# </style>
# """,
#     unsafe_allow_html=True,
# )


# # =====================================================
# # 6. SESSION
# # =====================================================
# defaults = {
#     "messages": [],
#     "suggestion": None,
#     "langue_courante": "Français",
#     "mode_langue": "Auto",
#     "page": "Chat Santé",
# }
# for cle, valeur in defaults.items():
#     st.session_state.setdefault(cle, valeur)

# if ERREUR_IMPORT is None:
#     try:
#         moteur_disponible = bool(service_pret())
#         if moteur_disponible and callable(prechauffer):
#             prechauffer()
#     except Exception:
#         moteur_disponible = False
# else:
#     moteur_disponible = False

# QUESTIONS_RAPIDES = {
#     "Nos services": "Quels sont les services de radiologie ?",
#     "Horaires": "Quels sont les horaires d'ouverture de la radiologie ?",
#     "Prendre rendez-vous": "Comment prendre rendez-vous pour un examen de radiologie ?",
#     "Conseils santé": "Comment se préparer à une échographie ou un scanner ?",
# }


# def poser(question: str, page: str = "Chat Santé"):
#     st.session_state.suggestion = question
#     st.session_state.page = page
#     st.rerun()


# # =====================================================
# # 7. BARRE LATÉRALE
# # =====================================================
# PAGES = {
#     "Chat Santé": "💬",
#     "Services": "🧩",
#     "Informations utiles": "❓",
#     "À propos": "ℹ️",
# }

# with st.sidebar:
#     logo_html = f'<img src="{LOGO}">' if LOGO else LOGO_SVG
#     st.markdown(f'<div class="brand">{logo_html}<div>{NOM_HOPITAL}</div></div>', unsafe_allow_html=True)

#     for nom, icone in PAGES.items():
#         actif = st.session_state.page == nom
#         if st.button(f"{icone}  {nom}", key=f"nav_{nom}", use_container_width=True,
#                      type="primary" if actif else "secondary"):
#             st.session_state.page = nom
#             st.rerun()

#     st.markdown(
#         f'<div class="side-card">{COEUR_SVG}<span>Votre santé,<br>notre priorité</span></div>',
#         unsafe_allow_html=True,
#     )
#     st.write("")
#     choix = st.selectbox(
#         "Langue de réponse", ["Auto", "Wolof", "Français", "English"],
#         index=["Auto", "Wolof", "Français", "English"].index(st.session_state.mode_langue),
#     )
#     st.session_state.mode_langue = choix
#     if choix != "Auto":
#         st.session_state.langue_courante = choix

#     if st.button("🗑️  Nouvelle discussion", use_container_width=True):
#         st.session_state.messages = []
#         st.session_state.suggestion = None
#         st.session_state.page = "Chat Santé"
#         st.rerun()

#     transcription = "\n\n".join(
#         f"[{'Patient' if m['role'] == 'user' else NOM_BOT}] {m.get('heure', '')}\n{m['content']}"
#         for m in st.session_state.messages
#     )
#     st.download_button(
#         "⬇️  Exporter l'échange",
#         data=transcription or "Aucun échange enregistré.",
#         file_name=f"medibot_conversation_{datetime.now():%Y%m%d_%H%M}.txt",
#         mime="text/plain",
#         use_container_width=True,
#         disabled=not st.session_state.messages,
#     )
#     point = "🟢" if moteur_disponible else "🟠"
#     st.caption(f"{point} Moteur RAG {'opérationnel' if moteur_disponible else 'hors ligne'}")


# # =====================================================
# # 8. EN-TÊTE + BANNIÈRE
# # =====================================================
# pic_html = f'<img src="{PHOTO_USER}">' if PHOTO_USER else "👤"
# st.markdown(
#     f"""
# <div class="topbar">
#   <div class="slogan">Ensemble pour une meilleure santé</div>
#   <div class="user"><div class="pic">{pic_html}</div><span>{NOM_UTILISATEUR}</span></div>
# </div>
# <div class="banner">
#   <div class="photo"></div>
#   <div class="txt">
#     <div class="titre">{CROIX_SVG}<h1>{NOM_BOT}</h1></div>
#     <div class="sous">Votre assistant santé intelligent</div>
#     <div class="acc">Posez vos questions, obtenez des réponses fiables et rapides !</div>
#   </div>
# </div>
# """,
#     unsafe_allow_html=True,
# )

# if ERREUR_IMPORT is not None:
#     st.error("Impossible de charger chatbot.py. Vérifiez qu'il est dans le même dossier que app.py.")
#     with st.expander("Détails techniques de l'import"):
#         st.code(str(ERREUR_IMPORT))


# # =====================================================
# # 9. PAGES SECONDAIRES
# # =====================================================
# page = st.session_state.page

# if page == "Services":
#     st.markdown(
#         """<div class="carte"><h3>Services de radiologie</h3>
#         ✅ Radiographie (Radio)<br>✅ Échographie (Écho)<br>✅ Scanner (TDM)<br>✅ IRM (sur indication médicale)</div>
#         <div class="avis">Liste indicative : à valider avec l'équipe du service.</div>""",
#         unsafe_allow_html=True,
#     )
#     if st.button("📅  Prendre rendez-vous"):
#         poser(QUESTIONS_RAPIDES["Prendre rendez-vous"])
#     st.stop()

# if page == "Informations utiles":
#     st.markdown('<div class="carte"><h3>Informations utiles</h3>Choisissez un sujet : MediBot répond à partir des documents du service.</div>', unsafe_allow_html=True)
#     sujets = {
#         "🕒 Horaires d'ouverture": QUESTIONS_RAPIDES["Horaires"],
#         "📄 Documents à apporter": "Quels documents dois-je apporter pour mon examen ?",
#         "📍 Où se situe le service ?": "Où se situe le service de radiologie ?",
#         "🧪 Préparation aux examens": QUESTIONS_RAPIDES["Conseils santé"],
#     }
#     cols = st.columns(2)
#     for i, (libelle, q) in enumerate(sujets.items()):
#         with cols[i % 2]:
#             if st.button(libelle, key=f"info_{i}", use_container_width=True):
#                 poser(q)
#     st.stop()

# if page == "À propos":
#     st.markdown(
#         f"""<div class="carte"><h3>À propos de {NOM_BOT}</h3>
#         {NOM_BOT} est un assistant virtuel de l'{NOM_HOPITAL}. Il répond en wolof, français et anglais
#         à partir des documents du service de radiologie.</div>""",
#         unsafe_allow_html=True,
#     )
#     st.stop()


# # =====================================================
# # 10. CONVERSATION
# # =====================================================
# def heure() -> str:
#     return datetime.now().strftime("%H:%M")


# def bulle_heure(m: dict) -> str:
#     coches = " ✓✓" if m["role"] == "user" else ""
#     return f'<div class="heure">{m.get("heure", "")}{coches}</div>'


# # Message d'accueil + puces (toujours en haut, comme sur la maquette)
# with st.chat_message("assistant", avatar=AVATAR_BOT):
#     st.markdown(
#         f"Bonjour ! 👋  \nJe suis {NOM_BOT}, votre assistant virtuel de l'{NOM_HOPITAL}.\n\n"
#         "Comment puis-je vous aider aujourd'hui ?\n\n"
#         "*Asalaamaalekum ! Bindal ci wolof, write in English, ou écrivez en français.*"
#     )
#     cols = st.columns(len(QUESTIONS_RAPIDES))
#     for col, (libelle, q) in zip(cols, QUESTIONS_RAPIDES.items()):
#         with col:
#             if st.button(libelle, key=f"puce_{libelle}", use_container_width=True):
#                 st.session_state.suggestion = q

# dernier_assistant = max(
#     (i for i, m in enumerate(st.session_state.messages) if m["role"] == "assistant"), default=-1
# )
# for i, message in enumerate(st.session_state.messages):
#     avatar = AVATAR_BOT if message["role"] == "assistant" else AVATAR_USER
#     with st.chat_message(message["role"], avatar=avatar):
#         st.markdown(message["content"])
#         st.markdown(bulle_heure(message), unsafe_allow_html=True)
#         if i == dernier_assistant:
#             if st.button("📅  Prendre rendez-vous", key=f"rdv_{i}"):
#                 st.session_state.suggestion = QUESTIONS_RAPIDES["Prendre rendez-vous"]


# # =====================================================
# # 11. SAISIE ET RÉPONSE
# # =====================================================
# saisie = st.chat_input("Écrivez en français, bindal ci wolof, or write in English...")
# question = saisie if saisie is not None else st.session_state.suggestion
# st.session_state.suggestion = None

# if question:
#     envoi = {"role": "user", "content": question, "heure": heure()}
#     st.session_state.messages.append(envoi)
#     with st.chat_message("user", avatar=AVATAR_USER):
#         st.markdown(question)
#         st.markdown(bulle_heure(envoi), unsafe_allow_html=True)

#     langue_demandee = commande_langue(question)

#     with st.chat_message("assistant", avatar=AVATAR_BOT):
#         if langue_demandee:
#             st.session_state.langue_courante = langue_demandee
#             st.session_state.mode_langue = langue_demandee
#             reponse = CONFIRMATIONS[langue_demandee]
#             st.markdown(reponse)
#         else:
#             if st.session_state.mode_langue == "Auto":
#                 langue_detectee = detecter_langue(question, st.session_state.langue_courante)
#             else:
#                 langue_detectee = st.session_state.mode_langue
#             st.session_state.langue_courante = langue_detectee
#             msgs = MESSAGES_ERREUR[langue_detectee]

#             if ask_ai_stream is None:
#                 reponse = msgs["offline"]
#                 st.error(reponse)
#             else:
#                 try:
#                     with st.spinner(msgs["thinking"]):
#                         resultat = st.write_stream(
#                             ask_ai_stream(question, langue=LANGUES[langue_detectee])
#                         )
#                     if isinstance(resultat, str) and resultat.strip():
#                         reponse = resultat
#                     else:
#                         reponse = msgs["no_answer"]
#                         st.warning(reponse)
#                 except Exception as erreur:
#                     reponse = msgs["offline"]
#                     st.error(reponse)
#                     with st.expander("Détails techniques"):
#                         st.code(str(erreur))

#     st.session_state.messages.append({"role": "assistant", "content": reponse, "heure": heure()})
#     st.rerun()
# # Fin Nouveau
# # Hopital
# Hopital fin
# import base64
# import re
# from datetime import datetime
# from pathlib import Path

# import streamlit as st
# import streamlit.components.v1 as components

# # =====================================================
# # 1. MOTEUR RAG (chatbot.py) — inchangé
# # =====================================================
# try:
#     from chatbot import ask_ai_stream, prechauffer, service_pret
#     ERREUR_IMPORT = None
# except Exception as erreur:
#     ask_ai_stream = None
#     prechauffer = None
#     ERREUR_IMPORT = erreur

#     def service_pret():
#         return False


# # =====================================================
# # 2. CONFIGURATION
# # =====================================================
# NOM_BOT = "HospitalAI"
# NOM_HOPITAL = "Hôpital Régional de Thiès"
# NOM_UTILISATEUR = "Ibrahima Dieng"
# DOSSIER = Path(__file__).parent
# LANGUES = {"Wolof": "wolof", "Français": "français", "English": "anglais"}

# VUE = st.query_params.get("vue", "")          # "" = appli complète | "pc" | "tel" = mode intégré
# EMBED = VUE in ("pc", "tel")

# st.set_page_config(
#     page_title=f"{NOM_BOT} — {NOM_HOPITAL}",
#     page_icon="🩺",
#     layout="wide",
#     initial_sidebar_state="collapsed" if EMBED else "expanded",
# )

# # =====================================================
# # 3. DÉTECTION DE LANGUE
# # =====================================================
# WOLOF_FORTS = set("""wolof nanga def naka jàmm jamm jërëjëf jerejef dama bëgg begg laaj laajal serwiis kayit
# waxtu lañuy lanuy fii ubbeeku ubbi tontu waaw deedeet déedéet dëkk toog jàppale yoon fekk nekk ndax léegi legi
# asalaamaalekum salaam maalekum lii loolu walla mbaa rekk mën dafa amul xam xamul ngi kaay dem indi xibaar
# doktoor ekografi lopitaal ana ngir sama suñu sunu nuyoo sant""".split())
# WOLOF_FAIBLES = {"bi", "yi", "ci", "ak", "sa", "am", "la", "na", "di", "du", "bu", "su"}
# MOTS_FR = set("""le la les des du de un une est sont je vous nous quel quels quelle où ou et pour dans avec sur que qui
# quoi comment combien peut bonjour salut bonsoir merci horaires service services examens examen documents apporter
# rendez-vous faut dois il elle au aux ce cette mon ma mes radiologie veux voudrais besoin échographie echographie
# scanner irm préparation résultats hôpital hopital faire tarif tarifs ouvert svp conseils santé nos""".split())
# MOTS_EN = set("""the is are what where how do does can i you my your which when who with for and of to hello hi thanks
# thank please hours appointment need want should bring open available department exam exams it there this that me
# ultrasound ct mri xray results preparation cost price hospital radiology""".split())
# COMMANDES_LANGUE = {"wolof": "Wolof", "français": "Français", "francais": "Français", "french": "Français",
#                     "anglais": "English", "english": "English"}
# CONFIRMATIONS = {
#     "Wolof": "Waaw, dinaa la tontu ci **wolof** ci saa si. Laajal sa laaj.",
#     "Français": "Parfait, je vous répondrai désormais en **français**.",
#     "English": "Understood, I will now answer in **English**.",
# }
# MESSAGES_ERREUR = {
#     "Français": {"offline": "Le moteur d'assistance est momentanément indisponible. Veuillez réessayer ou vous adresser à l'accueil.",
#                  "no_answer": "Aucune réponse n'a pu être générée. Merci de reformuler votre question.",
#                  "thinking": "HospitalAI consulte les documents du service..."},
#     "Wolof": {"offline": "Serwiis bi amul léegi. Jéemaatal ci kanam tuuti walla nga dem ci accueil.",
#               "no_answer": "Manul naa tontu. Jéemaatal di laaj ci beneen anam.",
#               "thinking": "Maa ngi seet ci kayiti serwiis bi..."},
#     "English": {"offline": "The assistant is temporarily unavailable. Please try again or contact the front desk.",
#                 "no_answer": "I could not generate a response. Please rephrase your question.",
#                 "thinking": "HospitalAI is searching the knowledge base..."},
# }


# def mots(t):
#     return re.findall(r"[\w'’\-àâäçéèêëîïôöùûüÿñœ]+", t.lower())


# def commande_langue(texte):
#     tk = mots(texte)
#     if 0 < len(tk) <= 3:
#         for t in tk:
#             if t in COMMANDES_LANGUE:
#                 return COMMANDES_LANGUE[t]
#     return None


# def detecter_langue(texte, precedente="Français"):
#     t = texte.lower().strip()
#     tk = mots(t)
#     if not tk:
#         return precedente
#     if re.search(r"[ñëà]|jàmm|jërëjëf|asalaamaalekum|ubbeeku|laajal|serwiis|"
#                  r"\b(dama|bëgg|begg|nanga|naka|waxtu|kayit|ekografi|lopitaal|waaw|deedeet|mën|lañuy|dinaa|ana)\b", t):
#         return "Wolof"
#     sw = sum(2.5 for m in tk if m in WOLOF_FORTS) + sum(0.6 for m in tk if m in WOLOF_FAIBLES)
#     sf = sum(1.0 for m in tk if m in MOTS_FR) + (1.5 if re.search(r"[çèùêôéîï]", t) else 0)
#     se = sum(1.0 for m in tk if m in MOTS_EN) + (2.0 if re.search(r"\b(i'm|i am|can i|do you|what is|where is|how do)\b", t) else 0)
#     if sw >= 1.5 and sw >= sf * 0.75 and sw >= se:
#         return "Wolof"
#     sc = {"Wolof": sw, "Français": sf, "English": se}
#     m = max(sc, key=sc.get)
#     return m if sc[m] > 0 else precedente


# # =====================================================
# # 4. AVATARS & LOGOS
# # =====================================================
# ROBOT_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><circle cx="60" cy="60" r="60" fill="#d6e8fb"/>
# <line x1="60" y1="20" x2="60" y2="32" stroke="#1d5fd0" stroke-width="3"/><circle cx="60" cy="18" r="4" fill="#f5b800"/>
# <rect x="26" y="32" width="68" height="50" rx="24" fill="#fff" stroke="#9fc2f0" stroke-width="2"/>
# <rect x="35" y="41" width="50" height="33" rx="15" fill="#0b1f4d"/>
# <ellipse cx="49" cy="56" rx="8" ry="10.5" fill="#38bdf8"/><ellipse cx="71" cy="56" rx="8" ry="10.5" fill="#38bdf8"/>
# <circle cx="46" cy="51" r="3" fill="#fff"/><circle cx="68" cy="51" r="3" fill="#fff"/>
# <path d="M54 68 Q60 72 66 68" fill="none" stroke="#38bdf8" stroke-width="2.4" stroke-linecap="round"/>
# <path d="M36 88 Q60 80 84 88 L88 114 Q60 122 32 114 Z" fill="#fff" stroke="#9fc2f0" stroke-width="2"/>
# <path d="M50 90 Q60 106 70 90" fill="none" stroke="#1d5fd0" stroke-width="3"/></svg>"""
# USER_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><circle cx="60" cy="60" r="60" fill="#d6e8fb"/>
# <circle cx="60" cy="48" r="16" fill="#1d5fd0"/><path d="M28 96 Q60 56 92 96 Q60 110 28 96 Z" fill="#1d5fd0"/></svg>"""
# COEUR = """<svg viewBox="0 0 64 64" width="{s}" height="{s}" xmlns="http://www.w3.org/2000/svg">
# <path d="M32 56 C8 38 6 22 16 15 C24 10 30 16 32 21 C34 16 40 10 48 15 C58 22 56 38 32 56 Z" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>
# <path d="M12 32 H24 L28 24 L34 40 L38 30 H52" fill="none" stroke="{c}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>"""


# def ecrire_avatar(nom, svg, defaut):
#     try:
#         p = DOSSIER / nom
#         p.write_text(" ".join(svg.split()), encoding="utf-8")
#         return str(p)
#     except Exception:
#         return defaut


# AVATAR_BOT = ecrire_avatar("hospitalai_bot.svg", ROBOT_SVG, "🤖")
# AVATAR_USER = ecrire_avatar("hospitalai_user.svg", USER_SVG, "🧑")


# def image_b64(*noms):
#     """Charge une image placée à côté de app.py et la renvoie en base64."""
#     for nom in noms:
#         p = DOSSIER / nom
#         if p.exists():
#             mime = "png" if p.suffix.lower() == ".png" else "jpeg"
#             return f"data:image/{mime};base64," + base64.b64encode(p.read_bytes()).decode()
#     return None


# PHOTO_USER = image_b64("ibrahima.jpg", "ibrahima.jpeg", "ibrahima.png")
# PIC_HTML = f'<img src="{PHOTO_USER}">' if PHOTO_USER else NOM_UTILISATEUR[0]
# POINTS = '<div class="typing"><span></span><span></span><span></span></div>'

# # =====================================================
# # 5. STYLE
# # =====================================================
# CSS = """
# <style>
# #MainMenu, footer {visibility:hidden}
# header[data-testid="stHeader"] {background:transparent}
# .stApp {background:linear-gradient(160deg,#eef4fd 0%,#f7faff 55%,#e6effc 100%)}
# .stApp, .stApp p, .stApp li, .stApp span, .stApp label {color:#1e293b}
# .main .block-container {max-width:1080px; padding:.6rem 1.6rem 6rem}

# /* Sidebar */
# [data-testid="stSidebar"] {background:linear-gradient(185deg,#0d3f9e 0%,#082a66 70%,#061d4a 100%)}
# [data-testid="stSidebar"], [data-testid="stSidebar"] * {color:#fff !important}
# .brand {text-align:center; padding:6px 0 16px}
# .brand b {display:block; font-size:1.55rem; font-weight:800; margin-top:6px}
# .brand b i {color:#f5b800; font-style:normal}
# .brand small {opacity:.85}
# .online {display:inline-flex; gap:7px; align-items:center; background:rgba(255,255,255,.12); border-radius:99px; padding:4px 12px; font-size:.85rem; margin-top:8px}
# .dot {width:9px; height:9px; border-radius:50%; background:#22c55e; box-shadow:0 0 0 0 rgba(34,197,94,.7); animation:pulse 1.8s infinite}
# @keyframes pulse {70%{box-shadow:0 0 0 9px rgba(34,197,94,0)} 100%{box-shadow:0 0 0 0 rgba(34,197,94,0)}}
# [data-testid="stSidebar"] div.stButton>button {justify-content:flex-start; width:100%; min-height:46px; border-radius:12px; background:transparent; border:none; font-weight:600}
# [data-testid="stSidebar"] div.stButton>button:hover {background:rgba(255,255,255,.12)}
# [data-testid="stSidebar"] button[data-testid="stBaseButton-primary"] {background:linear-gradient(90deg,#2f6fd6,#4a8cf0); box-shadow:0 4px 14px rgba(0,0,0,.3)}
# [data-testid="stSidebar"] [data-baseweb="select"]>div {background:#04122e !important; border:2px solid #5eb4ff !important; border-radius:12px}
# [data-baseweb="popover"] li, [data-baseweb="popover"] ul {background:#04122e !important; color:#fff !important}
# .side-card {background:linear-gradient(160deg,#2f6fd6,#0a3a82); border-radius:16px; padding:18px; margin:16px 0; display:flex; gap:12px; align-items:center; font-weight:700; border:1px solid rgba(255,255,255,.2)}
# .side-card span {color:#f5b800 !important}

# /* Hero */
# .hero {position:relative; overflow:hidden; border-radius:22px; padding:26px 32px; margin-bottom:16px; color:#fff;
#  background:radial-gradient(circle at 85% 20%,rgba(94,180,255,.45),transparent 45%),linear-gradient(120deg,#0a2f78,#1556c4 70%,#2f7be8);
#  box-shadow:0 14px 36px rgba(11,58,143,.35); display:flex; align-items:center; justify-content:space-between; gap:20px}
# .hero * {color:#fff !important}
# .hero h1 {margin:0; font-size:2.7rem; font-weight:800; line-height:1; padding:0}
# .hero h1 i {color:#f5b800 !important; font-style:normal}
# .hero .t1 {display:flex; align-items:center; gap:14px}
# .hero p {margin:8px 0 0; font-size:1.1rem; opacity:.95}
# .hero em {display:block; margin-top:6px; opacity:.85}
# .hero .tag {background:rgba(255,255,255,.14); border:1px solid rgba(255,255,255,.3); border-radius:99px; padding:8px 16px; font-weight:600; white-space:nowrap}
# .topbar {display:flex; justify-content:space-between; align-items:center; padding:2px 4px 10px; font-weight:600}
# .topbar .slogan {border-left:3px solid #f5b800; padding-left:12px; font-style:italic; color:#1e3a6e}
# .pic {width:52px; height:52px; border-radius:50%; background:#1d5fd0; color:#fff !important; display:inline-flex; align-items:center; justify-content:center; margin-right:12px; font-weight:700; overflow:hidden; vertical-align:middle; border:3px solid #fff; box-shadow:0 0 0 2px #1d5fd0,0 6px 16px rgba(15,63,135,.35)}
# .pic img {width:100%; height:100%; object-fit:cover; border-radius:50%}
# .typing {display:inline-flex; gap:6px; align-items:center; padding:8px 4px}
# .typing span {width:10px; height:10px; border-radius:50%; background:#6f97d6; animation:rebond 1.3s infinite ease-in-out}
# .typing span:nth-child(2) {animation-delay:.18s}
# .typing span:nth-child(3) {animation-delay:.36s}
# @keyframes rebond {0%,60%,100% {transform:translateY(0); opacity:.4} 30% {transform:translateY(-7px); opacity:1}}

# /* Badges */
# .badges {display:grid; grid-template-columns:repeat(5,1fr); gap:12px; margin-bottom:16px}
# .badge {background:#fff; border-radius:16px; padding:14px 8px; text-align:center; border:1px solid #dbe6f5; box-shadow:0 6px 18px rgba(15,63,135,.08); font-weight:700; font-size:.9rem; color:#0f3f87; transition:.2s}
# .badge:hover {transform:translateY(-4px); box-shadow:0 12px 26px rgba(15,63,135,.18)}
# .badge b {display:block; font-size:1.7rem; margin-bottom:2px}
# .badge small {display:block; font-weight:500; color:#64748b}
# .garanties {display:flex; justify-content:space-around; background:linear-gradient(90deg,#0a2f78,#1556c4); border-radius:16px; padding:14px; margin-top:20px; font-weight:600}
# .garanties span {color:#fff !important}
# @media (max-width:800px) {.badges {grid-template-columns:repeat(2,1fr)} .hero {flex-direction:column; align-items:flex-start} .hero h1 {font-size:2rem} .garanties {flex-direction:column; gap:6px}}

# /* Chat */
# [data-testid="stChatMessage"] {background:transparent; padding:6px 0; gap:12px; align-items:flex-start}
# [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {flex-direction:row-reverse}
# [data-testid^="stChatMessageAvatar"] {width:48px; height:48px; border-radius:50%; background:#d6e8fb; box-shadow:0 3px 10px rgba(15,63,135,.2)}
# [data-testid="stChatMessageContent"] {background:#fff; border:1px solid #dbe6f5; border-radius:6px 18px 18px 18px; padding:12px 18px; width:fit-content; max-width:82%; box-shadow:0 4px 14px rgba(15,63,135,.07)}
# [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] {background:linear-gradient(135deg,#1560c7,#2f7be8); border:none; border-radius:18px 6px 18px 18px; margin-left:auto}
# [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] * {color:#fff !important}
# .heure {text-align:right; font-size:.75rem; color:#8a97ab !important; margin-top:4px}
# [data-testid="stMain"] div.stButton>button {border-radius:14px; min-height:52px; font-weight:600; background:#fff; border:1px solid #9bbcef; color:#1d4f9f; box-shadow:0 3px 10px rgba(15,63,135,.07); transition:.15s}
# [data-testid="stMain"] div.stButton>button p {color:#1d4f9f !important}
# [data-testid="stMain"] div.stButton>button:hover {background:#eaf2fe; border-color:#1d5fd0; transform:translateY(-2px)}
# [data-testid="stBottom"], [data-testid="stBottom"]>div {background:transparent !important}
# [data-testid="stChatInput"] {background:#fff !important; border:2px solid #5aa0f2 !important; border-radius:999px !important; box-shadow:0 6px 24px rgba(21,96,199,.22) !important}
# [data-testid="stChatInput"] * {background:transparent !important}
# [data-testid="stChatInput"] textarea {color:#0f2a5c !important; -webkit-text-fill-color:#0f2a5c !important; font-weight:500}
# [data-testid="stChatInput"] button {background:#1560c7 !important; border-radius:50% !important}
# [data-testid="stChatInput"] button svg {fill:#fff !important}
# .carte {background:#fff; border:1px solid #dbe6f5; border-radius:16px; padding:22px 26px; margin-bottom:14px; box-shadow:0 6px 18px rgba(15,63,135,.07)}
# .carte h3 {margin:0 0 10px; color:#0f3f87 !important}
# </style>
# """
# CSS_EMBED = """
# <style>
# [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="stHeader"] {display:none !important}
# .stApp {background:#eef4fd}
# .main .block-container {padding:.4rem .6rem 5rem; max-width:100%}
# [data-testid^="stChatMessageAvatar"] {width:34px; height:34px}
# [data-testid="stChatMessageContent"] {max-width:92%; padding:9px 13px; font-size:.9rem}
# [data-testid="stMain"] div.stButton>button {min-height:40px; font-size:.85rem; text-align:left; justify-content:flex-start}
# .mini {display:flex; align-items:center; gap:10px; background:linear-gradient(100deg,#0a2f78,#1556c4); color:#fff; border-radius:14px; padding:10px 14px; margin-bottom:8px; font-weight:700}
# .mini span, .mini small {color:#fff !important}
# .mini i {color:#f5b800; font-style:normal}
# </style>
# """
# st.markdown(CSS + (CSS_EMBED if EMBED else ""), unsafe_allow_html=True)

# # =====================================================
# # 6. SESSION
# # =====================================================
# for cle, val in {"messages": [], "suggestion": None, "langue_courante": "Français",
#                  "mode_langue": "Auto", "page": "Accueil"}.items():
#     st.session_state.setdefault(cle, val)

# moteur_disponible = False
# if ERREUR_IMPORT is None:
#     try:
#         moteur_disponible = bool(service_pret())
#         if moteur_disponible and callable(prechauffer):
#             prechauffer()
#     except Exception:
#         moteur_disponible = False

# ACTIONS = {
#     "🏥  Informations sur l'hôpital": "Présentez-moi le service de radiologie de l'hôpital.",
#     "📅  Prendre un rendez-vous": "Comment prendre rendez-vous pour un examen de radiologie ?",
#     "🩺  Services disponibles": "Quels sont les services de radiologie ?",
#     "🕒  Horaires et contacts": "Quels sont les horaires d'ouverture de la radiologie ?",
#     "❓  Questions fréquentes": "Quels documents dois-je apporter pour mon examen ?",
#     "💬  Préparer mon examen": "Comment se préparer à une échographie ou un scanner ?",
# }


# def poser(question, page="Accueil"):
#     st.session_state.suggestion = question
#     st.session_state.page = page
#     st.rerun()


# def heure():
#     return datetime.now().strftime("%H:%M")


# def bulle_heure(m):
#     return f'<div class="heure">{m.get("heure", "")}{" ✓✓" if m["role"] == "user" else ""}</div>'


# # =====================================================
# # 7. SIDEBAR (appli complète uniquement)
# # =====================================================
# PAGES = {"Accueil": "🏠", "Vitrine PC + Téléphone": "📱", "Services": "🧩", "FAQ": "❓", "À propos": "ℹ️"}

# if not EMBED:
#     with st.sidebar:
#         st.markdown(
#             f'<div class="brand">{COEUR.format(s=56, c="#ffffff")}<b>Hospital<i>AI</i></b>'
#             f'<small>{NOM_HOPITAL}</small><br><span class="online"><span class="dot"></span>En ligne</span></div>',
#             unsafe_allow_html=True)
#         for nom, ico in PAGES.items():
#             if st.button(f"{ico}  {nom}", key=f"nav_{nom}", use_container_width=True,
#                          type="primary" if st.session_state.page == nom else "secondary"):
#                 st.session_state.page = nom
#                 st.rerun()
#         st.markdown(f'<div class="side-card">{COEUR.format(s=44, c="#ffffff")}<div>Ensemble pour<br><span>une meilleure santé</span></div></div>',
#                     unsafe_allow_html=True)
#         opts = ["Auto", "Wolof", "Français", "English"]
#         choix = st.selectbox("🌍 Langue de réponse", opts, index=opts.index(st.session_state.mode_langue))
#         st.session_state.mode_langue = choix
#         if choix != "Auto":
#             st.session_state.langue_courante = choix
#         if st.button("🗑️  Nouvelle discussion", use_container_width=True):
#             st.session_state.messages = []
#             st.session_state.page = "Accueil"
#             st.rerun()
#         transcription = "\n\n".join(
#             f"[{'Patient' if m['role'] == 'user' else NOM_BOT}] {m.get('heure', '')}\n{m['content']}"
#             for m in st.session_state.messages)
#         st.download_button("⬇️  Exporter l'échange", data=transcription or "Aucun échange.",
#                            file_name=f"hospitalai_{datetime.now():%Y%m%d_%H%M}.txt", mime="text/plain",
#                            use_container_width=True, disabled=not st.session_state.messages)
#         st.caption(f"{'🟢' if moteur_disponible else '🟠'} Moteur RAG {'opérationnel' if moteur_disponible else 'hors ligne'}")

# page = "Accueil" if EMBED else st.session_state.page

# # =====================================================
# # 8. EN-TÊTES
# # =====================================================
# if EMBED:
#     st.markdown(f'<div class="mini">{COEUR.format(s=30, c="#ffffff")}<div><span>Hospital<i>AI</i></span><br>'
#                 f'<small>🟢 En ligne</small></div></div>', unsafe_allow_html=True)
# else:
#     st.markdown(f"""
# <div class="topbar"><div class="slogan">Votre santé, notre priorité</div>
# <div><span class="pic">{PIC_HTML}</span>{NOM_UTILISATEUR}</div></div>
# <div class="hero"><div><div class="t1">{COEUR.format(s=62, c="#ffffff")}<h1>Hospital<i>AI</i></h1></div>
# <p>Votre assistant intelligent à l'hôpital</p><em>Posez vos questions, obtenez des réponses fiables et instantanées.</em></div>
# <div class="tag">🤖 {NOM_HOPITAL}</div></div>
# <div class="badges">
# <div class="badge"><b>🕒</b>Informations<small>24h/24 – 7j/7</small></div>
# <div class="badge"><b>📅</b>Prise de rendez-vous<small>Simple et rapide</small></div>
# <div class="badge"><b>📍</b>Orientation<small>des services</small></div>
# <div class="badge"><b>⚡</b>Réponses<small>instantanées</small></div>
# <div class="badge"><b>🌍</b>Multilingue<small>Français · English · Wolof</small></div></div>
# """, unsafe_allow_html=True)

# if ERREUR_IMPORT is not None:
#     st.error("Impossible de charger chatbot.py. Vérifiez qu'il est dans le même dossier que app.py.")
#     with st.expander("Détails techniques"):
#         st.code(str(ERREUR_IMPORT))

# # =====================================================
# # 9. PAGES SECONDAIRES
# # =====================================================
# def url_base():
#     try:
#         h = st.context.headers
#         host = h.get("Host", "")
#         proto = h.get("X-Forwarded-Proto") or ("http" if host.startswith(("localhost", "127.")) else "https")
#         return f"{proto}://{host}" if host else ""
#     except Exception:
#         return ""


# if page == "Vitrine PC + Téléphone":
#     base = st.text_input("Adresse de l'application (détectée automatiquement)", value=url_base(),
#                          help="Ex. http://localhost:8501 ou https://monapp.streamlit.app")
#     if not base:
#         st.warning("Saisissez l'adresse de l'application pour afficher la vitrine.")
#         st.stop()
#     base = base.rstrip("/")
#     components.html(f"""
# <style>
# body{{margin:0;font-family:Segoe UI,Arial,sans-serif}}
# .scene{{display:flex;align-items:flex-end;justify-content:center;gap:34px;padding:26px 10px 20px;border-radius:24px;
# background:radial-gradient(circle at 20% 10%,#cfe3fa,transparent 50%),linear-gradient(135deg,#dbe9fb,#bcd5f4);}}
# .phone{{width:290px;height:590px;border-radius:44px;background:#0b0f1a;padding:11px;box-shadow:0 30px 60px rgba(8,30,80,.45),inset 0 0 0 2px #3b4660;position:relative;flex:none}}
# .phone:before{{content:"";position:absolute;top:18px;left:50%;transform:translateX(-50%);width:96px;height:22px;background:#0b0f1a;border-radius:0 0 16px 16px;z-index:3}}
# .phone iframe{{width:100%;height:100%;border:0;border-radius:34px;background:#fff}}
# .laptop{{flex:none;width:720px}}
# .lscreen{{background:#0b0f1a;border-radius:16px 16px 0 0;padding:12px 12px 14px;box-shadow:0 20px 50px rgba(8,30,80,.35),inset 0 0 0 2px #3b4660}}
# .lscreen iframe{{width:100%;height:430px;border:0;border-radius:6px;background:#fff;display:block}}
# .lbase{{height:16px;background:linear-gradient(#cfd5de,#9aa3b2);border-radius:0 0 22px 22px;width:112%;margin-left:-6%;box-shadow:0 14px 26px rgba(0,0,0,.3)}}
# .cap{{text-align:center;color:#0f3f87;font-weight:700;margin-top:10px}}
# @media(max-width:1100px){{.scene{{flex-direction:column;align-items:center}}.laptop{{width:96%}}}}
# </style>
# <div class="scene">
#  <div><div class="phone"><iframe src="{base}/?vue=tel&embed=true"></iframe></div><div class="cap">📱 Version mobile</div></div>
#  <div class="laptop"><div class="lscreen"><iframe src="{base}/?vue=pc&embed=true"></iframe></div><div class="lbase"></div>
#  <div class="cap">💻 Version ordinateur</div></div>
# </div>""", height=720, scrolling=True)
#     st.caption("Les deux écrans sont de vrais chatbots connectés au moteur RAG : testez-les en direct.")
#     st.stop()

# if page == "Services":
#     st.markdown('<div class="carte"><h3>Services de radiologie</h3>✅ Radiographie<br>✅ Échographie<br>✅ Scanner (TDM)<br>✅ IRM (sur indication médicale)</div>', unsafe_allow_html=True)
#     if st.button("📅  Prendre un rendez-vous"):
#         poser(ACTIONS["📅  Prendre un rendez-vous"])
#     st.stop()

# if page == "FAQ":
#     st.markdown('<div class="carte"><h3>Questions fréquentes</h3>Choisissez un sujet : HospitalAI répond à partir des documents du service.</div>', unsafe_allow_html=True)
#     cols = st.columns(2)
#     for i, (lib, q) in enumerate(ACTIONS.items()):
#         with cols[i % 2]:
#             if st.button(lib, key=f"faq_{i}", use_container_width=True):
#                 poser(q)
#     st.stop()

# if page == "À propos":
#     st.markdown(f'<div class="carte"><h3>À propos de {NOM_BOT}</h3>{NOM_BOT} est l\'assistant virtuel de l\'{NOM_HOPITAL}. '
#                 'Il répond en wolof, français et anglais à partir des documents officiels du service de radiologie, '
#                 'sans jamais inventer d\'information ni donner de diagnostic.</div>', unsafe_allow_html=True)
#     st.stop()

# # =====================================================
# # 10. CONVERSATION
# # =====================================================
# with st.chat_message("assistant", avatar=AVATAR_BOT):
#     st.markdown(f"**Bonjour !** 👋  \nJe suis {NOM_BOT}, votre assistant intelligent de l'{NOM_HOPITAL}. "
#                 "Je suis là pour vous informer, vous orienter et répondre à vos questions.\n\n"
#                 "*Asalaamaalekum ! Bindal ci wolof, write in English, ou écrivez en français.*")
#     st.markdown("**Que souhaitez-vous faire aujourd'hui ?**")
#     ncol = 1 if VUE == "tel" else 2
#     cols = st.columns(ncol)
#     for i, (lib, q) in enumerate(ACTIONS.items()):
#         with cols[i % ncol]:
#             if st.button(lib, key=f"puce_{i}", use_container_width=True):
#                 st.session_state.suggestion = q

# for m in st.session_state.messages:
#     with st.chat_message(m["role"], avatar=AVATAR_BOT if m["role"] == "assistant" else AVATAR_USER):
#         st.markdown(m["content"])
#         st.markdown(bulle_heure(m), unsafe_allow_html=True)

# # =====================================================
# # 11. SAISIE ET RÉPONSE
# # =====================================================
# saisie = st.chat_input("Posez votre question ici... / Bindal ci wolof... / Ask in English...")
# question = saisie if saisie is not None else st.session_state.suggestion
# st.session_state.suggestion = None

# if question:
#     envoi = {"role": "user", "content": question, "heure": heure()}
#     st.session_state.messages.append(envoi)
#     with st.chat_message("user", avatar=AVATAR_USER):
#         st.markdown(question)
#         st.markdown(bulle_heure(envoi), unsafe_allow_html=True)

#     demandee = commande_langue(question)
#     with st.chat_message("assistant", avatar=AVATAR_BOT):
#         if demandee:
#             st.session_state.langue_courante = st.session_state.mode_langue = demandee
#             reponse = CONFIRMATIONS[demandee]
#             st.markdown(reponse)
#         else:
#             langue = (detecter_langue(question, st.session_state.langue_courante)
#                       if st.session_state.mode_langue == "Auto" else st.session_state.mode_langue)
#             st.session_state.langue_courante = langue
#             msgs = MESSAGES_ERREUR[langue]
#             if ask_ai_stream is None:
#                 reponse = msgs["offline"]
#                 st.error(reponse)
#             else:
#                 attente = st.empty()
#                 attente.markdown(POINTS, unsafe_allow_html=True)

#                 def flux():
#                     premier = True
#                     for morceau in ask_ai_stream(question, langue=LANGUES[langue]):
#                         if premier:
#                             attente.empty()
#                             premier = False
#                         yield morceau

#                 try:
#                     res = st.write_stream(flux())
#                     attente.empty()
#                     if isinstance(res, str) and res.strip():
#                         reponse = res
#                     else:
#                         reponse = msgs["no_answer"]
#                         st.warning(reponse)
#                 except Exception as e:
#                     attente.empty()
#                     reponse = msgs["offline"]
#                     st.error(reponse)
#                     with st.expander("Détails techniques"):
#                         st.code(str(e))
#     st.session_state.messages.append({"role": "assistant", "content": reponse, "heure": heure()})
#     st.rerun()

# if not EMBED:
#     st.markdown('<div class="garanties"><span>🛡️ Accès facile et sécurisé</span><span>⚡ Réponses rapides et fiables</span>'
#                 '<span>🤝 Un service pour tous</span></div>', unsafe_allow_html=True)
# Fin hopital
# ============================================================
# RADIOLOGYBOT AI — Application Streamlit professionnelle
# RAG agentique + Qdrant Cloud + Ollama + mémoire SQLite
# Adapté de votre notebook chatbot_multilingue (3).ipynb
# ============================================================
# import os, re, json, uuid, html, textwrap
# from datetime import datetime
# import streamlit as st
# import requests

# # ------------------------------------------------------------
# # SECRETS STREAMLIT CLOUD -> VARIABLES D'ENVIRONNEMENT
# # ------------------------------------------------------------
# for _key in (
#     "OLLAMA_BASE_URL", "QDRANT_URL", "QDRANT_API_KEY", "GEMINI_API_KEY",
#     "MODELE_CHAT", "MODELE_GEMINI", "MODELE_EMBED", "COLLECTION",
#     "MODELE_WOLOF_OLLAMA", "MODELE_GEMINI_SECOURS",
# ):
#     try:
#         _value = st.secrets.get(_key)
#         if _value is not None and str(_value).strip():
#             os.environ[_key] = str(_value).strip()
#     except Exception:
#         pass

# st.set_page_config(page_title="HospitalAI | Hôpital Régional de Thiès", page_icon="🏥",
#                    layout="wide", initial_sidebar_state="expanded")

# NOM_HOPITAL = "Hôpital Régional de Thiès"
# OLLAMA_URL = os.environ.get("OLLAMA_BASE_URL", "http://127.0.0.1:11434").strip().rstrip("/")

# MODELE_CHAT = os.environ.get("MODELE_CHAT", "gemma4:e4b")            # secours
# MODELE_GEMINI = os.environ.get("MODELE_GEMINI", "gemini-3.8-flash")  # chat + vocal
# MODELE_EMBED = os.environ.get("MODELE_EMBED", "bge-m3")
# # Optionnel : un modèle wolof servi par votre Ollama (ex. une version GGUF).
# MODELE_WOLOF_OLLAMA = os.environ.get("MODELE_WOLOF_OLLAMA", "").strip()
# GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
# # Modèle Gemini de secours (chat + vocal) si le principal est surchargé (503) ou indisponible.
# MODELE_GEMINI_SECOURS = os.environ.get("MODELE_GEMINI_SECOURS", "gemini-3.5-flash").strip()

# COLLECTION = os.environ.get("COLLECTION", "radiologiehospital")
# K = 4
# QDRANT_URL = os.environ.get("QDRANT_URL", "").strip()
# QDRANT_API_KEY = os.environ.get("QDRANT_API_KEY", "").strip()

# # ============================================================
# # SVG
# # ============================================================
# ROBOT_SVG = """
# <svg viewBox="0 0 240 300" xmlns="http://www.w3.org/2000/svg" class="robot-svg">
#  <defs>
#   <linearGradient id="gh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfe2f7"/></linearGradient>
#   <linearGradient id="gb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dbe9f8"/></linearGradient>
#   <linearGradient id="gv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e3a8a"/><stop offset="1" stop-color="#0b1f4d"/></linearGradient>
#  </defs>
#  <ellipse cx="120" cy="290" rx="70" ry="8" fill="#0b1f4d" opacity=".15"/>
#  <g class="float">
#   <line x1="120" y1="18" x2="120" y2="40" stroke="#1d4ed8" stroke-width="5" stroke-linecap="round"/>
#   <circle cx="120" cy="14" r="8" fill="#22c55e" class="pulse"/>
#   <rect x="34" y="78" width="16" height="44" rx="8" fill="#1d4ed8"/>
#   <rect x="190" y="78" width="16" height="44" rx="8" fill="#1d4ed8"/>
#   <path d="M42 80 Q120 -5 198 80" fill="none" stroke="#1d4ed8" stroke-width="6"/>
#   <rect x="46" y="40" width="148" height="110" rx="48" fill="url(#gh)" stroke="#b6cdea" stroke-width="2"/>
#   <rect x="62" y="58" width="116" height="74" rx="34" fill="url(#gv)"/>
#   <ellipse class="eye" cx="96" cy="92" rx="13" ry="15" fill="#38bdf8"/>
#   <ellipse class="eye" cx="144" cy="92" rx="13" ry="15" fill="#38bdf8"/>
#   <circle cx="100" cy="86" r="4" fill="#fff"/><circle cx="148" cy="86" r="4" fill="#fff"/>
#   <path d="M104 116 Q120 128 136 116" fill="none" stroke="#38bdf8" stroke-width="4" stroke-linecap="round"/>
#   <circle cx="72" cy="112" r="6" fill="#f9a8d4" opacity=".55"/><circle cx="168" cy="112" r="6" fill="#f9a8d4" opacity=".55"/>
#   <path d="M64 168 Q120 150 176 168 L186 270 Q120 285 54 270 Z" fill="url(#gb)" stroke="#b6cdea" stroke-width="2"/>
#   <path d="M104 160 L120 200 L136 160" fill="#1d4ed8"/>
#   <rect x="140" y="222" width="26" height="22" rx="4" fill="#fff" stroke="#b6cdea"/>
#   <path d="M146 233 h14 M153 226 v14" stroke="#ef4444" stroke-width="3" stroke-linecap="round"/>
#   <path d="M84 160 C70 210 92 240 112 232 C130 226 134 206 124 192" fill="none" stroke="#334155" stroke-width="5" stroke-linecap="round"/>
#   <path d="M156 160 C170 200 150 228 130 224" fill="none" stroke="#334155" stroke-width="5" stroke-linecap="round"/>
#   <circle cx="118" cy="236" r="13" fill="#94a3b8" stroke="#334155" stroke-width="4"/>
#   <circle cx="118" cy="236" r="5" fill="#e2e8f0"/>
#   <rect x="30" y="178" width="28" height="70" rx="14" fill="url(#gb)" stroke="#b6cdea" stroke-width="2"/>
#   <g class="wave"><rect x="182" y="170" width="28" height="64" rx="14" fill="url(#gb)" stroke="#b6cdea" stroke-width="2"/>
#   <circle cx="196" cy="168" r="13" fill="#e8f1fb" stroke="#b6cdea" stroke-width="2"/></g>
#  </g>
# </svg>
# """

# MINI_SVG = """
# <svg viewBox="0 0 60 60" xmlns="http://www.w3.org/2000/svg">
#  <circle cx="30" cy="30" r="30" fill="#dbeafe"/>
#  <rect x="10" y="12" width="40" height="34" rx="14" fill="#fff" stroke="#1d4ed8" stroke-width="2"/>
#  <rect x="15" y="18" width="30" height="21" rx="9" fill="#0b1f4d"/>
#  <ellipse class="eye" cx="24" cy="28" rx="3.5" ry="4.5" fill="#38bdf8"/>
#  <ellipse class="eye" cx="36" cy="28" rx="3.5" ry="4.5" fill="#38bdf8"/>
#  <path d="M26 34 Q30 37 34 34" stroke="#38bdf8" stroke-width="1.8" fill="none" stroke-linecap="round"/>
#  <path d="M14 50 Q30 42 46 50" stroke="#475569" stroke-width="2.5" fill="none"/>
# </svg>
# """

# HEART_SVG = """
# <svg viewBox="0 0 48 48" width="46" height="46" xmlns="http://www.w3.org/2000/svg">
#  <path d="M24 42S6 31 6 18c0-6 4.5-10 10-10 4 0 6.500 2 8 4.500C25.500 10 28 8 32 8c5.500 0 10 4 10 10 0 13-18 24-18 24z" fill="#fff" stroke="#1d4ed8" stroke-width="3"/>
#  <polyline points="9,24 18,24 21,17 26,31 29,24 39,24" fill="none" stroke="#1d4ed8" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
# </svg>
# """

# CSS = """
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
# html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
# #MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] { display:none !important; }
# header[data-testid="stHeader"] { background: transparent; }
# .stApp { background: linear-gradient(160deg,#eaf2ff 0%,#f6faff 45%,#e6f0fb 100%); color:#0b1f4d; }
# .block-container { padding-top: 1.2rem; padding-bottom: 5rem; max-width: 1180px; }
# [data-testid="stSidebar"] { background: linear-gradient(180deg,#0b2a6b,#0a2058 60%,#071a45); }
# [data-testid="stSidebar"] * { color:#fff !important; }
# [data-testid="stSidebar"] .stButton>button { background:transparent; border:0; text-align:left; justify-content:flex-start;
#    box-shadow:none; border-radius:10px; padding:.65rem .9rem; font-weight:600; }
# [data-testid="stSidebar"] .stButton>button:hover { background:rgba(255,255,255,.14); }
# [data-testid="stSidebar"] .stButton>button[kind="primary"] { background:#1d4ed8; }

# .brand { display:flex; align-items:center; gap:12px; }
# .brand b { font-size:26px; font-weight:800; letter-spacing:-.5px; }
# .brand b span { color:#38bdf8; }
# .brand small { display:block; font-size:12px; opacity:.85; font-weight:500; }

# .hero { background: linear-gradient(120deg,#0b2a6b,#1d4ed8 60%,#0ea5e9); color:#fff; border-radius:22px;
#    padding:22px 26px; display:flex; align-items:center; justify-content:space-between; gap:16px;
#    box-shadow:0 14px 34px rgba(11,42,107,.25); margin-bottom:16px; flex-wrap:wrap; }
# .hero .brand b { color:#fff; font-size:32px; } .hero .brand b span{color:#7dd3fc;}
# .badge-on { background:#dcfce7; color:#166534; padding:7px 14px; border-radius:99px; font-weight:700; font-size:13px; }
# .badge-off { background:#fee2e2; color:#991b1b; padding:7px 14px; border-radius:99px; font-weight:700; font-size:13px; }
# .dot-on{display:inline-block;width:9px;height:9px;border-radius:50%;background:#22c55e;margin-right:6px;animation:pulse 1.6s infinite}

# .chips { display:grid; grid-template-columns:repeat(5,1fr); gap:12px; margin-bottom:18px; }
# .chip { background:#fff; border:1px solid #dbe7f5; border-radius:16px; padding:14px 8px; text-align:center;
#    font-weight:600; font-size:13px; color:#0b2a6b; box-shadow:0 6px 16px rgba(11,42,107,.07); transition:.2s; }
# .chip:hover { transform:translateY(-3px); box-shadow:0 12px 24px rgba(11,42,107,.14); }
# .chip i { font-style:normal; display:block; font-size:26px; margin-bottom:4px; }

# .stage { display:grid; grid-template-columns: 300px 1fr; gap:26px; align-items:center;
#    background:rgba(255,255,255,.65); border:1px solid #d6e5f7; border-radius:24px; padding:22px;
#    box-shadow:0 10px 30px rgba(11,42,107,.08); margin-bottom:14px; }
# .robot-svg { width:100%; max-width:280px; margin:auto; display:block; }
# .eye { animation: blink 4s infinite; transform-box: fill-box; transform-origin:center; }
# .float { animation: float 3.5s ease-in-out infinite; }
# .wave { animation: wave 2.2s ease-in-out infinite; transform-box: fill-box; transform-origin:50% 85%; }
# .pulse { animation: pulse 1.4s infinite; }
# @keyframes blink { 0%,90%,100%{transform:scaleY(1)} 94%{transform:scaleY(.08)} }
# @keyframes float { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-8px)} }
# @keyframes wave { 0%,100%{transform:rotate(0)} 50%{transform:rotate(-14deg)} }
# @keyframes pulse { 0%,100%{opacity:1} 50%{opacity:.35} }

# .bubble-bot { background:#e3efff; border:1px solid #c9ddf7; padding:16px 18px; border-radius:6px 20px 20px 20px;
#    color:#0b2a6b; font-size:16px; line-height:1.5; margin-bottom:12px; animation:pop .5s ease; }
# .ask { font-weight:700; color:#0b2a6b; margin:14px 0 8px; }
# @keyframes pop { from{opacity:0;transform:translateY(8px) scale(.97)} to{opacity:1;transform:none} }

# .main .stButton>button { background:#fff; color:#0b2a6b; border:1px solid #c9ddf7; border-radius:14px; font-weight:600;
#    padding:.8rem 1rem; width:100%; justify-content:flex-start; box-shadow:0 4px 12px rgba(11,42,107,.07); transition:.2s; }
# .main .stButton>button:hover { border-color:#1d4ed8; color:#1d4ed8; transform:translateY(-2px); box-shadow:0 10px 20px rgba(29,78,216,.18); }
# .main .stButton>button[kind="primary"] { background:linear-gradient(120deg,#1d4ed8,#0ea5e9); color:#fff; border:0; justify-content:center; }

# .trust { display:grid; grid-template-columns:repeat(3,1fr); gap:10px; background:linear-gradient(120deg,#0b2a6b,#1d4ed8);
#    color:#fff; border-radius:18px; padding:16px 20px; margin-top:16px; font-weight:600; }
# .trust div { text-align:center; }

# .chat-head { display:flex; align-items:center; gap:12px; background:#fff; border:1px solid #d6e5f7; border-radius:18px;
#    padding:12px 16px; margin-bottom:12px; box-shadow:0 6px 18px rgba(11,42,107,.07); }
# .av { width:44px; height:44px; flex:none; } .av svg{width:100%;height:100%}
# .row { display:flex; gap:10px; margin:10px 0; align-items:flex-end; animation:pop .35s ease; }
# .row.user { justify-content:flex-end; }
# .msg { max-width:78%; padding:12px 16px; line-height:1.5; font-size:15px; box-shadow:0 2px 8px rgba(11,42,107,.08); word-wrap:break-word; }
# .msg.bot { background:#fff; border:1px solid #dbe7f5; border-radius:18px 18px 18px 4px; color:#0b1f4d; }
# .msg.user { background:#d7e9ff; border-radius:18px 18px 4px 18px; color:#0b1f4d; }
# .msg time { display:block; font-size:10px; color:#6b7f99; text-align:right; margin-top:4px; }
# .typing { display:inline-flex; gap:5px; padding:6px 2px; }
# .typing span { width:9px; height:9px; border-radius:50%; background:#8aa4c8; animation:bounce 1.2s infinite; }
# .typing span:nth-child(2){animation-delay:.18s} .typing span:nth-child(3){animation-delay:.36s}
# @keyframes bounce { 0%,60%,100%{transform:translateY(0);opacity:.5} 30%{transform:translateY(-7px);opacity:1} }

# .card { background:#fff; border:1px solid #dbe7f5; border-radius:16px; padding:18px; box-shadow:0 6px 16px rgba(11,42,107,.06); }
# .footer { text-align:center; color:#64748b; font-size:12px; padding:22px 0 6px; }

# .st-key-topbar, .st-key-mobilenav { display:none; }

# @media (max-width: 900px) {
#   [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="stSidebarCollapseButton"] { display:none !important; }
#   .st-key-topbar { display:block; background:linear-gradient(120deg,#0b2a6b,#1d4ed8); border-radius:16px; padding:8px 10px; margin-bottom:12px; }
#   .st-key-topbar [data-testid="stHorizontalBlock"] { flex-direction:row !important; flex-wrap:nowrap !important; align-items:center; gap:8px; }
#   .st-key-topbar [data-testid="stColumn"] { min-width:0 !important; }
#   .st-key-topbar .stButton>button { background:rgba(255,255,255,.15) !important; color:#fff !important; border:0 !important;
#      font-size:24px; width:48px; justify-content:center; padding:.2rem; box-shadow:none; }
#   .st-key-topbar .brand { color:#fff; } .st-key-topbar .brand b{font-size:22px} .st-key-topbar .brand b span{color:#7dd3fc}
#   .st-key-mobilenav { display:block; background:#0b2a6b; border-radius:16px; padding:8px; margin-bottom:12px; }
#   .st-key-mobilenav .stButton>button { background:transparent; color:#fff; border:0; box-shadow:none; }
#   .st-key-mobilenav .stButton>button:hover { background:rgba(255,255,255,.15); color:#fff; }
#   .hero { display:none; }
#   .chips { grid-template-columns:repeat(3,1fr); }
#   .stage { grid-template-columns:1fr; text-align:center; padding:16px; }
#   .robot-svg { max-width:190px; }
#   .bubble-bot { text-align:left; }
#   .msg { max-width:88%; }
#   .block-container { padding-left:.8rem; padding-right:.8rem; }
# }
# @media (max-width: 560px) {
#   .chips { grid-template-columns:repeat(2,1fr); }
#   .trust { grid-template-columns:1fr; }
# }
# </style>
# """
# st.markdown(CSS, unsafe_allow_html=True)

# import streamlit.components.v1 as components
# components.html("<script>try{const d=window.parent.document;d.documentElement.setAttribute('translate','no');d.documentElement.classList.add('notranslate');d.documentElement.lang='fr';if(!d.querySelector('meta[name=google]')){const m=d.createElement('meta');m.name='google';m.content='notranslate';d.head.appendChild(m);}}catch(e){}</script>", height=0)


# def afficher_html(contenu):
#     st.markdown(textwrap.dedent(contenu).strip(), unsafe_allow_html=True)


# def fmt(texte):
#     t = html.escape(texte)
#     t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
#     return t.replace("\n", "<br>")


# # ============================================================
# # SERVICES IA
# # ============================================================
# def verifier_ollama():
#     """Vérifie Ollama (embeddings bge-m3 et modèle de secours)."""
#     try:
#         r = requests.get(OLLAMA_URL + "/api/tags", timeout=8)
#         r.raise_for_status()
#         noms = [m.get("name", "") for m in r.json().get("models", [])]
#         ok = lambda modele: bool(modele) and any(n == modele or n.startswith(modele + ":") for n in noms)
#         return True, ok(MODELE_CHAT), ok(MODELE_EMBED), ok(MODELE_WOLOF_OLLAMA), noms
#     except Exception as e:
#         return False, False, False, False, str(e)


# def _avec_reessais(fonction, essais=3):
#     """Réessaie quand Gemini est surchargé (503) ou limité (429)."""
#     import time
#     attente = 2
#     derniere = None
#     for _ in range(essais):
#         try:
#             return fonction()
#         except Exception as e:
#             derniere = e
#             msg = repr(e)
#             if not any(c in msg for c in ("503", "429", "UNAVAILABLE", "RESOURCE_EXHAUSTED", "overloaded")):
#                 raise
#             time.sleep(attente)
#             attente *= 2
#     raise derniere


# def _essayer_modeles_gemini(appel):
#     """Essaie le modèle principal (avec réessais), puis le modèle de secours."""
#     modeles = [MODELE_GEMINI]
#     if MODELE_GEMINI_SECOURS and MODELE_GEMINI_SECOURS != MODELE_GEMINI:
#         modeles.append(MODELE_GEMINI_SECOURS)
#     derniere = None
#     for modele in modeles:
#         try:
#             return _avec_reessais(lambda: appel(modele))
#         except Exception as e:
#             derniere = e
#     raise derniere


# def _appel_gemini(systeme, prompt):
#     from google import genai
#     from google.genai import types
#     client = genai.Client(api_key=GEMINI_API_KEY)

#     def appel(modele):
#         r = client.models.generate_content(
#             model=modele,
#             contents=prompt,
#             config=types.GenerateContentConfig(system_instruction=systeme),
#         )
#         return (r.text or "").strip()

#     return _essayer_modeles_gemini(appel)


# def _appel_ollama(llm, systeme, prompt):
#     from langchain_core.messages import SystemMessage, HumanMessage
#     r = llm.invoke([SystemMessage(content=systeme), HumanMessage(content=prompt)])
#     return str(getattr(r, "content", r)).strip()


# def generer_reponse_texte(question, contexte, historique, langue):
#     """Réponse en français, anglais ou wolof."""
#     consignes_langue = {
#         "Français": "Réponds exclusivement en français.",
#         "English": "Answer exclusively in English.",
#         "Wolof": (
#             "Réponds en wolof (alphabet latin, orthographe du Sénégal), avec des phrases simples et courtes. "
#             "Ta maîtrise du wolof peut être imparfaite : termine par une phrase très courte en français "
#             "qui résume l'essentiel."
#         ),
#     }
#     systeme = f"""
# Tu es HospitalAI, assistant numérique d'information de {NOM_HOPITAL}.
# {consignes_langue.get(langue, consignes_langue["Français"])}

# RÈGLES DE SÉCURITÉ :
# - Pour les informations propres à l'hôpital, utilise uniquement les extraits documentaires fournis.
# - Ne fabrique jamais d'horaires, de tarifs, de coordonnées ou de procédures.
# - Si les documents ne contiennent pas la réponse, dis-le clairement.
# - Ne pose jamais de diagnostic médical.
# - Ne prescris aucun médicament et ne recommande aucun traitement.
# - Rappelle que tu ne remplaces pas un professionnel de santé.
# - En cas de symptômes graves ou d'urgence, recommande de contacter immédiatement les services d'urgence ou de se rendre à l'hôpital.
# - Sois clair, professionnel, concis et bienveillant.
# - Ne révèle pas de raisonnement interne.

# EXTRAITS DOCUMENTAIRES :
# {contexte if contexte else "Aucun document pertinent n'a été retrouvé."}
# """
#     historique_texte = "\n".join(
#         f"{'Patient' if e.get('role') == 'user' else 'HospitalAI'} : {e.get('content', '')}"
#         for e in historique[-6:]
#     )
#     prompt = (
#         f"HISTORIQUE RÉCENT :\n{historique_texte if historique_texte else 'Début de la conversation.'}\n\n"
#         f"QUESTION DU PATIENT :\n{question}\n"
#     )

#     # Wolof : modèle wolof sur Ollama si disponible, sinon Gemini.
#     if langue == "Wolof" and S.get("WOLOF_LLM") is not None:
#         try:
#             texte = _appel_ollama(S["WOLOF_LLM"], systeme, prompt)
#             texte = re.sub(r"<think>.*?</think>", "", texte, flags=re.DOTALL | re.IGNORECASE).strip()
#             if texte:
#                 return texte
#         except Exception:
#             pass

#     if GEMINI_API_KEY:
#         try:
#             texte = _appel_gemini(systeme, prompt)
#             if texte:
#                 return texte
#         except Exception:
#             if S.get("GEMMA_LLM") is None:
#                 raise

#     if S.get("GEMMA_LLM") is not None:
#         texte = _appel_ollama(S["GEMMA_LLM"], systeme, prompt)
#         if texte:
#             return texte

#     raise RuntimeError("Aucun modèle de génération disponible (GEMINI_API_KEY absente ou invalide).")


# def transcrire_audio(audio_bytes, mime_type, langue):
#     """Voix -> texte avec Gemini (réessais + modèle de secours)."""
#     if not GEMINI_API_KEY:
#         raise RuntimeError("GEMINI_API_KEY est absente : la transcription vocale est impossible.")
#     from google import genai
#     from google.genai import types
#     nom_langue = {"Français": "français", "English": "English", "Wolof": "wolof"}.get(langue, "français")
#     client = genai.Client(api_key=GEMINI_API_KEY)
#     contenu = [
#         "Transcris fidèlement cet enregistrement audio. Langue parlée : " + nom_langue + ". "
#         "Réponds uniquement avec la transcription, sans commentaire ni guillemets. "
#         "S'il n'y a aucune parole audible, réponds par une chaîne vide.",
#         types.Part.from_bytes(data=audio_bytes, mime_type=mime_type or "audio/wav"),
#     ]

#     def appel(modele):
#         r = client.models.generate_content(model=modele, contents=contenu)
#         return (r.text or "").strip()

#     return _essayer_modeles_gemini(appel)


# @st.cache_resource(show_spinner="Connexion aux services HospitalAI...")
# def initialiser_services():
#     """Initialise Ollama (embeddings), Qdrant et le graphe LangGraph."""
#     S = {
#         "AGENT": None, "VECTORSTORE": None, "GEMMA_LLM": None, "WOLOF_LLM": None,
#         "OLLAMA_OK": False, "GEMMA_OK": False, "BGE_OK": False, "WOLOF_OK": False,
#         "GEMINI_OK": bool(GEMINI_API_KEY),
#         "QDRANT_OK": False, "AGENT_OK": False, "POINTS": 0,
#         "OLLAMA_ERREUR": None, "QDRANT_ERREUR": None, "AGENT_ERREUR": None,
#     }

#     # 1. Ollama
#     try:
#         o, g, b, w, modeles = verifier_ollama()
#         S.update(OLLAMA_OK=o, GEMMA_OK=g, BGE_OK=b, WOLOF_OK=w)
#         if not o:
#             raise RuntimeError("Serveur Ollama injoignable (" + OLLAMA_URL + ") : " + str(modeles))
#         from langchain_ollama import ChatOllama
#         if g:
#             S["GEMMA_LLM"] = ChatOllama(model=MODELE_CHAT, base_url=OLLAMA_URL, temperature=0)
#         if w:
#             S["WOLOF_LLM"] = ChatOllama(model=MODELE_WOLOF_OLLAMA, base_url=OLLAMA_URL, temperature=0.3)
#         if not b:
#             raise RuntimeError(f"Modèle d'embeddings {MODELE_EMBED} absent. Modèles : {modeles}")
#     except Exception as e:
#         S["OLLAMA_ERREUR"] = str(e)

#     # 2. Qdrant
#     try:
#         if not S["BGE_OK"]:
#             raise RuntimeError("Embeddings indisponibles (Ollama / bge-m3).")
#         if not QDRANT_URL or not QDRANT_API_KEY:
#             raise RuntimeError("QDRANT_URL ou QDRANT_API_KEY manquant dans les secrets.")
#         from qdrant_client import QdrantClient
#         from langchain_ollama import OllamaEmbeddings
#         from langchain_qdrant import QdrantVectorStore

#         client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY, timeout=30, check_compatibility=False)
#         collections = [c.name for c in client.get_collections().collections]
#         if COLLECTION not in collections:
#             raise RuntimeError(f"La collection {COLLECTION} n'existe pas. Collections : {collections}")
#         S["POINTS"] = client.get_collection(COLLECTION).points_count or 0
#         embeddings = OllamaEmbeddings(model=MODELE_EMBED, base_url=OLLAMA_URL)
#         S["VECTORSTORE"] = QdrantVectorStore.from_existing_collection(
#             embedding=embeddings, collection_name=COLLECTION, url=QDRANT_URL, api_key=QDRANT_API_KEY
#         )
#         S["QDRANT_OK"] = True
#     except Exception as e:
#         S["QDRANT_ERREUR"] = str(e)

#     # 3. LangGraph : récupération -> génération
#     try:
#         if not S["QDRANT_OK"]:
#             raise RuntimeError("Qdrant n'est pas disponible.")
#         from typing import TypedDict
#         from langgraph.graph import StateGraph, START, END

#         class EtatHospitalAI(TypedDict):
#             question: str
#             langue: str
#             historique: list
#             contexte: str
#             reponse: str

#         def recuperer_documents(etat):
#             docs = S["VECTORSTORE"].similarity_search(etat["question"], k=K)
#             contexte = "\n\n".join(f"DOCUMENT {i}\n{d.page_content}" for i, d in enumerate(docs, 1))
#             return {"contexte": contexte}

#         def generer_reponse(etat):
#             rep = generer_reponse_texte(etat["question"], etat["contexte"], etat["historique"], etat["langue"])
#             return {"reponse": rep}

#         g = StateGraph(EtatHospitalAI)
#         g.add_node("recuperer_documents", recuperer_documents)
#         g.add_node("generer_reponse", generer_reponse)
#         g.add_edge(START, "recuperer_documents")
#         g.add_edge("recuperer_documents", "generer_reponse")
#         g.add_edge("generer_reponse", END)
#         S["AGENT"] = g.compile()
#         S["AGENT_OK"] = True
#     except Exception as e:
#         S["AGENT_ERREUR"] = repr(e)

#     return S


# def enregistrer_demande(nom, telephone, motif):
#     d = {"date": datetime.now().isoformat(), "nom": nom, "telephone": telephone, "motif": motif}
#     chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "demandes_rappel.jsonl")
#     with open(chemin, "a", encoding="utf-8") as f:
#         f.write(json.dumps(d, ensure_ascii=False) + "\n")


# S = initialiser_services()
# EN_LIGNE = S["BGE_OK"] and S["QDRANT_OK"] and S["AGENT_OK"]
# if not EN_LIGNE:
#     # Ne pas garder une panne en cache : la prochaine interaction réessaiera.
#     initialiser_services.clear()

# # ============================================================
# # ÉTAT ET NAVIGATION
# # ============================================================
# PAGES = [("Accueil", "🏠"), ("Assistant IA", "🤖"), ("Mes rendez-vous", "📅"), ("Services", "🩻"),
#          ("FAQ", "❓"), ("Diagnostic", "🔧"), ("À propos", "ℹ️"), ("Contact", "✉️")]

# for cle, val in [("page", "Accueil"), ("historique", []), ("thread_id", str(uuid.uuid4())),
#                  ("menu_open", False), ("pending", None), ("a_repondre", None),
#                  ("audio_n", 0), ("erreur_chat", None)]:
#     if cle not in st.session_state:
#         st.session_state[cle] = val


# def aller(page):
#     st.session_state.page = page
#     st.session_state.menu_open = False


# with st.sidebar:
#     afficher_html(f'<div class="brand" style="padding:8px 4px 14px">{HEART_SVG}<div><b>Hospital<span>AI</span></b><small>{NOM_HOPITAL}</small></div></div>')
#     for nom, ic in PAGES:
#         st.button(f"{ic}  {nom}", key=f"menu_{nom}", use_container_width=True,
#                   type="primary" if st.session_state.page == nom else "secondary", on_click=aller, args=(nom,))
#     st.divider()
#     (st.success if EN_LIGNE else st.error)("Moteur IA disponible" if EN_LIGNE else "Moteur IA indisponible")
#     st.caption("Ensemble pour une meilleure santé")


# def barre_mobile():
#     with st.container(key="topbar"):
#         c1, c2 = st.columns([1, 5])
#         with c1:
#             if st.button("☰", key="burger"):
#                 st.session_state.menu_open = not st.session_state.menu_open
#                 st.rerun()
#         with c2:
#             afficher_html(f'<div class="brand">{HEART_SVG}<div><b>Hospital<span>AI</span></b></div></div>')
#     if st.session_state.menu_open:
#         with st.container(key="mobilenav"):
#             for nom, ic in PAGES:
#                 st.button(f"{ic}  {nom}", key=f"mob_{nom}", use_container_width=True, on_click=aller, args=(nom,))


# def entete():
#     barre_mobile()
#     statut = ('<span class="badge-on"><span class="dot-on"></span>En ligne</span>' if EN_LIGNE
#               else '<span class="badge-off">● Indisponible</span>')
#     afficher_html(f"""
#     <div class="hero">
#       <div class="brand">{HEART_SVG}<div><b>Hospital<span>AI</span></b><small>Votre assistant intelligent à l'hôpital · {NOM_HOPITAL}</small></div></div>
#       <div>{statut}</div>
#     </div>""")


# def poser(question):
#     st.session_state.pending = question
#     aller("Assistant IA")


# # ============================================================
# # ACCUEIL
# # ============================================================
# def page_accueil():
#     entete()
#     afficher_html("""
#     <div class="chips">
#       <div class="chip"><i>🕐</i>Informations<br>24h/24 – 7j/7</div>
#       <div class="chip"><i>📅</i>Prise de<br>rendez-vous</div>
#       <div class="chip"><i>📍</i>Orientation<br>des services</div>
#       <div class="chip"><i>🎙️</i>Questions<br>par la voix</div>
#       <div class="chip"><i>🌍</i>Assistant<br>multilingue</div>
#     </div>""")
#     afficher_html(f"""
#     <div class="stage">
#       <div>{ROBOT_SVG}</div>
#       <div>
#         <div class="bubble-bot">Bonjour ! 👋<br>Je suis HospitalAI, votre assistant intelligent de l'{NOM_HOPITAL}.<br>
#         Je suis là pour vous informer, vous orienter et répondre à vos questions sur nos services.</div>
#         <div class="ask">Que souhaitez-vous faire aujourd'hui ?</div>
#       </div>
#     </div>""")
#     actions = [("🏢  Informations sur l'hôpital", "Présente-moi l'hôpital et ses informations générales."),
#                ("🕐  Horaires et contacts", "Quels sont les horaires et les contacts de l'hôpital ?"),
#                ("📅  Prendre un rendez-vous", None),
#                ("🩻  Services disponibles", "Quels sont les services disponibles dans l'hôpital ?"),
#                ("❓  Questions fréquentes", "Quelles sont les questions fréquentes des patients ?"),
#                ("💬  Autre question", "Bonjour, j'ai une autre question.")]
#     c1, c2 = st.columns(2)
#     for i, (lib, q) in enumerate(actions):
#         with (c1 if i % 2 == 0 else c2):
#             if q is None:
#                 st.button(lib, key=f"act{i}", on_click=aller, args=("Mes rendez-vous",))
#             else:
#                 st.button(lib, key=f"act{i}", on_click=poser, args=(q,))
#     st.button("🤖  Ouvrir l'assistant IA", key="open_chat", type="primary", use_container_width=True,
#               on_click=aller, args=("Assistant IA",))
#     afficher_html("""
#     <div class="trust"><div>🛡️ Accès facile et sécurisé</div><div>⚡ Réponses rapides et fiables</div><div>🤝 Un service pour tous</div></div>""")


# # ============================================================
# # ASSISTANT IA (texte + vocal)
# # ============================================================
# def bulle(role, contenu, heure=""):
#     h = f"<time>{heure}</time>" if heure else ""
#     if role == "user":
#         return f'<div class="row user"><div class="msg user">{fmt(contenu)}{h}</div></div>'
#     return f'<div class="row"><div class="av">{MINI_SVG}</div><div class="msg bot">{fmt(contenu)}{h}</div></div>'


# DOTS = f'<div class="row"><div class="av">{MINI_SVG}</div><div class="msg bot"><div class="typing"><span></span><span></span><span></span></div></div></div>'


# def envoyer_transcription():
#     """Callback du bouton d'envoi : s'exécute avant le rechargement de la page."""
#     texte = str(st.session_state.get("texte_audio", "")).strip()
#     if texte:
#         st.session_state.pending = texte
#     st.session_state["texte_audio"] = ""
#     st.session_state["audio_pret"] = False
#     st.session_state.audio_n += 1  # remet l'enregistreur à zéro


# def page_assistant():
#     barre_mobile()
#     statut = "● En ligne" if EN_LIGNE else "● Indisponible"
#     afficher_html(f"""
#     <div class="chat-head"><div class="av">{MINI_SVG}</div>
#       <div><b style="font-size:17px">HospitalAI</b><br><small style="color:{'#16a34a' if EN_LIGNE else '#dc2626'};font-weight:600">{statut}</small></div></div>""")
#     if not EN_LIGNE:
#         st.error("L'agent IA n'est pas disponible. Consultez la page Diagnostic.")
#         return

#     if not st.session_state.historique:
#         afficher_html(bulle("bot", "Bonjour ! 👋\nJe suis HospitalAI, votre assistant de l'" + NOM_HOPITAL + ".\nComment puis-je vous aider ?"))
#     for el in st.session_state.historique:
#         afficher_html(bulle(el["role"], el["content"], el.get("heure", "")))

#     if st.session_state.a_repondre:
#         afficher_html(DOTS)

#     langues = ["Français", "Wolof", "English"]
#     if "langue_chat" not in st.session_state:
#         st.session_state.langue_chat = "Français"
#     st.selectbox("🌍 Langue de conversation", langues, key="langue_chat",
#                  help="La langue choisie sert à la réponse et à la reconnaissance vocale.")
#     if st.session_state.langue_chat == "Wolof" and S.get("WOLOF_LLM") is not None:
#         modele_affiche = MODELE_WOLOF_OLLAMA
#     else:
#         modele_affiche = MODELE_GEMINI
#     st.caption(f"Modèle actif : **{modele_affiche}**")
#     if st.session_state.langue_chat == "Wolof":
#         st.caption("⚠️ Le wolof est moins fiable que le français : vérifiez toujours les informations importantes auprès du personnel.")

#     # ---------------- VOCAL ----------------
#     with st.expander("🎙️ Poser ma question par la voix", expanded=False):
#         if not GEMINI_API_KEY:
#             st.warning("Le vocal nécessite la clé GEMINI_API_KEY dans les secrets.")
#         st.caption("Choisissez d'abord la langue ci-dessus, enregistrez votre message, puis cliquez sur « Transcrire ». "
#                    "Vous pourrez relire et corriger le texte avant de l'envoyer.")
#         audio = st.audio_input("Enregistrer votre message", key=f"audio_{st.session_state.audio_n}")

#         if st.button("📝 Transcrire le message vocal", key="btn_transcrire",
#                      use_container_width=True, disabled=(audio is None or not GEMINI_API_KEY)):
#             try:
#                 with st.spinner("Transcription en cours..."):
#                     texte = transcrire_audio(audio.getvalue(), getattr(audio, "type", None) or "audio/wav",
#                                              st.session_state.langue_chat)
#                 if texte:
#                     st.session_state["texte_audio"] = texte
#                     st.session_state["audio_pret"] = True
#                 else:
#                     st.warning("Aucune parole détectée. Réessayez dans un endroit calme.")
#             except Exception as e:
#                 st.error("La transcription a échoué. Réessayez dans un instant ou écrivez votre question dans le champ de texte.")
#                 st.session_state.erreur_chat = "Transcription : " + repr(e)

#         if st.session_state.get("audio_pret"):
#             st.text_area("Texte reconnu (modifiable avant envoi)", key="texte_audio", height=110)
#             st.button("📨 Envoyer à HospitalAI", key="btn_envoyer_audio", type="primary",
#                       use_container_width=True, on_click=envoyer_transcription)

#     # ---------------- TEXTE ----------------
#     question = st.chat_input("Posez votre question ici...")
#     if not question and st.session_state.pending:
#         question, st.session_state.pending = st.session_state.pending, None

#     if question and question.strip():
#         st.session_state.historique.append(
#             {"role": "user", "content": question.strip(), "heure": datetime.now().strftime("%H:%M")})
#         st.session_state.a_repondre = question.strip()
#         st.rerun()

#     if st.session_state.a_repondre:
#         q = st.session_state.a_repondre
#         try:
#             res = S["AGENT"].invoke({
#                 "question": q,
#                 "langue": st.session_state.langue_chat,
#                 "historique": st.session_state.historique[:-1],
#                 "contexte": "",
#                 "reponse": "",
#             })
#             reponse = res.get("reponse") or "Je n'ai pas réussi à produire une réponse."
#         except Exception as e:
#             reponse = "Désolé, une erreur est survenue pendant la génération de la réponse."
#             st.session_state.erreur_chat = repr(e)
#         st.session_state.historique.append(
#             {"role": "assistant", "content": reponse, "heure": datetime.now().strftime("%H:%M")})
#         st.session_state.a_repondre = None
#         st.rerun()

#     if st.session_state.historique:
#         if st.button("🗑️ Effacer la conversation"):
#             st.session_state.historique = []
#             st.session_state.thread_id = str(uuid.uuid4())
#             st.rerun()


# # ============================================================
# # AUTRES PAGES
# # ============================================================
# def page_rendezvous():
#     entete()
#     st.subheader("📅 Demande de rappel / rendez-vous")
#     st.info("Ce formulaire enregistre une demande localement. Il ne confirme pas un rendez-vous et n'envoie pas automatiquement une notification au personnel.")
#     with st.form("form_rdv"):
#         nom = st.text_input("Nom et prénom")
#         tel = st.text_input("Téléphone")
#         motif = st.text_area("Motif de la demande")
#         ok = st.form_submit_button("Enregistrer ma demande", use_container_width=True)
#     if ok:
#         if not nom.strip() or not tel.strip() or not motif.strip():
#             st.warning("Veuillez renseigner tous les champs.")
#         else:
#             try:
#                 enregistrer_demande(nom, tel, motif)
#                 st.success("Votre demande a été enregistrée. Elle devra être consultée par le personnel.")
#             except Exception:
#                 st.error("Impossible d'enregistrer la demande pour le moment.")


# def page_services():
#     entete()
#     st.subheader("🩻 Services hospitaliers")
#     st.write("Retrouvez les services décrits dans la documentation de l'établissement.")
#     st.button("Interroger l'assistant sur les services", on_click=poser,
#               args=("Quels sont les services disponibles dans l'hôpital ?",))


# def page_faq():
#     entete()
#     st.subheader("❓ Questions fréquentes")
#     for q in ["Quels sont les services de l'hôpital ?", "Comment préparer une demande de rendez-vous ?",
#               "Comment contacter l'hôpital ?", "Quels documents dois-je apporter lors d'une consultation ?"]:
#         with st.expander(q):
#             st.write("Pour une réponse adaptée aux informations disponibles, utilisez l'assistant HospitalAI.")
#             st.button("Demander à l'assistant", key="faq_" + q, on_click=poser, args=(q,))


# def page_diagnostic():
#     entete()
#     st.subheader("🔧 Diagnostic technique")

#     def ligne(nom, ok, detail=""):
#         (st.success if ok else st.error)(f"{'✅' if ok else '❌'} {nom} — {'opérationnel' if ok else 'indisponible'}")
#         if detail:
#             st.caption(str(detail))

#     ligne("Serveur Ollama", S["OLLAMA_OK"], S["OLLAMA_ERREUR"] or OLLAMA_URL)
#     ligne("Clé Gemini (chat + vocal)", S["GEMINI_OK"], "Principal : " + MODELE_GEMINI + " | Secours : " + (MODELE_GEMINI_SECOURS or "aucun"))
#     ligne("Modèle Gemma (secours)", S["GEMMA_OK"], MODELE_CHAT)
#     ligne("Modèle BGE-M3", S["BGE_OK"], MODELE_EMBED)
#     if MODELE_WOLOF_OLLAMA:
#         ligne("Modèle wolof (Ollama)", S["WOLOF_OK"], MODELE_WOLOF_OLLAMA)
#     else:
#         st.info("Wolof : pas de modèle dédié configuré, Gemini est utilisé (qualité limitée).")
#     ligne("Connexion Qdrant", S["QDRANT_OK"], S["QDRANT_ERREUR"])
#     ligne("Graphe LangGraph", S["AGENT_OK"], S["AGENT_ERREUR"])
#     st.divider()
#     st.write("Collection :", COLLECTION)
#     st.write("Nombre de vecteurs :", S["POINTS"])
#     st.write("Modèle d'embedding :", MODELE_EMBED)
#     if st.session_state.get("erreur_chat"):
#         st.warning("Dernière erreur de l'assistant :")
#         st.code(st.session_state.erreur_chat)
#     q = st.text_input("Question de test", value="Quels services sont disponibles dans l'hôpital ?")
#     if st.button("Tester Qdrant", use_container_width=True):
#         if not S["QDRANT_OK"]:
#             st.error("Qdrant n'est pas connecté.")
#         else:
#             try:
#                 docs = S["VECTORSTORE"].similarity_search(q, k=K)
#                 st.success(f"{len(docs)} document(s) retrouvé(s).")
#                 for i, d in enumerate(docs, 1):
#                     with st.expander(f"Document {i}"):
#                         st.write(d.page_content[:2500])
#                         st.json(d.metadata)
#             except Exception as e:
#                 st.error("Échec de la recherche vectorielle.")
#                 st.code(repr(e))
#     if st.button("🔄 Réinitialiser les services"):
#         st.cache_resource.clear()
#         st.rerun()


# def page_apropos():
#     entete()
#     st.subheader("ℹ️ À propos de HospitalAI")
#     st.write("HospitalAI est un prototype d'assistant numérique destiné à faciliter l'accès aux informations hospitalières.")
#     st.markdown("- **Streamlit** : interface utilisateur\n- **Gemini** : réponses (français, anglais, wolof) et transcription vocale\n- **Gemma 4 (Ollama)** : modèle de secours\n- **BGE-M3** : embeddings multilingues\n- **Qdrant** : base vectorielle\n- **LangGraph** : orchestration RAG")
#     st.warning("Prototype d'information : pas de diagnostic médical, ne remplace pas l'avis d'un professionnel de santé.")


# def page_contact():
#     entete()
#     st.subheader("✉️ Contact")
#     st.write(NOM_HOPITAL)
#     st.info("Les coordonnées officielles doivent être renseignées et vérifiées par l'établissement avant la mise en production.")


# PAGES_FONCTIONS = {"Accueil": page_accueil, "Assistant IA": page_assistant, "Mes rendez-vous": page_rendezvous,
#                    "Services": page_services, "FAQ": page_faq, "Diagnostic": page_diagnostic,
#                    "À propos": page_apropos, "Contact": page_contact}
# PAGES_FONCTIONS.get(st.session_state.page, page_accueil)()

# afficher_html("""<div class="footer">HospitalAI — Prototype d'assistance numérique hospitalière<br>
# Les réponses générées doivent être vérifiées par le personnel compétent.</div>""")
# Fin vocal
import os, re, html, time, uuid
from datetime import datetime
import streamlit as st
import streamlit.components.v1 as components
import requests

# ----------------------------- CONFIGURATION -----------------------------
st.set_page_config(page_title="RadiologyAI | Assistant de radiologie", page_icon="🩻", layout="wide", initial_sidebar_state="expanded")
for key in ("OLLAMA_BASE_URL", "QDRANT_URL", "QDRANT_API_KEY", "GEMINI_API_KEY", "MODELE_CHAT", "MODELE_GEMINI", "MODELE_EMBED", "COLLECTION", "MODELE_WOLOF_OLLAMA", "MODELE_GEMINI_SECOURS"):
    try:
        value = st.secrets.get(key)
        if value is not None and str(value).strip(): os.environ[key] = str(value).strip()
    except Exception: pass

HOSPITAL = os.getenv("NOM_HOPITAL", "Hôpital Régional de Thiès")
OLLAMA_URL = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434").rstrip("/")
QDRANT_URL = os.getenv("QDRANT_URL", "").strip(); QDRANT_KEY = os.getenv("QDRANT_API_KEY", "").strip()
GEMINI_KEY = os.getenv("GEMINI_API_KEY", "").strip()
MODEL_GEMINI = os.getenv("MODELE_GEMINI", "gemini-3.8-flash")
MODEL_GEMINI_BACKUP = os.getenv("MODELE_GEMINI_SECOURS", "gemini-3.5-flash")
MODEL_EMBED = os.getenv("MODELE_EMBED", "bge-m3")
MODEL_CHAT = os.getenv("MODELE_CHAT", "gemma4:e4b")
MODEL_WOLOF = os.getenv("MODELE_WOLOF_OLLAMA", "").strip()
COLLECTION = os.getenv("COLLECTION", "radiologiehospital")
TOP_K = int(os.getenv("TOP_K", "4"))

# ----------------------------- PREMIUM THEME -----------------------------
CSS = r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root{--bg:#04152c;--panel:#082343;--panel2:#0b2d52;--line:#23618b;--cyan:#18e5f4;--cyan2:#00bcd4;--white:#f4faff;--muted:#a9c4dc}
html,body,[class*="css"]{font-family:Inter, sans-serif}
.stApp{background:radial-gradient(ellipse at 72% 0%,#0d4b7c 0%,#061d3a 36%,#031226 78%);color:var(--white)}
.block-container{max-width:1600px;padding-top:1rem;padding-bottom:2rem}
#MainMenu,footer,[data-testid="stToolbar"],[data-testid="stDecoration"]{visibility:hidden}
header[data-testid="stHeader"]{background:transparent}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#061b35,#031226);border-right:1px solid #164a70}
[data-testid="stSidebar"] *{color:#eaf7ff}
[data-testid="stSidebar"] .stButton>button{background:transparent;border:1px solid transparent;color:#d8efff;text-align:left;border-radius:13px;padding:.72rem .85rem}
[data-testid="stSidebar"] .stButton>button:hover{background:#0b3859;border-color:#087f9d}
.brand{display:flex;align-items:center;gap:12px;padding:8px 2px 20px}.brand-icon{width:52px;height:52px;border:2px solid var(--cyan);border-radius:16px;display:grid;place-items:center;color:var(--cyan);font-size:28px;box-shadow:0 0 22px #00d9ff55}.brand-name{font-size:27px;font-weight:800;letter-spacing:-1px}.brand-name span{color:var(--cyan)}.brand-sub{font-size:11px;color:#9bbbd4;letter-spacing:.8px;text-transform:uppercase}
.hero{min-height:170px;border:1px solid #1d6591;border-radius:22px;padding:24px 28px;margin-bottom:16px;background:linear-gradient(90deg,#071c38f5 0%,#0a3156df 53%,#07345b99 100%),url('https://images.unsplash.com/photo-1559757175-0eb30cd8c063?auto=format&fit=crop&w=1500&q=85') center/cover;box-shadow:0 15px 45px #0005;display:flex;align-items:center;justify-content:space-between;gap:20px}
.hero h1{font-size:clamp(25px,3vw,42px);line-height:1.15;margin:0 0 10px;color:#f6fbff;font-weight:800}.hero h1 span{color:var(--cyan);text-shadow:0 0 20px #00dfff66}.hero p{margin:0;color:#c4d8e9;font-size:14px;max-width:720px}.status{white-space:nowrap;border:1px solid #00d99b;border-radius:99px;padding:9px 14px;background:#052e38;color:#b9ffe8;font-weight:700;font-size:12px}.led{display:inline-block;width:9px;height:9px;background:#22e58b;border-radius:50%;margin-right:8px;box-shadow:0 0 12px #22e58b}
.feature-row{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:0 0 16px}.feature{background:linear-gradient(135deg,#0d3458,#092541);border:1px solid #28658c;border-radius:15px;padding:12px 15px;display:flex;align-items:center;gap:12px;color:#eaf8ff}.feature b{display:block;font-size:13px}.feature small{color:#9fc0d9;font-size:11px}.feature .ico{font-size:24px;color:var(--cyan)}
.panel{background:linear-gradient(145deg,#082442ee,#061a33f2);border:1px solid #1c5a82;border-radius:20px;padding:17px;box-shadow:0 14px 35px #0003}.panel-title{font-weight:750;font-size:16px;margin-bottom:13px;color:#f2faff}.muted{color:#9dbbd3;font-size:12px}.chat-area{min-height:450px;max-height:620px;overflow-y:auto;padding:10px 5px}.bubble{max-width:90%;padding:14px 17px;border-radius:17px;margin:10px 0;line-height:1.55;font-size:14px;white-space:pre-wrap;box-shadow:0 6px 18px #0002}.bubble.user{margin-left:auto;background:linear-gradient(120deg,#1264a5,#0e477e);border:1px solid #3296d2;color:white;border-bottom-right-radius:5px}.bubble.bot{background:linear-gradient(145deg,#153957,#102d4a);border:1px solid #376789;color:#f2f8ff;border-bottom-left-radius:5px}.bubble .meta{display:block;text-align:right;color:#a9c7dc;font-size:10px;margin-top:7px}.bot-label{display:inline-block;border:1px solid #00bcd4;color:#4ceeff;border-radius:99px;padding:3px 9px;font-size:10px;font-weight:700;margin-bottom:8px}.warning{background:#0d3b60;border:1px solid #2876a6;border-radius:13px;padding:11px 13px;color:#d8efff;font-size:12px;margin-top:12px}
.stTextInput input,.stTextArea textarea,.stSelectbox div[data-baseweb="select"]>div{background:#0a2b4b!important;color:#effaff!important;border:1px solid #32719a!important;border-radius:12px!important}.stTextInput label,.stSelectbox label,.stAudioInput label{color:#cde7f7!important}
.stButton>button{background:linear-gradient(120deg,#0c466c,#0b7591);color:white;border:1px solid #2aa5c2;border-radius:12px;font-weight:650;min-height:42px;transition:.2s}.stButton>button:hover{border-color:#28f0ff;box-shadow:0 0 18px #00dfff55;transform:translateY(-1px)}.stButton>button[kind="primary"]{background:linear-gradient(110deg,#00b9d2,#087eae);border:1px solid #4df3ff;color:#001a2d}
[data-testid="stChatInput"] textarea{background:#0b2e4e!important;color:white!important;border:1px solid #3983ad!important;border-radius:16px!important}
.voice-card{background:linear-gradient(145deg,#0a3153,#071d36);border:1px solid #2a7198;border-radius:18px;padding:16px;margin-bottom:14px}.mic{font-size:42px;text-align:center;color:#22e8f4;text-shadow:0 0 20px #00dfff}.wave{font-size:22px;letter-spacing:3px;text-align:center;color:#1ce8f5;margin:4px 0 10px}.lang-option{border:1px solid #326d91;border-radius:12px;padding:10px 12px;margin:7px 0;background:#092844}.lang-active{border:1px solid #16e5ed;background:linear-gradient(90deg,#075477,#0b3657);box-shadow:0 0 14px #00dfff33}.footer-note{border:1px solid #2c668c;border-radius:14px;padding:13px;background:#092b49;color:#c7e2f4;font-size:12px}
hr{border-color:#1a496b!important}
@media(max-width:1050px){.hero{padding:20px}.feature-row{grid-template-columns:1fr}.chat-area{min-height:300px}}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# ----------------------------- BACKEND -----------------------------
def gemini_generate(system_prompt, prompt):
    if not GEMINI_KEY: raise RuntimeError("GEMINI_API_KEY manquante dans les secrets Streamlit.")
    from google import genai
    from google.genai import types
    client = genai.Client(api_key=GEMINI_KEY)
    last = None
    for model in [MODEL_GEMINI, MODEL_GEMINI_BACKUP]:
        if not model: continue
        for delay in (0, 2, 5):
            try:
                if delay: time.sleep(delay)
                result = client.models.generate_content(model=model, contents=prompt, config=types.GenerateContentConfig(system_instruction=system_prompt))
                return (result.text or "").strip()
            except Exception as exc:
                last = exc
                if not any(x in repr(exc) for x in ("503", "429", "UNAVAILABLE", "RESOURCE_EXHAUSTED")): break
    raise RuntimeError(f"Gemini n'a pas pu répondre : {last}")

def ollama_status():
    try:
        r=requests.get(OLLAMA_URL+"/api/tags",timeout=5); r.raise_for_status()
        names=[x.get("name","") for x in r.json().get("models",[])]
        return True, names
    except Exception as e: return False, str(e)

@st.cache_resource(show_spinner="Connexion à RadiologyAI...")
def init_rag():
    result={"ollama":False,"bge":False,"qdrant":False,"rag":False,"vectorstore":None,"points":0,"error":None}
    try:
        ok, models=ollama_status(); result["ollama"]=ok
        if not ok: raise RuntimeError(f"Ollama inaccessible : {models}")
        if not any(n==MODEL_EMBED or n.startswith(MODEL_EMBED+":") for n in models): raise RuntimeError(f"Modèle {MODEL_EMBED} absent d'Ollama.")
        result["bge"]=True
        if not QDRANT_URL or not QDRANT_KEY: raise RuntimeError("QDRANT_URL / QDRANT_API_KEY manquants.")
        from qdrant_client import QdrantClient
        from langchain_ollama import OllamaEmbeddings
        from langchain_qdrant import QdrantVectorStore
        client=QdrantClient(url=QDRANT_URL,api_key=QDRANT_KEY,timeout=20,check_compatibility=False)
        names=[c.name for c in client.get_collections().collections]
        if COLLECTION not in names: raise RuntimeError(f"Collection Qdrant introuvable : {COLLECTION}")
        result["points"]=client.get_collection(COLLECTION).points_count or 0
        embeddings=OllamaEmbeddings(model=MODEL_EMBED,base_url=OLLAMA_URL)
        result["vectorstore"]=QdrantVectorStore.from_existing_collection(embedding=embeddings,collection_name=COLLECTION,url=QDRANT_URL,api_key=QDRANT_KEY)
        result["qdrant"]=True; result["rag"]=True
    except Exception as e: result["error"]=str(e)
    return result

SERVICES=init_rag()

def answer_question(question, language, history):
    # Orchestration RAG en deux étapes avec LangGraph : récupération puis génération.
    from typing import TypedDict
    from langgraph.graph import StateGraph, START, END
    class RagState(TypedDict):
        question: str
        language: str
        history: list
        context: str
        sources: list
        answer: str
    def retrieve(state):
        context="Aucun extrait documentaire n'a été récupéré. Ne donne aucune information spécifique à l'établissement qui ne soit pas sourcée."
        sources=[]
        if SERVICES["rag"]:
            docs=SERVICES["vectorstore"].similarity_search(state["question"],k=TOP_K)
            if docs:
                context="\n\n".join(f"SOURCE {i+1}: {d.page_content}" for i,d in enumerate(docs))
                sources=[d.metadata for d in docs]
        return {"context":context,"sources":sources}
    def generate(state):
        lang_rules={"Français":"Réponds exclusivement en français.","Wolof":"Réponds en wolof sénégalais simple, en alphabet latin. Si tu n'es pas certain d'une traduction, indique-le et ajoute un bref résumé en français.","English":"Answer exclusively in English."}
        system=f"""Tu es RadiologyAI, assistant d'information du service de radiologie de {HOSPITAL}. {lang_rules[state['language']]}
RÈGLES : informations propres à l'établissement uniquement depuis les sources; si les sources sont absentes ou insuffisantes, dis-le clairement. Ne pose jamais de diagnostic, ne prescris aucun traitement et n'interprète pas une image médicale. Pour urgence ou symptômes graves, recommande de contacter immédiatement les urgences ou un professionnel de santé. Ne remplace jamais un professionnel de santé. Réponds clairement et avec empathie.
DOCUMENTS RÉCUPÉRÉS :\n{state['context']}"""
        recent="\n".join(f"{m['role']}: {m['content']}" for m in state['history'][-6:])
        prompt=f"Conversation récente:\n{recent}\n\nQuestion: {state['question']}"
        return {"answer":gemini_generate(system,prompt)}
    graph=StateGraph(RagState)
    graph.add_node("retrieve",retrieve); graph.add_node("generate",generate)
    graph.add_edge(START,"retrieve"); graph.add_edge("retrieve","generate"); graph.add_edge("generate",END)
    result=graph.compile().invoke({"question":question,"language":language,"history":history,"context":"","sources":[],"answer":""})
    return result["answer"],result["sources"]

def transcribe_audio(audio_bytes,mime,language):
    if not GEMINI_KEY: raise RuntimeError("Clé Gemini absente.")
    from google import genai
    from google.genai import types
    client=genai.Client(api_key=GEMINI_KEY)
    names={"Français":"français","Wolof":"wolof sénégalais","English":"anglais"}
    part=types.Part.from_bytes(data=audio_bytes,mime_type=mime or "audio/wav")
    prompt=f"Transcris fidèlement cet enregistrement en {names[language]}. Réponds uniquement avec les paroles transcrites."
    last=None
    for model in [MODEL_GEMINI,MODEL_GEMINI_BACKUP]:
        try:
            r=client.models.generate_content(model=model,contents=[prompt,part]); return (r.text or "").strip()
        except Exception as e: last=e
    raise RuntimeError(str(last))

def speak_text(text,language):
    # gTTS ne propose pas de voix Wolof native : on ne prétend pas la prendre en charge.
    if language=="Wolof": return None
    from gtts import gTTS
    import io
    lang="en" if language=="English" else "fr"
    buffer=io.BytesIO(); gTTS(text=text,lang=lang).write_to_fp(buffer); buffer.seek(0); return buffer.getvalue()

# ----------------------------- SESSION -----------------------------
for key,default in {"page":"Assistant IA","history":[],"language":"Français","transcript":"","audio_ready":False,"menu_open":False,"last_sources":[]}.items():
    if key not in st.session_state: st.session_state[key]=default

def status_html():
    return '<span class="status"><span class="led"></span>Interface active</span>'

def sidebar():
    with st.sidebar:
        st.markdown('<div class="brand"><div class="brand-icon">🩻</div><div><div class="brand-name">Radiology<span>AI</span></div><div class="brand-sub">Assistant intelligent de radiologie</div></div></div>',unsafe_allow_html=True)
        st.markdown('<div class="muted">ESPACE DE TRAVAIL</div>',unsafe_allow_html=True)
        for label,icon in [("Accueil","⌂"),("Assistant IA","▣"),("Historique","◷"),("Documents","▤"),("Paramètres","⚙")]:
            if st.button(f"{icon}   {label}",key="nav_"+label,use_container_width=True): st.session_state.page=label
        st.markdown("---")
        if SERVICES["rag"]: st.success("RAG connecté")
        else: st.warning("RAG non connecté")
        st.caption(f"Collection : {COLLECTION}\n\nVecteurs détectés : {SERVICES['points']}")
        st.markdown('<div class="muted">Prototype de démonstration · validation clinique requise</div>',unsafe_allow_html=True)

def header():
    st.markdown(f'''<div class="hero"><div><h1>Votre assistant de radiologie,<br>disponible <span>à tout moment</span></h1><p>Posez vos questions par texte ou par la voix, en français, en wolof ou en anglais.<br>Obtenez des informations claires sur les examens et leur préparation.</p></div>{status_html()}</div>''',unsafe_allow_html=True)
    st.markdown('''<div class="feature-row"><div class="feature"><span class="ico">▣</span><div><b>Assistant IA</b><small>Conversation texte & voix</small></div></div><div class="feature"><span class="ico">◉</span><div><b>Recherche documentaire</b><small>RAG · Documents du service</small></div></div><div class="feature"><span class="ico">⌁</span><div><b>Français · Wolof · English</b><small>Interface multilingue</small></div></div></div>''',unsafe_allow_html=True)

def render_chat():
    st.markdown('<div class="panel"><div class="panel-title">💬 Conversation avec RadiologyAI</div>',unsafe_allow_html=True)
    if not st.session_state.history:
        st.markdown('<div class="bubble bot"><span class="bot-label">✦ ASSISTANT IA</span><br>Bonjour ! Je suis RadiologyAI, votre assistant d’information en radiologie. Comment puis-je vous aider aujourd’hui ?<span class="meta">Maintenant</span></div>',unsafe_allow_html=True)
    for item in st.session_state.history:
        role=item["role"]; safe=html.escape(item["content"]).replace("\n","<br>")
        if role=="user": st.markdown(f'<div class="bubble user">{safe}<span class="meta">{item.get("time","")} ✓✓</span></div>',unsafe_allow_html=True)
        else: st.markdown(f'<div class="bubble bot"><span class="bot-label">✦ ASSISTANT IA</span><br>{safe}<span class="meta">{item.get("time","")}</span></div>',unsafe_allow_html=True)
    st.markdown('</div>',unsafe_allow_html=True)
    if st.session_state.history and st.session_state.history[-1]["role"]=="assistant":
        last=st.session_state.history[-1]["content"]
        c1,c2,c3=st.columns([1,1,1])
        with c1:
            if st.button("🔊 Écouter la réponse",use_container_width=True):
                try:
                    audio=speak_text(last,st.session_state.language)
                    if audio: st.audio(audio,format="audio/mp3")
                    else: st.info("La synthèse vocale Wolof n’est pas configurée. La réponse écrite reste disponible.")
                except Exception as e: st.error(f"Synthèse vocale indisponible : {e}")
        with c2:
            if st.button("▢ Copier la réponse",use_container_width=True): st.code(last)
        with c3:
            if st.button("⌕ Voir les sources",use_container_width=True):
                if st.session_state.last_sources:
                    for i,src in enumerate(st.session_state.last_sources,1): st.write(f"Source {i}",src)
                else: st.info("Aucune source documentaire retournée pour cette réponse.")

def process_pending():
    q=st.session_state.pop("pending_question",None)
    if not q: return
    st.session_state.history.append({"role":"user","content":q,"time":datetime.now().strftime("%H:%M")})
    with st.spinner("RadiologyAI prépare une réponse..."):
        try:
            reply,sources=answer_question(q,st.session_state.language,st.session_state.history[:-1])
            st.session_state.last_sources=sources
        except Exception as e:
            reply=f"Je ne peux pas traiter votre demande pour le moment. Vérifiez la connexion aux services IA. Détail technique : {e}"
            st.session_state.last_sources=[]
    st.session_state.history.append({"role":"assistant","content":reply,"time":datetime.now().strftime("%H:%M")})

# ----------------------------- MAIN LAYOUT -----------------------------
sidebar()
header()
left,right=st.columns([2.25,1],gap="medium")
with left:
    render_chat()
    prompt=st.chat_input("Écrivez votre question...")
    if prompt and prompt.strip(): st.session_state.pending_question=prompt.strip(); process_pending(); st.rerun()
    if st.session_state.history and st.button("🗑 Effacer la conversation",key="clear_chat"):
        st.session_state.history=[]; st.session_state.last_sources=[]; st.rerun()
with right:
    st.markdown('<div class="voice-card"><div class="panel-title">🎙 Assistant vocal</div><div class="muted">Posez votre question à l’oral</div><div class="wave">▁▂▃▅▇▅▃▂▅▇▆▃▂▁</div></div>',unsafe_allow_html=True)
    st.selectbox("Langue de conversation",["Français","Wolof","English"],key="language",format_func=lambda x:{"Français":"🇫🇷  Français","Wolof":"🇸🇳  Wolof","English":"🇬🇧  English"}[x])
    st.markdown('<div class="muted">ENREGISTREMENT VOCAL</div>',unsafe_allow_html=True)
    audio=st.audio_input("Enregistrer votre question",key="voice_input")
    if audio is not None:
        st.audio(audio)
        if st.button("📝 Transcrire le message",use_container_width=True):
            try:
                with st.spinner("Transcription en cours..."):
                    st.session_state.transcript=transcribe_audio(audio.getvalue(),getattr(audio,"type",None) or "audio/wav",st.session_state.language)
                st.session_state.audio_ready=True
            except Exception as e: st.error(f"Transcription impossible : {e}")
    if st.session_state.audio_ready:
        st.text_area("Transcription modifiable",key="transcript")
        if st.button("➤ Envoyer la transcription",type="primary",use_container_width=True):
            q=st.session_state.transcript.strip()
            if q: st.session_state.pending_question=q; st.session_state.audio_ready=False; st.session_state.transcript=""; process_pending(); st.rerun()
    st.markdown('<div class="footer-note">🛡️ <b>Information importante</b><br>RadiologyAI fournit des informations générales. Il ne réalise pas de diagnostic et ne remplace pas l’avis d’un professionnel de santé.</div>',unsafe_allow_html=True)

st.markdown('<div style="text-align:center;color:#789bb8;font-size:11px;padding:20px">RadiologyAI · Prototype de démonstration · '+html.escape(HOSPITAL)+'</div>',unsafe_allow_html=True)

