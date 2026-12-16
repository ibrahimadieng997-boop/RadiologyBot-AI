# import os, re, html, time, uuid
# from datetime import datetime
# import streamlit as st
# import streamlit.components.v1 as components
# import requests
# from pathlib import Path
# import base64

# # ----------------------------- CONFIGURATION -----------------------------
# st.set_page_config(page_title="RadiologyAI | Assistant de radiologie", page_icon="🩻", layout="wide", initial_sidebar_state="expanded")
# for key in ("OLLAMA_BASE_URL", "QDRANT_URL", "QDRANT_API_KEY", "GEMINI_API_KEY", "MODELE_CHAT", "MODELE_GEMINI", "MODELE_EMBED", "COLLECTION", "MODELE_WOLOF_OLLAMA", "MODELE_GEMINI_SECOURS"):
#     try:
#         value = st.secrets.get(key)
#         if value is not None and str(value).strip(): os.environ[key] = str(value).strip()
#     except Exception: pass

# HOSPITAL = os.getenv("NOM_HOPITAL", "Hôpital Régional de Thiès")
# OLLAMA_URL = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434").rstrip("/")
# QDRANT_URL = os.getenv("QDRANT_URL", "").strip(); QDRANT_KEY = os.getenv("QDRANT_API_KEY", "").strip()
# GEMINI_KEY = os.getenv("GEMINI_API_KEY", "").strip()
# MODEL_GEMINI = os.getenv("MODELE_GEMINI", "gemini-3.8-flash")
# MODEL_GEMINI_BACKUP = os.getenv("MODELE_GEMINI_SECOURS", "gemini-3.5-flash")
# MODEL_EMBED = os.getenv("MODELE_EMBED", "bge-m3")
# MODEL_CHAT = os.getenv("MODELE_CHAT", "gemma4:e4b")
# MODEL_WOLOF = os.getenv("MODELE_WOLOF_OLLAMA", "").strip()
# COLLECTION = os.getenv("COLLECTION", "radiologiehospital")
# TOP_K = int(os.getenv("TOP_K", "4"))


# # ----------------------------- VISUAL ASSETS -----------------------------
# APP_DIR = Path(__file__).resolve().parent
# ASSET_DIR = APP_DIR / "assets"
# BANNER_PATH = ASSET_DIR / "radiology_banner.webp"
# PROFILE_PATH = ASSET_DIR / "profile.webp"
# VOICE_PANEL_PATH = ASSET_DIR / "voice_panel.webp"

# def image_as_data_uri(path):
#     """Charge une image locale et la convertit en URI intégrable dans le CSS/HTML."""
#     try:
#         raw = path.read_bytes()
#         encoded = base64.b64encode(raw).decode("ascii")
#         suffix = path.suffix.lower()
#         mime = "image/webp" if suffix == ".webp" else "image/png"
#         return f"data:{mime};base64,{encoded}"
#     except Exception:
#         return ""

# BANNER_DATA = image_as_data_uri(BANNER_PATH)
# PROFILE_DATA = image_as_data_uri(PROFILE_PATH)

# # ----------------------------- PREMIUM THEME -----------------------------
# CSS = r"""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
# :root{--bg:#04152c;--panel:#082343;--panel2:#0b2d52;--line:#23618b;--cyan:#18e5f4;--cyan2:#00bcd4;--white:#f4faff;--muted:#a9c4dc}
# html,body,[class*="css"]{font-family:Inter, sans-serif}
# .stApp{background:radial-gradient(ellipse at 72% 0%,#0d4b7c 0%,#061d3a 36%,#031226 78%);color:var(--white)}
# .block-container{max-width:1600px;padding-top:1rem;padding-bottom:2rem}
# #MainMenu,footer,[data-testid="stToolbar"],[data-testid="stDecoration"]{visibility:hidden}
# header[data-testid="stHeader"]{background:transparent}
# [data-testid="stSidebar"]{background:linear-gradient(180deg,#061b35,#031226);border-right:1px solid #164a70}
# [data-testid="stSidebar"] *{color:#eaf7ff}
# [data-testid="stSidebar"] .stButton>button{background:transparent;border:1px solid transparent;color:#d8efff;text-align:left;border-radius:13px;padding:.72rem .85rem}
# [data-testid="stSidebar"] .stButton>button:hover{background:#0b3859;border-color:#087f9d}
# .brand{display:flex;align-items:center;gap:12px;padding:8px 2px 20px}.brand-photo{width:64px;height:64px;flex:0 0 64px;border-radius:50%;object-fit:cover;object-position:center 22%;border:2px solid var(--cyan);box-shadow:0 0 22px #00d9ff77}.brand-name{font-size:27px;font-weight:800;letter-spacing:-1px}.brand-name span{color:var(--cyan)}.brand-sub{font-size:11px;color:#9bbbd4;letter-spacing:.8px;text-transform:uppercase}
# .hero{min-height:190px;border:1px solid #1d6591;border-radius:22px;padding:26px 30px;margin-bottom:16px;background:linear-gradient(90deg,rgba(3,17,38,.97) 0%,rgba(5,32,62,.86) 48%,rgba(4,30,58,.36) 100%),url('__BANNER_DATA__') center/cover no-repeat;box-shadow:0 15px 45px #0005;display:flex;align-items:center;justify-content:space-between;gap:20px}
# .hero h1{font-size:clamp(25px,3vw,42px);line-height:1.15;margin:0 0 10px;color:#f6fbff;font-weight:800}.hero h1 span{color:var(--cyan);text-shadow:0 0 20px #00dfff66}.hero p{margin:0;color:#c4d8e9;font-size:14px;max-width:720px}.status{white-space:nowrap;border:1px solid #00d99b;border-radius:99px;padding:9px 14px;background:#052e38;color:#b9ffe8;font-weight:700;font-size:12px}.led{display:inline-block;width:9px;height:9px;background:#22e58b;border-radius:50%;margin-right:8px;box-shadow:0 0 12px #22e58b}
# .feature-row{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:0 0 16px}.feature{background:linear-gradient(135deg,#0d3458,#092541);border:1px solid #28658c;border-radius:15px;padding:12px 15px;display:flex;align-items:center;gap:12px;color:#eaf8ff}.feature b{display:block;font-size:13px}.feature small{color:#9fc0d9;font-size:11px}.feature .ico{font-size:24px;color:var(--cyan)}
# .panel{background:linear-gradient(145deg,#082442ee,#061a33f2);border:1px solid #1c5a82;border-radius:20px;padding:17px;box-shadow:0 14px 35px #0003}.panel-title{font-weight:750;font-size:16px;margin-bottom:13px;color:#f2faff}.muted{color:#9dbbd3;font-size:12px}.chat-area{min-height:450px;max-height:620px;overflow-y:auto;padding:10px 5px}.bubble{max-width:90%;padding:14px 17px;border-radius:17px;margin:10px 0;line-height:1.55;font-size:14px;white-space:pre-wrap;box-shadow:0 6px 18px #0002}.bubble.user{margin-left:auto;background:linear-gradient(120deg,#1264a5,#0e477e);border:1px solid #3296d2;color:white;border-bottom-right-radius:5px}.bubble.bot{background:linear-gradient(145deg,#153957,#102d4a);border:1px solid #376789;color:#f2f8ff;border-bottom-left-radius:5px}.bubble .meta{display:block;text-align:right;color:#a9c7dc;font-size:10px;margin-top:7px}.bot-label{display:inline-block;border:1px solid #00bcd4;color:#4ceeff;border-radius:99px;padding:3px 9px;font-size:10px;font-weight:700;margin-bottom:8px}.warning{background:#0d3b60;border:1px solid #2876a6;border-radius:13px;padding:11px 13px;color:#d8efff;font-size:12px;margin-top:12px}
# .stTextInput input,.stTextArea textarea,.stSelectbox div[data-baseweb="select"]>div{background:#0a2b4b!important;color:#effaff!important;border:1px solid #32719a!important;border-radius:12px!important}.stTextInput label,.stSelectbox label,.stAudioInput label{color:#cde7f7!important}
# .stButton>button{background:linear-gradient(120deg,#0c466c,#0b7591);color:white;border:1px solid #2aa5c2;border-radius:12px;font-weight:650;min-height:42px;transition:.2s}.stButton>button:hover{border-color:#28f0ff;box-shadow:0 0 18px #00dfff55;transform:translateY(-1px)}.stButton>button[kind="primary"]{background:linear-gradient(110deg,#00b9d2,#087eae);border:1px solid #4df3ff;color:#001a2d}
# [data-testid="stChatInput"] textarea{background:#0b2e4e!important;color:white!important;border:1px solid #3983ad!important;border-radius:16px!important}
# .voice-card{background:linear-gradient(145deg,#0a3153,#071d36);border:1px solid #2a7198;border-radius:18px;padding:16px;margin-bottom:14px}.voice-heading{font-weight:800;font-size:18px;color:#f2faff;margin-bottom:4px}.voice-hint{color:#a9c4dc;font-size:12px;margin-bottom:10px}.voice-visual img{border-radius:18px;border:1px solid #267da3;box-shadow:0 0 24px #00dfff22}.stAudioInput button{width:52px!important;height:52px!important;min-width:52px!important;min-height:52px!important;padding:0!important;border-radius:50%!important;background:linear-gradient(145deg,#20d878,#079e61)!important;border:2px solid #8bffd0!important;box-shadow:0 0 0 4px #19d87920,0 0 16px #19d87966!important;color:white!important;display:flex!important;align-items:center!important;justify-content:center!important;margin:8px auto!important;transition:transform .18s ease,box-shadow .18s ease!important}.stAudioInput button:hover{transform:scale(1.04)!important;box-shadow:0 0 0 5px #19d87925,0 0 20px #19d87988!important}.stAudioInput button svg{width:21px!important;height:21px!important;fill:white!important;color:white!important}.stAudioInput [data-testid="stWidgetLabel"]{text-align:center!important;color:#d8f7ff!important}.lang-option{border:1px solid #326d91;border-radius:12px;padding:10px 12px;margin:7px 0;background:#092844}.lang-active{border:1px solid #16e5ed;background:linear-gradient(90deg,#075477,#0b3657);box-shadow:0 0 14px #00dfff33}.footer-note{border:1px solid #2c668c;border-radius:14px;padding:13px;background:#092b49;color:#c7e2f4;font-size:12px}
# hr{border-color:#1a496b!important}
# @media(max-width:1050px){.hero{padding:20px}.feature-row{grid-template-columns:1fr}.chat-area{min-height:300px}}
# </style>
# """
# CSS = CSS.replace("__BANNER_DATA__", BANNER_DATA or "none")
# st.markdown(CSS, unsafe_allow_html=True)

