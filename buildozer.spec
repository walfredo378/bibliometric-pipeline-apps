# ============================================================
# buildozer.spec — APK Android del pipeline bibliométrico
# Buildozer spec — Android APK for the bibliometric pipeline
#
# CORRECCIÓN PRINCIPAL / MAIN FIX
# No usar p4a v2026.05.09/master para este conjunto: esa línea compila
# Python 3.14.2 con las recetas numpy/pandas 2.3.0, y pandas muere en
# ccalendar.pyx.c con PyDataType_* / _PyUFuncObject_GET_ITEM_DATA sin declarar.
# Se fija el último commit de p4a anterior al salto a Python 3.14:
# Python 3.11.13 + numpy/pandas 2.3.0 + Kivy 2.3.1 + matplotlib 3.10.7.
# Las recetas locales de ./recipes fijan además Cython/numpy/herramientas
# de compilación y usan --no-isolation.
# ============================================================

[app]
title = Biblio Pipeline
package.name = bibliopipeline
package.domain = org.biblio

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,txt,md
source.exclude_dirs = bin,.buildozer,.github,.git,__pycache__,venv,tests,recipes,src,ios,build,dist
source.exclude_patterns = LEEME.md,INFORME*.md,constraints-build.txt,pyproject.toml,verificar_repo_apk.py,verificar_ios.py

# Versión de la APK 1.3.0 (el pipeline incluido es la v3.39.6).
version = 1.3.0

# Todas las dependencias Python puras van fijadas. Las nativas las fijan
# las recetas locales/upstream del commit de p4a indicado abajo.
# Ojo: numpy/pandas llevan v (==v2.3.0) porque p4a usa ese valor como
# etiqueta git; sin la v, git checkout 2.3.0 falla con pathspec.
# scikit-learn no tiene receta Android en este p4a: clustering/KMeans/MDS
# se omiten y el pipeline lo declara; el resto del análisis sí se ejecuta.
requirements = python3,kivy==2.3.1,numpy==v2.3.0,pandas==v2.3.0,matplotlib==3.10.7,contourpy==1.3.2,pillow==11.3.0,lxml==5.3.0,openpyxl==3.1.5,et-xmlfile==2.0.0,python-docx==1.1.2,typing_extensions==4.14.1,networkx==3.5,pypdf==5.9.0,certifi==2025.8.3,requests==2.32.5,urllib3==2.5.0,idna==3.10,chardet==5.2.0,filetype==1.2.0,cycler==0.12.1,fonttools==4.59.1,packaging==25.0,pyparsing==3.2.3,python-dateutil==2.9.0.post0,pytz==2025.2,reportlab==4.2.5,plotly==5.24.1,tenacity==9.0.0,narwhals==1.48.1,thefuzz==0.22.1

orientation = portrait
fullscreen = 0

# INTERNET: APIs y PDF OA. WAKE_LOCK: análisis largos.
# Almacenamiento: leer CSV de Descargas y copiar resultados a Descargas.
android.permissions = INTERNET,WAKE_LOCK,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,MANAGE_EXTERNAL_STORAGE

# API objetivo/minima y NDK coherentes con el commit fijado de p4a.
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
# Perfil de respaldo sin gráficas/Word/redes. Conserva el núcleo
# numpy+pandas+Excel+PDF (pypdf). Compilar con:
#   buildozer -p basica -v android debug
# ------------------------------------------------------------
[app@basica]
title = Biblio Pipeline (basica)
requirements = python3,kivy==2.3.1,numpy==v2.3.0,pandas==v2.3.0,openpyxl==3.1.5,et-xmlfile==2.0.0,pypdf==5.9.0,certifi==2025.8.3,requests==2.32.5,urllib3==2.5.0,idna==3.10,chardet==5.2.0,filetype==1.2.0,python-dateutil==2.9.0.post0,pytz==2025.2

[buildozer]
log_level = 2
warn_on_root = 0
