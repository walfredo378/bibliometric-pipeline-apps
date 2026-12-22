# -*- coding: utf-8 -*-
"""Verificador previo iOS: estructura Briefcase y pipeline v3.39.3 idéntico.
iOS preflight verifier: Briefcase layout and identical v3.39.3 pipeline."""
import hashlib
import sys
from pathlib import Path

raiz = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
errores = []

def ok(cond, es, en):
    print(("OK  " if cond else "ERROR ") + f"{es} / {en}")
    if not cond:
        errores.append(es)

for f in ("pyproject.toml", "src/bibliopipeline/__main__.py",
          "src/bibliopipeline/pipeline.py", "pipeline.py",
          ".github/workflows/compilar_ios.yml"):
    ok((raiz / f).is_file(), f"existe {f}", f"{f} exists")

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

if (raiz / "pipeline.py").is_file() and (raiz / "src/bibliopipeline/pipeline.py").is_file():
    ok(sha(raiz / "pipeline.py") == sha(raiz / "src/bibliopipeline/pipeline.py"),
       "pipeline.py idéntico en Android e iOS", "identical pipeline.py on Android and iOS")
    cab = (raiz / "pipeline.py").read_text(encoding="utf-8", errors="ignore")[:4000]
    ok("v3.39.3" in cab, "pipeline.py declara v3.39.3", "pipeline.py declares v3.39.3")

py = (raiz / "pyproject.toml").read_text(encoding="utf-8") if (raiz / "pyproject.toml").is_file() else ""
for dep in ("pandas==1.5.3", "numpy==1.26.2", "matplotlib==3.6.0", "toga-iOS"):
    ok(dep in py, f"pyproject fija {dep}", f"pyproject pins {dep}")
ok("scikit-learn" not in py and "scipy" not in py,
   "sin scikit-learn/scipy en iOS (fallback declarado)",
   "no scikit-learn/scipy on iOS (declared fallback)")

print(f"\nVerificador iOS: {'0 errores' if not errores else str(len(errores)) + ' errores'}")
sys.exit(1 if errores else 0)