# # ----------------------------- BACKEND -----------------------------
# def gemini_generate(system_prompt, prompt):
#     if not GEMINI_KEY: raise RuntimeError("GEMINI_API_KEY manquante dans les secrets Streamlit.")
#     from google import genai
#     from google.genai import types
#     client = genai.Client(api_key=GEMINI_KEY)
#     last = None
#     for model in [MODEL_GEMINI, MODEL_GEMINI_BACKUP]:
#         if not model: continue
#         for delay in (0, 2, 5):
#             try:
#                 if delay: time.sleep(delay)
#                 result = client.models.generate_content(model=model, contents=prompt, config=types.GenerateContentConfig(system_instruction=system_prompt))
#                 return (result.text or "").strip()
#             except Exception as exc:
#                 last = exc
#                 if not any(x in repr(exc) for x in ("503", "429", "UNAVAILABLE", "RESOURCE_EXHAUSTED")): break
#     raise RuntimeError(f"Gemini n'a pas pu répondre : {last}")

# def ollama_status():
#     try:
#         r=requests.get(OLLAMA_URL+"/api/tags",timeout=5); r.raise_for_status()
#         names=[x.get("name","") for x in r.json().get("models",[])]
#         return True, names
#     except Exception as e: return False, str(e)

# @st.cache_resource(show_spinner="Connexion à RadiologyAI...")
# def init_rag():
#     result={"ollama":False,"bge":False,"qdrant":False,"rag":False,"vectorstore":None,"points":0,"error":None}
#     try:
#         ok, models=ollama_status(); result["ollama"]=ok
#         if not ok: raise RuntimeError(f"Ollama inaccessible : {models}")
#         if not any(n==MODEL_EMBED or n.startswith(MODEL_EMBED+":") for n in models): raise RuntimeError(f"Modèle {MODEL_EMBED} absent d'Ollama.")
#         result["bge"]=True
#         if not QDRANT_URL or not QDRANT_KEY: raise RuntimeError("QDRANT_URL / QDRANT_API_KEY manquants.")
#         from qdrant_client import QdrantClient
#         from langchain_ollama import OllamaEmbeddings
#         from langchain_qdrant import QdrantVectorStore
#         client=QdrantClient(url=QDRANT_URL,api_key=QDRANT_KEY,timeout=20,check_compatibility=False)
#         names=[c.name for c in client.get_collections().collections]
#         if COLLECTION not in names: raise RuntimeError(f"Collection Qdrant introuvable : {COLLECTION}")
#         result["points"]=client.get_collection(COLLECTION).points_count or 0
#         embeddings=OllamaEmbeddings(model=MODEL_EMBED,base_url=OLLAMA_URL)
#         result["vectorstore"]=QdrantVectorStore.from_existing_collection(embedding=embeddings,collection_name=COLLECTION,url=QDRANT_URL,api_key=QDRANT_KEY)
#         result["qdrant"]=True; result["rag"]=True
#     except Exception as e: result["error"]=str(e)
#     return result

# SERVICES=init_rag()

