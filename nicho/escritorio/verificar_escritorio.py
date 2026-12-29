# -*- coding: utf-8 -*-
"""
Comprobación previa (preflight) de los ejecutables Windows/Linux.
Preflight check for the Windows/Linux executables.

Falla en segundos, antes de instalar/compilar nada, si falta un fichero
del proyecto, si el Python no es 3.11 o si el script empaquetado no es
la v1.6.16 exacta por SHA-256. Con --deps exige además que todas las
dependencias fijadas estén importables (tras pip install).
Fails in seconds if a project file is missing, Python is not 3.11, or
the packaged script is not the exact v1.6.16 by SHA-256.

[v1.6.16] También falla en segundos si el nombre que el workflow de
la APK verifica dentro de la APK (nicho_pipeline_v1_6_4) no coincide
con el núcleo empaquetado para Android (fichero ausente, excluido en
buildozer.spec, main.py importando otro módulo o VERSION distinta) o
si vuelve la lectura de código fuente en tiempo de ejecución
(inspect.getsource): los tres workflows se disparan con nicho/** y
así el fallo de la APK se ve en el primer preflight, no tras compilar.

Uso / Usage:  python escritorio/verificar_escritorio.py [--deps]
(Se ejecuta desde nicho/; los workflows viven en la raíz del repo.)
"""
import hashlib
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION_ESPERADA = "1.6.16"
NOMBRE_VERIFICADO_WORKFLOW = "nicho_pipeline_v1_6_4"
NUCLEO_APK = NOMBRE_VERIFICADO_WORKFLOW + ".py"
NUCLEO_ESCRITORIO = "nicho_pipeline_v1_6_16.py"
SHA_ORIGINAL = ("0ae6b28f0eec01dd6f1bee6d5ea810a0560ced163dc7bc14ff"
                "5275b2c1318e82")
# v1.6.16 exacta salvo parche de compatibilidad Python 3.11 en la
# línea 20788 de la canónica (f-string PEP 701 extraída a variable);
# sin parche PDF (arreglo en origen v1.6.8). Ambas copias del núcleo
# (escritorio v1_6_16 y APK v1_6_4) son byte a byte idénticas.
SHA_SCRIPT = ("237c8e4b73a4fc04e092abae382d2c8b8866a29351ccb8aff519"
              "498be61ac4c6")

