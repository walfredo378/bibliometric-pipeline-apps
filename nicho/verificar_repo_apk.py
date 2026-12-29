# -*- coding: utf-8 -*-
"""
Comprobación previa del proyecto APK (falla en segundos).
Preflight check for the APK project (fails in seconds).

Uso / Usage: python verificar_repo_apk.py . --idioma bilingue

[v1.6.16] El núcleo dentro de la APK se llama
nicho_pipeline_v1_6_4.py (contenido v1.6.16, VERSION 1.6.16) porque
el workflow compilar_nicho_apk.yml verifica ese nombre dentro de la
APK y la integración no puede editar .github/workflows (403). En
v1.6.14 el núcleo iba como nicho_pipeline_v1_6_14.py y estaba
excluido el v1_6_4, así que la APK compilaba pero la verificación
del workflow fallaba. Este preflight falla en segundos si el nombre
verificado por el workflow no coincide con el núcleo empaquetado en
la APK (fichero ausente, excluido en buildozer.spec, main.py
importando otro módulo o VERSION distinta) o si vuelve la lectura de
código fuente en tiempo de ejecución (inspect.getsource).
"""
import hashlib
import os
import re
import sys

VERSION_ESPERADA = "1.6.16"
# Nombre que el workflow busca dentro de la APK (grep sobre el
# listado de la APK y de assets/private.tar*). No cambiar sin poder
# editar .github/workflows/compilar_nicho_apk.yml.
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
    "buildozer.spec", "main.py", NUCLEO_APK, NUCLEO_ESCRITORIO,
    "constraints-build.txt",
    os.path.join("recipes", "pandas", "__init__.py"),
    os.path.join("recipes", "numpy", "__init__.py"),
    os.path.join("recipes", "reportlab", "__init__.py"),
]


def _leer(raiz, rel):
    ruta = os.path.join(raiz, rel)
    if not os.path.isfile(ruta):
        return ""
    with open(ruta, encoding="utf-8") as f:
        return f.read()


def _hash(raiz, rel):
    ruta = os.path.join(raiz, rel)
    if not os.path.isfile(ruta):
        return ""
    datos = open(ruta, "rb").read().replace(b"\r\n", b"\n")
    return hashlib.sha256(datos).hexdigest()


