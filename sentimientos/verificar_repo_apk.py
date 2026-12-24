# -*- coding: utf-8 -*-
"""Verificador previo del repositorio APK / APK repository preflight checker.

Uso / Usage:
    python verificar_repo_apk.py [carpeta] [--idioma es|en|bilingue]

No modifica archivos. Detecta en segundos los fallos que hoy costaron
corridas completas de GitHub Actions: carpeta anidada, .github/ o recipes/
sin subir, restricciones globales de herramientas, receta Kivy con
versiones fuera de su pyproject y etiquetas numpy/pandas sin la v.
It modifies nothing. It catches in seconds the failures that cost full
GitHub Actions runs: nested folder, missing .github/ or recipes/, a global
tool constraints, a Kivy recipe outside its pyproject ranges, and
numpy/pandas tags without the leading v.
"""
import argparse
import ast
import hashlib
import py_compile
import re
import sys
import tempfile
from pathlib import Path

TEXTOS = {
    "ok": ("OK", "OK"),
    "error": ("ERROR", "ERROR"),
    "aviso": ("AVISO", "WARNING"),
    "falta": ("Falta {x}", "Missing {x}"),
    "presente": ("Presente: {x}", "Present: {x}"),
    "anidado": ("buildozer.spec está dentro de {x}; el proyecto debe vivir bajo sentimientos/ en el repo",
                "buildozer.spec is inside {x}; the project must live under sentimientos/ in the repo"),
    "spec_ok": ("buildozer.spec: p4a fijado, NDK 28c y numpy/pandas con etiqueta v2.3.0 en ambas variantes",
                "buildozer.spec: pinned p4a, NDK 28c, and numpy/pandas v2.3.0 tags in both variants"),
    "spec_mal": ("buildozer.spec no cumple: {x}",
                 "buildozer.spec does not comply: {x}"),
    "constraints_ok": ("constraints-build.txt sin build/setuptools/wheel/Cython/numpy globales",
                       "constraints-build.txt has no global build/setuptools/wheel/Cython/numpy"),
    "constraints_mal": ("constraints-build.txt fija {x} globalmente; eso rompe la resolución de pip de p4a",
                        "constraints-build.txt pins {x} globally; that breaks p4a pip resolution"),
    "kivy_ok": ("Receta Kivy con setuptools 69.2.0/wheel 0.44.0/packaging 24.0/Cython 3.0.11 (pyproject de Kivy 2.3.1)",
                "Kivy recipe with setuptools 69.2.0/wheel 0.44.0/packaging 24.0/Cython 3.0.11 (Kivy 2.3.1 pyproject)"),
    "kivy_mal": ("Receta Kivy fuera de su pyproject: {x}; con --no-isolation eso da «Missing dependencies»",
                 "Kivy recipe outside its pyproject: {x}; with --no-isolation that yields 'Missing dependencies'"),
    "recetas_ok": ("Recetas matplotlib/kiwisolver/lxml dentro de sus pyproject (meson-python 0.16.0, setuptools_scm[toml], Cython 3.0.12)",
                   "matplotlib/kiwisolver/lxml recipes inside their pyproject ranges (meson-python 0.16.0, setuptools_scm[toml], Cython 3.0.12)"),
    "recetas_mal": ("Recetas fuera de su pyproject: {x}; con --no-isolation eso da «Missing dependencies»",
                    "Recipes outside their pyproject: {x}; with --no-isolation that yields 'Missing dependencies'"),
    "workflow_ok": ("Workflow presente con ambas variantes y comprobación previa",
                    "Workflow present with both variants and preflight check"),
    "workflow_mal": ("Al workflow le falta: {x}", "Workflow is missing: {x}"),
    "compila": ("Compilan main.py, sentimientos.py y las {x} recetas locales",
                "main.py, sentimientos.py, and the {x} local recipes compile"),
    "no_compila": ("No compila {x}: {y}", "{x} does not compile: {y}"),
    "parche_falta": ("La receta {x} declara el parche {y} pero no está en su carpeta",
                     "Recipe {x} declares patch {y} but it is not in its folder"),
    "sentimientos_ok": ("sentimientos.py es la v4.0 canónica",
                    "sentimientos.py is the canonical v4.0"),
    "sentimientos_mal": ("sentimientos.py no declara v4.0 en su cabecera",
                     "sentimientos.py does not declare v4.0 in its header"),
    "manifiesto_ok": ("Manifiesto SHA-256: {x} archivos coinciden",
                      "SHA-256 manifest: {x} files match"),
    "manifiesto_aviso": ("Manifiesto SHA-256: {x} difiere(n) o falta(n) (aviso; si editaste a propósito, regenera el manifiesto)",
                         "SHA-256 manifest: {x} differ(s) or missing (warning; if you edited on purpose, regenerate the manifest)"),
    "resumen": ("Resumen: {ok} OK, {av} aviso(s), {er} error(es)",
                "Summary: {ok} OK, {av} warning(s), {er} error(s)"),
    "listo": ("Listo para subir bajo sentimientos/ en el repo",
              "Ready to upload under sentimientos/ in the repo"),
    "no_listo": ("NO subas todavía: corrige los errores de arriba",
                 "Do NOT upload yet: fix the errors above"),
}

