# -*- mode: python ; coding: utf-8 -*-
"""
Spec de PyInstaller: ejecutable autónomo onefile del detector de
nichos v1.6.10. / PyInstaller spec: standalone onefile executable.

Se ejecuta desde la carpeta nicho/ del repositorio:
Run from the repository's nicho/ folder:
    pyinstaller --noconfirm --clean escritorio/Nicho.spec

Produce dist/Nicho.exe (Windows) o dist/Nicho (Linux), sin necesidad
de Python ni dependencias en el equipo destino.
Produces dist/Nicho.exe (Windows) or dist/Nicho (Linux), with no
Python or dependencies needed on the target machine.

console=True a propósito: el mismo ejecutable sirve de GUI (sin
argumentos) y de CLI completa (--nombre, --selftest, --help).
console=True on purpose: the same executable is both the GUI and CLI.
"""
import os

from PyInstaller.utils.hooks import collect_all, collect_data_files

RAIZ = os.path.abspath(os.path.join(SPECPATH, ".."))

datas = []
binaries = []
hiddenimports = [
    "nicho_pipeline_v1_6_10",
    "tkinter", "tkinter.ttk", "tkinter.filedialog", "tkinter.messagebox",
    "tkinter.scrolledtext", "tkinter.simpledialog",
    "docx", "openpyxl", "reportlab", "requests", "bs4", "soupsieve",
    "scipy.stats",
    "sklearn.feature_extraction.text", "sklearn.decomposition",
    "matplotlib.backends.backend_agg",
    "matplotlib.backends.backend_tkagg",
    "PIL.Image", "lxml.etree", "lxml.html",
    "backports", "backports.tarfile", "jaraco.context", "jaraco.text",
]

# Datos/binarios que PyInstaller no detecta solo: fuentes de
# matplotlib, datos de sklearn, default.docx de python-docx, fuentes
# de reportlab, certificados de requests.
# Data/binaries PyInstaller cannot detect alone.
for paquete in ("matplotlib", "sklearn", "docx", "reportlab",
                "requests", "certifi"):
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
        # Embeddings locales pesados no incluidos: degradación
        # declarada (Ollama/API/TF-IDF). / Heavy local embeddings not
        # included: declared fallback.
        "torch", "transformers", "sentence_transformers",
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
    name="Nicho",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,  # UPX rompe DLL de scipy/sklearn y dispara antivirus
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,  # x86_64 del runner / runner x86_64
    codesign_identity=None,
    entitlements_file=None,
)
