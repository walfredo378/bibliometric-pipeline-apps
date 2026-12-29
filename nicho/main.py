# -*- coding: utf-8 -*-
"""
Lanzador Android Kivy del Detector de nichos de conocimiento v1.6.16.
Android Kivy launcher for the Knowledge Niche Detector v1.6.16.

El núcleo dentro de la APK se llama ``nicho_pipeline_v1_6_4.py`` pero
su contenido es la v1.6.16 exacta (``VERSION = "1.6.16"``) salvo un
parche de compatibilidad Python 3.11 en una línea, hash verificable;
selftest apto para congelado sin leer código fuente. El nombre
interno v1_6_4 se conserva porque el workflow
compilar_nicho_apk.yml verifica «nicho_pipeline_v1_6_4» dentro de la
APK y la integración no puede editar .github/workflows (403); en el
repositorio la misma copia byte a byte va también como
``nicho_pipeline_v1_6_16.py`` para escritorio, y buildozer.spec
excluye esa de la APK para no duplicar el núcleo. No se modifica su
lógica. Novedad v1.6.16: corrección interna de coherencia con
clústeres válidos (conteo entero de obras por clúster cruzado con
indices; LEEME/manifiesto nunca desaparecen si la coherencia falla,
error declarado), sin cambios de GUI ni de CLI, así que el espejo
Kivy no cambia salvo la versión esperada. Novedades v1.6.15 espejadas de la GUI de escritorio: índices
estables ante bloqueos 429 (reintentos con Retry-After y backoff,
claves opcionales OpenAlex/Semantic Scholar enmascaradas, caché
persistente de citas con casilla y ruta, pausa cortés entre autores)
y botón «Añadir perfil Google Académico…» (texto/HTML/BibTeX/RIS/CSV,
h/i10 Scholar separados), además de la unión proceso×dominio
(T77-T82, nicho compuesto al mismo umbral que el nivel 3, facetas,
programas y veredicto unificado, siempre activa en el núcleo),
clasificación y nicho en 3 niveles (área > subárea > especialidad, T65-T70), botones
Cargar/Exportar taxonomía 3 niveles (JSON/CSV), campos del umbral
mínimo de nicho (artículos / % clasificado / años) y la cuarta
opción independiente: clusterización opcional (co-palabras/
Callon, acoplamiento, co-citación, densidad; T71-T76, G26-G27),
Preguntar/Sí/No, ninguna opción implica otra; regla
objeto-disciplina universal y taxonomía 11/53/116 (v1.6.7) en
el núcleo. Espejo v1.6.9/v1.6.10 de la GUI de Windows: barras
de scroll visibles en todas las pestañas y en el Registro, que
sigue en vivo solo si está abajo del todo (si sube a leer no se
le arrastra; la posición se conserva también al cambiar el
idioma); pie siempre visible fuera del scroll con progreso,
autor/informe n/total, latido «GUI activa · última actividad
hace Xs», porcentaje y contador hecho/total abajo a la
derecha; pintado por lotes (solo si el registro cambió) sin
saturar el hilo principal; cada fuente se anuncia antes de
esperarla con timeout total acotado (núcleo), todo llega con
hora y flush al registro en vivo y a registro_corrida_gui.log,
y Cancelar se respeta entre fuentes, trozos y reintentos.
Brechas declaradas: no hay consola MS-DOS en Android (registro
en vivo + ficheros hacen esa función) ni diálogo de
desambiguación (sin consola interactiva el núcleo elige el
mejor candidato y lo declara; ninguna espera modal), y la
rueda/teclas de escritorio se sustituyen por arrastre táctil
y barra arrastrable.
Se importa como módulo (``import nicho_pipeline_v1_6_4``, contenido
v1.6.16) y se llama a su ``main(argv)`` (firma verificada:
``def main(argv=None)``, ``VERSION = "1.6.16"``) en un hilo, con los
mismos argumentos CLI que en
escritorio. La interfaz replica en estructura, rótulos y orden la GUI
tkinter de escritorio: cabecera, Ejecutar/Cancelar/Ayuda, selector
Idioma/Language (bilingüe/es/en en vivo) y pestañas
Datos/Parámetros/Progreso/Resultados/Registro.

The core inside the APK is named ``nicho_pipeline_v1_6_4.py`` but
its content is exact v1.6.16 (``VERSION = "1.6.16"``) except a
one-line Python 3.11 compatibility patch, verifiable hash. The
internal v1_6_4 name is kept because the compilar_nicho_apk.yml
workflow verifies "nicho_pipeline_v1_6_4" inside the APK and the
integration cannot edit .github/workflows (403); in the repository
the same byte-for-byte copy also ships as
``nicho_pipeline_v1_6_16.py`` for desktop, and buildozer.spec
excludes that one from the APK so the core is not duplicated. Its
logic is not modified. v1.6.16 news: internal coherence fix with
valid clusters (integer per-cluster work count cross-checked with
indices; LEEME/manifest never vanish if coherence fails, error
declared), with no GUI or CLI changes, so the Kivy mirror only
changes the expected version. v1.6.15 news mirrored from the desktop GUI:
stable indices under 429 blocks (retries with Retry-After and
backoff, optional masked OpenAlex/Semantic Scholar keys, persistent
citation cache with checkbox and path, courteous pause between
authors) and an "Add Google Scholar profile…" button
(text/HTML/BibTeX/RIS/CSV, separate Scholar h/i10), plus the
process×domain union (T77-T82,
composite niche at the same threshold as level 3, facets,
programmes and unified verdict, always on in the core), 3-level
classification and niche
(area > subarea > specialty, T65-T70), Load/Export 3-level taxonomy
buttons (JSON/CSV), niche-threshold fields (articles / %
classified / years) and the fourth independent option: optional
clustering (co-words/Callon, coupling, co-citation, density;
T71-T76, G26-G27), Ask/Yes/No, no option implies another.
v1.6.9/v1.6.10 mirror of the Windows GUI: visible scroll bars
on every tab and on the Log, which follows live only while at
the very bottom (scroll up to read and it will not drag you;
position is also kept when switching language); an always
visible footer outside the scroll area with progress, current
author/report n/total, a “GUI alive · last activity Xs ago”
heartbeat, percentage and the done/total counter at bottom
right; batched repainting (only when the log changed) so the
main thread never saturates; every source is announced before
it is awaited with a bounded total timeout (core), everything
arrives timestamped and flushed to the live log and to
registro_corrida_gui.log, and Cancel is honoured between
sources, chunks and retries. Declared gaps: Android has no
MS-DOS console (live log + files serve that purpose) and no
disambiguation dialog (with no interactive console the core
picks the best candidate and declares it; no modal wait), and
desktop wheel/keys are replaced by touch drag and a draggable
bar. It is imported as a module and its ``main(argv)`` is called
in a thread with the same CLI arguments as on desktop. The UI mirrors
the desktop tkinter GUI structure, labels and order.

Limitaciones declaradas de Android / Declared Android limitations:
- Sin scikit-learn/scipy ni sentence-transformers: la vía de embeddings
  «st» se muestra deshabilitada y el TF-IDF de sklearn degrada al
  TF-IDF puro del propio script (el núcleo lo declara en el registro).
  Ollama/API por red sí funcionan (permiso INTERNET).
- Entregables Word/PDF/Excel: el CLI del núcleo no tiene banderas para
  omitirlos; se generan siempre si las librerías están en la APK. Las
  casillas se muestran marcadas y deshabilitadas, declarado.
- Cancelar es cooperativo: se inyecta la bandera del lanzador en el
  ``Pipeline`` del núcleo (sin tocar su fichero); desde v1.6.10 el
  núcleo la comprueba entre fuentes, trozos de descarga y
  reintentos, con timeout total acotado por petición: una petición
  en curso termina a más tardar al agotarse su plazo declarado.
- Sin reconocimiento facial; la foto es solo la aportada por el usuario
  o la pública del perfil. No se instala ningún paquete en el equipo.
"""
import os
import sys

# Antes de importar Kivy / matplotlib.
os.environ.setdefault("KIVY_NO_ARGS", "1")
os.environ.setdefault("MPLBACKEND", "Agg")

import contextlib
import io
import json
import re
import shutil
import threading
import time
import traceback
from collections import deque
from datetime import datetime

ES_ANDROID = (
    "ANDROID_ARGUMENT" in os.environ
    or "ANDROID_PRIVATE" in os.environ
    or "android" in sys.platform.lower()
)
APP_DIR = os.path.dirname(os.path.abspath(__file__))
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)
# Nombre interno en la APK exigido por el workflow (contenido v1.6.16).
# Internal APK name required by the workflow (v1.6.16 content).
MODULO_NUCLEO = "nicho_pipeline_v1_6_4"
SCRIPT = os.path.join(APP_DIR, MODULO_NUCLEO + ".py")
VERSION_ESPERADA = "1.6.16"
RAIZ_ALMACENAMIENTO = "/storage/emulated/0"
DESCARGA_PUBLICA = RAIZ_ALMACENAMIENTO + "/Download"

# Extensiones por botón del selector / picker extensions per button.
EXT_FICHEROS = (".txt", ".md")
EXT_BIBLIOGRAFIA = (".bib", ".ris", ".csv", ".tsv", ".txt")
EXT_SCHOLAR_PERFIL = (".txt", ".md", ".html", ".htm", ".bib", ".ris",
                      ".csv", ".tsv")
EXT_SCHOLAR_HTML = (".html", ".htm")
EXT_FOTO = (".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp")
EXT_TAXONOMIA = (".json", ".csv")

MODOS = ("unico", "varios", "instituciones", "auto")
OPCIONES_ENTRE = ("comparar_autores", "explorar_areas_comunes",
                  "tareas_entre_varios", "clusterizacion")
VALORES_OPCION = ("preguntar", "si", "no")
LLM_BACKENDS = ("ninguno", "ollama", "lmstudio", "groq", "openrouter",
                "gemini", "anthropic", "cerebras", "nvidia", "sambanova",
                "mistral", "together", "xai")
LLM_SIN_CLAVE = ("ninguno", "ollama", "lmstudio")
EMB_VIAS = ("auto", "ollama", "api", "st")
EMB_PROVEEDORES = ("openai", "gemini", "mistral", "voyage", "jina",
                   "together", "openrouter", "huggingface", "lmstudio",
                   "personalizado")