REQUERIDOS = [
    "buildozer.spec", "main.py", "sentimientos.py", "constraints-build.txt",
    "vader_lexicon.txt", "emoji_utf8_lexicon.txt",
    "recipes/Pillow/__init__.py", "recipes/Pillow/setup.py.patch",
    "recipes/contourpy/__init__.py",
    "recipes/kivy/__init__.py", "recipes/kivy/no-ast-str.patch",
    "recipes/kivy/sdl-gl-swapwindow-nogil.patch", "recipes/kivy/use_cython.patch",
    "recipes/kiwisolver/__init__.py",
    "recipes/lxml/__init__.py",
    "recipes/matplotlib/__init__.py", "recipes/matplotlib/meson.patch",
    "recipes/numpy/__init__.py",
    "recipes/pandas/__init__.py", "recipes/pandas/fix_numpy_includes.patch",
]


class Informe:
    def __init__(self, idioma):
        self.idioma = idioma
        self.ok = self.avisos = self.errores = 0

    def t(self, clave, **kw):
        es, en = TEXTOS[clave]
        es, en = es.format(**kw), en.format(**kw)
        return {"es": es, "en": en}.get(self.idioma, f"{es} / {en}")

    def linea(self, nivel, clave, **kw):
        marca = {"ok": "OK   ", "error": "ERROR", "aviso": "AVISO"}[nivel]
        if self.idioma == "en":
            marca = {"ok": "OK   ", "error": "ERROR", "aviso": "WARN "}[nivel]
        print(f"[{marca}] {self.t(clave, **kw)}")
        if nivel == "ok":
            self.ok += 1
        elif nivel == "aviso":
            self.avisos += 1
        else:
            self.errores += 1


def leer(ruta):
    return ruta.read_text(encoding="utf-8", errors="replace") if ruta.is_file() else ""