FICHEROS = [
    NUCLEO_ESCRITORIO,
    NUCLEO_APK,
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


def _leer(rel):
    ruta = os.path.join(RAIZ, rel)
    if not os.path.isfile(ruta):
        return ""
    with open(ruta, encoding="utf-8") as f:
        return f.read()


def _hash(rel):
    ruta = os.path.join(RAIZ, rel)
    if not os.path.isfile(ruta):
        return ""
    # Normalizar CRLF->LF: el checkout de Windows convierte los
    # saltos de línea y cambiaría el hash sin cambiar el código.
    datos = open(ruta, "rb").read().replace(b"\r\n", b"\n")
    return hashlib.sha256(datos).hexdigest()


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
    for rel in (NUCLEO_ESCRITORIO, NUCLEO_APK):
        h = _hash(rel)
        if h and h != SHA_SCRIPT:
            errores.append(
                f"{rel} no es la v{VERSION_ESPERADA} empaquetada exacta: "
                f"SHA-256 {h} != {SHA_SCRIPT}")
        texto = _leer(rel)
        if texto and not re.search(
                r'^VERSION = "%s"$' % re.escape(VERSION_ESPERADA),
                texto, re.M):
            errores.append(
                f"{rel} sin VERSION = \"{VERSION_ESPERADA}\" / "
                "wrong VERSION inside the packaged core")
        if texto and "_nombre_seguro = re.sub" not in texto:
            errores.append(
                f"{rel} sin el parche Python 3.11 declarado / "
                "missing declared Python 3.11 patch")
        if texto and 'f"{i:02d}_{re.sub' in texto:
            errores.append(
                f"{rel} con f-string PEP 701 (barra invertida en la "
                "expresión): no compila en Python 3.11")
    if _hash(NUCLEO_ESCRITORIO) != _hash(NUCLEO_APK):
        errores.append(
            "las dos copias del núcleo difieren / desktop and APK core "
            f"copies differ: {NUCLEO_ESCRITORIO} vs {NUCLEO_APK}")
    # Lanzador y spec de escritorio apuntan a la copia v1_6_16.
    lanzador = _leer(os.path.join("escritorio", "lanzador_escritorio.py"))
    if lanzador:
        if "import nicho_pipeline_v1_6_16 as nicho" not in lanzador:
            errores.append(
                "lanzador_escritorio.py no importa "
                "nicho_pipeline_v1_6_16")
        if f'VERSION = "{VERSION_ESPERADA}"' not in lanzador:
            errores.append(
                f"lanzador_escritorio.py VERSION != {VERSION_ESPERADA}")
    spec_py = _leer(os.path.join("escritorio", "Nicho.spec"))
    if spec_py and '"nicho_pipeline_v1_6_16"' not in spec_py:
        errores.append(
            "Nicho.spec sin hiddenimport nicho_pipeline_v1_6_16")
    # Nombre verificado por el workflow de la APK == núcleo Android.
    spec_texto = _leer("buildozer.spec")
    if spec_texto:
        if f"version = {VERSION_ESPERADA}" not in spec_texto:
            errores.append(
                f"buildozer.spec version != {VERSION_ESPERADA}")
        m = re.search(r"^source\.exclude_patterns\s*=\s*(.+)$",
                      spec_texto, re.M)
        excluidos = [x.strip() for x in m.group(1).split(",")] if m else []
        if NUCLEO_APK in excluidos:
            errores.append(
                f"buildozer.spec excluye {NUCLEO_APK}: el workflow "
                f"verifica «{NOMBRE_VERIFICADO_WORKFLOW}» dentro de la "
                "APK y fallaría tras compilar / buildozer excludes the "
                "workflow-verified core name from the APK")
        for debe_excluir in (NUCLEO_ESCRITORIO,
                             "nicho_pipeline_v1_6_15.py"):
            if debe_excluir not in excluidos:
                errores.append(
                    f"buildozer.spec no excluye {debe_excluir}: el "
                    "núcleo iría duplicado o una versión antigua "
                    "dentro de la APK")
    main_texto = _leer("main.py")
    if main_texto:
        if f'MODULO_NUCLEO = "{NOMBRE_VERIFICADO_WORKFLOW}"' not in main_texto:
            errores.append(
                "main.py MODULO_NUCLEO no es el nombre verificado por "
                f"el workflow ({NOMBRE_VERIFICADO_WORKFLOW})")
        if f'VERSION_ESPERADA = "{VERSION_ESPERADA}"' not in main_texto:
            errores.append(
                f"main.py VERSION_ESPERADA != {VERSION_ESPERADA}")
        if f"import {NOMBRE_VERIFICADO_WORKFLOW} as nucleo" not in main_texto:
            errores.append(
                f"main.py no importa {NOMBRE_VERIFICADO_WORKFLOW} "
                "(el núcleo dentro de la APK)")
        for prohibido in ("import nicho_pipeline_v1_6_15",
                          "import nicho_pipeline_v1_6_16"):
            if prohibido in main_texto:
                errores.append(
                    f"main.py importa otro núcleo ({prohibido}): dentro "
                    f"de la APK solo va {NUCLEO_APK}")
    # Replicar el resto del paso preflight del workflow con
    # anotaciones visibles sin sesión: compilar e importar tkinter.
    for rel in (os.path.join("escritorio", "lanzador_escritorio.py"),
                os.path.join("escritorio", "verificar_escritorio.py"),
                NUCLEO_ESCRITORIO, NUCLEO_APK, "main.py"):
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

    # Anti-regresión: proceso×dominio/captura (v1.6.12-v1.6.14), red
    # estable/perfil Scholar (v1.6.15) y coherencia con clústeres
    # válidos / entregables que nunca desaparecen (v1.6.16).
    for rel2, marcas2 in (
            (NUCLEO_ESCRITORIO,
             ("_variantes_nombre", "_perfiles_partidos",
              "Fuentes-Alfonso", "T77", "T82", "proceso×dominio",
              "Veredicto unificado", "Retry-After", "_CACHE_CITAS",
              "scholar_perfil", "openalex_api_key",
              "semantic_scholar_api_key", "--sin-cache-citas",
              "--scholar-perfil", "_conteo_obras_cluster",
              "_coherencia_segura", "_escribir_entregable_minimo",
              "_entregable_final")),
            ("main.py",
             ("T77-T82", "proceso×dominio", "scholar_perfil",
              "--scholar-perfil", "--openalex-api-key",
              "--semantic-scholar-api-key", "--sin-cache-citas",
              "--reintentos-red", "--pausa-entre-autores",
              NOMBRE_VERIFICADO_WORKFLOW))):
        texto2 = _leer(rel2)
        for marca2 in marcas2:
            if marca2 not in texto2:
                errores.append(
                    f"anti-regresión v{VERSION_ESPERADA}: falta "
                    f"{marca2} en {rel2}")
    # Preflight anti-congelado: ninguna regresión puede leer el
    # código fuente en tiempo de ejecución (en PyInstaller/APK no hay .py).
    _token = "inspect." + "getsource"
    for rel in (NUCLEO_ESCRITORIO, NUCLEO_APK, "main.py",
                os.path.join("escritorio", "lanzador_escritorio.py")):
        if _token in _leer(rel):
            errores.append(
                "lectura de fuente en tiempo de ejecución / runtime "
                f"source reading ({_token}): {rel}")
    if errores:
        for e in errores:
            print(f"ERROR: {e}")
            print(f"::error title=Preflight escritorio::{e}")
        print(f"Preflight escritorio: {len(errores)} error(es) / error(s)")
        return 1
    print("Preflight escritorio: OK "
          f"(Python 3.11, {len(FICHEROS)} ficheros, script "
          f"v{VERSION_ESPERADA} exacto como {NUCLEO_ESCRITORIO} y "
          f"{NUCLEO_APK} en la APK"
          + (f", {len(MODULOS)} módulos" if "--deps" in sys.argv[1:] else "")
          + ")")
    return 0


if __name__ == "__main__":
    sys.exit(main())