# def answer_question(question, language, history):
#     # Orchestration RAG en deux étapes avec LangGraph : récupération puis génération.
#     from typing import TypedDict
#     from langgraph.graph import StateGraph, START, END
#     class RagState(TypedDict):
#         question: str
#         language: str
#         history: list
#         context: str
#         sources: list
#         answer: str
#     def retrieve(state):
#         context="Aucun extrait documentaire n'a été récupéré. Ne donne aucune information spécifique à l'établissement qui ne soit pas sourcée."
#         sources=[]
#         if SERVICES["rag"]:
#             docs=SERVICES["vectorstore"].similarity_search(state["question"],k=TOP_K)
#             if docs:
#                 context="\n\n".join(f"SOURCE {i+1}: {d.page_content}" for i,d in enumerate(docs))
#                 sources=[d.metadata for d in docs]
#         return {"context":context,"sources":sources}
#     def generate(state):
#         lang_rules={"Français":"Réponds exclusivement en français.","Wolof":"Réponds en wolof sénégalais simple, en alphabet latin. Si tu n'es pas certain d'une traduction, indique-le et ajoute un bref résumé en français.","English":"Answer exclusively in English."}
#         system=f"""Tu es RadiologyAI, assistant d'information du service de radiologie de {HOSPITAL}. {lang_rules[state['language']]}
# RÈGLES : informations propres à l'établissement uniquement depuis les sources; si les sources sont absentes ou insuffisantes, dis-le clairement. Ne pose jamais de diagnostic, ne prescris aucun traitement et n'interprète pas une image médicale. Pour urgence ou symptômes graves, recommande de contacter immédiatement les urgences ou un professionnel de santé. Ne remplace jamais un professionnel de santé. Réponds clairement et avec empathie.
# DOCUMENTS RÉCUPÉRÉS :\n{state['context']}"""
#         recent = "\n".join(f"{m['role']}: {m['content'][:500]}"for m in state['history'][-3:])
#         prompt=f"Conversation récente:\n{recent}\n\nQuestion: {state['question']}"
#         return {"answer":gemini_generate(system,prompt)}
#     graph=StateGraph(RagState)
#     graph.add_node("retrieve",retrieve); graph.add_node("generate",generate)
#     graph.add_edge(START,"retrieve"); graph.add_edge("retrieve","generate"); graph.add_edge("generate",END)
#     result=graph.compile().invoke({"question":question,"language":language,"history":history,"context":"","sources":[],"answer":""})
#     return result["answer"],result["sources"]

# def transcribe_audio(audio_bytes,mime,language):
#     if not GEMINI_KEY: raise RuntimeError("Clé Gemini absente.")
#     from google import genai
#     from google.genai import types
#     client=genai.Client(api_key=GEMINI_KEY)
#     names={"Français":"français","Wolof":"wolof sénégalais","English":"anglais"}
#     part=types.Part.from_bytes(data=audio_bytes,mime_type=mime or "audio/wav")
#     prompt=f"Transcris fidèlement cet enregistrement en {names[language]}. Réponds uniquement avec les paroles transcrites."
#     last=None
#     for model in [MODEL_GEMINI,MODEL_GEMINI_BACKUP]:
#         try:
#             r=client.models.generate_content(model=model,contents=[prompt,part]); return (r.text or "").strip()
#         except Exception as e: last=e
#     raise RuntimeError(str(last))

# def speak_text(text,language):
#     # gTTS ne propose pas de voix Wolof native : on ne prétend pas la prendre en charge.
#     if language=="Wolof": return None
#     from gtts import gTTS
#     import io
#     lang="en" if language=="English" else "fr"
#     buffer=io.BytesIO(); gTTS(text=text,lang=lang).write_to_fp(buffer); buffer.seek(0); return buffer.getvalue()

# # ----------------------------- SESSION -----------------------------
# for key,default in {"page":"Assistant IA","history":[],"language":"Français","transcript":"","audio_ready":False,"menu_open":False,"last_sources":[],"transcript_widget_version":0,"pending_question":None}.items():
#     if key not in st.session_state: st.session_state[key]=default

# def status_html():
#     return '<span class="status"><span class="led"></span>Interface active</span>'

# def sidebar():
#     with st.sidebar:
#         photo_html = (
#             f'<img class="brand-photo" src="{PROFILE_DATA}" alt="Photo du développeur">'
#             if PROFILE_DATA else
#             '<div class="brand-photo" style="display:grid;place-items:center;background:#0b3859">👤</div>'
#         )
#         st.markdown(
#             f'<div class="brand">{photo_html}<div>'
#             '<div class="brand-name">Radiology<span>AI</span></div>'
#             '<div class="brand-sub">Assistant intelligent de radiologie</div>'
#             '</div></div>',
#             unsafe_allow_html=True
#         )
#         st.markdown('<div class="muted">ESPACE DE TRAVAIL</div>',unsafe_allow_html=True)
#         for label,icon in [("Accueil","⌂"),("Assistant IA","▣"),("Historique","◷"),("Documents","▤"),("Paramètres","⚙")]:
#             nav_key = f"navigation_{label.lower().replace(' ', '_')}"
#             if st.button(f"{icon}   {label}", key=nav_key, use_container_width=True):
#                 st.session_state.page = label
#         st.markdown("---")
#         if SERVICES["rag"]: st.success("RAG connecté")
#         else: st.warning("RAG non connecté")
#         st.caption(f"Collection : {COLLECTION}\n\nVecteurs détectés : {SERVICES['points']}")
#         st.markdown('<div class="muted">Prototype de démonstration · validation clinique requise</div>',unsafe_allow_html=True)

# def header():
#     st.markdown(f'''<div class="hero"><div><h1>Votre assistant de radiologie,<br>disponible <span>à tout moment</span></h1><p>Posez vos questions par texte ou par la voix, en français, en wolof ou en anglais.<br>Obtenez des informations claires sur les examens et leur préparation.</p></div>{status_html()}</div>''',unsafe_allow_html=True)
#     st.markdown('''<div class="feature-row"><div class="feature"><span class="ico">▣</span><div><b>Assistant IA</b><small>Conversation texte & voix</small></div></div><div class="feature"><span class="ico">◉</span><div><b>Recherche documentaire</b><small>RAG · Documents du service</small></div></div><div class="feature"><span class="ico">⌁</span><div><b>Français · Wolof · English</b><small>Interface multilingue</small></div></div></div>''',unsafe_allow_html=True)

