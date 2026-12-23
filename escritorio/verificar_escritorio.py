# -*- coding: utf-8 -*-
"""
Comprobación previa (preflight) de los ejecutables Windows/Linux.
Preflight check for the Windows/Linux executables.

Falla en segundos, antes de instalar/compilar nada, si falta un fichero
del proyecto o si el Python no es 3.11. Con --deps exige además que
todas las dependencias fijadas estén importables (tras pip install).
Fails in seconds, before installing/building anything, if a project
file is missing or Python is not 3.11. With --deps it also requires
every pinned dependency to be importable (after pip install).

Uso / Usage:  python escritorio/verificar_escritorio.py [--deps]
"""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FICHEROS = [
    "pipeline.py",
    os.path.join("escritorio", "lanzador_escritorio.py"),
    os.path.join("escritorio", "BiblioPipeline.spec"),
    os.path.join("escritorio", "requirements-escritorio.txt"),
    os.path.join(".github", "workflows", "compilar_windows.yml"),
    os.path.join(".github", "workflows", "compilar_linux.yml"),
]

# Módulo importable -> paquete fijado en requirements-escritorio.txt
# Importable module -> pinned package in requirements-escritorio.txt
MODULOS = {
    "PyInstaller": "PyInstaller", "numpy": "numpy", "pandas": "pandas",
    "scipy": "scipy", "sklearn": "scikit-learn",
    "matplotlib": "matplotlib", "openpyxl": "openpyxl",
    "docx": "python-docx", "lxml": "lxml", "PIL": "Pillow",
    "fitz": "PyMuPDF", "pypdf": "pypdf", "reportlab": "reportlab",
    "wordcloud": "wordcloud", "plotly": "plotly",
    "networkx": "networkx", "certifi": "certifi",
    "thefuzz": "thefuzz", "Levenshtein": "python-Levenshtein",
    "hdbscan": "hdbscan", "umap": "umap-learn",
    "tkinter": "tkinter (GUI del pipeline / pipeline GUI)",
}


def main():
    errores = []
    if sys.version_info[:2] != (3, 11):
        errores.append(
            f"Python {sys.version_info.major}.{sys.version_info.minor} "
            "!= 3.11 fijado / pinned")
    for rel in FICHEROS:
        if not os.path.isfile(os.path.join(RAIZ, rel)):
            errores.append(f"falta / missing: {rel}")
    # El pipeline empaquetado debe ser la v3.39.6 exacta de la raíz.
    # The packaged pipeline must be the exact v3.39.6 at the root.
    try:
        with open(os.path.join(RAIZ, "pipeline.py"), encoding="utf-8",
                  errors="replace") as f:
            if 'VERSION = "3.39.6"' not in f.read():
                errores.append("pipeline.py no declara VERSION 3.39.6 / "
                               "pipeline.py does not declare VERSION 3.39.6")
    except OSError as exc:
        errores.append(f"pipeline.py ilegible / unreadable: {exc}")
    # Embeddings v3.39.6 visibles en CLI/GUI sin dependencias nuevas.
    try:
        with open(os.path.join(RAIZ, "pipeline.py"), encoding="utf-8",
                  errors="replace") as f:
            pipe = f.read()
        for marca in ("--embeddings-proveedor", "--definiciones",
                      "--listar-proveedores-embeddings", "EMB_PROVEEDORES"):
            if marca not in pipe:
                errores.append(f"pipeline.py sin {marca} / missing {marca}")
    except OSError:
        pass
    if "--deps" in sys.argv[1:]:
        for modulo, paquete in MODULOS.items():
            try:
                __import__(modulo)
            except Exception as exc:
                errores.append(f"no importable / not importable: "
                               f"{modulo} ({paquete}): {exc}")
    if errores:
        for e in errores:
            print(f"ERROR: {e}")
        print(f"Preflight escritorio: {len(errores)} error(es) / error(s)")
        return 1
    print("Preflight escritorio: OK "
          f"(Python 3.11, {len(FICHEROS)} ficheros"
          + (f", {len(MODULOS)} módulos" if "--deps" in sys.argv[1:] else "")
          + ")")
    return 0


if __name__ == "__main__":
    sys.exit(main())
