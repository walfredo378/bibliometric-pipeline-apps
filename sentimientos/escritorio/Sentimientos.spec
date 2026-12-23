# -*- mode: python ; coding: utf-8 -*-
"""
Spec de PyInstaller: ejecutable autónomo onefile de Sentimientos v4.0.
PyInstaller spec: standalone onefile executable of Sentimientos v4.0.

Se ejecuta desde la carpeta sentimientos/ del repositorio:
Run from the repository's sentimientos/ folder:
    pyinstaller --noconfirm --clean escritorio/Sentimientos.spec

Produce dist/Sentimientos.exe (Windows) o dist/Sentimientos (Linux),
sin necesidad de Python ni dependencias en el equipo destino.
Produces dist/Sentimientos.exe (Windows) or dist/Sentimientos (Linux),
with no Python or dependencies needed on the target machine.

console=True a propósito: el mismo ejecutable sirve de GUI (sin
argumentos, abre la ventana tkinter) y de CLI completa (--help,
--selftest, --headless). En Windows se verá una consola detrás de la
GUI; es el precio de un solo fichero para ambos usos y permite ver los
mensajes y errores de arranque.
console=True on purpose: the same executable is both the GUI (no
arguments) and the full CLI (--help, --selftest, --headless).
"""
import os

from PyInstaller.utils.hooks import collect_all, collect_data_files

RAIZ = os.path.abspath(os.path.join(SPECPATH, ".."))

datas = []
binaries = []
hiddenimports = [
    # Módulo principal, importado por el lanzador / main module
    "sentimientos",
    # GUI tkinter / tkinter GUI
    "tkinter", "tkinter.ttk", "tkinter.filedialog", "tkinter.messagebox",
    "tkinter.scrolledtext",
    # Importados dinámicamente o en ramas opcionales de sentimientos.py
    # Imported dynamically or in optional branches of sentimientos.py
    "docx", "openpyxl", "yaml", "odf", "xlrd",
    "vaderSentiment", "vaderSentiment.vaderSentiment",
    "scipy.stats",
    "sklearn.cluster", "sklearn.decomposition", "sklearn.ensemble",
    "sklearn.feature_extraction.text", "sklearn.linear_model",
    "sklearn.metrics", "sklearn.model_selection", "sklearn.naive_bayes",
    "sklearn.neural_network", "sklearn.pipeline", "sklearn.preprocessing",
    "sklearn.svm",
    "matplotlib.backends.backend_agg",
    "matplotlib.backends.backend_tkagg",
    "wordcloud", "PIL.Image", "lxml.etree",
    # pkg_resources/jaraco en Linux (fallo real en la cadena del pipeline)
    "backports", "backports.tarfile", "jaraco.context", "jaraco.text",
]

# Datos y binarios que PyInstaller no detecta solo: fuentes de
# matplotlib/wordcloud, datos de sklearn, léxico de VADER
# (vader_lexicon.txt), default.docx de python-docx.
# Data/binaries PyInstaller cannot detect alone: matplotlib/wordcloud
# fonts, sklearn data, the VADER lexicon, python-docx default.docx.
for paquete in ("matplotlib", "wordcloud", "sklearn", "docx",
                "vaderSentiment"):
    try:
        d, b, h = collect_all(paquete)
        datas += d
        binaries += b
        hiddenimports += h
    except Exception as exc:  # el preflight ya exigió el paquete
        raise SystemExit(f"collect_all({paquete}) falló / failed: {exc}")

datas += collect_data_files("openpyxl")

a = Analysis(
    [os.path.join(RAIZ, "escritorio", "lanzador_escritorio.py")],
    pathex=[RAIZ],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        # Opcionales muy pesados no incluidos: degradación declarada
        # (léxico híbrido + VADER, sin transformers).
        # Very heavy optionals not included: declared fallback.
        "torch", "transformers", "sentence_transformers",
        # Lanzadores móviles, no de escritorio / mobile launchers
        "kivy", "toga", "briefcase",
        "IPython", "jupyter", "notebook", "pytest",
    ],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="Sentimientos",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,  # UPX rompe DLL de scipy/sklearn y dispara antivirus
                # UPX breaks scipy/sklearn DLLs and trips antivirus
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,  # x86_64 del runner / runner x86_64
    codesign_identity=None,
    entitlements_file=None,
)