# def render_chat():
#     st.markdown('<div class="panel"><div class="panel-title">💬 Conversation avec RadiologyAI</div>',unsafe_allow_html=True)
#     if not st.session_state.history:
#         st.markdown('<div class="bubble bot"><span class="bot-label">✦ ASSISTANT IA</span><br>Bonjour ! Je suis RadiologyAI, votre assistant d’information en radiologie. Comment puis-je vous aider aujourd’hui ?<span class="meta">Maintenant</span></div>',unsafe_allow_html=True)
#     for item in st.session_state.history:
#         role=item["role"]; safe=html.escape(item["content"]).replace("\n","<br>")
#         if role=="user": st.markdown(f'<div class="bubble user">{safe}<span class="meta">{item.get("time","")} ✓✓</span></div>',unsafe_allow_html=True)
#         else: st.markdown(f'<div class="bubble bot"><span class="bot-label">✦ ASSISTANT IA</span><br>{safe}<span class="meta">{item.get("time","")}</span></div>',unsafe_allow_html=True)
#     st.markdown('</div>',unsafe_allow_html=True)
#     if st.session_state.history and st.session_state.history[-1]["role"]=="assistant":
#         last=st.session_state.history[-1]["content"]
#         c1,c2,c3=st.columns([1,1,1])
#         with c1:
#             if st.button("🔊 Écouter la réponse",use_container_width=True):
#                 try:
#                     audio=speak_text(last,st.session_state.language)
#                     if audio: st.audio(audio,format="audio/mp3")
#                     else: st.info("La synthèse vocale Wolof n’est pas configurée. La réponse écrite reste disponible.")
#                 except Exception as e: st.error(f"Synthèse vocale indisponible : {e}")
#         with c2:
#             if st.button("▢ Copier la réponse",use_container_width=True): st.code(last)
#         with c3:
#             if st.button("⌕ Voir les sources",use_container_width=True):
#                 if st.session_state.last_sources:
#                     for i,src in enumerate(st.session_state.last_sources,1): st.write(f"Source {i}",src)
#                 else: st.info("Aucune source documentaire retournée pour cette réponse.")

# def process_pending():
#     q=st.session_state.pop("pending_question",None)
#     if not q: return
#     st.session_state.history.append({"role":"user","content":q,"time":datetime.now().strftime("%H:%M")})
#     with st.spinner("RadiologyAI prépare une réponse..."):
#         try:
#             reply,sources=answer_question(q,st.session_state.language,st.session_state.history[:-1])
#             st.session_state.last_sources=sources
#         except Exception as e:
#             reply=f"Je ne peux pas traiter votre demande pour le moment. Vérifiez la connexion aux services IA. Détail technique : {e}"
#             st.session_state.last_sources=[]
#     st.session_state.history.append({"role":"assistant","content":reply,"time":datetime.now().strftime("%H:%M")})

# # ----------------------------- MAIN LAYOUT -----------------------------
# sidebar()
# header()
# left,right=st.columns([2.25,1],gap="medium")
# with left:
#     render_chat()
#     prompt=st.chat_input("Écrivez votre question...")
#     if prompt and prompt.strip(): st.session_state.pending_question=prompt.strip(); process_pending(); st.rerun()
#     if st.session_state.history and st.button("🗑 Effacer la conversation",key="clear_chat"):
#         st.session_state.history=[]; st.session_state.last_sources=[]; st.rerun()
# with right:
#     st.markdown(
#         '<div class="voice-card">'
#         '<div class="voice-heading">🎙 Assistant vocal</div>'
#         '<div class="voice-hint">Posez votre question à l’oral</div>'
#         '</div>',
#         unsafe_allow_html=True
#     )
#     # Visuel fourni par l'utilisateur : remplace l'ancienne petite carte à ondes.
#     if VOICE_PANEL_PATH.exists():
#         st.image(str(VOICE_PANEL_PATH), width="stretch")
#     else:
#         st.warning("Visuel vocal introuvable : vérifiez assets/voice_panel.webp.")

#     st.markdown(
#         '<div style="text-align:center;color:#b9d9ec;font-size:12px;'
#         'margin:8px 0 4px">Appuyez pour démarrer, puis pour arrêter l’enregistrement</div>',
#         unsafe_allow_html=True
#     )
#     st.selectbox("Langue de conversation",["Français","Wolof","English"],key="language",format_func=lambda x:{"Français":"🇫🇷  Français","Wolof":"🇸🇳  Wolof","English":"🇬🇧  English"}[x])
#     audio=st.audio_input("🎙 Enregistrer votre question",key="voice_input")
#     if audio is not None:
#         st.audio(audio)
#         if st.button("📝 Transcrire le message",use_container_width=True):
#             try:
#                 with st.spinner("Transcription en cours..."):
#                     st.session_state.transcript=transcribe_audio(audio.getvalue(),getattr(audio,"type",None) or "audio/wav",st.session_state.language)
#                 st.session_state.audio_ready=True
#             except Exception as e: st.error(f"Transcription impossible : {e}")
#     if st.session_state.audio_ready:
#         transcript_key = f"transcript_editor_{st.session_state.transcript_widget_version}"
#         st.text_area(
#             "Transcription modifiable",
#             value=st.session_state.transcript,
#             key=transcript_key,
#             height=110,
#             placeholder="Vérifiez ou corrigez la transcription avant l'envoi."
#         )

#         def queue_transcription():
#             # Le callback s'exécute avant la reconstruction des widgets.
#             current_key = f"transcript_editor_{st.session_state.transcript_widget_version}"
#             question = st.session_state.get(current_key, "").strip()
#             if question:
#                 st.session_state.pending_question = question
#                 st.session_state.audio_ready = False
#                 # Nouvelle clé au prochain rendu : aucune modification d'une clé widget déjà instanciée.
#                 st.session_state.transcript_widget_version += 1

#         st.button(
#             "➤ Envoyer la transcription",
#             key="send_transcription",
#             type="primary",
#             use_container_width=True,
#             on_click=queue_transcription
#         )
#     st.markdown('<div class="footer-note">🛡️ <b>Information importante</b><br>RadiologyAI fournit des informations générales. Il ne réalise pas de diagnostic et ne remplace pas l’avis d’un professionnel de santé.</div>',unsafe_allow_html=True)

# # Traiter une question mise en attente par le callback vocal.
# if st.session_state.get("pending_question"):
#     process_pending()
#     st.rerun()

# st.markdown('<div style="text-align:center;color:#789bb8;font-size:11px;padding:20px">RadiologyAI · Prototype de démonstration · '+html.escape(HOSPITAL)+'</div>',unsafe_allow_html=True)


import os, re, html, time, json, base64
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests
import streamlit as st

# ----------------------------- CONFIGURATION -----------------------------
st.set_page_config(page_title="RadiologyAI | Assistant de radiologie", page_icon="🩻", layout="wide", initial_sidebar_state="expanded")

SECRET_KEYS = ("OLLAMA_BASE_URL", "QDRANT_URL", "QDRANT_API_KEY", "GEMINI_API_KEY", "MODELE_CHAT",
               "MODELE_GEMINI", "MODELE_EMBED", "COLLECTION", "MODELE_WOLOF_OLLAMA", "MODELE_GEMINI_SECOURS",
               "MODELES_GEMINI_EXTRA", "NOM_HOPITAL", "TOP_K")
for key in SECRET_KEYS:
    try:
        value = st.secrets.get(key)
        if value is not None and str(value).strip():
            os.environ[key] = str(value).strip()
    except Exception:
        pass

