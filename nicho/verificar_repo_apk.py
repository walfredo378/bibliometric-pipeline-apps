# -*- coding: utf-8 -*-
"""
Comprobación previa del proyecto APK (falla en segundos).
Preflight check for the APK project (fails in seconds).

Uso / Usage: python verificar_repo_apk.py . --idioma bilingue
"""
import hashlib
import os
import sys

SHA_SCRIPT = ("5471aaa4a498dc974a50796166254e4ccd9b105df764175eb9a777dd"
              "db232033")
FICHEROS = [
    "buildozer.spec", "main.py", "nicho_pipeline_v1_6_4.py",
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
    ruta = os.path.join(raiz, "nicho_pipeline_v1_6_4.py")
    if os.path.isfile(ruta):
        h = hashlib.sha256(open(ruta, "rb").read()).hexdigest()
        if h != SHA_SCRIPT:
            errores.append(f"script no exacto v1.6.4: SHA-256 {h}")
    spec = os.path.join(raiz, "buildozer.spec")
    if os.path.isfile(spec):
        texto = open(spec, encoding="utf-8").read()
        for marca in ("p4a.commit = 3762c88c56e3443efb8eba2a02a2604b680240fd",
                      "android.ndk = 28c", "numpy==v2.3.0",
                      "pandas==v2.3.0", "INTERNET"):
            if marca not in texto:
                errores.append(f"buildozer.spec sin / missing: {marca}")
    if errores:
        for e in errores:
            print(f"ERROR: {e}")
            print(f"::error title=Preflight APK::{e}")
        return 1
    print("Preflight APK: OK (ficheros, script v1.6.4 exacto, p4a fijado)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