def main():
    raiz = sys.argv[1] if len(sys.argv) > 1 else "."
    print(f"::notice title=Preflight APK::Python "
          f"{sys.version.split()[0]} en {sys.executable}; cwd={os.getcwd()}; "
          f"raiz={os.path.abspath(raiz)}")
    errores = []
    for rel in FICHEROS:
        if not os.path.isfile(os.path.join(raiz, rel)):
            errores.append(f"falta / missing: {rel}")
    # Núcleo v1.6.16 exacto en ambas copias, con VERSION 1.6.16.
    for rel in (NUCLEO_ESCRITORIO, NUCLEO_APK):
        h = _hash(raiz, rel)
        if h and h != SHA_SCRIPT:
            errores.append(
                f"{rel} no es la v{VERSION_ESPERADA} empaquetada exacta: "
                f"SHA-256 {h} != {SHA_SCRIPT}")
        texto = _leer(raiz, rel)
        if texto and not re.search(
                r'^VERSION = "%s"$' % re.escape(VERSION_ESPERADA),
                texto, re.M):
            errores.append(
                f"{rel} sin VERSION = \"{VERSION_ESPERADA}\" / "
                "wrong VERSION inside the packaged core")
        # Parche Python 3.11 presente y patrón PEP 701 ausente.
        if texto and "_nombre_seguro = re.sub" not in texto:
            errores.append(
                f"{rel} sin el parche Python 3.11 declarado / "
                "missing declared Python 3.11 patch")
        if texto and 'f"{i:02d}_{re.sub' in texto:
            errores.append(
                f"{rel} con f-string PEP 701 (barra invertida en la "
                "expresión): no compila en Python 3.11")
    if _hash(raiz, NUCLEO_ESCRITORIO) != _hash(raiz, NUCLEO_APK):
        errores.append(
            "las dos copias del núcleo difieren / desktop and APK core "
            f"copies differ: {NUCLEO_ESCRITORIO} vs {NUCLEO_APK}")
    # Nombre verificado por el workflow == núcleo dentro de la APK:
    # existe (arriba), buildozer no lo excluye, excluye la copia de
    # escritorio y los núcleos antiguos, y main.py lo importa.
    spec_texto = _leer(raiz, "buildozer.spec")
    if spec_texto:
        for marca in ("p4a.commit = 3762c88c56e3443efb8eba2a02a2604b680240fd",
                      "android.ndk = 28c", "numpy==v2.3.0",
                      "pandas==v2.3.0", "INTERNET",
                      f"version = {VERSION_ESPERADA}",
                      "android.numeric_version = 1616"):
            if marca not in spec_texto:
                errores.append(f"buildozer.spec sin / missing: {marca}")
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
    main_texto = _leer(raiz, "main.py")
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
    # Replicar el resto del paso preflight del workflow (py_compile y
    # greps) con anotaciones visibles sin sesión.
    import glob
    for rel in (["main.py", NUCLEO_APK, NUCLEO_ESCRITORIO] +
                sorted(glob.glob(os.path.join(raiz, "recipes", "*",
                                              "__init__.py")))):
        p = rel if os.path.isabs(rel) or os.path.sep in rel else \
            os.path.join(raiz, rel)
        if os.path.isfile(p):
            try:
                compile(open(p, encoding="utf-8").read(), p, "exec")
            except Exception as exc:
                errores.append(f"no compila / does not compile: {p}: "
                               f"{type(exc).__name__}: {exc}")
    marcas = [
        ("buildozer.spec",
         r"^p4a\.commit = 3762c88c56e3443efb8eba2a02a2604b680240fd$"),
        ("buildozer.spec", r"^android\.ndk = 28c$"),
        ("buildozer.spec", r"numpy==v2\.3\.0"),
        ("buildozer.spec", r"pandas==v2\.3\.0"),
        ("recipes/pandas/__init__.py", r'"Cython==3\.0\.12"'),
        ("recipes/pandas/__init__.py", r'"numpy==2\.3\.0"'),
        ("recipes/pandas/__init__.py", r'"--no-isolation"'),
        ("recipes/kivy/__init__.py", r'"setuptools==69\.2\.0"'),
        ("recipes/kivy/__init__.py", r'"wheel==0\.44\.0"'),
        ("recipes/kivy/__init__.py", r'"packaging==24\.0"'),
        ("recipes/kivy/__init__.py", r'"cython==3\.0\.11"'),
        ("recipes/matplotlib/__init__.py", r'"meson-python==0\.16\.0"'),
        ("recipes/kiwisolver/__init__.py",
         r'"setuptools_scm\[toml\]==8\.3\.1"'),
        ("recipes/lxml/__init__.py", r'"Cython==3\.0\.12"'),
    ]
    for rel, patron in marcas:
        texto = _leer(raiz, rel)
        if not re.search(patron, texto, re.M):
            errores.append(f"marca ausente / missing mark: {patron} en {rel}")
    cons = _leer(raiz, "constraints-build.txt")
    if cons and re.search(
            r"^(build|setuptools|wheel|Cython|numpy)\s*[=<>~!]",
            cons, re.M):
        errores.append("constraints-build.txt fija herramientas / pins tools")
    if spec_texto and re.search(
            r"p4a\.commit = 58d21141|"
            r"requirements = python3,kivy,numpy,pandas(,|$)",
            spec_texto):
        errores.append("configuración antigua / old configuration")

    # Anti-regresión: proceso×dominio/captura (v1.6.12-v1.6.14), red
    # estable/perfil Scholar (v1.6.15) y coherencia con clústeres
    # válidos / entregables que nunca desaparecen (v1.6.16).
    for rel2, marcas2 in (
            (NUCLEO_APK,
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
        texto2 = _leer(raiz, rel2)
        for marca2 in marcas2:
            if marca2 not in texto2:
                errores.append(
                    f"anti-regresión v{VERSION_ESPERADA}: falta "
                    f"{marca2} en {rel2}")
    # Preflight anti-congelado: sin lectura de fuente en runtime (en
    # la APK/PyInstaller no hay .py del que leer).
    _token = "inspect." + "getsource"
    for rel in (NUCLEO_APK, NUCLEO_ESCRITORIO, "main.py"):
        if _token in _leer(raiz, rel):
            errores.append(
                "lectura de fuente en tiempo de ejecución / runtime "
                f"source reading ({_token}): {rel}")
    if errores:
        for e in errores:
            print(f"ERROR: {e}")
            print(f"::error title=Preflight APK::{e}")
        return 1
    print(f"Preflight APK: OK (ficheros, núcleo v{VERSION_ESPERADA} "
          f"exacto como {NUCLEO_APK} dentro de la APK y "
          f"{NUCLEO_ESCRITORIO} en escritorio, p4a fijado)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
