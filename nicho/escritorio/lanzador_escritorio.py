# -*- coding: utf-8 -*-
"""
Lanzador de escritorio (Windows/Linux) del detector de nichos v1.6.16.
Desktop launcher (Windows/Linux) for the niche detector v1.6.16.

Se empaqueta con PyInstaller en un único ejecutable autónomo: el equipo
destino no necesita Python ni ninguna dependencia instalada.
Packaged with PyInstaller as a single standalone executable: the target
machine needs neither Python nor any dependency installed.

Uso / Usage:
  Nicho                     abre la GUI tkinter / opens the tkinter GUI
  Nicho --help              ayuda CLI / CLI help
  Nicho --selftest          autoprueba / self-test
  Nicho --nombre "Nombre Completo" --informes integrado
  Nicho --version           versión / version
  Nicho --comprobar-dependencias
                            importa cada dependencia incluida / imports
                            every bundled dependency

nicho_pipeline_v1_6_16.py es la v1.6.16 exacta (SHA-256 original
0ae6b28f…e82) salvo un parche de compatibilidad Python 3.11 en una
línea; se importa tal cual, sin tocar su lógica. La misma copia va
en la APK como nicho_pipeline_v1_6_4.py (nombre interno que
verifica el workflow; contenido y VERSION 1.6.16).
nicho_pipeline_v1_6_16.py is exact v1.6.16 except a one-line Python
3.11 compatibility patch; imported as-is. The same copy ships in
the APK as nicho_pipeline_v1_6_4.py (workflow-verified name).
"""
import multiprocessing
import os
import sys

VERSION = "1.6.16"


def _preparar_salida():
    """Consola UTF-8 en Windows/Linux para mensajes con tildes."""
    for flujo in (sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


def _ruta_script():
    """Añade al sys.path la carpeta con nicho_pipeline_v1_6_16.py."""
    if getattr(sys, "frozen", False):
        return
    aqui = os.path.dirname(os.path.abspath(__file__))
    raiz = os.path.dirname(aqui)
    for candidata in (raiz, aqui, os.getcwd()):
        if os.path.isfile(os.path.join(candidata,
                                       "nicho_pipeline_v1_6_16.py")):
            if candidata not in sys.path:
                sys.path.insert(0, candidata)
            return


# Todo lo que nicho_pipeline_v1_6_16.py importa, obligatorio u opcional,
# salvo sentence-transformers/torch (embeddings «st», excluidos siempre
# y declarados en PARIDAD_FUNCIONAL.md; Ollama/API sí van por red).
# Everything the script imports, required or optional, except
# sentence-transformers/torch (declared in PARIDAD_FUNCIONAL.md).
MODULOS = [
    "numpy", "pandas", "matplotlib", "matplotlib.pyplot", "sklearn",
    "scipy", "docx", "reportlab", "openpyxl", "requests", "bs4",
    "PIL", "lxml", "tkinter",
]


def comprobar_dependencias():
    """Importa cada dependencia dentro del ejecutable; 0 si están todas."""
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
    print("Dependencias completas / all dependencies present "
          f"({len(MODULOS)}/{len(MODULOS)})")
    return 0


def main(argv=None):
    # Imprescindible en ejecutables congelados que usan multiprocessing
    # (sklearn/joblib): sin esto, Windows relanzaría la GUI en bucle.
    multiprocessing.freeze_support()
    _preparar_salida()
    args = list(sys.argv[1:] if argv is None else argv)
    if args in (["--version"], ["-V"]):
        print(f"Detector de nichos v{VERSION} / Niche detector v{VERSION} "
              "(nicho_pipeline_v1_6_16.py)")
        return 0
    if args in (["--comprobar-dependencias"], ["--check-dependencies"]):
        return comprobar_dependencias()
    _ruta_script()
    import nicho_pipeline_v1_6_16 as nicho  # v1.6.16, parche 3.11 declarado
    # Sin argumentos abre su GUI tkinter; con argumentos es la CLI
    # completa (--nombre, --selftest, …).
    # No arguments: tkinter GUI; with arguments: the full CLI.
    return nicho.main(args)


if __name__ == "__main__":
    sys.exit(main())
