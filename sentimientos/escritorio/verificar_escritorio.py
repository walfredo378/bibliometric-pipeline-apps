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
(Se ejecuta desde sentimientos/; los workflows viven en la raíz del
repo, .github/workflows/, y por eso no se exigen aquí.)
"""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FICHEROS = [
    "sentimientos.py",
    os.path.join("escritorio", "lanzador_escritorio.py"),
    os.path.join("escritorio", "Sentimientos.spec"),
    os.path.join("escritorio", "requirements-escritorio.txt"),
]

# Módulo importable -> paquete fijado en requirements-escritorio.txt
# Importable module -> pinned package in requirements-escritorio.txt
MODULOS = {
    "PyInstaller": "PyInstaller", "numpy": "numpy", "pandas": "pandas",
    "scipy": "scipy", "sklearn": "scikit-learn",
    "matplotlib": "matplotlib", "openpyxl": "openpyxl",
    "docx": "python-docx", "lxml": "lxml", "PIL": "Pillow",
    "wordcloud": "wordcloud", "vaderSentiment": "vaderSentiment",
    "yaml": "PyYAML", "odf": "odfpy", "xlrd": "xlrd",
    "tkinter": "tkinter (GUI / GUI)",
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
    # El script empaquetado debe ser la v4.0 exacta.
    # The packaged script must be the exact v4.0.
    try:
        with open(os.path.join(RAIZ, "sentimientos.py"), encoding="utf-8",
                  errors="replace") as f:
            if 'APP_VERSION = "4.0"' not in f.read():
                errores.append('sentimientos.py no declara APP_VERSION = "4.0"')
    except OSError as exc:
        errores.append(f"sentimientos.py ilegible / unreadable: {exc}")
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
