# -*- coding: utf-8 -*-
"""
Comprobación previa (preflight) de los ejecutables Windows/Linux.
Preflight check for the Windows/Linux executables.

Falla en segundos, antes de instalar/compilar nada, si falta un fichero
del proyecto, si el Python no es 3.11 o si el script empaquetado no es
la v1.6.11 exacta por SHA-256. Con --deps exige además que todas las
dependencias fijadas estén importables (tras pip install).
Fails in seconds if a project file is missing, Python is not 3.11, or
the packaged script is not the exact v1.6.11 by SHA-256.

Uso / Usage:  python escritorio/verificar_escritorio.py [--deps]
(Se ejecuta desde nicho/; los workflows viven en la raíz del repo.)
"""
import hashlib
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHA_SCRIPT = ("8d0b1d24638ba6454d981db60714b07c3d267be7b000330f"
              "f400fd023f950f1a")
# v1.6.11 exacta salvo parche de compatibilidad Python 3.11 en la
# línea 16555 de la canónica (f-string PEP 701); sin parche PDF
# (arreglo en origen v1.6.8). Original SHA 550a3a70...bb5d.

FICHEROS = [
    "nicho_pipeline_v1_6_11.py",
    "main.py",
    "buildozer.spec",
    os.path.join("escritorio", "lanzador_escritorio.py"),
    os.path.join("escritorio", "Nicho.spec"),
    os.path.join("escritorio", "requirements-escritorio.txt"),
]

MODULOS = {
    "PyInstaller": "PyInstaller", "numpy": "numpy", "pandas": "pandas",
    "scipy": "scipy", "sklearn": "scikit-learn",
    "matplotlib": "matplotlib", "openpyxl": "openpyxl",
    "docx": "python-docx", "reportlab": "reportlab",
    "requests": "requests", "bs4": "beautifulsoup4",
    "lxml": "lxml", "PIL": "Pillow",
    "tkinter": "tkinter (GUI / GUI)",
}


def main():
    print(f"::notice title=Preflight escritorio::Python "
          f"{sys.version.split()[0]} en {sys.executable}; cwd={os.getcwd()}; "
          f"raiz={RAIZ}")
    errores = []
    if sys.version_info[:2] != (3, 11):
        errores.append(
            f"Python {sys.version_info.major}.{sys.version_info.minor} "
            "!= 3.11 fijado / pinned")
    for rel in FICHEROS:
        if not os.path.isfile(os.path.join(RAIZ, rel)):
            errores.append(f"falta / missing: {rel}")
    ruta = os.path.join(RAIZ, "nicho_pipeline_v1_6_11.py")
    if os.path.isfile(ruta):
        # Normalizar CRLF->LF: el checkout de Windows convierte los
        # saltos de línea y cambiaría el hash sin cambiar el código.
        datos = open(ruta, "rb").read().replace(b"\r\n", b"\n")
        h = hashlib.sha256(datos).hexdigest()
        if h != SHA_SCRIPT:
            errores.append(
                "nicho_pipeline_v1_6_11.py no es la v1.6.11 exacta: "
                f"SHA-256 {h} != {SHA_SCRIPT}")
    # Replicar el resto del paso preflight del workflow con
    # anotaciones visibles sin sesión: compilar e importar tkinter.
    for rel in (os.path.join("escritorio", "lanzador_escritorio.py"),
                os.path.join("escritorio", "verificar_escritorio.py"),
                "nicho_pipeline_v1_6_11.py", "main.py"):
        p = os.path.join(RAIZ, rel)
        if os.path.isfile(p):
            try:
                compile(open(p, encoding="utf-8").read(), rel, "exec")
            except Exception as exc:
                errores.append(f"no compila / does not compile: {rel}: "
                               f"{type(exc).__name__}: {exc}")
    try:
        import tkinter
        print(f"::notice title=Preflight escritorio::tkinter "
              f"{tkinter.TkVersion} importable")
    except Exception as exc:
        errores.append(f"tkinter no importable / not importable: {exc}")
    if "--deps" in sys.argv[1:]:
        for modulo, paquete in MODULOS.items():
            try:
                __import__(modulo)
            except Exception as exc:
                errores.append(f"no importable / not importable: "
                               f"{modulo} ({paquete}): {exc}")

    # [v1.6.11] Preflight anti-congelado: ninguna regresión puede leer el
    # código fuente en tiempo de ejecución (en PyInstaller/APK no hay .py).
    _token = "get" + "source"
    for rel in ("nicho_pipeline_v1_6_11.py", "main.py",
                os.path.join("escritorio", "lanzador_escritorio.py")):
        p = os.path.join(RAIZ, rel)
        if os.path.isfile(p) and _token in open(p, encoding="utf-8").read():
            errores.append(f"lectura de fuente en tiempo de ejecución / "
                           f"runtime source reading: {rel}")
    if errores:
        for e in errores:
            print(f"ERROR: {e}")
            print(f"::error title=Preflight escritorio::{e}")
        print(f"Preflight escritorio: {len(errores)} error(es) / error(s)")
        return 1
    print("Preflight escritorio: OK "
          f"(Python 3.11, {len(FICHEROS)} ficheros, script v1.6.11 exacto"
          + (f", {len(MODULOS)} módulos" if "--deps" in sys.argv[1:] else "")
          + ")")
    return 0


if __name__ == "__main__":
    sys.exit(main())