TEXTOS = {
    "titulo": ("Detector de nichos de conocimiento (perfiles académicos)",
               "Knowledge niche detector (academic profiles)"),
    "subtitulo": ("Autor(es) o institución(es) desde texto pegado, ficheros, ORCID, OpenAlex, URLs, ResearchGate y Scopus",
                  "Author(s) or institution(s) from pasted text, files, ORCID, OpenAlex, URLs, ResearchGate and Scopus"),
    "ejecutar": ("Ejecutar", "Run"),
    "cancelar": ("Cancelar", "Cancel"),
    "ayuda": ("Ayuda", "Help"),
    "idioma": ("Idioma / Language:", "Idioma / Language:"),
    "tab_datos": ("Datos", "Data"),
    "tab_param": ("Parámetros", "Parameters"),
    "tab_prog": ("Progreso", "Progress"),
    "tab_res": ("Resultados", "Results"),
    "tab_log": ("Registro", "Log"),
    # Datos / Data
    "modo": ("Modo de análisis", "Analysis mode"),
    "modo_unico": ("Un autor (todos los perfiles son de la misma persona)",
                   "Single author (all profiles are the same person)"),
    "modo_varios": ("Varios autores (desambiguación por ORCID y nombre)",
                    "Multiple authors (disambiguation by ORCID and name)"),
    "modo_instituciones": ("Instituciones (cada perfil/ID es una institución)",
                           "Institutions (each profile/ID is an institution)"),
    "modo_auto": ("Automático (se infiere de cada perfil)",
                  "Automatic (inferred from each profile)"),
    "opciones_entre": ("Opciones independientes (opcionales)",
                       "Independent options (optional)"),
    "comparar_autores": ("Comparar autores (métricas relativas entre personas):",
                         "Compare authors (relative metrics between people):"),
    "explorar_areas_comunes": ("Explorar áreas comunes / puntos de contacto (sin comparar):",
                               "Explore common areas / contact points (without comparing):"),
    "tareas_entre_varios": ("Tareas entre varios (propuestas conjuntas T54):",
                            "Joint tasks (shared proposals T54):"),
    "clusterizacion": ("Clusterización opcional (co-palabras, acoplamiento, co-citación, densidad; T71-T76):",
                       "Optional clustering (co-words, coupling, co-citation, density; T71-T76):"),
    "preguntar": ("Preguntar", "Ask"),
    "si": ("Sí", "Yes"),
    "no": ("No", "No"),
    "buscar_nombre": ("Buscar autor por nombre completo",
                      "Search author by full name"),
    "buscar_nombre_pista": (
        "Solo el nombre completo basta: el script busca todos sus artículos en OpenAlex, ORCID, Semantic Scholar, Crossref, Europe PMC y Google Scholar (intento directo), desambigua homónimos con puntuación explicable y declara cada sitio en «Fuentes de información». Necesita conexión a Internet.",
        "The full name alone is enough: the script searches all their articles in OpenAlex, ORCID, Semantic Scholar, Crossref, Europe PMC and Google Scholar (direct attempt), disambiguates homonyms with an explainable score and declares each site under “Information sources”. Internet connection required."),
    "nombre_campo": ("Nombre completo (uno por línea o separados por ;):",
                     "Full name (one per line or separated by ;):"),
    "anadir_nombre": ("Añadir nombre a buscar", "Add name to search"),
    "anadir_foto": ("Añadir foto aportada…", "Add supplied photo…"),
    "enriquecer": ("Enriquecer por búsqueda los perfiles pegados/ficheros sin obras fechadas (recomendado)",
                   "Enrich pasted/file profiles without dated works by searching (recommended)"),
    "foto_pista": ("Foto aportada por el usuario para el informe (opcional; si el perfil público no sirve foto, se muestra el recuadro de foto no disponible). Sin reconocimiento facial.",
                   "User-supplied photo for the report (optional; if the public profile serves no photo, the photo-not-available box is shown). No facial recognition."),
    "cargar_taxonomia": ("Cargar taxonomía 3 niveles…",
                         "Load 3-level taxonomy…"),
    "exportar_taxonomia": ("Exportar taxonomía 3 niveles…",
                           "Export 3-level taxonomy…"),
    "taxonomia_pista": ("Clasificación en 3 niveles (área > subárea > especialidad): taxonomía curada bilingüe incorporada; cargue la suya (JSON/CSV) si su disciplina necesita otras subáreas. Exportar la guarda en Descargas como taxonomia_3_niveles.json para editarla.",
                        "3-level classification (area > subarea > specialty): built-in curated bilingual taxonomy; load your own (JSON/CSV) if your discipline needs other subareas. Export saves it to Downloads as taxonomia_3_niveles.json for editing."),
    "taxonomia_ninguna": ("Taxonomía activa: incorporada v1.6.16",
                          "Active taxonomy: built-in v1.6.16"),
    "taxonomia_activa": ("Taxonomía propia cargada:",
                         "Custom taxonomy loaded:"),
    "taxonomia_exportada": ("Taxonomía exportada a:",
                            "Taxonomy exported to:"),
    "taxonomia_error": ("No se pudo cargar/exportar la taxonomía:",
                        "Could not load/export the taxonomy:"),
    "umbral_titulo": ("Umbral mínimo de nicho nivel 3",
                      "Minimum level-3 niche threshold"),
    "umbral_obras": ("Artículos mínimos en la especialidad:",
                     "Minimum articles in the specialty:"),
    "umbral_pct": ("% mínimo del corpus clasificado:",
                   "Minimum % of the classified corpus:"),
    "umbral_anios": ("Años mínimos con presencia:",
                     "Minimum years present:"),
    "umbral_pista": ("Por debajo del umbral hay temática presente/emergente y puede existir autor sin nicho (T65-T70). Defecto: 5 artículos, 10 %, 3 años.",
                     "Below the threshold there is present/emerging subject matter and an author may have no niche (T65-T70). Default: 5 articles, 10%, 3 years."),
    "fuentes": ("Fuentes de perfiles", "Profile sources"),
    "pegado_pista": ("Texto de perfiles pegado a mano (bloques separados por líneas «----» o «PERFIL:»)",
                     "Manually pasted profile text (blocks separated by «----» lines or «PROFILE:»)"),
    "linkedin": ("LinkedIn se descarta por sus condiciones de uso: pegue el texto de su perfil",
                 "LinkedIn is discarded due to its terms of use: paste the profile text"),
    "scholar_hint": ("Pista de nombre para Google Académico (opcional):",
                     "Name hint for Google Scholar (optional):"),
    "anadir_pegado": ("Añadir texto pegado", "Add pasted text"),
    "anadir_ficheros": ("Añadir ficheros…", "Add files…"),
    "anadir_orcid": ("Añadir ORCID (uno por línea)", "Add ORCID (one per line)"),
    "anadir_oa_autor": ("Añadir OpenAlex autor (IDs A… o ORCID)",
                        "Add OpenAlex author (A… IDs or ORCID)"),
    "anadir_oa_inst": ("Añadir OpenAlex institución (IDs I…)",
                       "Add OpenAlex institution (I… IDs)"),
    "anadir_urls": ("Añadir URLs (una por línea; se admite Google Académico)",
                    "Add URLs (one per line; Google Scholar supported)"),
    "anadir_rg": ("Añadir ResearchGate (URLs o perfiles)",
                  "Add ResearchGate (URLs or profile slugs)"),
    "anadir_scopus": ("Añadir Scopus autor (AU-IDs)", "Add Scopus author (AU-IDs)"),
    "scholar_html_pista": ("HTML de Google Académico: páginas de la búsqueda de autores de una universidad guardadas desde el navegador (Guardar como). Útil si Google bloquea al script; añada también la URL de esa búsqueda institucional.",
                           "Google Scholar HTML: pages of a university author search saved from the browser (Save as). Useful if Google blocks the script; also add that institutional search URL."),
    "bibliografia_pista": ("Bibliografía exportada (BibTeX/RIS/CSV de Google Académico o de un gestor): cada fichero es un perfil autor con sus obras, años y citas si el fichero las trae.",
                           "Exported bibliography (BibTeX/RIS/CSV from Google Scholar or a reference manager): each file is one author profile with its works, years and citations if the file has them."),
    "anadir_scholar_html": ("Añadir HTML de Google Académico…",
                            "Add Google Scholar HTML…"),
    "anadir_carpeta_html": ("Añadir carpeta HTML…", "Add HTML folder…"),
    "anadir_bibliografia": ("Añadir bibliografía BibTeX/RIS/CSV…",
                            "Add BibTeX/RIS/CSV bibliography…"),
    "anadir_scholar_perfil": ("Añadir perfil Google Académico…",
                              "Add Google Scholar profile…"),
    "scholar_perfil_pista": ("Perfil de Google Académico importado [v1.6.15]: texto del perfil (con «Citado por N» e índice h), HTML del perfil guardado desde el navegador o BibTeX/RIS/CSV exportado. Entra como fuente declarada con h/i10 Scholar separados de las fuentes abiertas; útil cuando Google bloquea al script.",
                             "Imported Google Scholar profile [v1.6.15]: profile text (with «Cited by N» and h-index), saved profile HTML from the browser, or exported BibTeX/RIS/CSV. It enters as a declared source with Scholar h/i10 kept separate from open sources; useful when Google blocks the script."),
    "cola": ("Cola de perfiles", "Profile queue"),
    "cola_vacia": ("Cola vacía. Añada nombres, texto pegado, ficheros o identificadores.",
                   "Empty queue. Add names, pasted text, files or identifiers."),
    "quitar": ("Quitar seleccionada", "Remove selected"),
    "fuente_nombre": ("Nombre", "Name"),
    "fuente_foto": ("Foto", "Photo"),
    "fuente_pegado": ("Texto pegado", "Pasted text"),
    "fuente_fichero": ("Ficheros", "Files"),
    "fuente_bibliografia": ("Bibliografía", "Bibliography"),
    "fuente_scholar_html": ("HTML Google Académico", "Google Scholar HTML"),
    "fuente_scholar_perfil": ("Perfil Google Académico",
                              "Google Scholar profile"),
    "fuente_orcid": ("ORCID", "ORCID"),
    "fuente_oa_autor": ("OpenAlex autor", "OpenAlex author"),
    "fuente_oa_inst": ("OpenAlex institución", "OpenAlex institution"),
    "fuente_urls": ("URL", "URL"),
    "fuente_rg": ("ResearchGate", "ResearchGate"),
    "fuente_scopus": ("Scopus", "Scopus"),
    # Parámetros / Parameters
    "claves": ("Claves y conexiones", "Keys and connections"),
    "openalex_key": ("Clave API OpenAlex (opcional, sube el límite 429):",
                     "OpenAlex API key (optional, raises the 429 limit):"),
    "s2_key": ("Clave API Semantic Scholar (opcional, sube el límite 429):",
               "Semantic Scholar API key (optional, raises the 429 limit):"),
    "scopus_key": ("Clave Elsevier/Scopus (opcional):",
                   "Elsevier/Scopus key (optional):"),
    "emb_key": ("Clave API de embeddings (opcional):",
                "Embeddings API key (optional):"),
    "llm_titulo": ("Motor LLM del análisis cronológico (opcional)",
                   "LLM engine for the chronological analysis (optional)"),
    "llm_backend": ("Backend LLM:", "LLM backend:"),
    "llm_key": ("API Key del motor LLM (se pide si el backend la necesita):",
                "LLM engine API key (asked for when the backend requires it):"),
    "llm_url": ("URL del servicio (opcional, p. ej. http://localhost:11434):",
                "Service URL (optional, e.g. http://localhost:11434):"),
    "llm_modelo": ("Modelo del motor LLM (opcional):",
                   "LLM engine model (optional):"),
    "emb_titulo": ("Embeddings", "Embeddings"),
    "emb_activar": ("Usar embeddings (auto → Ollama → API → sentence-transformers → TF-IDF)",
                    "Use embeddings (auto → Ollama → API → sentence-transformers → TF-IDF)"),
    "emb_via": ("Vía:", "Route:"),
    "emb_st_no": ("st (sentence-transformers) — no disponible en Android: degrada a TF-IDF puro del script",
                  "st (sentence-transformers) — not available on Android: degrades to the script's pure TF-IDF"),
    "emb_nota": ("En Android no hay scikit-learn/scipy ni sentence-transformers: el TF-IDF de sklearn degrada al TF-IDF puro del script y se declara en el registro. Ollama/API por red sí funcionan.",
                 "Android has no scikit-learn/scipy or sentence-transformers: sklearn TF-IDF degrades to the script's pure TF-IDF and is declared in the log. Ollama/API over the network do work."),
    "emb_proveedor": ("Proveedor:", "Provider:"),
    "emb_url": ("URL base:", "Base URL:"),
    "emb_modelo": ("Modelo:", "Model:"),
    "param_analisis": ("Parámetros del análisis", "Analysis parameters"),
    "top": ("Términos por nicho (top):", "Terms per niche (top):"),
    "temas": ("Temas:", "Themes:"),
    "salida": ("Carpeta de salida (opcional):", "Output folder (optional):"),
    "salida_pista": ("Por defecto se crea Descargas/Nicho_<fecha> y dentro la carpeta fechada del núcleo. Si no hay acceso a Descargas, se usa la carpeta privada de la app y se declara.",
                     "By default Downloads/Nicho_<date> is created, with the core's dated folder inside. Without Downloads access, the app private folder is used and declared."),
    "examinar": ("Examinar…", "Browse…"),
    "entregables": ("Entregables", "Deliverables"),
    "entregables_nota": ("Word/PDF/Excel se generan siempre si las librerías están en la APK (el CLI del núcleo no tiene banderas para omitirlos); por eso van marcados y deshabilitados.",
                         "Word/PDF/Excel are always generated if the libraries are in the APK (the core CLI has no flags to omit them); hence ticked and disabled."),
    "claves_nota": ("Las claves no se guardan en el dispositivo ni se escriben en el registro o los entregables.",
                    "Keys are not stored on the device nor written to the log or deliverables."),
    "red_pista": ("Red estable e índices [v1.6.15]: reintentos 429/5xx con Retry-After, claves opcionales OpenAlex/Semantic Scholar (enmascaradas, nunca en informes/registro/manifiesto/caché), caché de citas y aviso visible si el h es parcial por bloqueo. En Android la caché por defecto queda en la carpeta privada de la app (~/.nicho_pipeline/cache_citas.json) y persiste entre corridas.",
                  "Stable network and indices [v1.6.15]: 429/5xx retries with Retry-After, optional OpenAlex/Semantic Scholar keys (masked, never in reports/log/manifest/cache), citation cache and a visible warning if h is partial due to blocks. On Android the default cache lives in the app private folder (~/.nicho_pipeline/cache_citas.json) and persists between runs."),
    "cache_citas": ("Caché persistente de citas por obra [v1.6.15] (si una fuente bloquea, usa su última cita verificada con fecha declarada)",
                    "Persistent per-work citation cache [v1.6.15] (if a source blocks, uses its last verified citation with declared date)"),
    "cache_ruta": ("Ruta de la caché de citas (vacío: ~/.nicho_pipeline/cache_citas.json):",
                   "Citation cache path (empty: ~/.nicho_pipeline/cache_citas.json):"),
    "reintentos_red": ("Reintentos de red ante 429/5xx (con Retry-After y backoff):",
                       "Network retries on 429/5xx (with Retry-After and backoff):"),
    "pausa_autores": ("Pausa cortés entre autores (segundos):",
                      "Courteous pause between authors (seconds):"),
    # Progreso / Resultados / Registro
    "estado": ("Estado", "Status"),
    "listo": ("Listo. Añada fuentes y pulse Ejecutar.",
              "Ready. Add sources and press Run."),
    "ejecutando": ("Ejecutando… no cierres la app.", "Running… do not close the app."),
    "sin_iniciar": ("Sin iniciar", "Not started"),
    "terminado": ("Completado", "Completed"),
    "detenida": ("Detenida", "Stopped"),
    "error_fatal": ("Error fatal", "Fatal error"),
    "resultados_carpeta": ("Carpeta de resultados:", "Results folder:"),
    "resultados_vacios": ("Todavía no hay ficheros generados.",
                          "No generated files yet."),
    "abrir_carpeta": ("Abrir carpeta", "Open folder"),
    "registro_nota": ("Registro completo en vivo, con hora y flush por línea: cada fuente se anuncia antes de esperarla (timeout total acotado) y el error real va con su traceback si lo hay (nunca solo el código de salida). Queda también en registro_corrida_gui.log.",
                      "Full live log, timestamped and flushed per line: every source is announced before it is awaited (bounded total timeout) and the real error carries its traceback if any (never just the exit code). Also kept in registro_corrida_gui.log."),
    "registro_scroll_nota": ("Desplácese con la barra vertical o arrastrando. Si sube a leer, el registro no lo arrastrará; vuelva abajo del todo para seguirlo en vivo.",
                             "Scroll with the vertical bar or by dragging. If you scroll up to read, the log will not drag you down; return to the very bottom to follow it live."),
    "hecho_total": ("Hecho / total:", "Done / total:"),
    # Permiso / selector
    "acceso": ("Dar acceso a todos los archivos", "Grant all-files access"),
    "sin_permiso": ("⚠ Sin permiso de acceso amplio solo se ven algunas carpetas. Toca el botón y activa «Permitir acceso a todos los archivos» para esta app; luego vuelve aquí.",
                    "⚠ Without broad file access only some folders are visible. Tap the button and enable “Allow access to all files” for this app, then come back."),
    "sel_titulo": ("Elige archivos (toca para marcar varios)",
                   "Choose files (tap to mark several)"),
    "sel_carpeta_titulo": ("Elige la carpeta", "Choose the folder"),
    "inicio": ("Inicio", "Home"),
    "descargas": ("Descargas", "Downloads"),
    "documentos": ("Documentos", "Documents"),
    "subir": ("Subir nivel", "Up one level"),
    "carpeta_vacia": ("Esta carpeta no tiene subcarpetas ni archivos compatibles para este botón.",
                      "This folder has no subfolders or files supported by this button."),
    "sin_acceso_carpeta": ("No se puede leer esta carpeta (falta el permiso de acceso amplio).",
                           "This folder cannot be read (broad file access is missing)."),
    "anadir_sel": ("Añadir seleccionados", "Add selected"),
    "usar_carpeta": ("Usar esta carpeta", "Use this folder"),
    "aceptar": ("Aceptar", "Accept"),
    "ya_anadido": ("ya añadido", "already added"),
    # Diálogos y mensajes
    "falta_entrada": ("Al menos una entrada es obligatoria.",
                      "At least one input is required."),
    "escriba_nombre": ("Escriba primero el nombre completo.",
                       "Type the full name first."),
    "pegue_texto": ("Pegue primero el texto de los perfiles en el cuadro de la pestaña Datos.",
                    "First paste the profile text into the box on the Data tab."),
    "lista_vacia": ("Escriba al menos un valor (uno por línea).",
                    "Type at least one value (one per line)."),
    "opciones_entre_titulo": ("Opciones entre profesores",
                              "Between-researcher options"),
    "preg_comparar": ("¿Comparar a los autores entre sí (métricas relativas entre personas)?",
                      "Compare the authors with each other (relative metrics between people)?"),
    "preg_areas": ("¿Explorar áreas comunes / puntos de contacto entre profesores (sin comparar ni rankear personas)?",
                   "Explore common areas / contact points among researchers (without comparing or ranking people)?"),
    "preg_tareas": ("¿Proponer tareas entre varios profesores (T54 conjuntas)?",
                    "Propose joint tasks among researchers (T54)?"),
    "preg_clusterizacion": ("¿Activar la clusterización opcional de la producción científica (T71-T76)?",
                            "Enable optional clustering of the scientific production (T71-T76)?"),
    "informes_titulo": ("Informes juntos o separados",
                        "Combined or separate reports"),
    "informes_preg": ("Hay varias entradas. ¿Un solo informe integrado con todas, o un informe separado por entrada?",
                      "There are several inputs. One combined report with all of them, or a separate report per input?"),
    "informes_integrado": ("Integrado (todas juntas)", "Combined (all together)"),
    "informes_separados": ("Separados (uno por entrada)", "Separate (one per input)"),
    "falta_url_inst": ("Añadió páginas HTML de Google Académico sin la URL de la búsqueda institucional de esa universidad. Sin esa URL el script no sabe de qué universidad son y no podrá usarlas. ¿Continuar igualmente (se avisará en el registro)?",
                       "You added Google Scholar HTML pages without the institutional search URL of that university. Without that URL the script does not know which university they belong to and cannot use them. Continue anyway (a warning will be logged)?"),
    "continuar": ("Continuar", "Continue"),
    "cancelando": ("Deteniendo…: el núcleo respeta la cancelación entre fuentes, trozos y reintentos; la petición en curso termina a más tardar al agotarse su timeout total acotado. No se mata el hilo a la fuerza.",
                   "Stopping…: the core honours cancellation between sources, chunks and retries; the current request ends at the latest when its bounded total timeout runs out. The thread is not force-killed."),
    "error_real": ("Error:", "Error:"),
    "ver_registro": ("Revise la pestaña Registro: ahí está el error completo con su traceback.",
                     "Check the Log tab: the full error with its traceback is there."),
    "sin_descargas": ("No se pudo usar Descargas; los resultados quedan en la carpeta privada de la app. Concede «Todos los archivos» y repite.",
                      "Downloads could not be used; results remain in the app private folder. Grant “All files access” and run again."),
    "ayuda_titulo": ("Ayuda del detector de nichos", "Niche detector help"),
    "cerrar": ("Cerrar", "Close"),
    "ayuda_texto": (
        "1) En Datos elija el modo y las cuatro opciones independientes (comparar, áreas comunes, tareas entre varios y clusterización opcional T71-T76; cada una Preguntar/Sí/No, ninguna implica otra). 2) Añada entradas: nombre completo (búsqueda en Internet), texto pegado, ficheros, ORCID, OpenAlex, URLs, ResearchGate, Scopus, HTML de Google Académico, bibliografía BibTeX/RIS/CSV o perfil Google Académico importado [v1.6.15]; quedan en la Cola de perfiles. 3) En Datos ajuste también la taxonomía 3 niveles (cargar/exportar JSON/CSV) y el umbral mínimo de nicho; en Parámetros, claves (OpenAlex/Semantic Scholar/Scopus/embeddings), red estable v1.6.15 (reintentos 429/5xx, caché persistente de citas, pausa entre autores), motor LLM, embeddings, top/temas y salida. 4) Pulse Ejecutar; siga Progreso y Registro; los ficheros quedan en Resultados (Descargas/Nicho_<fecha>). Registro, Progreso y Resultados tienen barra de scroll visible: arrastre o use la barra; el registro sigue en vivo solo si está abajo del todo, si sube a leer no lo arrastrará. El pie, siempre visible, muestra progreso, autor/informe n/total, latido «GUI activa», porcentaje y contador hecho/total abajo a la derecha. Cada fuente se anuncia antes de esperarla con timeout total acotado; todo se registra con hora y flush en vivo y en registro_corrida_gui.log; si un informe falla se declara y se continúa con los demás.\n\nLa unión proceso×dominio (T77-T82) va siempre activa en el núcleo: nicho compuesto al mismo umbral que el nivel 3, facetas, programas y veredicto unificado en informe/tablas; en Android no hay pantalla propia de ejes (brecha declarada: se lee en el informe, como en escritorio el detalle va en T77-T82). Android: sin scikit-learn/scipy ni sentence-transformers (TF-IDF puro del script, declarado; vía «st» deshabilitada); Ollama/API por red sí. Word/PDF/Excel se generan siempre si las librerías están en la APK. Cancelar es cooperativo entre fuentes, trozos y reintentos (timeout total acotado). Sin reconocimiento facial. Los errores de una fuente se aíslan y se declaran en el registro sin abortar las demás.",
        "1) On Data choose the mode and the four independent options (compare, common areas, joint tasks and optional clustering T71-T76; each Ask/Yes/No, none implies another). 2) Add inputs: full name (Internet search), pasted text, files, ORCID, OpenAlex, URLs, ResearchGate, Scopus, Google Scholar HTML, BibTeX/RIS/CSV bibliography or an imported Google Scholar profile [v1.6.15]; they go to the Profile queue. 3) On Data also set the 3-level taxonomy (load/export JSON/CSV) and the minimum niche threshold; on Parameters, keys (OpenAlex/Semantic Scholar/Scopus/embeddings), v1.6.15 stable network (429/5xx retries, persistent citation cache, pause between authors), LLM engine, embeddings, top/themes and output. 4) Press Run; follow Progress and Log; files land in Results (Downloads/Nicho_<date>). Log, Progress and Results have a visible scroll bar: drag or use the bar; the log follows live only while at the very bottom, scroll up to read and it will not drag you down. The always visible footer shows progress, current author/report n/total, a “GUI alive” heartbeat, percentage and the done/total counter at bottom right. Every source is announced before it is awaited with a bounded total timeout; everything is logged timestamped and flushed live and in registro_corrida_gui.log; if one report fails it is declared and the rest continue.\n\nThe process×domain union (T77-T82) is always on in the core: composite niche at the same threshold as level 3, facets, programmes and unified verdict in report/tables; Android has no dedicated axes screen (declared gap: read it in the report, as on desktop the detail is in T77-T82). Android: no scikit-learn/scipy or sentence-transformers (the script's pure TF-IDF, declared; “st” route disabled); Ollama/API over the network do work. Word/PDF/Excel are always generated if the libraries are in the APK. Cancel is cooperative between sources, chunks and retries (bounded total timeout). No facial recognition. One source's errors are isolated and declared in the log without aborting the rest."),
}


