# -*- mode: python ; coding: utf-8 -*-
"""
Spec de PyInstaller: ejecutable autónomo onefile del pipeline v3.39.6.
PyInstaller spec: standalone onefile executable of pipeline v3.39.6.

Se ejecuta desde la raíz del repositorio:
Run from the repository root:
    pyinstaller --noconfirm --clean escritorio/BiblioPipeline.spec

Produce dist/BiblioPipeline.exe (Windows) o dist/BiblioPipeline (Linux),
sin necesidad de Python ni dependencias en el equipo destino.
Produces dist/BiblioPipeline.exe (Windows) or dist/BiblioPipeline
(Linux), with no Python or dependencies needed on the target machine.

console=True a propósito: el mismo ejecutable sirve de GUI (sin
argumentos, abre la ventana tkinter del pipeline) y de CLI completa
(--help, --selftest, análisis por argumentos). En Windows se verá una
consola detrás de la GUI; es el precio de un solo fichero para ambos
usos y permite ver los mensajes ES/EN y errores de arranque.
console=True on purpose: the same executable is both the GUI (no
arguments, opens the pipeline tkinter window) and the full CLI
(--help, --selftest, argument-driven analysis). On Windows a console
shows behind the GUI; that is the price of one file for both uses and
it exposes ES/EN messages and startup errors.
"""
import os

from PyInstaller.utils.hooks import (collect_all, collect_data_files,
                                     copy_metadata)

RAIZ = os.path.abspath(os.path.join(SPECPATH, ".."))

datas = []
binaries = []
hiddenimports = [
    # Módulo principal, importado por el lanzador / main module
    "pipeline",
    # GUI tkinter del pipeline / pipeline tkinter GUI
    "tkinter", "tkinter.ttk", "tkinter.filedialog", "tkinter.messagebox",
    "tkinter.simpledialog", "tkinter.font",
    # Importados dinámicamente o en ramas opcionales del pipeline
    # Imported dynamically or in optional branches of the pipeline
    "fitz", "pymupdf", "pypdf",
    "docx", "openpyxl", "networkx", "certifi",
    "thefuzz", "Levenshtein", "hdbscan", "umap",
    "sklearn.cluster", "sklearn.decomposition", "sklearn.ensemble",
    "sklearn.feature_extraction.text", "sklearn.manifold",
    "sklearn.metrics", "sklearn.metrics.pairwise", "sklearn.mixture",
    "sklearn.neighbors", "sklearn.preprocessing",
    "scipy.cluster.hierarchy", "scipy.sparse",
    "matplotlib.backends.backend_agg",
    "plotly.graph_objects", "wordcloud",
    "reportlab.platypus", "reportlab.pdfbase.ttfonts",
    "PIL.Image", "lxml.etree",
    # pkg_resources/jaraco en Linux (fallo real corrida 51047719279)
    "backports", "backports.tarfile", "jaraco.context", "jaraco.text",
]

# Datos y binarios que PyInstaller no detecta solo: fuentes de
# matplotlib/reportlab/wordcloud, plantillas de plotly, datos de
# sklearn, DLL de PyMuPDF, certificados de certifi, default.docx.
# Data/binaries PyInstaller cannot detect alone: matplotlib/reportlab/
# wordcloud fonts, plotly templates, sklearn data, PyMuPDF DLLs,
# certifi certificates, default.docx.
for paquete in ("matplotlib", "plotly", "wordcloud", "sklearn",
                "reportlab", "docx", "certifi", "fitz", "pymupdf",
                "hdbscan", "umap"):
    try:
        d, b, h = collect_all(paquete)
        datas += d
        binaries += b
        hiddenimports += h
    except Exception as exc:  # el preflight ya exigió el paquete
        raise SystemExit(f"collect_all({paquete}) falló / failed: {exc}")

datas += collect_data_files("openpyxl")

# umap/hdbscan consultan importlib.metadata al importarse: sin los
# .dist-info, el ejecutable falla con «No package metadata was found»
# (comprobado en la construcción local Linux).
# umap/hdbscan query importlib.metadata on import: without the
# .dist-info, the executable fails with "No package metadata was
# found" (verified in the local Linux build).
for paquete in ("umap-learn", "pynndescent", "hdbscan", "scikit-learn",
                "numba", "llvmlite", "tqdm"):
    datas += copy_metadata(paquete)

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
        # Opcionales muy pesados no incluidos: sin sentence-transformers
        # local, pero los embeddings densos v3.39.6 van por Ollama/API
        # (urllib, sin dependencias nuevas); si no hay vía, TF-IDF+LSA
        # declarado. / No local sentence-transformers, but dense
        # embeddings v3.39.6 run via Ollama/API (urllib, no new deps);
        # with no route, stated TF-IDF+LSA fallback.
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
    name="BiblioPipeline",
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
