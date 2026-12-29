# ============================================================
# buildozer.spec — APK Android del detector de nichos v1.6.16
# Buildozer spec — Android APK for the niche detector v1.6.16
#
# Cadena YA PROBADA en pipeline/sentimientos (2026-12-22/24): p4a
# fijado por commit anterior al salto a Python 3.14 (Python 3.11.13 +
# numpy/pandas 2.3.0 + Kivy 2.3.1 + matplotlib 3.10.7), recetas
# locales en ./recipes y --no-isolation. No subir p4a a master.
# Chain ALREADY PROVEN in pipeline/sentimientos: p4a pinned by commit
# before the Python 3.14 jump. Do not move p4a to master.
# ============================================================

[app]
title = Nicho
package.name = nicho
package.domain = org.nicho

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,txt,md
source.exclude_dirs = bin,.buildozer,.github,.git,__pycache__,venv,tests,recipes,src,escritorio,build,dist
# Núcleo dentro de la APK: nicho_pipeline_v1_6_4.py con contenido
# v1.6.16 (VERSION 1.6.16), nombre interno que verifica el workflow
# compilar_nicho_apk.yml (no editable, 403). NO excluirlo: si se
# excluye, la APK compila pero la verificación del workflow falla
# (eso pasó en v1.6.14). La copia de escritorio
# nicho_pipeline_v1_6_16.py (mismo contenido byte a byte) y los
# núcleos antiguos sí se excluyen para no duplicar el núcleo.
# Core inside the APK: nicho_pipeline_v1_6_4.py with v1.6.16
# content, the internal name the workflow verifies. Do NOT exclude
# it; the desktop copy and old cores are excluded instead.
source.exclude_patterns = LEEME.md,PARIDAD_FUNCIONAL.md,constraints-build.txt,verificar_repo_apk.py,nicho_pipeline_v1_6_5.py,nicho_pipeline_v1_6_6.py,nicho_pipeline_v1_6_7.py,nicho_pipeline_v1_6_8.py,nicho_pipeline_v1_6_9.py,nicho_pipeline_v1_6_10.py,nicho_pipeline_v1_6_11.py,nicho_pipeline_v1_6_12.py,nicho_pipeline_v1_6_13.py,nicho_pipeline_v1_6_14.py,nicho_pipeline_v1_6_15.py,nicho_pipeline_v1_6_16.py

# Versión de la APK (el script incluido es nicho_pipeline v1.6.16
# con parche de compatibilidad Python 3.11 en una línea, dentro de
# la APK con el nombre nicho_pipeline_v1_6_4.py; original
# SHA-256 0ae6b28f…e82, copia empaquetada 237c8e4b…ac4c6,
# verificada por hash en el preflight).
version = 1.6.16
android.numeric_version = 1616

# Dependencias: conjunto probado del pipeline reducido a lo que
# nicho_pipeline v1.6.16 importa, más beautifulsoup4/soupsieve
# (Python puro). numpy/pandas llevan v (==v2.3.0): etiqueta git p4a.
# Sin scikit-learn/scipy en Android (sin receta en este p4a): TF-IDF/
# NMF/PCA de sklearn degradan al TF-IDF puro del script, declarado en
# el registro/informe y en PARIDAD_FUNCIONAL.md. Sin
# sentence-transformers: embeddings por Ollama/API o TF-IDF.
# No scikit-learn/scipy on Android (no recipe in this p4a): sklearn
# TF-IDF/NMF/PCA fall back to the script's pure TF-IDF, declared.
requirements = python3,kivy==2.3.1,numpy==v2.3.0,pandas==v2.3.0,matplotlib==3.10.7,contourpy==1.3.2,pillow==11.3.0,lxml==5.3.0,openpyxl==3.1.5,et-xmlfile==2.0.0,python-docx==1.1.2,typing_extensions==4.14.1,certifi==2025.8.3,requests==2.32.5,urllib3==2.5.0,idna==3.10,chardet==5.2.0,beautifulsoup4==4.12.3,soupsieve==2.6,cycler==0.12.1,fonttools==4.59.1,packaging==25.0,pyparsing==3.2.3,python-dateutil==2.9.0.post0,pytz==2025.2,reportlab==4.2.5

orientation = portrait
fullscreen = 0

# INTERNET: búsqueda por nombre (OpenAlex/ORCID/Semantic Scholar/
# Crossref/Europe PMC/Scholar) y LLM/embeddings por API.
# WAKE_LOCK: análisis largos. Almacenamiento: leer ficheros de
# Descargas y copiar resultados a Descargas/Nicho_<fecha>.
android.permissions = INTERNET,WAKE_LOCK,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,MANAGE_EXTERNAL_STORAGE

android.api = 34
android.minapi = 24
android.ndk = 28c
android.archs = arm64-v8a
android.accept_sdk_license = True
android.allow_backup = True

# python-for-android fijado por commit (no master, no v2026.05.09).
p4a.branch = master
p4a.commit = 3762c88c56e3443efb8eba2a02a2604b680240fd
p4a.local_recipes = ./recipes
p4a.bootstrap = sdl2

log_level = 2

# ------------------------------------------------------------
# Perfil de respaldo sin Word/PDF/gráficas/lxml. Conserva el núcleo
# numpy+pandas+Excel+red (búsqueda por nombre y tablas CSV/Excel;
# Word/PDF/gráficas se omiten y el script lo declara).
# Fallback profile without Word/PDF/charts/lxml.
#   buildozer -p basica -v android debug
# ------------------------------------------------------------
[app@basica]
title = Nicho (basica)
requirements = python3,kivy==2.3.1,numpy==v2.3.0,pandas==v2.3.0,pillow==11.3.0,openpyxl==3.1.5,et-xmlfile==2.0.0,typing_extensions==4.14.1,certifi==2025.8.3,requests==2.32.5,urllib3==2.5.0,idna==3.10,chardet==5.2.0,beautifulsoup4==4.12.3,soupsieve==2.6,python-dateutil==2.9.0.post0,pytz==2025.2

[buildozer]
log_level = 2
warn_on_root = 0
