# ============================================================
# buildozer.spec — APK Android de Sentimientos v4.0
# Buildozer spec — Android APK for Sentimientos v4.0
#
# Cadena YA PROBADA en el pipeline (2026-12-22/23): p4a fijado por
# commit anterior al salto a Python 3.14 (Python 3.11.13 +
# numpy/pandas 2.3.0 + Kivy 2.3.1 + matplotlib 3.10.7), recetas
# locales en ./recipes con Cython/herramientas fijadas y
# --no-isolation. No subir p4a a master/v2026.05.09: pandas muere
# compilando con Python 3.14.
# Chain ALREADY PROVEN in the pipeline (2026-12-22/23): p4a pinned
# by commit before the Python 3.14 jump. Do not move p4a to master.
# ============================================================

[app]
title = Sentimientos
package.name = sentimientos
package.domain = org.sentimientos

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,txt,md
source.exclude_dirs = bin,.buildozer,.github,.git,__pycache__,venv,tests,recipes,src,escritorio,build,dist
source.exclude_patterns = LEEME.md,LEEME_subida.md,PARIDAD_FUNCIONAL.md,constraints-build.txt,pyproject.toml,verificar_repo_apk.py,verificar_ios.py,LICENSE.txt

# Versión de la APK (el script incluido es Sentimientos v4.0).
# 1.0.1: selector navegable + interfaz como Windows. 1.0.2: una fuente ilegible no tumba las demás, HTML sin lxml, error real visible.
# 1.0.2 (recompilada): vader_lexicon.txt + emoji_utf8_lexicon.txt van en el código fuente (p4a no empaqueta los datos de vaderSentiment).
version = 1.0.2
android.numeric_version = 102

# Todas las dependencias Python puras van fijadas. Las nativas las fijan
# las recetas locales/upstream del commit de p4a indicado abajo.
# Ojo: numpy/pandas llevan v (==v2.3.0) porque p4a usa ese valor como
# etiqueta git; sin la v, git checkout 2.3.0 falla con pathspec.
# Sin scikit-learn/scipy/wordcloud/PyYAML en Android (sin receta en este
# p4a): ML, pruebas estadísticas, nubes (→barras) y config YAML se omiten
# y sentimientos.py lo declara. vaderSentiment/odfpy/xlrd son Python puro.
# No scikit-learn/scipy/wordcloud/PyYAML on Android (no recipe in this
# p4a): ML, statistical tests, clouds (→bars) and YAML config are
# skipped and sentimientos.py states it. vaderSentiment/odfpy/xlrd are
# pure Python.
requirements = python3,kivy==2.3.1,numpy==v2.3.0,pandas==v2.3.0,matplotlib==3.10.7,contourpy==1.3.2,pillow==11.3.0,lxml==5.3.0,openpyxl==3.1.5,et-xmlfile==2.0.0,python-docx==1.1.2,typing_extensions==4.14.1,vaderSentiment==3.3.2,odfpy==1.4.1,xlrd==2.0.1,cycler==0.12.1,fonttools==4.59.1,packaging==25.0,pyparsing==3.2.3,python-dateutil==2.9.0.post0,pytz==2025.2

orientation = portrait
fullscreen = 0

# Sin INTERNET: el análisis es local y no se piden credenciales.
# WAKE_LOCK: análisis largos. Almacenamiento: leer archivos de
# Descargas y copiar resultados a Descargas/Sentimientos_<fecha>.
# No INTERNET: analysis is local, no credentials are requested.
android.permissions = WAKE_LOCK,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,MANAGE_EXTERNAL_STORAGE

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
# Perfil de respaldo sin Word/lxml/VADER/ODS/XLS. Conserva el núcleo
# numpy+pandas+matplotlib (sentimientos.py importa matplotlib
# siempre) + Excel. Word/HTML de entrada se omiten con error
# declarado en el registro. Compilar con:
#   buildozer -p basica -v android debug
# Fallback profile without Word/lxml/VADER/ODS/XLS. Keeps the
# numpy+pandas+matplotlib core + Excel.
# ------------------------------------------------------------
[app@basica]
title = Sentimientos (basica)
requirements = python3,kivy==2.3.1,numpy==v2.3.0,pandas==v2.3.0,matplotlib==3.10.7,contourpy==1.3.2,pillow==11.3.0,openpyxl==3.1.5,et-xmlfile==2.0.0,typing_extensions==4.14.1,cycler==0.12.1,fonttools==4.59.1,packaging==25.0,pyparsing==3.2.3,python-dateutil==2.9.0.post0,pytz==2025.2

[buildozer]
log_level = 2
warn_on_root = 0