def texto(clave, idioma="bilingue"):
    """Texto de interfaz en es, en o bilingüe. Función pura."""
    es, en = TEXTOS[clave]
    if es == en:
        return es
    if idioma == "es":
        return es
    if idioma == "en":
        return en
    return f"{es} / {en}"


# ----------------------------------------------------------------------
# Funciones puras (probables sin GUI) / Pure functions (testable, no GUI)
# ----------------------------------------------------------------------

def dividir_lista(valor, separadores=";\n"):
    """«a; b\\nc» → [a, b, c] sin vacíos ni duplicados. Pura."""
    if isinstance(valor, (list, tuple)):
        trozos = []
        for v in valor:
            trozos.extend(dividir_lista(v, separadores))
        return list(dict.fromkeys(trozos))
    patron = "[" + re.escape(separadores) + "]+"
    return list(dict.fromkeys(
        t.strip() for t in re.split(patron, str(valor or "")) if t.strip()))


def _tokens(valor):
    """IDs/URLs separados por espacios, comas, ; o saltos de línea."""
    if isinstance(valor, (list, tuple)):
        salida = []
        for v in valor:
            salida.extend(_tokens(v))
        return list(dict.fromkeys(salida))
    return list(dict.fromkeys(
        t for t in re.split(r"[\s,;]+", str(valor or "").strip()) if t))


def _entero(valor, defecto, minimo, maximo):
    try:
        n = int(float(str(valor).strip()))
    except (TypeError, ValueError):
        n = defecto
    return max(minimo, min(maximo, n))


def _decimal(valor, defecto, minimo, maximo):
    try:
        n = float(str(valor).strip().replace(",", "."))
    except (TypeError, ValueError):
        n = defecto
    return max(minimo, min(maximo, n))


def agrupar_cola(cola=(), pegado=""):
    """Agrupa la cola [{fuente, entrada}] por fuente. Pura.

    Devuelve dict con listas: nombres, fotos, pegados, ficheros,
    bibliografia, scholar_html, scholar_perfil, orcid, oa_autor,
    oa_inst, urls, rg, scopus. El texto del cuadro «pegado» se suma
    como un bloque más.
    """
    grupos = {k: [] for k in ("nombres", "fotos", "pegados", "ficheros",
                              "bibliografia", "scholar_html",
                              "scholar_perfil", "orcid",
                              "oa_autor", "oa_inst", "urls", "rg", "scopus")}
    mapa = {"nombre": "nombres", "foto": "fotos", "pegado": "pegados",
            "fichero": "ficheros", "bibliografia": "bibliografia",
            "scholar_html": "scholar_html",
            "scholar_perfil": "scholar_perfil", "orcid": "orcid",
            "oa_autor": "oa_autor", "oa_inst": "oa_inst", "urls": "urls",
            "rg": "rg", "scopus": "scopus"}
    for item in cola or ():
        if isinstance(item, dict):
            fuente, entrada = item.get("fuente", ""), item.get("entrada", "")
        else:
            fuente, entrada = item[0], item[1]
        clave = mapa.get(str(fuente).strip())
        if not clave:
            continue
        if clave in ("nombres", "pegados"):
            valores = dividir_lista(entrada) if clave == "nombres" \
                else [str(entrada).strip()] if str(entrada).strip() else []
        elif clave in ("fotos", "ficheros", "bibliografia", "scholar_html",
                       "scholar_perfil"):
            valores = [str(entrada).strip()] if str(entrada).strip() else []
        else:
            valores = _tokens(entrada)
        for v in valores:
            if v not in grupos[clave]:
                grupos[clave].append(v)
    if str(pegado or "").strip():
        grupos["pegados"].append(str(pegado).strip())
    return grupos


def contar_entradas(cola=(), pegado=""):
    """Nº de entradas (sin contar fotos), como dividir_entradas del núcleo."""
    g = agrupar_cola(cola, pegado)
    bloques = sum(len([b for b in re.split(r"(?m)^\s*-{4,}\s*$", p)
                       if b.strip()]) or 1 for p in g["pegados"])
    return (bloques + len(g["nombres"]) + len(g["ficheros"])
            + len(g["bibliografia"]) + len(g["scholar_perfil"])
            + len(g["orcid"]) + len(g["oa_autor"])
            + len(g["oa_inst"]) + len(g["urls"]) + len(g["rg"])
            + len(g["scopus"])
            + (1 if g["scholar_html"] and not g["urls"] else 0))


def construir_argumentos(cola=(), pegado="", modo="auto",
                         comparar_autores="preguntar",
                         explorar_areas_comunes="preguntar",
                         tareas_entre_varios="preguntar",
                         clusterizacion="preguntar",
                         nombre_hint="", buscar_autores=True,
                         taxonomia="", umbral_obras=5, umbral_pct=10,
                         umbral_anios=3,
                         idioma="bilingue", top=25, temas=4, salida="",
                         informes=None, scopus_key="",
                         openalex_key="", s2_key="",
                         cache_citas=True, cache_ruta="",
                         reintentos_red=3, pausa_autores=5,
                         llm="ninguno", llm_key="", llm_url="", llm_modelo="",
                         embeddings="ninguno", emb_proveedor="openai",
                         emb_url="", emb_key="", emb_modelo=""):
    """Argumentos CLI del núcleo v1.6.16 (main(argv)). Función pura.

    - «preguntar» se pasa tal cual si no se resolvió antes con diálogo
      (sin consola interactiva el núcleo lo trata como «no», declarado).
    - embeddings «st» no existe en Android: se mapea a «ninguno» (el
      núcleo degrada a su TF-IDF puro); la GUI lo muestra deshabilitado.
    - Claves/URL/modelos vacíos se omiten para no pisar las variables de
      entorno que el núcleo ya lee por defecto.
    """
    g = agrupar_cola(cola, pegado)
    args = ["--autor", modo if modo in MODOS else "auto"]
    for bandera, valor in (("--comparar-autores", comparar_autores),
                           ("--areas-comunes", explorar_areas_comunes),
                           ("--tareas-entre-varios", tareas_entre_varios),
                           ("--clusterizacion", clusterizacion)):
        args += [bandera, valor if valor in VALORES_OPCION else "preguntar"]
    for nombre in g["nombres"]:
        args += ["--nombre", nombre]
    for foto in g["fotos"]:
        args += ["--foto", foto]
    if g["pegados"]:
        args += ["--pegado", "\n----\n".join(g["pegados"])]
    for bandera, clave in (("--ficheros", "ficheros"),
                           ("--bibliografia", "bibliografia"),
                           ("--scholar-html", "scholar_html"),
                           ("--scholar-perfil", "scholar_perfil"),
                           ("--orcid", "orcid"),
                           ("--openalex-autor", "oa_autor"),
                           ("--openalex-institucion", "oa_inst"),
                           ("--urls", "urls"),
                           ("--researchgate", "rg"),
                           ("--scopus-autor", "scopus")):
        if g[clave]:
            args += [bandera] + g[clave]
    if str(nombre_hint or "").strip():
        args += ["--nombre-hint", str(nombre_hint).strip()]
    if not buscar_autores:
        args.append("--sin-buscar-autores")
    if str(taxonomia or "").strip():
        args += ["--taxonomia", str(taxonomia).strip()]
    args += ["--umbral-nicho-obras",
             str(_entero(umbral_obras, 5, 1, 1000)),
             "--umbral-nicho-pct",
             ("%g" % _decimal(umbral_pct, 10.0, 0.0, 100.0)),
             "--umbral-nicho-anios",
             str(_entero(umbral_anios, 3, 1, 100))]
    if informes in ("integrado", "separados"):
        args += ["--informes", informes]
    if str(scopus_key or "").strip():
        args += ["--scopus-key", str(scopus_key).strip()]
    # [v1.6.15] Claves OpenAlex/Semantic Scholar solo si se escribieron
    # (vacías no pisan el entorno); nunca van al registro (redactadas).
    if str(openalex_key or "").strip():
        args += ["--openalex-api-key", str(openalex_key).strip()]
    if str(s2_key or "").strip():
        args += ["--semantic-scholar-api-key", str(s2_key).strip()]
    if not cache_citas:
        args.append("--sin-cache-citas")
    if str(cache_ruta or "").strip():
        args += ["--cache-citas-ruta", str(cache_ruta).strip()]
    args += ["--reintentos-red",
             str(_entero(reintentos_red, 3, 0, 8)),
             "--pausa-entre-autores",
             ("%g" % _decimal(pausa_autores, 5.0, 0.0, 3600.0))]
    args += ["--idioma", idioma if idioma in ("es", "en", "bilingue")
             else "bilingue"]
    args += ["--top", str(_entero(top, 25, 5, 60)),
             "--temas", str(_entero(temas, 4, 2, 8))]
    if str(salida or "").strip():
        args += ["--output", str(salida).strip()]
    backend = llm if llm in LLM_BACKENDS else "ninguno"
    args += ["--llm", backend]
    if backend != "ninguno":
        if str(llm_key or "").strip():
            args += ["--api-key", str(llm_key).strip()]
        if str(llm_url or "").strip():
            args += ["--api-url", str(llm_url).strip()]
        if str(llm_modelo or "").strip():
            args += ["--modelo", str(llm_modelo).strip()]
    via = embeddings if embeddings in EMB_VIAS else "ninguno"
    if via == "st":  # sin sentence-transformers en Android (declarado)
        via = "ninguno"
    args += ["--embeddings", via]
    if via != "ninguno":
        args += ["--embeddings-proveedor",
                 emb_proveedor if emb_proveedor in EMB_PROVEEDORES
                 else "openai"]
        if str(emb_url or "").strip():
            args += ["--embeddings-api-url", str(emb_url).strip()]
        if str(emb_key or "").strip():
            args += ["--embeddings-api-key", str(emb_key).strip()]
        if str(emb_modelo or "").strip():
            args += ["--embeddings-modelo", str(emb_modelo).strip()]
    return args


_BANDERAS_SECRETAS = ("--scopus-key", "--api-key", "--embeddings-api-key",
                      "--openalex-api-key",
                      "--semantic-scholar-api-key")


def redactar_argumentos(args):
    """Copia de argv con las claves ocultas, para el registro. Pura."""
    salida, ocultar = [], False
    for a in args or ():
        if ocultar:
            salida.append("•••")
            ocultar = False
        else:
            salida.append(str(a))
            ocultar = str(a) in _BANDERAS_SECRETAS
    return salida


def ultimo_error(registro_texto):
    """Última línea de error legible del registro. Pura."""
    for linea in reversed((registro_texto or "").splitlines()):
        limpia = linea.strip()
        if re.search(r"(?i)(error fatal|traceback|exception|❌|"
                     r": (error|failed|fallo)\b)", limpia):
            return limpia[:300]
    return ""


def _sin_sello(linea):
    """Quita el sello «[HH:MM:SS] » de la consola viva v1.6.10. Pura."""
    return re.sub(r"^\[\d{2}:\d{2}:\d{2}\]\s*", "", linea or "")


def extraer_contador(registro_texto):
    """(hecho, total) del último progreso «[hecho/total]» v1.6.10. Pura.

    Sin líneas de progreso devuelve (0, 0): no se inventa avance.
    """
    hecho, total = 0, 0
    for linea in (registro_texto or "").splitlines():
        m = re.match(r"\[(\d+)\s*/\s*(\d+)\]\s*(.*)$",
                     _sin_sello(linea.strip()))
        if m and int(m.group(2)) > 0:
            hecho, total = int(m.group(1)), int(m.group(2))
    return hecho, total


def extraer_autor_actual(registro_texto):
    """(i, total, etiqueta) del informe/autor en curso. Pura.

    Lee «=== Informe i de N: etiqueta ===» (CLI), «Autor i de N:
    etiqueta» / «Author i of N: label» (GUI) y, si aún no hay
    n/total, el nombre de la última fuente anunciada
    «Consultando X para «nombre»…» como (0, 0, nombre).
    """
    actual = (0, 0, "")
    for linea in (registro_texto or "").splitlines():
        limpia = _sin_sello(linea.strip()).strip("= ").strip()
        m = re.match(r"(?:Informe|Report|Autor|Author)\s+(\d+)\s+"
                     r"(?:de|of)\s+(\d+)\s*:\s*(.+)$", limpia)
        if m:
            actual = (int(m.group(1)), int(m.group(2)),
                      m.group(3).strip()[:80])
            continue
        m = re.search(r"(?:Consultando|Querying)\s+\S.*?\s+"
                      r"(?:para|for)\s+«(.+?)»", limpia)
        if m and not actual[1]:
            actual = (0, 0, m.group(1).strip()[:80])
    return actual


def debe_seguir_log(scroll_y):
    """Autoscroll condicional (espejo v1.6.9): en Kivy scroll_y=0 es
    abajo del todo y 1 arriba; seguir en vivo solo si está abajo.
    Pura."""
    try:
        return float(scroll_y) <= 0.02
    except (TypeError, ValueError):
        return True


def formatear_autor(i, total, etiqueta, idioma="bilingue"):
    """«Autor i/total: etiqueta» bilingüe según el modo. Pura."""
    if not etiqueta:
        return ""
    if not total:
        return str(etiqueta)
    pref = {"es": "Autor", "en": "Author"}.get(idioma, "Autor / Author")
    return f"{pref} {i}/{total}: {etiqueta}"


def formatear_latido(segundos, idioma="bilingue"):
    """Latido «GUI activa · última actividad hace Xs» v1.6.10. Pura."""
    seg = max(0, int(segundos or 0))
    if idioma == "es":
        return f"GUI activa · última actividad hace {seg} s"
    if idioma == "en":
        return f"GUI alive · last activity {seg} s ago"
    return (f"GUI activa / alive · última actividad / "
            f"last activity {seg} s")


def estimar_progreso(registro_texto):
    """(porcentaje, último paso) del registro en vivo. Pura.

    v1.6.10: las líneas llevan sello «[HH:MM:SS] », el progreso va
    como «[hecho/total] etiqueta» y cada fuente se anuncia
    («Consultando X para «nombre»…») antes de esperarla: ese
    anuncio es el paso visible mientras se espera la red. Sin
    progreso todavía devuelve (0, paso): la barra no inventa avance.
    """
    hecho, total = extraer_contador(registro_texto)
    pct = min(99, round(hecho / total * 100)) if total else 0
    paso = ""
    for linea in (registro_texto or "").splitlines():
        limpia = _sin_sello(linea.strip())
        m = re.match(r"\[(\d+)\s*/\s*(\d+)\]\s*(.*)$", limpia)
        if m:
            if m.group(3).strip():
                paso = m.group(3).strip()[:160]
            continue
        m = re.match(r">\s*(\d+)\.\s*(.+?):\s*(running|ok|error)\b",
                     limpia)
        if m:
            if not total:
                pct = max(pct, min(99, round(int(m.group(1)) / 27 * 100)))
            paso = limpia[2:].strip()[:160]
            continue
        if re.search(r"(?:Consultando|Querying)\s+\S", limpia):
            paso = re.sub(r"^\[(?:info|aviso|error)\]\s*", "",
                          limpia)[:160]
    return pct, paso

def listar_resultados(carpeta):
    """[(ruta_relativa, bytes)] recursivo ordenado; [] si no existe."""
    salida = []
    if carpeta and os.path.isdir(carpeta):
        for raiz, _dirs, ficheros in os.walk(carpeta):
            for nombre in ficheros:
                ruta = os.path.join(raiz, nombre)
                try:
                    salida.append((os.path.relpath(ruta, carpeta),
                                   os.path.getsize(ruta)))
                except OSError:
                    continue
    return sorted(salida)


# ----------------------------------------------------------------------
# Navegación de archivos (puras) / File browsing (pure)
# ----------------------------------------------------------------------

def accesos_directos(raiz=None):
    """[(clave_texto, ruta)] de accesos directos que existen."""
    raiz = raiz or RAIZ_ALMACENAMIENTO
    candidatos = [("inicio", raiz),
                  ("descargas", os.path.join(raiz, "Download")),
                  ("documentos", os.path.join(raiz, "Documents"))]
    return [(c, r) for c, r in candidatos
            if c == "inicio" or os.path.isdir(r)]


