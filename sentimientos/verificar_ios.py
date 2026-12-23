# -*- coding: utf-8 -*-
"""Verificador previo iOS: estructura Briefcase y sentimientos.py v4.0 idéntico.
iOS preflight verifier: Briefcase layout and identical sentimientos.py v4.0.

Uso / Usage: python verificar_ios.py [carpeta sentimientos/]
El workflow iOS vive en la raíz del repo (.github/workflows/) cuando el
proyecto se sube bajo sentimientos/; en el proyecto local vive en
.github/workflows/. Se acepta cualquiera de las dos ubicaciones.
"""
import hashlib
import sys
from pathlib import Path

raiz = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
errores = []


def ok(cond, es, en):
    print(("OK  " if cond else "ERROR ") + f"{es} / {en}")
    if not cond:
        errores.append(es)


for f in ("pyproject.toml", "src/sentimientos/__main__.py",
          "src/sentimientos/sentimientos.py", "sentimientos.py"):
    ok((raiz / f).is_file(), f"existe {f}", f"{f} exists")

wf_local = raiz / ".github/workflows/compilar_sentimientos_ios.yml"
wf_repo = raiz.parent / ".github/workflows/compilar_sentimientos_ios.yml"
ok(wf_local.is_file() or wf_repo.is_file(),
   "existe workflow iOS (.github/workflows/compilar_sentimientos_ios.yml)",
   "iOS workflow exists (.github/workflows/compilar_sentimientos_ios.yml)")


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


if (raiz / "sentimientos.py").is_file() and \
        (raiz / "src/sentimientos/sentimientos.py").is_file():
    ok(sha(raiz / "sentimientos.py") ==
       sha(raiz / "src/sentimientos/sentimientos.py"),
       "sentimientos.py idéntico en Android/escritorio e iOS",
       "identical sentimientos.py on Android/desktop and iOS")
    cab = (raiz / "sentimientos.py").read_text(
        encoding="utf-8", errors="ignore")
    ok('APP_VERSION = "4.0"' in cab,
       'sentimientos.py declara APP_VERSION = "4.0"',
       'sentimientos.py declares APP_VERSION = "4.0"')

py = (raiz / "pyproject.toml").read_text(encoding="utf-8") \
    if (raiz / "pyproject.toml").is_file() else ""
for dep in ("pandas==1.5.3", "numpy==1.26.2", "matplotlib==3.6.0",
            "toga-iOS", "vaderSentiment==3.3.2"):
    ok(dep in py, f"pyproject fija {dep}", f"pyproject pins {dep}")
for ausente in ("scikit-learn", "scipy", "python-docx", "lxml",
                "wordcloud", "PyYAML"):
    ok(f'"{ausente}' not in py and f"'{ausente}" not in py,
       f"sin {ausente} en iOS (fallback declarado)",
       f"no {ausente} on iOS (declared fallback)")

print(f"\nVerificador iOS: "
      f"{'0 errores' if not errores else str(len(errores)) + ' errores'}")
sys.exit(1 if errores else 0)