def main():
    ap = argparse.ArgumentParser(description="Verificador del repo APK / APK repo checker")
    ap.add_argument("carpeta", nargs="?", default=".")
    ap.add_argument("--idioma", choices=["es", "en", "bilingue"], default="bilingue")
    args = ap.parse_args()
    raiz = Path(args.carpeta).expanduser().resolve()
    inf = Informe(args.idioma)

    if not (raiz / "buildozer.spec").is_file():
        anidados = [p.parent for p in raiz.glob("*/buildozer.spec")]
        if anidados:
            inf.linea("error", "anidado", x=anidados[0].name + "/")

    faltan = [r for r in REQUERIDOS if not (raiz / r).is_file()]
    for r in faltan:
        inf.linea("error", "falta", x=r)
    if not faltan:
        inf.linea("ok", "presente", x=f"{len(REQUERIDOS)}/{len(REQUERIDOS)}")

    spec = leer(raiz / "buildozer.spec")
    problemas = []
    if "p4a.commit = 3762c88c56e3443efb8eba2a02a2604b680240fd" not in spec:
        problemas.append("p4a.commit")
    if not re.search(r"^android\.ndk = 28c$", spec, re.M):
        problemas.append("android.ndk = 28c")
    if spec.count("numpy==v2.3.0") < 2:
        problemas.append("numpy==v2.3.0 (x2)")
    if spec.count("pandas==v2.3.0") < 2:
        problemas.append("pandas==v2.3.0 (x2)")
    if re.search(r"(?:numpy|pandas)==2\.3\.0", spec):
        problemas.append("etiqueta sin v / tag without v")
    if "p4a.local_recipes = ./recipes" not in spec:
        problemas.append("p4a.local_recipes")
    inf.linea("error" if problemas else "ok",
              "spec_mal" if problemas else "spec_ok",
              **({"x": ", ".join(problemas)} if problemas else {}))

    cons = leer(raiz / "constraints-build.txt")
    malas = [p for p in ("build", "setuptools", "wheel", "Cython", "numpy")
             if re.search(rf"^{p}\s*[=<>~!]", cons, re.M | re.I)]
    inf.linea("error" if malas else "ok",
              "constraints_mal" if malas else "constraints_ok",
              **({"x": ", ".join(malas)} if malas else {}))

    kivy = leer(raiz / "recipes/kivy/__init__.py")
    faltan_kivy = [s for s in ('"setuptools==69.2.0"', '"wheel==0.44.0"',
                               '"packaging==24.0"', '"cython==3.0.11"')
                   if s not in kivy]
    inf.linea("error" if faltan_kivy else "ok",
              "kivy_mal" if faltan_kivy else "kivy_ok",
              **({"x": ", ".join(faltan_kivy)} if faltan_kivy else {}))

    faltan_recetas = []
    if '"meson-python==0.16.0"' not in leer(raiz / "recipes/matplotlib/__init__.py"):
        faltan_recetas.append("matplotlib meson-python==0.16.0")
    if '"setuptools_scm[toml]==8.3.1"' not in leer(raiz / "recipes/kiwisolver/__init__.py"):
        faltan_recetas.append("kiwisolver setuptools_scm[toml]==8.3.1")
    if '"Cython==3.0.12"' not in leer(raiz / "recipes/lxml/__init__.py"):
        faltan_recetas.append("lxml Cython==3.0.12")
    inf.linea("error" if faltan_recetas else "ok",
              "recetas_mal" if faltan_recetas else "recetas_ok",
              **({"x": ", ".join(faltan_recetas)} if faltan_recetas else {}))

    wf = leer(raiz / ".github/workflows/compilar_sentimientos_apk.yml") or \
        leer(raiz.parent / ".github/workflows/compilar_sentimientos_apk.yml")
    faltan_wf = [s for s in ("variante: [completa, basica]", "workflow_dispatch",
                             "verificar_repo_apk.py", "unset PIP_CONSTRAINT",
                             "parche CI p4a", "--skip-dependency-check")
                 if s not in wf]
    if "libsdl2-dev" in wf:
        faltan_wf.append("sin libsdl2-dev del host / no host libsdl2-dev")
    inf.linea("error" if faltan_wf else "ok",
              "workflow_mal" if faltan_wf else "workflow_ok",
              **({"x": ", ".join(faltan_wf)} if faltan_wf else {}))

    recetas = sorted((raiz / "recipes").glob("*/__init__.py"))
    for receta in recetas:
        try:
            arbol = ast.parse(leer(receta))
        except SyntaxError:
            continue
        for nodo in ast.walk(arbol):
            if isinstance(nodo, ast.Assign) and any(
                    isinstance(d, ast.Name) and d.id == "patches"
                    for d in nodo.targets):
                for elt in getattr(nodo.value, "elts", []):
                    if isinstance(elt, ast.Constant) and isinstance(elt.value, str):
                        if not (receta.parent / elt.value).is_file():
                            inf.linea("error", "parche_falta",
                                      x=receta.parent.name, y=elt.value)

    objetivos = [raiz / "main.py", raiz / "sentimientos.py", *recetas]
    compilados = 0
    with tempfile.TemporaryDirectory() as tmp:
        for i, ruta in enumerate(objetivos):
            if not ruta.is_file():
                continue
            try:
                py_compile.compile(str(ruta), cfile=f"{tmp}/{i}.pyc", doraise=True)
                compilados += 1
            except py_compile.PyCompileError as exc:
                inf.linea("error", "no_compila", x=ruta.name, y=str(exc)[:160])
    if compilados == len([o for o in objetivos if o.is_file()]) and recetas:
        inf.linea("ok", "compila", x=len(recetas))

    # La versión del sentimientos es aviso, no error: una cabecera distinta
    # no impide compilar la APK y no debe tumbar la corrida de Actions.
    cabecera = leer(raiz / "sentimientos.py")[:4000]
    inf.linea("ok" if "v4.0" in cabecera else "aviso",
              "sentimientos_ok" if "v4.0" in cabecera else "sentimientos_mal")

    manifiesto = raiz / "MANIFIESTO_SHA256.txt"
    if manifiesto.is_file():
        coinciden = difieren = 0
        for linea in leer(manifiesto).splitlines():
            m = re.match(r"^([0-9a-f]{64})  (.+)$", linea.strip())
            if not m:
                continue
            ruta = raiz / m.group(2)
            if ruta.is_file() and hashlib.sha256(ruta.read_bytes()).hexdigest() == m.group(1):
                coinciden += 1
            else:
                difieren += 1
        if difieren:
            inf.linea("aviso", "manifiesto_aviso", x=difieren)
        else:
            inf.linea("ok", "manifiesto_ok", x=coinciden)

    print(inf.t("resumen", ok=inf.ok, av=inf.avisos, er=inf.errores))
    print(inf.t("listo" if inf.errores == 0 else "no_listo"))
    return 0 if inf.errores == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