def listar_carpeta(ruta, extensiones=()):
    """{"carpetas": [...], "archivos": [(nombre, bytes)], "error": str}.

    Solo archivos con las extensiones pedidas (todas si vacío); carpetas
    ocultas omitidas. Nunca lanza: error = "" | "sin_acceso" | "no_existe".
    """
    resultado = {"carpetas": [], "archivos": [], "error": ""}
    if not os.path.isdir(ruta):
        resultado["error"] = "no_existe"
        return resultado
    try:
        nombres = os.listdir(ruta)
    except (PermissionError, OSError):
        resultado["error"] = "sin_acceso"
        return resultado
    exts = tuple(e.lower() for e in extensiones or ())
    for nombre in nombres:
        if nombre.startswith("."):
            continue
        completa = os.path.join(ruta, nombre)
        try:
            if os.path.isdir(completa):
                resultado["carpetas"].append(nombre)
            elif os.path.isfile(completa) and (
                    not exts or nombre.lower().endswith(exts)):
                try:
                    tamano = os.path.getsize(completa)
                except OSError:
                    tamano = 0
                resultado["archivos"].append((nombre, tamano))
        except OSError:
            continue
    resultado["carpetas"].sort(key=str.casefold)
    resultado["archivos"].sort(key=lambda par: par[0].casefold())
    return resultado


def carpeta_padre(ruta, raiz=None):
    """Carpeta superior sin salir de la raíz de almacenamiento. Pura."""
    raiz = os.path.normpath(raiz or RAIZ_ALMACENAMIENTO)
    ruta = os.path.normpath(ruta or raiz)
    if ruta == raiz or not ruta.startswith(raiz):
        return raiz
    padre = os.path.dirname(ruta)
    return padre if padre.startswith(raiz) else raiz


def tamano_legible(bytes_):
    valor = float(bytes_ or 0)
    for unidad in ("B", "KB", "MB", "GB"):
        if valor < 1024 or unidad == "GB":
            return (f"{valor:.0f} {unidad}" if unidad == "B"
                    else f"{valor:.1f} {unidad}")
        valor /= 1024.0
    return f"{valor:.1f} GB"


def tiene_acceso_amplio():
    """True/False en Android (MANAGE_EXTERNAL_STORAGE); None fuera."""
    if not ES_ANDROID:
        return None
    try:
        from jnius import autoclass
        return bool(autoclass("android.os.Environment")
                    .isExternalStorageManager())
    except Exception:
        return None


def abrir_ajuste_todos_archivos():
    """Abre «Acceso a todos los archivos» de la app; True si se abrió."""
    if not ES_ANDROID:
        return False
    try:
        from jnius import autoclass
        intent_cls = autoclass("android.content.Intent")
        uri_cls = autoclass("android.net.Uri")
        settings = autoclass("android.provider.Settings")
        actividad = autoclass("org.kivy.android.PythonActivity").mActivity
        intent = intent_cls(
            settings.ACTION_MANAGE_APP_ALL_FILES_ACCESS_PERMISSION)
        intent.setData(uri_cls.fromParts(
            "package", actividad.getPackageName(), None))
        actividad.startActivity(intent)
        return True
    except Exception:
        pass
    try:
        from jnius import autoclass
        actividad = autoclass("org.kivy.android.PythonActivity").mActivity
        actividad.startActivity(autoclass("android.content.Intent")(
            autoclass("android.provider.Settings")
            .ACTION_MANAGE_ALL_FILES_ACCESS_PERMISSION))
        return True
    except Exception:
        return False


class RegistroSeguro:
    """Buffer de log acotado y seguro entre hilos para stdout/stderr.

    v1.6.10: cada línea completa se vuelca con flush al fichero
    registro_corrida_gui.log si está fijado, se marca la hora de
    última actividad (latido del pie) y sube una versión para que
    el pintado por lotes solo repinte cuando algo cambió.
    """

    def __init__(self, max_lineas=4000):
        self._lineas = deque(maxlen=max_lineas)
        self._parcial = ""
        self._lock = threading.Lock()
        self._fichero = None
        self._ultima_actividad = time.time()
        self._version = 0

    def fijar_fichero(self, ruta):
        """Abre (append) el registro de la corrida; True si se pudo."""
        try:
            fichero = open(ruta, "a", encoding="utf-8")
        except OSError:
            return False
        with self._lock:
            if self._fichero is not None:
                try:
                    self._fichero.close()
                except OSError:
                    pass
            self._fichero = fichero
        return True

    def cerrar_fichero(self):
        with self._lock:
            if self._fichero is not None:
                try:
                    self._fichero.flush()
                    self._fichero.close()
                except OSError:
                    pass
                self._fichero = None

    def ultima_actividad(self):
        with self._lock:
            return self._ultima_actividad

    def version(self):
        with self._lock:
            return self._version

    def write(self, datos):
        if not datos:
            return 0
        with self._lock:
            self._ultima_actividad = time.time()
            self._version += 1
            partes = (self._parcial + str(datos)).split("\n")
            self._parcial = partes.pop()
            for parte in partes:
                linea = parte.rstrip("\r")
                self._lineas.append(linea)
                if self._fichero is not None:
                    try:
                        self._fichero.write(linea + "\n")
                        self._fichero.flush()
                    except OSError:
                        pass
        return len(datos)

    def flush(self):
        with self._lock:
            self._ultima_actividad = time.time()
            if self._fichero is not None:
                try:
                    self._fichero.flush()
                except OSError:
                    pass

    def isatty(self):
        return False

    def cola(self, max_caracteres=20000):
        with self._lock:
            lineas = list(self._lineas)
            if self._parcial:
                lineas.append(self._parcial)
        return "\n".join(lineas)[-max_caracteres:]

    def completo(self):
        with self._lock:
            lineas = list(self._lineas)
            if self._parcial:
                lineas.append(self._parcial)
        return "\n".join(lineas)


def _carpeta_descargas():
    """Descargas escribible, o la externa propia de la app, o None."""
    candidatas = []
    if ES_ANDROID:
        try:
            from android.storage import primary_external_storage_path
            candidatas.append(os.path.join(
                primary_external_storage_path(), "Download"))
        except Exception:
            pass
    candidatas.append(DESCARGA_PUBLICA)
    for carpeta in candidatas:
        try:
            os.makedirs(carpeta, exist_ok=True)
            prueba = os.path.join(carpeta, ".prueba_nicho")
            with open(prueba, "w", encoding="utf-8") as f:
                f.write("ok")
            os.remove(prueba)
            return carpeta
        except Exception:
            continue
    if ES_ANDROID:
        try:
            from jnius import autoclass
            actividad = autoclass("org.kivy.android.PythonActivity").mActivity
            externo = actividad.getExternalFilesDir(None)
            if externo is not None:
                carpeta = os.path.join(externo.getAbsolutePath(),
                                       "Resultados")
                os.makedirs(carpeta, exist_ok=True)
                return carpeta
        except Exception:
            pass
    return None


def selftest_lanzador():
    """Prueba las funciones puras sin abrir ventana. Devuelve 0 si OK."""
    cola = [
        {"fuente": "nombre", "entrada": "María Pérez García; Juan López"},
        {"fuente": "foto", "entrada": "/storage/emulated/0/DCIM/foto.jpg"},
        {"fuente": "fichero", "entrada": "/storage/emulated/0/Download/a.txt"},
        {"fuente": "bibliografia", "entrada": "/storage/emulated/0/Download/b.bib"},
        {"fuente": "scholar_html", "entrada": "/storage/emulated/0/Download/s.html"},
        {"fuente": "scholar_perfil",
         "entrada": "/storage/emulated/0/Download/perfil_scholar.txt"},
        {"fuente": "orcid", "entrada": "0000-0001-8974-3721"},
        {"fuente": "oa_autor", "entrada": "A123"},
        {"fuente": "oa_inst", "entrada": "I456"},
        {"fuente": "urls", "entrada": "https://example.org/perfil"},
        {"fuente": "rg", "entrada": "Maria-Perez"},
        {"fuente": "scopus", "entrada": "12345678900"},
    ]
    args = construir_argumentos(
        cola=cola, pegado="Nombre: Ana\n----\nNombre: Luis", modo="varios",
        comparar_autores="si", explorar_areas_comunes="no",
        tareas_entre_varios="preguntar", clusterizacion="si",
        nombre_hint="Ana",
        buscar_autores=False,
        taxonomia="/storage/emulated/0/Download/taxonomia.json",
        umbral_obras=7, umbral_pct="12,5", umbral_anios=4,
        idioma="es", top=99, temas=1,
        salida="/storage/emulated/0/Download/Nicho_2026-12-27_1200",
        informes="integrado", scopus_key="SECRETA1",
        openalex_key="SECRETA3", s2_key="SECRETA4",
        cache_citas=False,
        cache_ruta="/storage/emulated/0/Download/cache_citas.json",
        reintentos_red=99, pausa_autores="2,5", llm="groq",
        llm_key="SECRETA2", llm_modelo="m1", embeddings="st")
    esperado = ["--autor", "varios", "--comparar-autores", "si",
                "--areas-comunes", "no", "--tareas-entre-varios", "preguntar",
                "--clusterizacion", "si",
                "--nombre", "María Pérez García", "--nombre", "Juan López",
                "--foto", "/storage/emulated/0/DCIM/foto.jpg",
                "--pegado", "Nombre: Ana\n----\nNombre: Luis",
                "--ficheros", "/storage/emulated/0/Download/a.txt",
                "--bibliografia", "/storage/emulated/0/Download/b.bib",
                "--scholar-html", "/storage/emulated/0/Download/s.html",
                "--scholar-perfil",
                "/storage/emulated/0/Download/perfil_scholar.txt",
                "--orcid", "0000-0001-8974-3721",
                "--openalex-autor", "A123",
                "--openalex-institucion", "I456",
                "--urls", "https://example.org/perfil",
                "--researchgate", "Maria-Perez",
                "--scopus-autor", "12345678900",
                "--nombre-hint", "Ana", "--sin-buscar-autores",
                "--taxonomia",
                "/storage/emulated/0/Download/taxonomia.json",
                "--umbral-nicho-obras", "7", "--umbral-nicho-pct", "12.5",
                "--umbral-nicho-anios", "4",
                "--informes", "integrado", "--scopus-key", "SECRETA1",
                "--openalex-api-key", "SECRETA3",
                "--semantic-scholar-api-key", "SECRETA4",
                "--sin-cache-citas",
                "--cache-citas-ruta",
                "/storage/emulated/0/Download/cache_citas.json",
                "--reintentos-red", "8",  # 99 acotado a 8 (tope del núcleo)
                "--pausa-entre-autores", "2.5",
                "--idioma", "es", "--top", "60", "--temas", "2",
                "--output", "/storage/emulated/0/Download/Nicho_2026-12-27_1200",
                "--llm", "groq", "--api-key", "SECRETA2", "--modelo", "m1",
                "--embeddings", "ninguno"]  # «st» degradado, declarado
    assert args == esperado, f"argv distinto:\n{args}\n!=\n{esperado}"
    assert contar_entradas(cola, "Nombre: Ana\n----\nNombre: Luis") == 13
    red = redactar_argumentos(args)
    assert not any("SECRETA" in a for a in red) and red.count("•••") == 4
    assert texto("ejecutar", "es") == "Ejecutar"
    assert texto("ejecutar", "en") == "Run"
    assert texto("ejecutar", "bilingue") == "Ejecutar / Run"
    assert dividir_lista(" a; b\na ") == ["a", "b"]
    assert estimar_progreso("> 0. Inicio: ok\n> 13. Análisis: running") == (
        48, "13. Análisis: running")
    # v1.6.10: sello de hora, progreso [hecho/total] y fuente anunciada.
    registro_v1610 = (
        "=== Informe 6 de 9: Teresa Pérez Soza ===\n"
        "[12:00:01] [info] Consultando ORCID para «Teresa Pérez Soza»: "
        "esperando respuesta (timeout total por petición acotado)…\n"
        "[12:00:02] > 2. Adquisición: running\n"
        "[12:00:03] [7/27] 2. Adquisición")
    assert estimar_progreso(registro_v1610) == (26, "2. Adquisición")
    assert extraer_contador(registro_v1610) == (7, 27)
    assert extraer_autor_actual(registro_v1610) == (
        6, 9, "Teresa Pérez Soza")
    assert extraer_autor_actual(
        "[12:00:01] [info] Consultando OpenAlex para «Ana Pérez»: "
        "esperando respuesta…") == (0, 0, "Ana Pérez")
    assert estimar_progreso(
        "[12:00:01] [info] Consultando OpenAlex para «Ana Pérez»: "
        "esperando respuesta…")[1].startswith("Consultando OpenAlex")
    # Scroll condicional: abajo sigue, arriba no arrastra.
    assert debe_seguir_log(0.0) and debe_seguir_log(0.01)
    assert not debe_seguir_log(0.5) and not debe_seguir_log(1.0)
    assert formatear_autor(6, 9, "Teresa Pérez Soza", "es") == \
        "Autor 6/9: Teresa Pérez Soza"
    assert formatear_autor(6, 9, "Teresa Pérez Soza", "en") == \
        "Author 6/9: Teresa Pérez Soza"
    assert "GUI activa" in formatear_latido(3, "es")
    assert "GUI alive" in formatear_latido(3, "en")
    assert "GUI activa / alive" in formatear_latido(3, "bilingue")
    assert texto("registro_scroll_nota", "en").startswith("Scroll with")
    assert texto("hecho_total", "es") == "Hecho / total:"
    # Registro con flush a fichero y versión para pintado por lotes.
    import tempfile
    with tempfile.TemporaryDirectory() as _td:
        _ruta = os.path.join(_td, "registro_corrida_gui.log")
        _reg = RegistroSeguro()
        assert _reg.fijar_fichero(_ruta)
        _v0 = _reg.version()
        _reg.write("[12:00:01] [info] Consultando ORCID…\n")
        _reg.flush()
        with open(_ruta, encoding="utf-8") as _f:
            assert "Consultando ORCID" in _f.read()
        assert _reg.version() > _v0
        _reg.cerrar_fichero()
    assert carpeta_padre("/storage/emulated/0/Download") == \
        "/storage/emulated/0"
    assert listar_carpeta("/no/existe/nicho")["error"] == "no_existe"
    # Embeddings por red y LLM local sí pasan tal cual.
    args2 = construir_argumentos(
        cola=[{"fuente": "nombre", "entrada": "Ana Pérez"}],
        embeddings="ollama", emb_url="http://localhost:11434",
        emb_modelo="nomic-embed-text", llm="ollama",
        llm_url="http://localhost:11434")
    assert "--embeddings" in args2 and "ollama" in args2
    assert "--embeddings-api-url" in args2 and "--api-url" in args2
    assert "--sin-buscar-autores" not in args2  # casilla activa por defecto
    # Umbral por defecto (5/10/3) sin taxonomía propia.
    assert "--taxonomia" not in args2
    # [v1.6.15] Defectos de red: caché activa (sin --sin-cache-citas ni
    # ruta), reintentos 3, pausa 5, claves vacías omitidas.
    assert "--sin-cache-citas" not in args2
    assert "--cache-citas-ruta" not in args2
    assert "--openalex-api-key" not in args2
    assert "--semantic-scholar-api-key" not in args2
    i = args2.index("--reintentos-red")
    assert args2[i:i + 4] == ["--reintentos-red", "3",
                              "--pausa-entre-autores", "5"]
    assert texto("anadir_scholar_perfil", "es") == \
        "Añadir perfil Google Académico…"
    assert texto("openalex_key", "en").startswith("OpenAlex API key")
    assert MODULO_NUCLEO == "nicho_pipeline_v1_6_4"  # nombre APK/workflow
    assert VERSION_ESPERADA == "1.6.16"
    i = args2.index("--umbral-nicho-obras")
    assert args2[i:i + 6] == ["--umbral-nicho-obras", "5",
                              "--umbral-nicho-pct", "10",
                              "--umbral-nicho-anios", "3"]
    print("selftest-lanzador OK: construir_argumentos, contar_entradas, "
          "redactar_argumentos, texto, estimar_progreso, listar_carpeta, "
          "scroll condicional, contador/autor n/total, latido, "
          "registro con flush, red v1.6.15 y perfil Scholar")
    return 0


try:
    from kivy.app import App
    from kivy.clock import Clock
    from kivy.core.window import Window
    from kivy.graphics import Color, RoundedRectangle
    from kivy.metrics import dp, sp
    from kivy.uix.boxlayout import BoxLayout
    from kivy.uix.button import Button
    from kivy.uix.checkbox import CheckBox
    from kivy.uix.label import Label
    from kivy.uix.popup import Popup
    from kivy.uix.progressbar import ProgressBar
    from kivy.uix.scrollview import ScrollView
    from kivy.uix.spinner import Spinner
    from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
    from kivy.uix.textinput import TextInput
    KIVY_OK = True
except Exception:  # permite --selftest-lanzador sin Kivy / sin ventana
    KIVY_OK = False


