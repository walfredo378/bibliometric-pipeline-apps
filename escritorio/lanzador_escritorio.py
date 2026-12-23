# -*- coding: utf-8 -*-
"""
Lanzador de escritorio (Windows/Linux) del pipeline bibliométrico v3.39.6.
Desktop launcher (Windows/Linux) for the bibliometric pipeline v3.39.6.

Se empaqueta con PyInstaller en un único ejecutable autónomo: el equipo
destino no necesita Python ni ninguna dependencia instalada.
Packaged with PyInstaller as a single standalone executable: the target
machine needs neither Python nor any dependency installed.

Uso / Usage:
  BiblioPipeline            abre la GUI tkinter del propio pipeline
                            opens the pipeline's own tkinter GUI
  BiblioPipeline --help     ayuda CLI del pipeline / pipeline CLI help
  BiblioPipeline <args...>  pasa los argumentos tal cual al pipeline
                            forwards the arguments verbatim to the pipeline
  BiblioPipeline --selftest autoprueba del pipeline / pipeline self-test

Embeddings v3.39.6 sin dependencias nuevas (urllib): la GUI tkinter del
pipeline trae la ventana completa de proveedores por país con clave
enmascarada, y la CLI acepta --embeddings-proveedor/-modelo/-pais,
--definicion/--definiciones y --listar-proveedores-embeddings. La clave
va por EMBEDDINGS_API_KEY o el campo enmascarado, nunca se guarda.
Embeddings v3.39.6 with no new dependencies (urllib): the pipeline
tkinter GUI carries the full country provider window with masked key,
and the CLI accepts --embeddings-proveedor/-modelo/-pais,
--definicion/--definiciones and --listar-proveedores-embeddings.

No se modifica el código del pipeline: se importa pipeline.py de la raíz
del repositorio (en el ejecutable va compilado dentro).
The pipeline code is not modified: pipeline.py from the repository root
is imported (compiled into the executable).
"""
import multiprocessing
import os
import sys


def _preparar_salida():
    """Consola UTF-8 en Windows/Linux para los mensajes ES/EN con tildes.
    UTF-8 console on Windows/Linux for the ES/EN messages with accents."""
    for flujo in (sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


def _ruta_pipeline():
    """Añade al sys.path la carpeta que contiene pipeline.py.
    En el ejecutable PyInstaller el módulo ya va dentro (pathex en el
    .spec); en desarrollo, pipeline.py está en la raíz del repo, un nivel
    por encima de escritorio/.
    Adds the folder containing pipeline.py to sys.path. In the PyInstaller
    executable the module is already bundled (pathex in the .spec); in
    development, pipeline.py sits at the repo root, one level above
    escritorio/."""
    if getattr(sys, "frozen", False):
        return
    aqui = os.path.dirname(os.path.abspath(__file__))
    raiz = os.path.dirname(aqui)
    for candidata in (raiz, aqui, os.getcwd()):
        if os.path.isfile(os.path.join(candidata, "pipeline.py")):
            if candidata not in sys.path:
                sys.path.insert(0, candidata)
            return


# Todo lo que pipeline.py importa, obligatorio u opcional, salvo
# sentence-transformers/transformers/torch (ver informe de paridad).
# Everything pipeline.py imports, required or optional, except
# sentence-transformers/transformers/torch (see parity report).
MODULOS = [
    "numpy", "pandas", "matplotlib", "matplotlib.pyplot", "sklearn",
    "scipy", "docx", "openpyxl", "networkx", "wordcloud", "plotly",
    "reportlab", "fitz", "pymupdf", "pypdf", "PIL", "lxml", "certifi",
    "thefuzz", "Levenshtein", "hdbscan", "umap", "tkinter",
]


def comprobar_dependencias():
    """Importa cada dependencia dentro del ejecutable; 0 si están todas.
    Imports every dependency inside the executable; 0 if all present."""
    import importlib

    faltan = []
    for nombre in MODULOS:
        try:
            modulo = importlib.import_module(nombre)
            print(f"  OK {nombre} {getattr(modulo, '__version__', '')}")
        except Exception as exc:
            faltan.append(nombre)
            print(f"  FALTA/MISSING {nombre}: {exc}")
    if faltan:
        print(f"Dependencias incompletas / incomplete: {', '.join(faltan)}")
        return 1
    print(f"Dependencias completas / all dependencies present "
          f"({len(MODULOS)}/{len(MODULOS)})")
    return 0


def main(argv=None):
    # Imprescindible en ejecutables congelados que usan multiprocessing
    # (sklearn/joblib): sin esto, Windows relanzaría la GUI en bucle.
    # Required in frozen executables using multiprocessing (sklearn/
    # joblib): without it, Windows would relaunch the GUI in a loop.
    multiprocessing.freeze_support()
    _preparar_salida()
    args = list(sys.argv[1:] if argv is None else argv)
    if args == ["--comprobar-dependencias"] or args == ["--check-dependencies"]:
        return comprobar_dependencias()
    _ruta_pipeline()
    import pipeline  # pipeline.py v3.39.6, sin modificar / unmodified
    # Sin argumentos, pipeline.main() abre su GUI tkinter (ES/EN/bilingüe
    # con selector en vivo); con argumentos actúa como CLI completa.
    # With no arguments, pipeline.main() opens its tkinter GUI (ES/EN/
    # bilingual with live selector); with arguments it is the full CLI.
    return pipeline.main(args)


if __name__ == "__main__":
    sys.exit(main())
