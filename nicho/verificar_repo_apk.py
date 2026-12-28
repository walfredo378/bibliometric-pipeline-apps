# -*- coding: utf-8 -*-
"""
Comprobación previa del proyecto APK (falla en segundos).
Preflight check for the APK project (fails in seconds).

Uso / Usage: python verificar_repo_apk.py . --idioma bilingue
"""
import hashlib
import os
import sys

SHA_SCRIPT = ("772fb98f583a188714f5b343e795e13ab91455e5c760ce00"
              "dc9d1a2c3d4ae475")
# v1.6.14 exacta salvo parche de compatibilidad Python 3.11 en la
# línea 16555 de la canónica (f-string PEP 701); sin parche PDF
# (arreglo en origen v1.6.8). Original SHA 8f561ade...bd96.
FICHEROS = [
    "buildozer.spec", "main.py", "nicho_pipeline_v1_6_14.py",
    "constraints-build.txt",
    os.path.join("recipes", "pandas", "__init__.py"),
    os.path.join("recipes", "numpy", "__init__.py"),
    os.path.join("recipes", "reportlab", "__init__.py"),
]


def main():
    raiz = sys.argv[1] if len(sys.argv) > 1 else "."
    print(f"::notice title=Preflight APK::Python "
          f"{sys.version.split()[0]} en {sys.executable}; cwd={os.getcwd()}; "
          f"raiz={os.path.abspath(raiz)}")
    errores = []
    for rel in FICHEROS:
        if not os.path.isfile(os.path.join(raiz, rel)):
            errores.append(f"falta / missing: {rel}")
    ruta = os.path.join(raiz, "nicho_pipeline_v1_6_14.py")
    if os.path.isfile(ruta):
        h = hashlib.sha256(open(ruta, "rb").read()).hexdigest()
        if h != SHA_SCRIPT:
            errores.append(f"script no exacto v1.6.14: SHA-256 {h}")
    spec = os.path.join(raiz, "buildozer.spec")
    if os.path.isfile(spec):
        texto = open(spec, encoding="utf-8").read()
        for marca in ("p4a.commit = 3762c88c56e3443efb8eba2a02a2604b680240fd",
                      "android.ndk = 28c", "numpy==v2.3.0",
                      "pandas==v2.3.0", "INTERNET"):
            if marca not in texto:
                errores.append(f"buildozer.spec sin / missing: {marca}")
    # Replicar el resto del paso preflight del workflow (py_compile y
    # greps) con anotaciones visibles sin sesión.
    import glob
    import re
    for rel in (["main.py", "nicho_pipeline_v1_6_14.py"] +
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
        p = os.path.join(raiz, rel)
        texto = open(p, encoding="utf-8").read() if os.path.isfile(p) else ""
        if not re.search(patron, texto, re.M):
            errores.append(f"marca ausente / missing mark: {patron} en {rel}")
    cons = os.path.join(raiz, "constraints-build.txt")
    if os.path.isfile(cons) and re.search(
            r"^(build|setuptools|wheel|Cython|numpy)\s*[=<>~!]",
            open(cons, encoding="utf-8").read(), re.M):
        errores.append("constraints-build.txt fija herramientas / pins tools")
    if os.path.isfile(spec) and re.search(
            r"p4a\.commit = 58d21141|"
            r"requirements = python3,kivy,numpy,pandas(,|$)",
            open(spec, encoding="utf-8").read()):
        errores.append("configuración antigua / old configuration")

    # [v1.6.14] Anti-regresión proceso×dominio: el núcleo y el espejo
    # deben declarar T77-T82 y el veredicto unificado; sin ello es
    # una versión anterior aunque el hash coincidiera.
    for rel2, marcas2 in (("nicho_pipeline_v1_6_14.py",
                           ("_variantes_nombre", "_perfiles_partidos", "Fuentes-Alfonso", "T77", "T82", "proceso×dominio",
                            "Veredicto unificado")),
                          ("main.py", ("T77-T82", "proceso×dominio"))):
        p2 = os.path.join(raiz, rel2)
        texto2 = open(p2, encoding="utf-8").read() if os.path.isfile(p2) else ""
        for marca2 in marcas2:
            if marca2 not in texto2:
                errores.append(f"anti-regresión v1.6.14: falta {marca2} en {rel2}")
    # [v1.6.14] Preflight anti-congelado: sin lectura de fuente en runtime.
    _token = "get" + "source"
    for rel in ("nicho_pipeline_v1_6_14.py", "main.py"):
        p = os.path.join(raiz, rel)
        if os.path.isfile(p) and _token in open(p, encoding="utf-8").read():
            errores.append(f"lectura de fuente en tiempo de ejecución / "
                           f"runtime source reading: {rel}")
    if errores:
        for e in errores:
            print(f"ERROR: {e}")
            print(f"::error title=Preflight APK::{e}")
        return 1
    print("Preflight APK: OK (ficheros, script v1.6.14 exacto, p4a fijado)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