HOSPITAL = os.getenv("NOM_HOPITAL", "Hôpital Régional de Thiès")
OLLAMA_URL = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434").rstrip("/")
QDRANT_URL = os.getenv("QDRANT_URL", "").strip()
QDRANT_KEY = os.getenv("QDRANT_API_KEY", "").strip()
GEMINI_KEY = os.getenv("GEMINI_API_KEY", "").strip()
MODEL_GEMINI = os.getenv("MODELE_GEMINI", "gemini-flash-latest")
MODEL_GEMINI_BACKUP = os.getenv("MODELE_GEMINI_SECOURS", "gemini-flash-lite-latest")
MODEL_EMBED = os.getenv("MODELE_EMBED", "bge-m3")
MODEL_CHAT = os.getenv("MODELE_CHAT", "gemma4:e4b")
MODEL_WOLOF = os.getenv("MODELE_WOLOF_OLLAMA", "").strip()
COLLECTION = os.getenv("COLLECTION", "radiologiehospital")
TOP_K = int(os.getenv("TOP_K", "4"))

# Chaîne de modèles Gemini : chaque modèle a son propre quota journalier gratuit.
GEMINI_MODELS = [m for m in dict.fromkeys(
    [MODEL_GEMINI, MODEL_GEMINI_BACKUP] +
    [x.strip() for x in os.getenv("MODELES_GEMINI_EXTRA", "gemini-2.5-flash").split(",")]
) if m]

# ----------------------------- VISUAL ASSETS -----------------------------
APP_DIR = Path(__file__).resolve().parent
ASSET_DIR = APP_DIR / "assets"
BANNER_PATH = ASSET_DIR / "radiology_banner.webp"
PROFILE_PATH = ASSET_DIR / "profile.webp"
VOICE_PANEL_PATH = ASSET_DIR / "voice_panel.webp"

def image_as_data_uri(path):
    """Charge une image locale et la convertit en URI intégrable dans le CSS/HTML."""
    try:
        encoded = base64.b64encode(path.read_bytes()).decode("ascii")
        mime = "image/webp" if path.suffix.lower() == ".webp" else "image/png"
        return f"data:{mime};base64,{encoded}"
    except Exception:
        return ""

@st.cache_resource
def load_images():
    return image_as_data_uri(BANNER_PATH), image_as_data_uri(PROFILE_PATH)

