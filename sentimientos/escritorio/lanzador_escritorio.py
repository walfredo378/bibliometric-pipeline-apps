# -*- coding: utf-8 -*-
"""
Lanzador de escritorio (Windows/Linux) de Sentimientos v4.0.
Desktop launcher (Windows/Linux) for Sentimientos v4.0.

Se empaqueta con PyInstaller en un único ejecutable autónomo: el equipo
destino no necesita Python ni ninguna dependencia instalada.
Packaged with PyInstaller as a single standalone executable: the target
machine needs neither Python nor any dependency installed.

Uso / Usage:
  Sentimientos              abre la GUI tkinter de sentimientos.py
                            opens the tkinter GUI of sentimientos.py
  Sentimientos --help       ayuda CLI / CLI help
  Sentimientos --selftest   autoprueba / self-test
  Sentimientos --headless --whatsapp "Grupo=chat.zip" --salida resultados/
  Sentimientos --version    versión / version
  Sentimientos --comprobar-dependencias
                            importa cada dependencia incluida / imports
                            every bundled dependency

No se modifica sentimientos.py (copia exacta de Sentiments4.py v4.0):
se importa tal cual. / sentimientos.py is not modified (exact copy of
Sentiments4.py v4.0): it is imported as-is.
"""
import multiprocessing
import os
import sys

VERSION = "4.0"


def _preparar_salida():
    """Consola UTF-8 en Windows/Linux para mensajes con tildes y emoji."""
    for flujo in (sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


def _ruta_sentimientos():
    """Añade al sys.path la carpeta que contiene sentimientos.py.

    En el ejecutable PyInstaller el módulo ya va dentro (pathex en el
    .spec); en desarrollo, sentimientos.py está en la raíz del proyecto,
    un nivel por encima de escritorio/.
    """
    if getattr(sys, "frozen", False):
        return
    aqui = os.path.dirname(os.path.abspath(__file__))
    raiz = os.path.dirname(aqui)
    for candidata in (raiz, aqui, os.getcwd()):
        if os.path.isfile(os.path.join(candidata, "sentimientos.py")):
            if candidata not in sys.path:
                sys.path.insert(0, candidata)
            return


# Todo lo que sentimientos.py importa, obligatorio u opcional, salvo
# transformers/torch (excluidos siempre, declarado en PARIDAD_FUNCIONAL.md).
# Everything sentimientos.py imports, required or optional, except
# transformers/torch (always excluded, stated in PARIDAD_FUNCIONAL.md).
MODULOS = [
    "numpy", "pandas", "matplotlib", "matplotlib.pyplot", "sklearn",
    "scipy", "docx", "openpyxl", "wordcloud", "yaml", "PIL", "lxml",
    "vaderSentiment", "odf", "xlrd", "tkinter",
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
        print(f"Sentimientos v{VERSION} "
              "(análisis de sentimientos: cualquier red social + WhatsApp)")
        return 0
    if args in (["--comprobar-dependencias"], ["--check-dependencies"]):
        return comprobar_dependencias()
    _ruta_sentimientos()
    import sentimientos  # sentimientos.py v4.0, sin modificar / unmodified
    # Sin argumentos, sentimientos.main() abre su GUI tkinter; con
    # argumentos actúa como CLI completa (--headless, --selftest, …).
    # With no arguments, sentimientos.main() opens its tkinter GUI; with
    # arguments it is the full CLI (--headless, --selftest, …).
    return sentimientos.main(args)


if __name__ == "__main__":
    sys.exit(main())