if KIVY_OK:

    # Paleta con contraste AA sobre fondo claro (patrón Sentimientos).
    FONDO = (0.96, 0.97, 0.98, 1)
    TARJETA = (1, 1, 1, 1)
    TINTA = (0.07, 0.10, 0.14, 1)
    TINTA_SUAVE = (0.30, 0.36, 0.42, 1)
    AZUL = (0.05, 0.36, 0.72, 1)
    AZUL_OSCURO = (0.04, 0.26, 0.55, 1)
    VERDE = (0.05, 0.48, 0.32, 1)
    GRIS_BOTON = (0.88, 0.90, 0.93, 1)
    AMBAR_FONDO = (1.0, 0.95, 0.82, 1)
    AMBAR_TINTA = (0.42, 0.28, 0.0, 1)
    ROJO = (0.72, 0.12, 0.12, 1)

    def _fondo(widget, color, radio=10):
        with widget.canvas.before:
            Color(*color)
            rect = RoundedRectangle(pos=widget.pos, size=widget.size,
                                    radius=[dp(radio)])
        widget.bind(pos=lambda w, v: setattr(rect, "pos", v),
                    size=lambda w, v: setattr(rect, "size", v))
        return widget

    def _etiqueta_auto(texto_inicial="", tamano=15, color=TINTA,
                       negrita=False, alto_min=24):
        etiqueta = Label(text=texto_inicial, halign="left", valign="top",
                         color=color, bold=negrita, font_size=sp(tamano),
                         size_hint_y=None, height=dp(alto_min))
        etiqueta.bind(width=lambda i, w: setattr(i, "text_size", (w, None)))
        etiqueta.bind(texture_size=lambda i, t: setattr(
            i, "height", max(dp(alto_min), t[1] + dp(4))))
        return etiqueta

    def _boton(texto_inicial="", fondo=AZUL, tinta=(1, 1, 1, 1),
               alto=56, tamano=16, negrita=True):
        boton = Button(text=texto_inicial, font_size=sp(tamano),
                       bold=negrita, size_hint_y=None, height=dp(alto),
                       background_normal="", background_down="",
                       background_color=fondo, color=tinta,
                       halign="center", valign="middle")
        boton.bind(width=lambda i, w: setattr(
            i, "text_size", (max(dp(40), w - dp(16)), None)))
        return boton

    class NichoApp(App):
        title = "Detector de nichos de conocimiento (perfiles académicos)"

        # ---------- construcción ----------
        def build(self):
            Window.clearcolor = FONDO
            self.work_dir = self.user_data_dir
            os.makedirs(self.work_dir, exist_ok=True)
            self.idioma = "bilingue"
            self.modo = "auto"
            self.opciones = {k: "preguntar" for k in OPCIONES_ENTRE}
            self.emb_via = "auto"
            self.cola = []            # [{fuente, entrada}]
            self._seleccionada = None
            self._ejecutando = False
            self._cancelar = threading.Event()
            self._wl = None
            self._evento_poll = None
            self._registro = RegistroSeguro()
            self._widgets_texto = []  # [(widget, clave)]
            self._carpeta_base = ""   # base elegida; vacío = Descargas
            self._carpeta_resultados = ""
            self.taxonomia_ruta = ""
            self._scrolls = {}        # clave pestaña -> ScrollView
            self._autor_actual = (0, 0, "")
            self._contador = (0, 0)
            self._registro_version_pintada = -1
            self._cargar_ajustes()

            raiz = BoxLayout(orientation="vertical", padding=dp(10),
                             spacing=dp(8))
            # Cabecera: mismo título que la ventana de escritorio.
            encabezado = BoxLayout(orientation="vertical", padding=dp(14),
                                   spacing=dp(4), size_hint_y=None)
            encabezado.bind(minimum_height=encabezado.setter("height"))
            _fondo(encabezado, AZUL_OSCURO, radio=14)
            titulo = _etiqueta_auto(tamano=20, color=(1, 1, 1, 1),
                                    negrita=True, alto_min=32)
            self._registrar(titulo, "titulo")
            encabezado.add_widget(titulo)
            subtitulo = _etiqueta_auto(tamano=13, color=(0.85, 0.92, 1, 1))
            self._registrar(subtitulo, "subtitulo")
            encabezado.add_widget(subtitulo)
            raiz.add_widget(encabezado)

            # Ejecutar / Cancelar / Ayuda + Idioma/Language (en vivo).
            barra = BoxLayout(orientation="horizontal", size_hint_y=None,
                              height=dp(60), spacing=dp(6))
            self.boton_run = _boton(fondo=VERDE, alto=60, tamano=17)
            self.boton_run.bind(on_press=self._lanzar)
            self.boton_cancel = _boton(fondo=GRIS_BOTON, tinta=ROJO,
                                       alto=60, tamano=15)
            self.boton_cancel.disabled = True
            self.boton_cancel.opacity = 0.45
            self.boton_cancel.bind(on_press=self._pedir_cancelar)
            self.boton_help = _boton(fondo=GRIS_BOTON, tinta=TINTA,
                                     alto=60, tamano=15)
            self.boton_help.bind(on_press=self._ayuda)
            barra.add_widget(self.boton_run)
            barra.add_widget(self.boton_cancel)
            barra.add_widget(self.boton_help)
            raiz.add_widget(barra)
            fila_idioma = BoxLayout(orientation="horizontal",
                                    size_hint_y=None, height=dp(52),
                                    spacing=dp(6))
            etiqueta = _etiqueta_auto("Idioma / Language:", tamano=14,
                                      color=TINTA_SUAVE, alto_min=48)
            etiqueta.size_hint_x = 0.34
            fila_idioma.add_widget(etiqueta)
            self._botones_idioma = {}
            for codigo, nombre in (("bilingue", "ES + EN"),
                                   ("es", "Español"), ("en", "English")):
                boton = _boton(nombre, alto=52, tamano=15)
                boton.bind(on_press=lambda _b, c=codigo:
                           self._cambiar_idioma(c))
                self._botones_idioma[codigo] = boton
                fila_idioma.add_widget(boton)
            raiz.add_widget(fila_idioma)

            if ES_ANDROID:
                self.aviso_permiso = _etiqueta_auto(
                    tamano=13, color=AMBAR_TINTA, alto_min=10)
                _fondo(self.aviso_permiso, AMBAR_FONDO, radio=8)
                self._registrar(self.aviso_permiso, "sin_permiso")
                raiz.add_widget(self.aviso_permiso)
                self.boton_perm = _boton(fondo=VERDE, alto=54)
                self.boton_perm.bind(
                    on_press=lambda *_: abrir_ajuste_todos_archivos())
                raiz.add_widget(self.boton_perm)
            else:
                self.aviso_permiso = None
                self.boton_perm = None

            # Pestañas Datos/Parámetros/Progreso/Resultados/Registro.
            self.panel = TabbedPanel(do_default_tab=False,
                                     tab_height=dp(54),
                                     background_color=FONDO)
            self._pestanas = {}
            for clave_tab, construir in (
                    ("tab_datos", self._construir_datos),
                    ("tab_param", self._construir_param),
                    ("tab_prog", self._construir_progreso),
                    ("tab_res", self._construir_resultados),
                    ("tab_log", self._construir_registro)):
                item = TabbedPanelItem(text="")
                item.content = construir()
                self.panel.add_widget(item)
                self._pestanas[clave_tab] = item
                self._scrolls[clave_tab] = item.content
            raiz.add_widget(self.panel)

            # Pie SIEMPRE visible, fuera del área con scroll (espejo
            # v1.6.9/v1.6.10 de Windows): progreso, autor/informe
            # n/total, latido, porcentaje y contador hecho/total
            # abajo a la derecha, desde cualquier pestaña.
            pie = BoxLayout(orientation="vertical", size_hint_y=None,
                            height=dp(64), spacing=dp(2),
                            padding=(dp(2), dp(2)))
            self.progreso_pie = ProgressBar(max=100, value=0,
                                            size_hint_y=None,
                                            height=dp(14))
            pie.add_widget(self.progreso_pie)
            fila_pie = BoxLayout(orientation="horizontal",
                                 size_hint_y=None, height=dp(42),
                                 spacing=dp(6))
            self.autor_label = Label(
                text="", halign="left", valign="middle", shorten=True,
                shorten_from="right", color=AZUL_OSCURO, bold=True,
                font_size=sp(13), size_hint_x=0.40)
            self.autor_label.bind(width=lambda i, w: setattr(
                i, "text_size", (w, None)))
            self.latido_label = Label(
                text="", halign="left", valign="middle", shorten=True,
                shorten_from="right", color=TINTA_SUAVE,
                font_size=sp(12), size_hint_x=0.32)
            self.latido_label.bind(width=lambda i, w: setattr(
                i, "text_size", (w, None)))
            self.pct_pie_label = Label(
                text="0 %", halign="right", valign="middle",
                color=AZUL_OSCURO, bold=True, font_size=sp(13),
                size_hint_x=0.10)
            self.contador_label = Label(
                text="", halign="right", valign="middle",
                color=AZUL_OSCURO, bold=True, font_size=sp(13),
                size_hint_x=0.18)
            fila_pie.add_widget(self.autor_label)
            fila_pie.add_widget(self.latido_label)
            fila_pie.add_widget(self.pct_pie_label)
            fila_pie.add_widget(self.contador_label)
            pie.add_widget(fila_pie)
            raiz.add_widget(pie)
            Clock.schedule_interval(self._latido, 1)

            self._aplicar_ajustes()
            self._refrescar_textos()
            self.registro_label.text = texto("listo", self.idioma)
            return raiz

        def _scroll(self):
            scroll = ScrollView(do_scroll_x=False, do_scroll_y=True,
                                bar_width=dp(10),
                                scroll_type=["bars", "content"],
                                bar_color=AZUL,
                                bar_inactive_color=(0.55, 0.65, 0.80, 1))
            caja = BoxLayout(orientation="vertical", padding=dp(10),
                             spacing=dp(12), size_hint_y=None)
            caja.bind(minimum_height=caja.setter("height"))
            scroll.add_widget(caja)
            return scroll, caja

        def _tarjeta(self, padre, clave_titulo=None):
            tarjeta = BoxLayout(orientation="vertical", padding=dp(12),
                                spacing=dp(8), size_hint_y=None)
            tarjeta.bind(minimum_height=tarjeta.setter("height"))
            _fondo(tarjeta, TARJETA, radio=14)
            if clave_titulo:
                etiqueta = _etiqueta_auto(tamano=17, color=AZUL_OSCURO,
                                          negrita=True, alto_min=28)
                self._registrar(etiqueta, clave_titulo)
                tarjeta.add_widget(etiqueta)
            padre.add_widget(tarjeta)
            return tarjeta

        def _registrar(self, widget, clave):
            self._widgets_texto.append((widget, clave))
            return widget

        def _lbl(self, padre, clave, tamano=14, color=TINTA_SUAVE,
                 negrita=False):
            etiqueta = _etiqueta_auto(tamano=tamano, color=color,
                                      negrita=negrita)
            self._registrar(etiqueta, clave)
            padre.add_widget(etiqueta)
            return etiqueta

        def _btn(self, padre, clave, al_pulsar, fondo=AZUL,
                 tinta=(1, 1, 1, 1), alto=56, tamano=15):
            boton = _boton(fondo=fondo, tinta=tinta, alto=alto,
                           tamano=tamano)
            self._registrar(boton, clave)
            boton.bind(on_press=al_pulsar)
            padre.add_widget(boton)
            return boton

        def _campo(self, padre, clave_etiqueta, clave_hint=None,
                   password=False, multiline=False, alto=56, texto_ini=""):
            if clave_etiqueta:
                self._lbl(padre, clave_etiqueta)
            entrada = TextInput(text=texto_ini, multiline=multiline,
                                password=password, size_hint_y=None,
                                height=dp(alto), font_size=sp(15),
                                hint_text=(texto(clave_hint, self.idioma)
                                           if clave_hint else ""))
            padre.add_widget(entrada)
            return entrada

        def _check(self, padre, clave, activa, deshabilitada=False):
            fila = BoxLayout(orientation="horizontal", size_hint_y=None,
                             height=dp(56), spacing=dp(4))
            check = CheckBox(active=activa, size_hint_x=None, width=dp(56),
                             color=AZUL, disabled=deshabilitada)
            fila.add_widget(check)
            etiqueta = _etiqueta_auto(
                tamano=15, color=TINTA_SUAVE if deshabilitada else TINTA,
                alto_min=52)
            self._registrar(etiqueta, clave)
            fila.add_widget(etiqueta)
            etiqueta.bind(height=lambda _i, h, f=fila: setattr(
                f, "height", max(dp(56), h + dp(8))))
            padre.add_widget(fila)
            return check

        def _grupo_botones(self, padre, opciones, al_elegir, alto=54,
                           tamano=14):
            """Botones tipo radio; opciones=[(valor, clave_texto|None, rotulo)]."""
            botones = {}
            for valor, clave, rotulo in opciones:
                boton = _boton(rotulo or "", alto=alto, tamano=tamano,
                               negrita=False)
                if clave:
                    self._registrar(boton, clave)
                boton.bind(on_press=lambda _b, v=valor: al_elegir(v))
                botones[valor] = boton
                padre.add_widget(boton)
            return botones

        @staticmethod
        def _pintar_grupo(botones, activo):
            for valor, boton in botones.items():
                elegido = valor == activo
                boton.background_color = AZUL if elegido else GRIS_BOTON
                boton.color = (1, 1, 1, 1) if elegido else TINTA
                boton.bold = elegido

        # ---------- pestaña Datos ----------
        def _construir_datos(self):
            scroll, caja = self._scroll()
            tarjeta = self._tarjeta(caja, "modo")
            self._botones_modo = self._grupo_botones(
                tarjeta, [(m, "modo_" + m, None) for m in MODOS],
                lambda v: self._elegir("modo", v), alto=58)
            tarjeta = self._tarjeta(caja, "opciones_entre")
            self._botones_opciones = {}
            for clave_op in OPCIONES_ENTRE:
                self._lbl(tarjeta, clave_op, tamano=15, color=TINTA)
                fila = BoxLayout(orientation="horizontal",
                                 size_hint_y=None, height=dp(54),
                                 spacing=dp(6))
                tarjeta.add_widget(fila)
                self._botones_opciones[clave_op] = self._grupo_botones(
                    fila, [(v, v, None) for v in VALORES_OPCION],
                    lambda v, k=clave_op: self._elegir_opcion(k, v))
            tarjeta = self._tarjeta(caja, "buscar_nombre")
            self._lbl(tarjeta, "buscar_nombre_pista")
            self.nombre_input = self._campo(tarjeta, "nombre_campo",
                                            multiline=True, alto=72)
            fila = BoxLayout(orientation="horizontal", size_hint_y=None,
                             height=dp(58), spacing=dp(6))
            tarjeta.add_widget(fila)
            self._btn(fila, "anadir_nombre", self._anadir_nombre)
            self._btn(fila, "anadir_foto",
                      lambda *_: self._abrir_selector(
                          EXT_FOTO, lambda rutas: self._anadir_rutas(
                              "foto", rutas)))
            fila_tax = BoxLayout(orientation="horizontal", size_hint_y=None,
                                 height=dp(58), spacing=dp(6))
            tarjeta.add_widget(fila_tax)
            self._btn(fila_tax, "cargar_taxonomia",
                      lambda *_: self._abrir_selector(
                          EXT_TAXONOMIA, self._elegir_taxonomia))
            self._btn(fila_tax, "exportar_taxonomia",
                      self._exportar_taxonomia,
                      fondo=GRIS_BOTON, tinta=TINTA)
            self.taxonomia_label = _etiqueta_auto(tamano=13, alto_min=30)
            tarjeta.add_widget(self.taxonomia_label)
            self.buscar_check = self._check(tarjeta, "enriquecer", True)
            self._lbl(tarjeta, "umbral_titulo", tamano=15, color=TINTA,
                      negrita=True)
            self.umbral_obras_input = self._campo(
                tarjeta, "umbral_obras", texto_ini="5")
            self.umbral_pct_input = self._campo(
                tarjeta, "umbral_pct", texto_ini="10")
            self.umbral_anios_input = self._campo(
                tarjeta, "umbral_anios", texto_ini="3")
            self._lbl(tarjeta, "umbral_pista", tamano=13)
            self._lbl(tarjeta, "taxonomia_pista", tamano=13)
            self._lbl(tarjeta, "foto_pista", tamano=13)

            tarjeta = self._tarjeta(caja, "fuentes")
            self._lbl(tarjeta, "pegado_pista")
            self.pegado_input = TextInput(multiline=True, size_hint_y=None,
                                          height=dp(170), font_size=sp(14))
            tarjeta.add_widget(self.pegado_input)
            self._lbl(tarjeta, "linkedin", tamano=13)
            self.hint_input = self._campo(tarjeta, "scholar_hint")
            botones = [
                ("anadir_pegado", self._anadir_pegado),
                ("anadir_ficheros", lambda *_: self._abrir_selector(
                    EXT_FICHEROS, lambda r: self._anadir_rutas("fichero", r))),
                ("anadir_orcid", lambda *_: self._dialogo_lista("orcid")),
                ("anadir_oa_autor", lambda *_: self._dialogo_lista("oa_autor")),
                ("anadir_oa_inst", lambda *_: self._dialogo_lista("oa_inst")),
                ("anadir_urls", lambda *_: self._dialogo_lista("urls")),
                ("anadir_rg", lambda *_: self._dialogo_lista("rg")),
                ("anadir_scopus", lambda *_: self._dialogo_lista("scopus")),
            ]
            for clave_btn, accion in botones:
                self._btn(tarjeta, clave_btn, accion, alto=58)
            self._lbl(tarjeta, "scholar_html_pista", tamano=13)
            self._lbl(tarjeta, "bibliografia_pista", tamano=13)
            self._btn(tarjeta, "anadir_scholar_html",
                      lambda *_: self._abrir_selector(
                          EXT_SCHOLAR_HTML,
                          lambda r: self._anadir_rutas("scholar_html", r)),
                      alto=58)
            self._btn(tarjeta, "anadir_carpeta_html",
                      lambda *_: self._abrir_selector(
                          (), lambda r: self._anadir_rutas("scholar_html", r),
                          modo_carpeta=True), alto=58)
            self._btn(tarjeta, "anadir_bibliografia",
                      lambda *_: self._abrir_selector(
                          EXT_BIBLIOGRAFIA,
                          lambda r: self._anadir_rutas("bibliografia", r)),
                      alto=58)
            self._lbl(tarjeta, "scholar_perfil_pista", tamano=13)
            self._btn(tarjeta, "anadir_scholar_perfil",
                      lambda *_: self._abrir_selector(
                          EXT_SCHOLAR_PERFIL,
                          lambda r: self._anadir_rutas(
                              "scholar_perfil", r)),
                      alto=58)

            tarjeta = self._tarjeta(caja, "cola")
            self.caja_cola = BoxLayout(orientation="vertical",
                                       spacing=dp(6), size_hint_y=None)
            self.caja_cola.bind(minimum_height=self.caja_cola.setter("height"))
            tarjeta.add_widget(self.caja_cola)
            self.boton_quitar = self._btn(
                tarjeta, "quitar", self._quitar_seleccionada,
                fondo=GRIS_BOTON, tinta=ROJO)
            return scroll

        # ---------- pestaña Parámetros ----------
        def _construir_param(self):
            scroll, caja = self._scroll()
            tarjeta = self._tarjeta(caja, "claves")
            self.openalex_key_input = self._campo(
                tarjeta, "openalex_key", password=True)
            self.s2_key_input = self._campo(
                tarjeta, "s2_key", password=True)
            self.scopus_key_input = self._campo(
                tarjeta, "scopus_key", password=True)
            self.emb_key_input = self._campo(tarjeta, "emb_key",
                                             password=True)
            self._lbl(tarjeta, "red_pista", tamano=13)
            self.cache_check = self._check(tarjeta, "cache_citas", True)
            self.cache_ruta_input = self._campo(tarjeta, "cache_ruta")
            self.reintentos_input = self._campo(
                tarjeta, "reintentos_red", texto_ini="3")
            self.pausa_input = self._campo(
                tarjeta, "pausa_autores", texto_ini="5")
            self._lbl(tarjeta, "claves_nota", tamano=13)

            tarjeta = self._tarjeta(caja, "llm_titulo")
            self._lbl(tarjeta, "llm_backend")
            self.llm_spinner = Spinner(text="ninguno", values=LLM_BACKENDS,
                                       size_hint_y=None, height=dp(56),
                                       font_size=sp(16))
            tarjeta.add_widget(self.llm_spinner)
            self.llm_key_input = self._campo(tarjeta, "llm_key",
                                             password=True)
            self.llm_url_input = self._campo(tarjeta, "llm_url")
            self.llm_modelo_input = self._campo(tarjeta, "llm_modelo")

            tarjeta = self._tarjeta(caja, "emb_titulo")
            self.emb_check = self._check(tarjeta, "emb_activar", False)
            self._lbl(tarjeta, "emb_via")
            fila = BoxLayout(orientation="horizontal", size_hint_y=None,
                             height=dp(54), spacing=dp(6))
            tarjeta.add_widget(fila)
            self._botones_emb = self._grupo_botones(
                fila, [(v, None, v) for v in ("auto", "ollama", "api")],
                lambda v: self._elegir("emb_via", v))
            boton_st = _boton(fondo=GRIS_BOTON, tinta=TINTA_SUAVE, alto=58,
                              tamano=13, negrita=False)
            boton_st.disabled = True
            boton_st.opacity = 0.55
            self._registrar(boton_st, "emb_st_no")
            tarjeta.add_widget(boton_st)
            self._lbl(tarjeta, "emb_nota", tamano=13)
            self._lbl(tarjeta, "emb_proveedor")
            self.emb_prov_spinner = Spinner(
                text="openai", values=EMB_PROVEEDORES, size_hint_y=None,
                height=dp(56), font_size=sp(16))
            tarjeta.add_widget(self.emb_prov_spinner)
            self.emb_url_input = self._campo(tarjeta, "emb_url")
            self.emb_modelo_input = self._campo(tarjeta, "emb_modelo")

            tarjeta = self._tarjeta(caja, "param_analisis")
            self.top_input = self._campo(tarjeta, "top", texto_ini="25")
            self.temas_input = self._campo(tarjeta, "temas", texto_ini="4")
            self._lbl(tarjeta, "salida")
            self.salida_label = _etiqueta_auto(tamano=14, alto_min=30)
            tarjeta.add_widget(self.salida_label)
            self._btn(tarjeta, "examinar",
                      lambda *_: self._abrir_selector(
                          (), self._elegir_carpeta_base, modo_carpeta=True),
                      fondo=GRIS_BOTON, tinta=TINTA)
            self._lbl(tarjeta, "salida_pista", tamano=13)

            tarjeta = self._tarjeta(caja, "entregables")
            for rotulo in ("Word (.docx)", "PDF (.pdf)", "Excel (.xlsx)"):
                fila = BoxLayout(orientation="horizontal", size_hint_y=None,
                                 height=dp(52), spacing=dp(4))
                fila.add_widget(CheckBox(active=True, disabled=True,
                                         size_hint_x=None, width=dp(56),
                                         color=AZUL))
                etiqueta = _etiqueta_auto(rotulo, tamano=15,
                                          color=TINTA_SUAVE, alto_min=48)
                fila.add_widget(etiqueta)
                tarjeta.add_widget(fila)
            self._lbl(tarjeta, "entregables_nota", tamano=13)
            return scroll

        # ---------- Progreso / Resultados / Registro ----------
        def _construir_progreso(self):
            scroll, caja = self._scroll()
            tarjeta = self._tarjeta(caja, "tab_prog")
            self._lbl(tarjeta, "estado", negrita=True, color=AZUL_OSCURO)
            self.estado_label = _etiqueta_auto(tamano=16, alto_min=40)
            tarjeta.add_widget(self.estado_label)
            self.pct_label = _etiqueta_auto("0 %", tamano=22, negrita=True,
                                            color=AZUL_OSCURO, alto_min=36)
            tarjeta.add_widget(self.pct_label)
            self.progreso = ProgressBar(max=100, value=0, size_hint_y=None,
                                        height=dp(22))
            tarjeta.add_widget(self.progreso)
            self.paso_label = _etiqueta_auto(tamano=14, color=TINTA_SUAVE)
            tarjeta.add_widget(self.paso_label)
            return scroll

        def _construir_resultados(self):
            scroll, caja = self._scroll()
            tarjeta = self._tarjeta(caja, "tab_res")
            self._lbl(tarjeta, "resultados_carpeta", negrita=True,
                      color=AZUL_OSCURO)
            self.resultados_carpeta_label = _etiqueta_auto(tamano=14)
            tarjeta.add_widget(self.resultados_carpeta_label)
            self.caja_resultados = BoxLayout(orientation="vertical",
                                             spacing=dp(6),
                                             size_hint_y=None)
            self.caja_resultados.bind(
                minimum_height=self.caja_resultados.setter("height"))
            tarjeta.add_widget(self.caja_resultados)
            self._btn(tarjeta, "abrir_carpeta", self._abrir_carpeta,
                      fondo=GRIS_BOTON, tinta=TINTA)
            return scroll

        def _construir_registro(self):
            scroll, caja = self._scroll()
            tarjeta = self._tarjeta(caja, "tab_log")
            self._lbl(tarjeta, "registro_nota", tamano=13)
            self._lbl(tarjeta, "registro_scroll_nota", tamano=13)
            scroll_log = ScrollView(
                do_scroll_x=False, size_hint_y=None, height=dp(520),
                bar_width=dp(12), scroll_type=["bars", "content"],
                bar_color=(0.55, 0.85, 0.60, 1),
                bar_inactive_color=(0.35, 0.50, 0.40, 1))
            self.scroll_log = scroll_log
            _fondo(scroll_log, (0.08, 0.10, 0.13, 1), radio=10)
            self.registro_label = Label(
                text="", halign="left", valign="top",
                color=(0.90, 0.95, 0.90, 1), font_size=sp(12),
                size_hint_y=None, padding=(dp(10), dp(10)))
            self.registro_label.bind(width=lambda i, w: setattr(
                i, "text_size", (w - dp(20), None)))
            self.registro_label.bind(texture_size=lambda i, t: setattr(
                i, "height", max(dp(510), t[1] + dp(20))))
            scroll_log.add_widget(self.registro_label)
            tarjeta.add_widget(scroll_log)
            return scroll

        # ---------- idioma y refresco ----------
        def _cambiar_idioma(self, idioma):
            # Conservar contenido y posición de desplazamiento de
            # cada pestaña y del registro al cambiar el idioma.
            posiciones = {}
            for clave, scroll in getattr(self, "_scrolls", {}).items():
                try:
                    posiciones[clave] = scroll.scroll_y
                except Exception:
                    pass
            if hasattr(self, "scroll_log"):
                posiciones["__log__"] = self.scroll_log.scroll_y
            self.idioma = idioma
            self._refrescar_textos()
            self._guardar_ajustes()

            def restaurar(_dt):
                for clave, scroll in getattr(self, "_scrolls",
                                             {}).items():
                    if clave in posiciones:
                        scroll.scroll_y = posiciones[clave]
                if "__log__" in posiciones and hasattr(self,
                                                      "scroll_log"):
                    self.scroll_log.scroll_y = posiciones["__log__"]
            Clock.schedule_once(restaurar, 0.05)

        def _elegir(self, atributo, valor):
            setattr(self, atributo, valor)
            self._refrescar_grupos()
            self._guardar_ajustes()

        def _elegir_opcion(self, clave, valor):
            self.opciones[clave] = valor
            self._refrescar_grupos()
            self._guardar_ajustes()

        def _refrescar_grupos(self):
            self._pintar_grupo(self._botones_modo, self.modo)
            for clave, botones in self._botones_opciones.items():
                self._pintar_grupo(botones, self.opciones[clave])
            self._pintar_grupo(self._botones_emb, self.emb_via)
            for codigo, boton in self._botones_idioma.items():
                activo = codigo == self.idioma
                boton.background_color = AZUL if activo else GRIS_BOTON
                boton.color = (1, 1, 1, 1) if activo else TINTA

        def _refrescar_textos(self):
            self._refrescar_taxonomia()
            for widget, clave in self._widgets_texto:
                widget.text = texto(clave, self.idioma)
            self.boton_run.text = texto("ejecutar", self.idioma)
            self.boton_cancel.text = texto("cancelar", self.idioma)
            self.boton_help.text = texto("ayuda", self.idioma)
            if self.boton_perm is not None:
                self.boton_perm.text = texto("acceso", self.idioma)
            for clave, item in self._pestanas.items():
                item.text = texto(clave, self.idioma)
            self._refrescar_grupos()
            self._refrescar_permiso()
            self._refrescar_cola()
            self._refrescar_salida()
            self._refrescar_resultados()
            if not self._ejecutando:
                self.estado_label.text = texto("listo", self.idioma)
            self._refrescar_pie()

        def _refrescar_pie(self):
            """Pie fijo: autor n/total, contador y latido en el idioma."""
            if not hasattr(self, "autor_label"):
                return
            i, total, etiqueta = self._autor_actual
            self.autor_label.text = formatear_autor(
                i, total, etiqueta, self.idioma)
            hecho, total_c = self._contador
            self.contador_label.text = (
                texto("hecho_total", self.idioma)
                + f" {hecho}/{total_c}")
            self._latido()

        def _latido(self, *_args):
            """Prueba de vida cada segundo: si este texto se actualiza,
            la ventana no está congelada aunque una fuente tarde."""
            if not hasattr(self, "latido_label"):
                return
            seg = time.time() - self._registro.ultima_actividad()
            self.latido_label.text = formatear_latido(seg, self.idioma)

        def _pintar_registro(self, registro_texto):
            """Registro en vivo con autoscroll condicional v1.6.9: solo
            sigue si estaba abajo del todo; si subió a leer conserva
            su posición (distancia desde arriba) al crecer el texto."""
            if registro_texto == self.registro_label.text:
                return
            scroll = getattr(self, "scroll_log", None)
            seguir = True
            distancia_arriba = 0
            if scroll is not None:
                seguir = debe_seguir_log(scroll.scroll_y)
                recorrido = max(0, self.registro_label.height
                                - scroll.height)
                distancia_arriba = (1 - scroll.scroll_y) * recorrido
            self.registro_label.text = registro_texto
            if scroll is None:
                return

            def restaurar(_dt):
                if seguir:
                    scroll.scroll_y = 0
                else:
                    recorrido = max(1, self.registro_label.height
                                    - scroll.height)
                    scroll.scroll_y = max(
                        0.0, min(1.0, 1 - distancia_arriba / recorrido))
            Clock.schedule_once(restaurar, 0.05)

        def _refrescar_permiso(self):
            if not ES_ANDROID:
                return
            visible = tiene_acceso_amplio() is False
            if self.aviso_permiso is not None:
                self.aviso_permiso.opacity = 1 if visible else 0
                if not visible:
                    self.aviso_permiso.height = 0
            if self.boton_perm is not None:
                self.boton_perm.opacity = 1 if visible else 0
                self.boton_perm.height = dp(54) if visible else 0
                self.boton_perm.disabled = not visible

        def _refrescar_salida(self):
            base = self._carpeta_base or DESCARGA_PUBLICA
            self.salida_label.text = os.path.join(base, "Nicho_<fecha>")

        def _elegir_carpeta_base(self, rutas):
            if rutas:
                self._carpeta_base = rutas[0]
                self._refrescar_salida()
                self._guardar_ajustes()

        # ---------- cola de perfiles ----------
        def _anadir_a_cola(self, fuente, entrada):
            entrada = str(entrada).strip()
            if not entrada:
                return False
            if any(c["fuente"] == fuente and c["entrada"] == entrada
                   for c in self.cola):
                return False
            self.cola.append({"fuente": fuente, "entrada": entrada})
            self._seleccionada = len(self.cola) - 1
            return True

        def _anadir_nombre(self, *_args):
            nombres = dividir_lista(self.nombre_input.text)
            if not nombres:
                self._aviso(texto("escriba_nombre", self.idioma))
                return
            for nombre in nombres:
                self._anadir_a_cola("nombre", nombre)
            self.nombre_input.text = ""
            self._refrescar_cola()

        def _anadir_pegado(self, *_args):
            if not self.pegado_input.text.strip():
                self._aviso(texto("pegue_texto", self.idioma))
                return
            self._anadir_a_cola("pegado", self.pegado_input.text.strip())
            self.pegado_input.text = ""
            self._refrescar_cola()

        def _anadir_rutas(self, fuente, rutas):
            for ruta in rutas or ():
                self._anadir_a_cola(fuente, ruta)
            self._refrescar_cola()

        def _quitar_seleccionada(self, *_args):
            if self._seleccionada is not None and self.cola:
                self.cola.pop(self._seleccionada)
                self._seleccionada = (len(self.cola) - 1
                                      if self.cola else None)
                self._refrescar_cola()

        def _refrescar_taxonomia(self):
            if not hasattr(self, "taxonomia_label"):
                return
            if self.taxonomia_ruta:
                self.taxonomia_label.text = (
                    texto("taxonomia_activa", self.idioma) + "\n"
                    + self.taxonomia_ruta)
            else:
                self.taxonomia_label.text = texto("taxonomia_ninguna",
                                                  self.idioma)

        def _elegir_taxonomia(self, rutas):
            if not rutas:
                return
            ruta = str(rutas[0])
            # Validación inmediata como en escritorio, en hilo: el
            # núcleo carga la taxonomía y declara especialidades o error.
            def trabajo():
                try:
                    import nicho_pipeline_v1_6_4 as nucleo  # contenido v1.6.16
                    n, err = nucleo.cargar_taxonomia3(ruta)
                except Exception as exc:
                    n, err = 0, f"{type(exc).__name__}: {exc}"
                def aplicar(_dt):
                    if err:
                        self._aviso(texto("taxonomia_error", self.idioma)
                                    + "\n" + str(err))
                    else:
                        self.taxonomia_ruta = ruta
                        self._refrescar_taxonomia()
                        self._guardar_ajustes()
                        self._aviso(
                            texto("taxonomia_activa", self.idioma)
                            + f" {n} / " + ruta)
                Clock.schedule_once(aplicar, 0)
            threading.Thread(target=trabajo, daemon=True).start()

        def _exportar_taxonomia(self, *_args):
            base = _carpeta_descargas() or self.work_dir
            ruta = os.path.join(base, "taxonomia_3_niveles.json")
            def trabajo():
                try:
                    import nicho_pipeline_v1_6_4 as nucleo  # contenido v1.6.16
                    if self.taxonomia_ruta:
                        nucleo.cargar_taxonomia3(self.taxonomia_ruta)
                    destino = nucleo.exportar_taxonomia3(ruta)
                    mensaje = (texto("taxonomia_exportada", self.idioma)
                               + "\n" + str(destino))
                except Exception as exc:
                    mensaje = (texto("taxonomia_error", self.idioma)
                               + f"\n{type(exc).__name__}: {exc}")
                Clock.schedule_once(
                    lambda _dt: self._aviso(mensaje), 0)
            threading.Thread(target=trabajo, daemon=True).start()

        def _refrescar_cola(self):
            if not hasattr(self, "caja_cola"):
                return
            self.caja_cola.clear_widgets()
            if not self.cola:
                etiqueta = _etiqueta_auto(tamano=14, color=TINTA_SUAVE,
                                          alto_min=40)
                etiqueta.text = texto("cola_vacia", self.idioma)
                self.caja_cola.add_widget(etiqueta)
            for indice, item in enumerate(self.cola):
                rotulo = texto("fuente_" + item["fuente"], self.idioma)
                resumen = item["entrada"].replace("\n", " ")[:110]
                boton = _boton(f"{indice + 1}. [{rotulo}] {resumen}",
                               fondo=(0.82, 0.90, 1.0, 1)
                               if indice == self._seleccionada else TARJETA,
                               tinta=TINTA, alto=62, tamano=14,
                               negrita=False)
                boton.halign = "left"
                boton.bind(on_press=lambda _b, i=indice:
                           self._seleccionar(i))
                self.caja_cola.add_widget(boton)
            hay = self._seleccionada is not None and bool(self.cola)
            self.boton_quitar.disabled = not hay
            self.boton_quitar.opacity = 1 if hay else 0.45

        def _seleccionar(self, indice):
            self._seleccionada = indice
            self._refrescar_cola()

        def _refrescar_resultados(self):
            if not hasattr(self, "caja_resultados"):
                return
            self.resultados_carpeta_label.text = (
                self._carpeta_resultados or "—")
            self.caja_resultados.clear_widgets()
            ficheros = listar_resultados(self._carpeta_resultados)
            if not ficheros:
                etiqueta = _etiqueta_auto(tamano=14, color=TINTA_SUAVE,
                                          alto_min=40)
                etiqueta.text = texto("resultados_vacios", self.idioma)
                self.caja_resultados.add_widget(etiqueta)
            for relativo, tamano in ficheros:
                etiqueta = _etiqueta_auto(
                    f"{relativo}  ·  {tamano_legible(tamano)}",
                    tamano=13, alto_min=30)
                self.caja_resultados.add_widget(etiqueta)

        def _abrir_carpeta(self, *_args):
            carpeta = self._carpeta_resultados
            if not carpeta or not ES_ANDROID:
                if carpeta:
                    self._aviso(carpeta)
                return
            try:
                from jnius import autoclass
                intent_cls = autoclass("android.content.Intent")
                uri_cls = autoclass("android.net.Uri")
                actividad = autoclass(
                    "org.kivy.android.PythonActivity").mActivity
                intent = intent_cls(intent_cls.ACTION_VIEW)
                intent.setDataAndType(
                    uri_cls.parse("file://" + carpeta),
                    "resource/folder")
                actividad.startActivity(intent)
            except Exception as exc:  # sin gestor que lo abra: se declara
                self._aviso(f"{carpeta}\n{type(exc).__name__}: {exc}")

        # ---------- diálogos ----------
        def _popup(self, titulo, contenido, alto=0.92):
            popup = Popup(title=titulo, content=contenido,
                          size_hint=(0.96, alto), auto_dismiss=False,
                          title_size=sp(17), separator_color=AZUL)
            return popup

        def _aviso(self, mensaje):
            contenido = BoxLayout(orientation="vertical", padding=dp(14),
                                  spacing=dp(10))
            _fondo(contenido, FONDO, radio=0)
            etiqueta = _etiqueta_auto(mensaje, tamano=16, alto_min=60)
            contenido.add_widget(etiqueta)
            popup = self._popup(texto("ayuda", self.idioma), contenido,
                                alto=0.55)
            boton = _boton(texto("aceptar", self.idioma), fondo=VERDE,
                           alto=60)
            boton.bind(on_press=popup.dismiss)
            contenido.add_widget(boton)
            popup.open()

        def _dialogo_si_no(self, titulo, pregunta, al_responder,
                           texto_si=None, texto_no=None):
            contenido = BoxLayout(orientation="vertical", padding=dp(14),
                                  spacing=dp(12))
            _fondo(contenido, FONDO, radio=0)
            contenido.add_widget(_etiqueta_auto(pregunta, tamano=16,
                                                alto_min=80))
            popup = self._popup(titulo, contenido, alto=0.6)
            fila = BoxLayout(orientation="horizontal", size_hint_y=None,
                             height=dp(64), spacing=dp(8))
            boton_no = _boton(texto_no or texto("no", self.idioma),
                              fondo=GRIS_BOTON, tinta=TINTA, alto=64)
            boton_si = _boton(texto_si or texto("si", self.idioma),
                              fondo=VERDE, alto=64, tamano=17)
            boton_no.bind(on_press=lambda *_: (popup.dismiss(),
                                               al_responder(False)))
            boton_si.bind(on_press=lambda *_: (popup.dismiss(),
                                               al_responder(True)))
            fila.add_widget(boton_no)
            fila.add_widget(boton_si)
            contenido.add_widget(fila)
            popup.open()

        def _dialogo_lista(self, fuente):
            claves = {"orcid": "anadir_orcid", "oa_autor": "anadir_oa_autor",
                      "oa_inst": "anadir_oa_inst", "urls": "anadir_urls",
                      "rg": "anadir_rg", "scopus": "anadir_scopus"}
            contenido = BoxLayout(orientation="vertical", padding=dp(14),
                                  spacing=dp(10))
            _fondo(contenido, FONDO, radio=0)
            entrada = TextInput(multiline=True, size_hint_y=None,
                                height=dp(220), font_size=sp(15))
            contenido.add_widget(entrada)
            aviso = _etiqueta_auto(tamano=14, color=ROJO, alto_min=30)
            contenido.add_widget(aviso)
            popup = self._popup(texto(claves[fuente], self.idioma),
                                contenido, alto=0.75)
            fila = BoxLayout(orientation="horizontal", size_hint_y=None,
                             height=dp(64), spacing=dp(8))
            boton_cancelar = _boton(texto("cancelar", self.idioma),
                                    fondo=GRIS_BOTON, tinta=TINTA, alto=64)
            boton_cancelar.bind(on_press=popup.dismiss)
            boton_anadir = _boton(texto("aceptar", self.idioma),
                                  fondo=VERDE, alto=64, tamano=17)

            def aceptar(*_a):
                valores = _tokens(entrada.text)
                if not valores:
                    aviso.text = texto("lista_vacia", self.idioma)
                    return
                for valor in valores:
                    self._anadir_a_cola(fuente, valor)
                popup.dismiss()
                self._refrescar_cola()

            boton_anadir.bind(on_press=aceptar)
            fila.add_widget(boton_cancelar)
            fila.add_widget(boton_anadir)
            contenido.add_widget(fila)
            popup.open()

        def _ayuda(self, *_args):
            contenido = BoxLayout(orientation="vertical", padding=dp(14),
                                  spacing=dp(10))
            _fondo(contenido, FONDO, radio=0)
            scroll = ScrollView(do_scroll_x=False, bar_width=dp(10),
                                scroll_type=["bars", "content"],
                                bar_color=AZUL,
                                bar_inactive_color=(0.55, 0.65, 0.80, 1))
            etiqueta = _etiqueta_auto(texto("ayuda_texto", self.idioma),
                                      tamano=15, alto_min=60)
            scroll.add_widget(etiqueta)
            contenido.add_widget(scroll)
            popup = self._popup(texto("ayuda_titulo", self.idioma),
                                contenido)
            boton = _boton(texto("cerrar", self.idioma), fondo=VERDE,
                           alto=60)
            boton.bind(on_press=popup.dismiss)
            contenido.add_widget(boton)
            popup.open()

        # ---------- selector de archivos navegable ----------
        def _abrir_selector(self, extensiones, al_elegir,
                            modo_carpeta=False):
            self._sel_extensiones = tuple(extensiones or ())
            self._sel_al_elegir = al_elegir
            self._sel_modo_carpeta = modo_carpeta
            self._sel_carpeta = (DESCARGA_PUBLICA
                                 if os.path.isdir(DESCARGA_PUBLICA)
                                 else RAIZ_ALMACENAMIENTO)
            self._sel_marcados = set()
            contenido = BoxLayout(orientation="vertical", padding=dp(12),
                                  spacing=dp(10))
            _fondo(contenido, FONDO, radio=0)
            self._sel_popup = self._popup(
                texto("sel_carpeta_titulo" if modo_carpeta else "sel_titulo",
                      self.idioma), contenido, alto=1)
            self._sel_popup.size_hint = (1, 1)
            fila_accesos = BoxLayout(orientation="horizontal",
                                     size_hint_y=None, height=dp(62),
                                     spacing=dp(6))
            for clave, ruta in accesos_directos():
                boton = _boton(texto(clave, self.idioma), fondo=GRIS_BOTON,
                               tinta=TINTA, alto=62, tamano=14)
                boton.bind(on_press=lambda _b, r=ruta: self._sel_ir(r))
                fila_accesos.add_widget(boton)
            contenido.add_widget(fila_accesos)
            if ES_ANDROID:
                self._sel_aviso = _etiqueta_auto(tamano=13,
                                                 color=AMBAR_TINTA,
                                                 alto_min=10)
                _fondo(self._sel_aviso, AMBAR_FONDO, radio=8)
                contenido.add_widget(self._sel_aviso)
                self._sel_boton_perm = _boton(
                    texto("acceso", self.idioma), fondo=VERDE, alto=54)
                self._sel_boton_perm.bind(
                    on_press=lambda *_: abrir_ajuste_todos_archivos())
                contenido.add_widget(self._sel_boton_perm)
            else:
                self._sel_aviso = None
                self._sel_boton_perm = None
            fila_ruta = BoxLayout(orientation="horizontal",
                                  size_hint_y=None, height=dp(54),
                                  spacing=dp(8))
            self._sel_boton_subir = _boton(texto("subir", self.idioma),
                                           alto=54, tamano=15)
            self._sel_boton_subir.size_hint_x = 0.36
            self._sel_boton_subir.bind(on_press=lambda *_: self._sel_ir(
                carpeta_padre(self._sel_carpeta)))
            fila_ruta.add_widget(self._sel_boton_subir)
            self._sel_ruta_label = _etiqueta_auto(tamano=13,
                                                  color=TINTA_SUAVE,
                                                  alto_min=50)
            fila_ruta.add_widget(self._sel_ruta_label)
            contenido.add_widget(fila_ruta)
            scroll = ScrollView(do_scroll_x=False, bar_width=dp(10),
                                scroll_type=["bars", "content"],
                                bar_color=AZUL,
                                bar_inactive_color=(0.55, 0.65, 0.80, 1))
            self._sel_lista = BoxLayout(orientation="vertical",
                                        spacing=dp(8), size_hint_y=None)
            self._sel_lista.bind(
                minimum_height=self._sel_lista.setter("height"))
            scroll.add_widget(self._sel_lista)
            contenido.add_widget(scroll)
            fila_pie = BoxLayout(orientation="horizontal", size_hint_y=None,
                                 height=dp(64), spacing=dp(8))
            boton_cancelar = _boton(texto("cancelar", self.idioma),
                                    fondo=GRIS_BOTON, tinta=TINTA, alto=64)
            boton_cancelar.size_hint_x = 0.36
            boton_cancelar.bind(on_press=self._sel_popup.dismiss)
            self._sel_boton_anadir = _boton(fondo=VERDE, alto=64, tamano=16)
            self._sel_boton_anadir.bind(on_press=self._sel_confirmar)
            fila_pie.add_widget(boton_cancelar)
            fila_pie.add_widget(self._sel_boton_anadir)
            contenido.add_widget(fila_pie)
            self._sel_pintar()
            self._sel_popup.open()

        def _sel_ir(self, ruta):
            self._sel_carpeta = ruta
            self._sel_pintar()

        def _sel_pintar(self):
            sin_permiso = tiene_acceso_amplio() is False
            if self._sel_aviso is not None:
                self._sel_aviso.text = (texto("sin_permiso", self.idioma)
                                        if sin_permiso else "")
                self._sel_aviso.opacity = 1 if sin_permiso else 0
                if not sin_permiso:
                    self._sel_aviso.height = 0
            if self._sel_boton_perm is not None:
                self._sel_boton_perm.opacity = 1 if sin_permiso else 0
                self._sel_boton_perm.height = dp(54) if sin_permiso else 0
                self._sel_boton_perm.disabled = not sin_permiso
            self._sel_ruta_label.text = self._sel_carpeta
            en_raiz = (os.path.normpath(self._sel_carpeta)
                       == os.path.normpath(RAIZ_ALMACENAMIENTO))
            self._sel_boton_subir.disabled = en_raiz
            self._sel_boton_subir.opacity = 0.45 if en_raiz else 1
            self._sel_lista.clear_widgets()
            listado = listar_carpeta(self._sel_carpeta,
                                     self._sel_extensiones)
            if listado["error"]:
                etiqueta = _etiqueta_auto(tamano=15, color=ROJO,
                                          alto_min=56)
                etiqueta.text = texto("sin_acceso_carpeta", self.idioma)
                self._sel_lista.add_widget(etiqueta)
            elif not listado["carpetas"] and (
                    self._sel_modo_carpeta or not listado["archivos"]):
                etiqueta = _etiqueta_auto(tamano=15, color=TINTA_SUAVE,
                                          alto_min=56)
                etiqueta.text = texto("carpeta_vacia", self.idioma)
                self._sel_lista.add_widget(etiqueta)
            for nombre in listado["carpetas"]:
                boton = _boton(f"[carpeta]  {nombre}   ›", fondo=TARJETA,
                               tinta=TINTA, alto=60, tamano=16,
                               negrita=False)
                boton.halign = "left"
                ruta = os.path.join(self._sel_carpeta, nombre)
                boton.bind(on_press=lambda _b, r=ruta: self._sel_ir(r))
                self._sel_lista.add_widget(boton)
            if not self._sel_modo_carpeta:
                ya = {os.path.abspath(c["entrada"]) for c in self.cola}
                for nombre, tamano in listado["archivos"]:
                    ruta = os.path.join(self._sel_carpeta, nombre)
                    marcado = ruta in self._sel_marcados
                    anadido = os.path.abspath(ruta) in ya
                    marca = "[x]" if marcado else ("[ok]" if anadido
                                                   else "[ ]")
                    sufijo = (f"  ({texto('ya_anadido', self.idioma)})"
                              if anadido and not marcado else "")
                    boton = _boton(
                        f"{marca}  {nombre}\n      "
                        f"{tamano_legible(tamano)}{sufijo}",
                        fondo=(0.85, 0.94, 0.88, 1) if marcado else TARJETA,
                        tinta=TINTA, alto=64, tamano=15, negrita=False)
                    boton.halign = "left"
                    boton.bind(on_press=lambda _b, r=ruta:
                               self._sel_alternar(r))
                    self._sel_lista.add_widget(boton)
            self._sel_actualizar_pie()

        def _sel_alternar(self, ruta):
            if ruta in self._sel_marcados:
                self._sel_marcados.discard(ruta)
            else:
                self._sel_marcados.add(ruta)
            self._sel_pintar()

        def _sel_actualizar_pie(self):
            if self._sel_modo_carpeta:
                self._sel_boton_anadir.text = texto("usar_carpeta",
                                                    self.idioma)
                self._sel_boton_anadir.disabled = False
                self._sel_boton_anadir.opacity = 1
                return
            n = len(self._sel_marcados)
            self._sel_boton_anadir.text = (
                f"{texto('anadir_sel', self.idioma)} ({n})")
            self._sel_boton_anadir.disabled = n == 0
            self._sel_boton_anadir.opacity = 1 if n else 0.45

        def _sel_confirmar(self, *_args):
            if self._sel_modo_carpeta:
                elegidas = [self._sel_carpeta]
            else:
                elegidas = sorted(self._sel_marcados)
            self._sel_marcados = set()
            self._sel_popup.dismiss()
            if elegidas and self._sel_al_elegir:
                self._sel_al_elegir(elegidas)

        # ---------- ajustes (sin claves ni contenidos) ----------
        def _ruta_ajustes(self):
            return os.path.join(self.work_dir, "ajustes_android.json")

        def _cargar_ajustes(self):
            self._ajustes = {}
            try:
                with open(self._ruta_ajustes(), encoding="utf-8") as f:
                    datos = json.load(f)
                if isinstance(datos, dict):
                    self._ajustes = datos
            except Exception:
                self._ajustes = {}
            if self._ajustes.get("idioma") in ("es", "en", "bilingue"):
                self.idioma = self._ajustes["idioma"]
            if self._ajustes.get("modo") in MODOS:
                self.modo = self._ajustes["modo"]
            for clave in OPCIONES_ENTRE:
                if self._ajustes.get(clave) in VALORES_OPCION:
                    self.opciones[clave] = self._ajustes[clave]
            if self._ajustes.get("emb_via") in ("auto", "ollama", "api"):
                self.emb_via = self._ajustes["emb_via"]
            self._carpeta_base = str(self._ajustes.get("salida_base", ""))
            self.taxonomia_ruta = str(
                self._ajustes.get("taxonomia_ruta", "") or "")
            if self.taxonomia_ruta and not os.path.isfile(
                    self.taxonomia_ruta):
                self.taxonomia_ruta = ""

        def _aplicar_ajustes(self):
            self.buscar_check.active = bool(
                self._ajustes.get("buscar_autores", True))
            self.emb_check.active = bool(self._ajustes.get("emb_on"))
            if self._ajustes.get("llm") in LLM_BACKENDS:
                self.llm_spinner.text = self._ajustes["llm"]
            if self._ajustes.get("emb_proveedor") in EMB_PROVEEDORES:
                self.emb_prov_spinner.text = self._ajustes["emb_proveedor"]
            self.top_input.text = str(self._ajustes.get("top", "25"))
            self.temas_input.text = str(self._ajustes.get("temas", "4"))
            self.umbral_obras_input.text = str(
                self._ajustes.get("umbral_obras", "5"))
            self.umbral_pct_input.text = str(
                self._ajustes.get("umbral_pct", "10"))
            self.umbral_anios_input.text = str(
                self._ajustes.get("umbral_anios", "3"))
            self.cache_check.active = bool(
                self._ajustes.get("cache_citas", True))
            self.cache_ruta_input.text = str(
                self._ajustes.get("cache_ruta", ""))
            self.reintentos_input.text = str(
                self._ajustes.get("reintentos_red", "3"))
            self.pausa_input.text = str(
                self._ajustes.get("pausa_autores", "5"))
            self._refrescar_taxonomia()

        def _guardar_ajustes(self):
            if not hasattr(self, "top_input"):
                return
            datos = {"idioma": self.idioma, "modo": self.modo,
                     "emb_via": self.emb_via,
                     "buscar_autores": bool(self.buscar_check.active),
                     "emb_on": bool(self.emb_check.active),
                     "llm": self.llm_spinner.text,
                     "emb_proveedor": self.emb_prov_spinner.text,
                     "top": self.top_input.text.strip(),
                     "temas": self.temas_input.text.strip(),
                     "umbral_obras": self.umbral_obras_input.text.strip(),
                     "umbral_pct": self.umbral_pct_input.text.strip(),
                     "umbral_anios": self.umbral_anios_input.text.strip(),
                     "cache_citas": bool(self.cache_check.active),
                     "cache_ruta": self.cache_ruta_input.text.strip(),
                     "reintentos_red": self.reintentos_input.text.strip(),
                     "pausa_autores": self.pausa_input.text.strip(),
                     "taxonomia_ruta": self.taxonomia_ruta,
                     "salida_base": self._carpeta_base}
            datos.update(self.opciones)
            try:
                with open(self._ruta_ajustes(), "w", encoding="utf-8") as f:
                    json.dump(datos, f, ensure_ascii=False, indent=2)
            except Exception:
                pass

        # ---------- ciclo de vida / permisos ----------
        def on_start(self):
            if not ES_ANDROID:
                return
            try:
                from jnius import autoclass
                sdk = autoclass("android.os.Build$VERSION").SDK_INT
            except Exception:
                sdk = 34
            if sdk <= 32:
                try:
                    from android.permissions import (Permission,
                                                     request_permissions)
                    request_permissions(
                        [Permission.READ_EXTERNAL_STORAGE,
                         Permission.WRITE_EXTERNAL_STORAGE],
                        lambda *_: Clock.schedule_once(
                            lambda _dt: self._refrescar_permiso(), 0))
                except Exception:
                    pass
            self._refrescar_permiso()

        def on_pause(self):
            return True

        def on_resume(self):
            self._refrescar_permiso()
            if hasattr(self, "_sel_popup") and self._sel_popup.parent:
                self._sel_pintar()

        def _wake_lock(self, activar):
            if not ES_ANDROID:
                return
            try:
                from jnius import autoclass
                actividad = autoclass(
                    "org.kivy.android.PythonActivity").mActivity
                contexto = autoclass("android.content.Context")
                gestor = actividad.getSystemService(contexto.POWER_SERVICE)
                if activar:
                    if self._wl is None:
                        power = autoclass("android.os.PowerManager")
                        self._wl = gestor.newWakeLock(
                            power.PARTIAL_WAKE_LOCK, "nicho:analisis")
                        self._wl.acquire()
                elif self._wl is not None:
                    self._wl.release()
                    self._wl = None
            except Exception:
                pass

        # ---------- ejecución ----------
        def _lanzar(self, *_args):
            if self._ejecutando:
                return
            pegado = self.pegado_input.text.strip()
            if contar_entradas(self.cola, pegado) == 0:
                self.estado_label.text = texto("falta_entrada", self.idioma)
                self.panel.switch_to(self._pestanas["tab_datos"])
                return
            self._guardar_ajustes()
            grupos = agrupar_cola(self.cola, pegado)
            # HTML de Scholar sin URL institucional: avisar antes, como
            # en escritorio; el núcleo también lo declara en el registro.
            if grupos["scholar_html"] and not any(
                    "search_authors" in u for u in grupos["urls"]):
                self._dialogo_si_no(
                    texto("anadir_scholar_html", self.idioma),
                    texto("falta_url_inst", self.idioma),
                    lambda ok: ok and self._preguntar_opciones(),
                    texto_si=texto("continuar", self.idioma),
                    texto_no=texto("cancelar", self.idioma))
                return
            self._preguntar_opciones()

        def _preguntar_opciones(self):
            # «Preguntar» en móvil = diálogo Sí/No antes de ejecutar,
            # una pregunta por opción independiente (como escritorio).
            self._opciones_resueltas = dict(self.opciones)
            pendientes = [k for k in OPCIONES_ENTRE
                          if self.opciones[k] == "preguntar"]
            preguntas = {"comparar_autores": "preg_comparar",
                         "explorar_areas_comunes": "preg_areas",
                         "tareas_entre_varios": "preg_tareas",
                         "clusterizacion": "preg_clusterizacion"}

            def siguiente():
                if not pendientes:
                    self._preguntar_informes()
                    return
                clave = pendientes.pop(0)
                self._dialogo_si_no(
                    texto("opciones_entre_titulo", self.idioma),
                    texto(preguntas[clave], self.idioma),
                    lambda ok, k=clave: (
                        self._opciones_resueltas.update(
                            {k: "si" if ok else "no"}), siguiente()))

            siguiente()

        def _preguntar_informes(self):
            if contar_entradas(self.cola,
                               self.pegado_input.text.strip()) <= 1:
                self._ejecutar(informes=None)
                return
            self._dialogo_si_no(
                texto("informes_titulo", self.idioma),
                texto("informes_preg", self.idioma),
                lambda integrado: self._ejecutar(
                    informes="integrado" if integrado else "separados"),
                texto_si=texto("informes_integrado", self.idioma),
                texto_no=texto("informes_separados", self.idioma))

        def _pedir_cancelar(self, *_args):
            if self._ejecutando:
                # Detener de verdad: señal al trabajador (el núcleo la
                # consulta entre fuentes/trozos/reintentos, timeout
                # total acotado). Sin diálogo de desambiguación en
                # Android: ninguna espera modal que cerrar.
                self._cancelar.set()
                self.boton_cancel.disabled = True
                self.boton_cancel.opacity = 0.45
                self.estado_label.text = texto("cancelando", self.idioma)
                self._registro.write(
                    "⚠️ " + texto("cancelando", self.idioma) + "\n")

        def _ejecutar(self, informes):
            sello = datetime.now().strftime("%Y-%m-%d_%H%M%S")
            base = self._carpeta_base or _carpeta_descargas()
            en_descargas = bool(base)
            if not base:
                base = os.path.join(self.work_dir, "resultados")
            salida = os.path.join(base, "Nicho_" + sello)
            try:
                os.makedirs(salida, exist_ok=True)
            except Exception:
                salida = os.path.join(self.work_dir, "resultados",
                                      "Nicho_" + sello)
                os.makedirs(salida, exist_ok=True)
                en_descargas = False
            args = construir_argumentos(
                cola=self.cola, pegado=self.pegado_input.text.strip(),
                modo=self.modo,
                comparar_autores=self._opciones_resueltas["comparar_autores"],
                explorar_areas_comunes=self._opciones_resueltas[
                    "explorar_areas_comunes"],
                tareas_entre_varios=self._opciones_resueltas[
                    "tareas_entre_varios"],
                clusterizacion=self._opciones_resueltas["clusterizacion"],
                nombre_hint=self.hint_input.text.strip(),
                buscar_autores=bool(self.buscar_check.active),
                taxonomia=self.taxonomia_ruta,
                umbral_obras=self.umbral_obras_input.text,
                umbral_pct=self.umbral_pct_input.text,
                umbral_anios=self.umbral_anios_input.text,
                idioma=self.idioma, top=self.top_input.text,
                temas=self.temas_input.text, salida=salida,
                informes=informes,
                scopus_key=self.scopus_key_input.text,
                openalex_key=self.openalex_key_input.text,
                s2_key=self.s2_key_input.text,
                cache_citas=bool(self.cache_check.active),
                cache_ruta=self.cache_ruta_input.text,
                reintentos_red=self.reintentos_input.text,
                pausa_autores=self.pausa_input.text,
                llm=self.llm_spinner.text,
                llm_key=self.llm_key_input.text,
                llm_url=self.llm_url_input.text,
                llm_modelo=self.llm_modelo_input.text,
                embeddings=(self.emb_via if self.emb_check.active
                            else "ninguno"),
                emb_proveedor=self.emb_prov_spinner.text,
                emb_url=self.emb_url_input.text,
                emb_key=self.emb_key_input.text,
                emb_modelo=self.emb_modelo_input.text)
            self._ejecutando = True
            self._cancelar = threading.Event()
            self._registro = RegistroSeguro()
            self._carpeta_resultados = salida
            self.boton_run.disabled = True
            self.boton_run.opacity = 0.45
            self.boton_cancel.disabled = False
            self.boton_cancel.opacity = 1
            self.progreso.value = 0
            self.progreso_pie.value = 0
            self.pct_label.text = "0 %"
            self.pct_pie_label.text = "0 %"
            self._autor_actual = (0, 0, "")
            self._contador = (0, 0)
            self._registro_version_pintada = -1
            self._refrescar_pie()
            self.estado_label.text = texto("ejecutando", self.idioma)
            self.registro_label.text = ""
            if hasattr(self, "scroll_log"):
                self.scroll_log.scroll_y = 0
            # Registro de la corrida con hora y flush por línea, en la
            # carpeta de salida (espejo de registro_corrida_gui.log).
            ruta_registro = os.path.join(
                salida, "registro_corrida_gui.log")
            if self._registro.fijar_fichero(ruta_registro):
                self._registro.write(
                    "=== Corrida GUI v" + VERSION_ESPERADA + ": "
                    + ruta_registro + " ===\n")
            if not en_descargas:
                self._registro.write(
                    "⚠️ " + texto("sin_descargas", self.idioma) + "\n")
            backend = self.llm_spinner.text
            if backend not in LLM_SIN_CLAVE and \
                    not self.llm_key_input.text.strip():
                self._registro.write(
                    "⚠️ LLM «" + backend + "» sin API Key: T45/T46 se "
                    "omitirán; la cronología estadística se genera igual. "
                    "/ Without an API key T45/T46 will be skipped.\n")
            # Ficheros de la cola que ya no existen: se avisa y el núcleo
            # aísla el error de esa fuente sin abortar las demás.
            for item in self.cola:
                if item["fuente"] in ("fichero", "bibliografia",
                                      "scholar_html", "scholar_perfil",
                                      "foto") and \
                        not os.path.exists(item["entrada"]):
                    self._registro.write(
                        "⚠️ No existe / Missing: " + item["entrada"] + "\n")
            self._wake_lock(True)
            # Sondeo acotado: repinta por lotes solo si el registro
            # cambió; el hilo principal nunca se satura.
            self._evento_poll = Clock.schedule_interval(
                self._pintar_progreso, 0.5)
            # Ver lo que pasa desde el primer momento (espejo Windows);
            # el pie fijo muestra el progreso desde cualquier pestaña.
            self.panel.switch_to(self._pestanas["tab_log"])
            hilo = threading.Thread(target=self._trabajo,
                                    args=(args, salida, en_descargas),
                                    daemon=True)
            hilo.start()

        def _pintar_progreso(self, *_args):
            # Lote acotado antibloqueo: si el registro no cambió desde
            # el último pintado, no se toca la interfaz.
            version = self._registro.version()
            if version == self._registro_version_pintada:
                return
            self._registro_version_pintada = version
            registro = self._registro.cola()
            self._pintar_registro(registro)
            pct, paso = estimar_progreso(registro)
            self.progreso.value = pct
            self.progreso_pie.value = pct
            self.pct_label.text = f"{pct} %"
            self.pct_pie_label.text = f"{pct} %"
            self._contador = extraer_contador(registro)
            self._autor_actual = extraer_autor_actual(registro)
            self._refrescar_pie()
            if paso:
                self.paso_label.text = paso

        def _trabajo(self, args_script, salida, en_descargas):
            rc = 0
            argv_anterior = sys.argv[:]
            stdin_anterior = sys.stdin
            cwd_anterior = os.getcwd()
            nucleo = None
            init_original = None
            try:
                os.chdir(self.work_dir)
                for var, sub in (("MPLCONFIGDIR", ".mplconfig"),
                                 ("TMPDIR", "tmp"), ("HOME", "")):
                    destino = (os.path.join(self.work_dir, sub) if sub
                               else self.work_dir)
                    os.makedirs(destino, exist_ok=True)
                    os.environ[var] = destino
                sys.argv = [MODULO_NUCLEO + ".py"] + list(args_script)
                # Sin consola interactiva: el núcleo no pide claves ni
                # candidatos por teclado (lo declara y sigue).
                sys.stdin = io.StringIO("")
                self._registro.write(
                    "$ " + MODULO_NUCLEO + ".py "
                    + " ".join(redactar_argumentos(args_script)) + "\n")
                with contextlib.redirect_stdout(self._registro), \
                        contextlib.redirect_stderr(self._registro):
                    import nicho_pipeline_v1_6_4 as nucleo  # contenido v1.6.16
                    version = getattr(nucleo, "VERSION", "?")
                    self._registro.write(
                        f"nucleo/core {MODULO_NUCLEO} v{version} "
                        f"(esperada/expected v{VERSION_ESPERADA})\n")
                    # Cancelación cooperativa: se inyecta la bandera del
                    # lanzador en Pipeline sin tocar el fichero del núcleo;
                    # v1.6.10 la comprueba entre fuentes, trozos y
                    # reintentos (timeout total acotado por petición).
                    try:
                        init_original = nucleo.Pipeline.__init__
                        cancelar = self._cancelar

                        def init_con_cancelar(self_p, cfg, emit=None,
                                              cancel=None,
                                              preguntar_opcion=None):
                            init_original(
                                self_p, cfg, emit=emit,
                                cancel=cancelar if cancel is None else cancel,
                                preguntar_opcion=preguntar_opcion)

                        nucleo.Pipeline.__init__ = init_con_cancelar
                    except Exception:
                        init_original = None
                        self._registro.write(
                            "⚠️ No se pudo inyectar la cancelación "
                            "cooperativa; Cancelar solo dejará constancia. "
                            "/ Cooperative cancel could not be injected.\n")
                    try:
                        resultado = nucleo.main(list(args_script))
                        rc = resultado if isinstance(resultado, int) else 0
                    except SystemExit as exc:
                        if isinstance(exc.code, str) and exc.code:
                            self._registro.write("❌ " + exc.code + "\n")
                        rc = exc.code if isinstance(exc.code, int) else (
                            0 if exc.code is None else 1)
            except Exception:
                traceback.print_exc(file=self._registro)
                rc = rc or 1
            finally:
                if nucleo is not None and init_original is not None:
                    try:
                        nucleo.Pipeline.__init__ = init_original
                    except Exception:
                        pass
                sys.argv = argv_anterior
                sys.stdin = stdin_anterior
                try:
                    os.chdir(cwd_anterior)
                except Exception:
                    pass
                self._wake_lock(False)
                Clock.schedule_once(
                    lambda _dt: self._terminado(rc, salida, en_descargas), 0)

        def _terminado(self, rc, salida, en_descargas):
            if self._evento_poll is not None:
                self._evento_poll.cancel()
                self._evento_poll = None
            self._ejecutando = False
            self.boton_run.disabled = False
            self.boton_run.opacity = 1
            self.boton_cancel.disabled = True
            self.boton_cancel.opacity = 0.45
            cancelado = self._cancelar.is_set()
            destino = salida
            if not en_descargas:
                copiado = self._copiar_a_descargas(salida)
                if copiado:
                    destino = copiado
                    en_descargas = True
            self._carpeta_resultados = destino
            try:
                with open(os.path.join(salida, "log_consola.txt"), "w",
                          encoding="utf-8") as f:
                    f.write(self._registro.completo())
            except Exception:
                pass
            registro = self._registro.completo()
            self._registro_version_pintada = -1
            self._pintar_progreso()
            self._registro.cerrar_fichero()
            if cancelado:
                estado = texto("detenida", self.idioma)
                self.progreso.value = 0
                self.progreso_pie.value = 0
                self.pct_label.text = "0 %"
                self.pct_pie_label.text = "0 %"
            elif rc == 0:
                estado = texto("terminado", self.idioma)
                self.progreso.value = 100
                self.progreso_pie.value = 100
                self.pct_label.text = "100 %"
                self.pct_pie_label.text = "100 %"
            else:
                estado = texto("error_fatal", self.idioma)
                self.progreso.value = 0
                self.progreso_pie.value = 0
                self.pct_label.text = "0 %"
                self.pct_pie_label.text = "0 %"
            estado += f" (rc={rc})"
            if rc != 0:
                detalle = ultimo_error(registro)
                if detalle:
                    estado += ("\n" + texto("error_real", self.idioma)
                               + " " + detalle)
                estado += "\n" + texto("ver_registro", self.idioma)
            estado += ("\n" + texto("resultados_carpeta", self.idioma)
                       + "\n" + destino)
            if not en_descargas:
                estado += "\n" + texto("sin_descargas", self.idioma)
            self.estado_label.text = estado
            self._refrescar_resultados()
            self.panel.switch_to(self._pestanas["tab_res"])

        def _copiar_a_descargas(self, salida):
            base = _carpeta_descargas()
            if not base:
                return None
            destino = os.path.join(base, os.path.basename(salida))
            if os.path.abspath(destino) == os.path.abspath(salida):
                return destino
            try:
                if os.path.exists(destino):
                    destino += "_" + datetime.now().strftime("%H%M%S")
                shutil.copytree(salida, destino)
                return destino
            except Exception:
                return None


if __name__ == "__main__":
    if "--selftest-lanzador" in sys.argv[1:]:
        raise SystemExit(selftest_lanzador())
    if not KIVY_OK:
        raise SystemExit("Kivy no está instalado / Kivy is not installed")
    NichoApp().run()