BANNER_DATA, PROFILE_DATA = load_images()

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
.brand{display:flex;align-items:center;gap:12px;padding:8px 2px 20px}.brand-photo{width:64px;height:64px;flex:0 0 64px;border-radius:50%;object-fit:cover;object-position:center 22%;border:2px solid var(--cyan);box-shadow:0 0 22px #00d9ff77}.brand-name{font-size:27px;font-weight:800;letter-spacing:-1px}.brand-name span{color:var(--cyan)}.brand-sub{font-size:11px;color:#9bbbd4;letter-spacing:.8px;text-transform:uppercase}
.hero{min-height:190px;border:1px solid #1d6591;border-radius:22px;padding:26px 30px;margin-bottom:16px;background:linear-gradient(90deg,rgba(3,17,38,.97) 0%,rgba(5,32,62,.86) 48%,rgba(4,30,58,.36) 100%),url('__BANNER_DATA__') center/cover no-repeat;box-shadow:0 15px 45px #0005;display:flex;align-items:center;justify-content:space-between;gap:20px}
.hero h1{font-size:clamp(25px,3vw,42px);line-height:1.15;margin:0 0 10px;color:#f6fbff;font-weight:800}.hero h1 span{color:var(--cyan);text-shadow:0 0 20px #00dfff66}.hero p{margin:0;color:#c4d8e9;font-size:14px;max-width:720px}.status{white-space:nowrap;border:1px solid #00d99b;border-radius:99px;padding:9px 14px;background:#052e38;color:#b9ffe8;font-weight:700;font-size:12px}.led{display:inline-block;width:9px;height:9px;background:#22e58b;border-radius:50%;margin-right:8px;box-shadow:0 0 12px #22e58b}
.feature-row{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:0 0 16px}.feature{background:linear-gradient(135deg,#0d3458,#092541);border:1px solid #28658c;border-radius:15px;padding:12px 15px;display:flex;align-items:center;gap:12px;color:#eaf8ff}.feature b{display:block;font-size:13px}.feature small{color:#9fc0d9;font-size:11px}.feature .ico{font-size:24px;color:var(--cyan)}
.panel{background:linear-gradient(145deg,#082442ee,#061a33f2);border:1px solid #1c5a82;border-radius:20px;padding:17px;box-shadow:0 14px 35px #0003}.panel-title{font-weight:750;font-size:16px;margin-bottom:13px;color:#f2faff}.muted{color:#9dbbd3;font-size:12px}.chat-area{min-height:450px;max-height:620px;overflow-y:auto;padding:10px 5px}.bubble{max-width:90%;padding:14px 17px;border-radius:17px;margin:10px 0;line-height:1.55;font-size:14px;white-space:pre-wrap;box-shadow:0 6px 18px #0002}.bubble.user{margin-left:auto;background:linear-gradient(120deg,#1264a5,#0e477e);border:1px solid #3296d2;color:white;border-bottom-right-radius:5px}.bubble.bot{background:linear-gradient(145deg,#153957,#102d4a);border:1px solid #376789;color:#f2f8ff;border-bottom-left-radius:5px}.bubble .meta{display:block;text-align:right;color:#a9c7dc;font-size:10px;margin-top:7px}.bot-label{display:inline-block;border:1px solid #00bcd4;color:#4ceeff;border-radius:99px;padding:3px 9px;font-size:10px;font-weight:700;margin-bottom:8px}.warning{background:#0d3b60;border:1px solid #2876a6;border-radius:13px;padding:11px 13px;color:#d8efff;font-size:12px;margin-top:12px}
.stTextInput input,.stTextArea textarea,.stSelectbox div[data-baseweb="select"]>div{background:#0a2b4b!important;color:#effaff!important;border:1px solid #32719a!important;border-radius:12px!important}.stTextInput label,.stSelectbox label,.stAudioInput label{color:#cde7f7!important}
.stButton>button{background:linear-gradient(120deg,#0c466c,#0b7591);color:white;border:1px solid #2aa5c2;border-radius:12px;font-weight:650;min-height:42px;transition:.2s}.stButton>button:hover{border-color:#28f0ff;box-shadow:0 0 18px #00dfff55;transform:translateY(-1px)}.stButton>button[kind="primary"]{background:linear-gradient(110deg,#00b9d2,#087eae);border:1px solid #4df3ff;color:#001a2d}
[data-testid="stChatInput"] textarea{background:#0b2e4e!important;color:white!important;border:1px solid #3983ad!important;border-radius:16px!important}
.voice-card{background:linear-gradient(145deg,#0a3153,#071d36);border:1px solid #2a7198;border-radius:18px;padding:16px;margin-bottom:14px}.voice-heading{font-weight:800;font-size:18px;color:#f2faff;margin-bottom:4px}.voice-hint{color:#a9c4dc;font-size:12px;margin-bottom:10px}.voice-visual img{border-radius:18px;border:1px solid #267da3;box-shadow:0 0 24px #00dfff22}.stAudioInput button{width:52px!important;height:52px!important;min-width:52px!important;min-height:52px!important;padding:0!important;border-radius:50%!important;background:linear-gradient(145deg,#20d878,#079e61)!important;border:2px solid #8bffd0!important;box-shadow:0 0 0 4px #19d87920,0 0 16px #19d87966!important;color:white!important;display:flex!important;align-items:center!important;justify-content:center!important;margin:8px auto!important;transition:transform .18s ease,box-shadow .18s ease!important}.stAudioInput button:hover{transform:scale(1.04)!important;box-shadow:0 0 0 5px #19d87925,0 0 20px #19d87988!important}.stAudioInput button svg{width:21px!important;height:21px!important;fill:white!important;color:white!important}.stAudioInput [data-testid="stWidgetLabel"]{text-align:center!important;color:#d8f7ff!important}.lang-option{border:1px solid #326d91;border-radius:12px;padding:10px 12px;margin:7px 0;background:#092844}.lang-active{border:1px solid #16e5ed;background:linear-gradient(90deg,#075477,#0b3657);box-shadow:0 0 14px #00dfff33}.footer-note{border:1px solid #2c668c;border-radius:14px;padding:13px;background:#092b49;color:#c7e2f4;font-size:12px}
hr{border-color:#1a496b!important}
@media(max-width:1050px){.hero{padding:20px}.feature-row{grid-template-columns:1fr}.chat-area{min-height:300px}}
</style>
"""
CSS = CSS.replace("__BANNER_DATA__", BANNER_DATA or "none")
st.markdown(CSS, unsafe_allow_html=True)

# ----------------------------- BACKEND : GEMINI / OLLAMA -----------------------------
@st.cache_resource
def get_gemini_client():
    from google import genai
    return genai.Client(api_key=GEMINI_KEY)

@st.cache_resource
def _blocked_models():
    return {}  # modèle -> timestamp de déblocage

def _is_quota(exc):
    s = repr(exc)
    return "429" in s or "RESOURCE_EXHAUSTED" in s

def _block(model, exc):
    """Bloque un modèle dont le quota est épuisé (disjoncteur)."""
    s = repr(exc)
    m = re.search(r"retryDelay['\"]?:\s*['\"](\d+)", s)
    delay = int(m.group(1)) if m else (3600 if "PerDay" in s else 30)
    _blocked_models()[model] = time.time() + delay

def _available(model):
    return time.time() >= _blocked_models().get(model, 0)

def ollama_status():
    try:
        r = requests.get(OLLAMA_URL + "/api/tags", timeout=5)
        r.raise_for_status()
        return True, [x.get("name", "") for x in r.json().get("models", [])]
    except Exception as e:
        return False, str(e)

def ollama_stream(system_prompt, prompt, language):
    model = MODEL_WOLOF if (language == "Wolof" and MODEL_WOLOF) else MODEL_CHAT
    payload = {"model": model, "stream": True, "keep_alive": "30m",
               "options": {"num_predict": 600, "temperature": 0.3},
               "messages": [{"role": "system", "content": system_prompt},
                            {"role": "user", "content": prompt}]}
    with requests.post(OLLAMA_URL + "/api/chat", json=payload, stream=True, timeout=(5, 120)) as r:
        r.raise_for_status()
        for line in r.iter_lines():
            if not line:
                continue
            d = json.loads(line)
            t = d.get("message", {}).get("content", "")
            if t:
                yield t
            if d.get("done"):
                break

def llm_stream(system_prompt, prompt, language):
    """Gemini (streaming) -> autres modèles Gemini -> Ollama local."""
    errors = []
    if GEMINI_KEY:
        from google.genai import types
        client = get_gemini_client()
        cfg = types.GenerateContentConfig(system_instruction=system_prompt, temperature=0.3, max_output_tokens=800)
        for model in GEMINI_MODELS:
            if not _available(model):
                errors.append(f"{model}: quota épuisé")
                continue
            for attempt in (0, 1):
                started = False
                try:
                    for chunk in client.models.generate_content_stream(model=model, contents=prompt, config=cfg):
                        if chunk.text:
                            started = True
                            yield chunk.text
                    return
                except Exception as exc:
                    if started:
                        return  # réponse partielle : on la garde
                    if _is_quota(exc):
                        _block(model, exc)
                        errors.append(f"{model}: 429")
                        break
                    errors.append(f"{model}: {str(exc)[:80]}")
                    if attempt == 0 and any(x in repr(exc) for x in ("503", "UNAVAILABLE")):
                        time.sleep(1)
                        continue  # un seul nouvel essai sur erreur temporaire
                    break
    else:
        errors.append("clé Gemini absente")
    try:
        yield from ollama_stream(system_prompt, prompt, language)
        return
    except Exception as exc:
        errors.append(f"Ollama: {str(exc)[:80]}")
    raise RuntimeError(" | ".join(errors))

# ----------------------------- BACKEND : RAG -----------------------------
@st.cache_resource(show_spinner="Connexion à RadiologyAI...")
def init_rag():
    result = {"ollama": False, "bge": False, "qdrant": False, "rag": False, "vectorstore": None, "points": 0, "error": None}
    try:
        ok, models = ollama_status()
        result["ollama"] = ok
        if not ok:
            raise RuntimeError(f"Ollama inaccessible : {models}")
        if not any(n == MODEL_EMBED or n.startswith(MODEL_EMBED + ":") for n in models):
            raise RuntimeError(f"Modèle {MODEL_EMBED} absent d'Ollama.")
        result["bge"] = True
        if not QDRANT_URL or not QDRANT_KEY:
            raise RuntimeError("QDRANT_URL / QDRANT_API_KEY manquants.")
        from qdrant_client import QdrantClient
        from langchain_ollama import OllamaEmbeddings
        from langchain_qdrant import QdrantVectorStore
        client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_KEY, timeout=20, check_compatibility=False)
        names = [c.name for c in client.get_collections().collections]
        if COLLECTION not in names:
            raise RuntimeError(f"Collection Qdrant introuvable : {COLLECTION}")
        result["points"] = client.get_collection(COLLECTION).points_count or 0
        embeddings = OllamaEmbeddings(model=MODEL_EMBED, base_url=OLLAMA_URL, keep_alive="30m")
        result["vectorstore"] = QdrantVectorStore.from_existing_collection(
            embedding=embeddings, collection_name=COLLECTION, url=QDRANT_URL, api_key=QDRANT_KEY)
        result["qdrant"] = True
        result["rag"] = True
    except Exception as e:
        result["error"] = str(e)
    return result

SERVICES = init_rag()

@st.cache_data(ttl=3600, max_entries=200, show_spinner=False)
def retrieve_cached(question, k):
    docs = SERVICES["vectorstore"].similarity_search(question, k=k)
    return [(d.page_content[:1200], d.metadata) for d in docs]

def answer_stream(question, language, history):
    """Retourne (générateur de texte, sources). La récupération est faite tout de suite."""
    context = "Aucun extrait documentaire n'a été récupéré. Ne donne aucune information spécifique à l'établissement qui ne soit pas sourcée."
    sources = []
    if SERVICES["rag"]:
        try:
            docs = retrieve_cached(question, TOP_K)
            if docs:
                context = "\n\n".join(f"SOURCE {i+1}: {c}" for i, (c, _) in enumerate(docs))
                sources = [m for _, m in docs]
        except Exception:
            pass  # le RAG ne doit jamais bloquer la réponse
    lang_rules = {
        "Français": "Réponds exclusivement en français.",
        "Wolof": "Réponds en wolof sénégalais simple, en alphabet latin. Si tu n'es pas certain d'une traduction, indique-le et ajoute un bref résumé en français.",
        "English": "Answer exclusively in English."}
    system = f"""Tu es RadiologyAI, assistant d'information du service de radiologie de {HOSPITAL}. {lang_rules[language]}
RÈGLES : informations propres à l'établissement uniquement depuis les sources; si les sources sont absentes ou insuffisantes, dis-le clairement. Ne pose jamais de diagnostic, ne prescris aucun traitement et n'interprète pas une image médicale. Pour urgence ou symptômes graves, recommande de contacter immédiatement les urgences ou un professionnel de santé. Ne remplace jamais un professionnel de santé. Réponds clairement, avec empathie et de façon concise.
DOCUMENTS RÉCUPÉRÉS :\n{context}"""
    ok_hist = [m for m in history if not m.get("error")][-3:]
    recent = "\n".join(f"{m['role']}: {m['content'][:500]}" for m in ok_hist)
    prompt = f"Conversation récente:\n{recent}\n\nQuestion: {question}"
    return llm_stream(system, prompt, language), sources

# ----------------------------- BACKEND : VOIX -----------------------------
def transcribe_audio(audio_bytes, mime, language):
    if not GEMINI_KEY:
        raise RuntimeError("Clé Gemini absente.")
    from google.genai import types
    names = {"Français": "français", "Wolof": "wolof sénégalais", "English": "anglais"}
    part = types.Part.from_bytes(data=audio_bytes, mime_type=mime or "audio/wav")
    prompt = f"Transcris fidèlement cet enregistrement en {names[language]}. Réponds uniquement avec les paroles transcrites."
    client = get_gemini_client()
    last = None
    for model in GEMINI_MODELS:
        if not _available(model):
            continue
        try:
            return (client.models.generate_content(model=model, contents=[prompt, part]).text or "").strip()
        except Exception as e:
            last = e
            if _is_quota(e):
                _block(model, e)
    raise RuntimeError(f"Quota Gemini épuisé ou service indisponible : {str(last)[:150]}")

def _clean_for_speech(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[*_`#>|~]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:1500]

def _split_text(text, size=350):
    parts, cur = [], ""
    for s in re.split(r"(?<=[.!?;:])\s+", text):
        if len(cur) + len(s) + 1 > size and cur:
            parts.append(cur)
            cur = s
        else:
            cur = f"{cur} {s}".strip()
    if cur:
        parts.append(cur)
    return parts or [text]

def _tts_chunk(args):
    from gtts import gTTS
    import io
    txt, lang = args
    buf = io.BytesIO()
    gTTS(text=txt, lang=lang).write_to_fp(buf)
    return buf.getvalue()

@st.cache_data(show_spinner=False, max_entries=50)
def speak_text(text, language):
    # gTTS n'a pas de voix Wolof native : on ne prétend pas la prendre en charge.
    if language == "Wolof":
        return None
    lang = "en" if language == "English" else "fr"
    chunks = _split_text(_clean_for_speech(text))
    with ThreadPoolExecutor(max_workers=min(4, len(chunks))) as pool:
        return b"".join(pool.map(_tts_chunk, [(c, lang) for c in chunks]))  # parallèle, ordre conservé

# ----------------------------- SESSION -----------------------------
for key, default in {"page": "Assistant IA", "history": [], "language": "Français", "transcript": "",
                     "audio_ready": False, "menu_open": False, "last_sources": [],
                     "transcript_widget_version": 0, "pending_question": None}.items():
    if key not in st.session_state:
        st.session_state[key] = default

def status_html():
    return '<span class="status"><span class="led"></span>Interface active</span>'

def sidebar():
    with st.sidebar:
        photo_html = (
            f'<img class="brand-photo" src="{PROFILE_DATA}" alt="Photo du développeur">'
            if PROFILE_DATA else
            '<div class="brand-photo" style="display:grid;place-items:center;background:#0b3859">👤</div>'
        )
        st.markdown(
            f'<div class="brand">{photo_html}<div>'
            '<div class="brand-name">Radiology<span>AI</span></div>'
            '<div class="brand-sub">Assistant intelligent de radiologie</div>'
            '</div></div>', unsafe_allow_html=True)
        st.markdown('<div class="muted">ESPACE DE TRAVAIL</div>', unsafe_allow_html=True)
        for label, icon in [("Accueil", "⌂"), ("Assistant IA", "▣"), ("Historique", "◷"), ("Documents", "▤"), ("Paramètres", "⚙")]:
            nav_key = f"navigation_{label.lower().replace(' ', '_')}"
            if st.button(f"{icon}   {label}", key=nav_key, use_container_width=True):
                st.session_state.page = label
        st.markdown("---")
        if SERVICES["rag"]:
            st.success("RAG connecté")
        else:
            st.warning("RAG non connecté")
            if SERVICES.get("error"):
                st.caption(f"Cause : {SERVICES['error'][:160]}")
        st.caption(f"Collection : {COLLECTION}\n\nVecteurs détectés : {SERVICES['points']}")
        st.markdown('<div class="muted">Prototype de démonstration · validation clinique requise</div>', unsafe_allow_html=True)

def header():
    st.markdown(f'''<div class="hero"><div><h1>Votre assistant de radiologie,<br>disponible <span>à tout moment</span></h1><p>Posez vos questions par texte ou par la voix, en français, en wolof ou en anglais.<br>Obtenez des informations claires sur les examens et leur préparation.</p></div>{status_html()}</div>''', unsafe_allow_html=True)
    st.markdown('''<div class="feature-row"><div class="feature"><span class="ico">▣</span><div><b>Assistant IA</b><small>Conversation texte & voix</small></div></div><div class="feature"><span class="ico">◉</span><div><b>Recherche documentaire</b><small>RAG · Documents du service</small></div></div><div class="feature"><span class="ico">⌁</span><div><b>Français · Wolof · English</b><small>Interface multilingue</small></div></div></div>''', unsafe_allow_html=True)

def bot_bubble(text, t=""):
    safe = html.escape(text).replace("\n", "<br>")
    return f'<div class="bubble bot"><span class="bot-label">✦ ASSISTANT IA</span><br>{safe}<span class="meta">{t}</span></div>'

def render_chat():
    st.markdown('<div class="panel"><div class="panel-title">💬 Conversation avec RadiologyAI</div>', unsafe_allow_html=True)
    if not st.session_state.history:
        st.markdown('<div class="bubble bot"><span class="bot-label">✦ ASSISTANT IA</span><br>Bonjour ! Je suis RadiologyAI, votre assistant d’information en radiologie. Comment puis-je vous aider aujourd’hui ?<span class="meta">Maintenant</span></div>', unsafe_allow_html=True)
    for item in st.session_state.history:
        if item["role"] == "user":
            safe = html.escape(item["content"]).replace("\n", "<br>")
            st.markdown(f'<div class="bubble user">{safe}<span class="meta">{item.get("time","")} ✓✓</span></div>', unsafe_allow_html=True)
        else:
            st.markdown(bot_bubble(item["content"], item.get("time", "")), unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    if st.session_state.history and st.session_state.history[-1]["role"] == "assistant":
        last = st.session_state.history[-1]["content"]
        c1, c2, c3 = st.columns([1, 1, 1])
        with c1:
            if st.button("🔊 Écouter la réponse", use_container_width=True):
                try:
                    with st.spinner("Génération audio..."):
                        audio = speak_text(last, st.session_state.language)
                    if audio:
                        st.audio(audio, format="audio/mp3", autoplay=True)
                    else:
                        st.info("La synthèse vocale Wolof n’est pas configurée. La réponse écrite reste disponible.")
                except Exception as e:
                    st.error(f"Synthèse vocale indisponible : {e}")
        with c2:
            if st.button("▢ Copier la réponse", use_container_width=True):
                st.code(last)
        with c3:
            if st.button("⌕ Voir les sources", use_container_width=True):
                if st.session_state.last_sources:
                    for i, src in enumerate(st.session_state.last_sources, 1):
                        st.write(f"Source {i}", src)
                else:
                    st.info("Aucune source documentaire retournée pour cette réponse.")

def friendly_error(e):
    msg = str(e)
    if "429" in msg or "quota" in msg.lower():
        return ("Le quota gratuit de Gemini est épuisé pour aujourd’hui et le modèle local Ollama n’est pas joignable. "
                "Réessayez plus tard ou activez la facturation Gemini.\n\nDétail technique : " + msg[:250])
    return "Je ne peux pas traiter votre demande pour le moment. Détail technique : " + msg[:250]

def run_answer(question):
    """Affiche la réponse en streaming, puis l'enregistre dans l'historique."""
    ph = st.empty()
    buf = ""
    sources = []
    failed = False
    ph.markdown(bot_bubble("Réflexion en cours…"), unsafe_allow_html=True)
    try:
        stream, sources = answer_stream(question, st.session_state.language, st.session_state.history[:-1])
        for chunk in stream:
            buf += chunk
            ph.markdown(bot_bubble(buf + " ▌"), unsafe_allow_html=True)
    except Exception as e:
        if not buf:
            buf = friendly_error(e)
            failed = True
    if not buf.strip():
        buf = "Je n’ai pas pu générer de réponse. Veuillez reformuler votre question."
        failed = True
    st.session_state.last_sources = sources
    st.session_state.history.append({"role": "assistant", "content": buf,
                                     "time": datetime.now().strftime("%H:%M"), "error": failed})
    st.rerun()

# ----------------------------- MAIN LAYOUT -----------------------------
sidebar()
header()
left, right = st.columns([2.25, 1], gap="medium")

with left:
    prompt = st.chat_input("Écrivez votre question...")
    if prompt and prompt.strip():
        st.session_state.pending_question = prompt.strip()
    question = st.session_state.pop("pending_question", None)  # texte OU transcription vocale
    if question:
        st.session_state.history.append({"role": "user", "content": question, "time": datetime.now().strftime("%H:%M")})
    render_chat()
    if question:
        run_answer(question)
    if st.session_state.history and st.button("🗑 Effacer la conversation", key="clear_chat"):
        st.session_state.history = []
        st.session_state.last_sources = []
        st.rerun()

with right:
    st.markdown(
        '<div class="voice-card">'
        '<div class="voice-heading">🎙 Assistant vocal</div>'
        '<div class="voice-hint">Posez votre question à l’oral</div>'
        '</div>', unsafe_allow_html=True)
    if VOICE_PANEL_PATH.exists():
        st.image(str(VOICE_PANEL_PATH), width="stretch")
    else:
        st.warning("Visuel vocal introuvable : vérifiez assets/voice_panel.webp.")

    st.markdown(
        '<div style="text-align:center;color:#b9d9ec;font-size:12px;margin:8px 0 4px">'
        'Appuyez pour démarrer, puis pour arrêter l’enregistrement</div>', unsafe_allow_html=True)
    st.selectbox("Langue de conversation", ["Français", "Wolof", "English"], key="language",
                 format_func=lambda x: {"Français": "🇫🇷  Français", "Wolof": "🇸🇳  Wolof", "English": "🇬🇧  English"}[x])
    audio = st.audio_input("🎙 Enregistrer votre question", key="voice_input")
    if audio is not None:
        st.audio(audio)
        if st.button("📝 Transcrire le message", use_container_width=True):
            try:
                with st.spinner("Transcription en cours..."):
                    st.session_state.transcript = transcribe_audio(
                        audio.getvalue(), getattr(audio, "type", None) or "audio/wav", st.session_state.language)
                st.session_state.audio_ready = True
            except Exception as e:
                st.error(f"Transcription impossible : {e}")
    if st.session_state.audio_ready:
        transcript_key = f"transcript_editor_{st.session_state.transcript_widget_version}"
        st.text_area("Transcription modifiable", value=st.session_state.transcript, key=transcript_key, height=110,
                     placeholder="Vérifiez ou corrigez la transcription avant l'envoi.")

        def queue_transcription():
            current_key = f"transcript_editor_{st.session_state.transcript_widget_version}"
            q = st.session_state.get(current_key, "").strip()
            if q:
                st.session_state.pending_question = q
                st.session_state.audio_ready = False
                st.session_state.transcript_widget_version += 1

        st.button("➤ Envoyer la transcription", key="send_transcription", type="primary",
                  use_container_width=True, on_click=queue_transcription)
    st.markdown('<div class="footer-note">🛡️ <b>Information importante</b><br>RadiologyAI fournit des informations générales. Il ne réalise pas de diagnostic et ne remplace pas l’avis d’un professionnel de santé.</div>', unsafe_allow_html=True)

st.markdown('<div style="text-align:center;color:#789bb8;font-size:11px;padding:20px">RadiologyAI · Prototype de démonstration · ' + html.escape(HOSPITAL) + '</div>', unsafe_allow_html=True)
