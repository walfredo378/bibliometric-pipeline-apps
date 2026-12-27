# Receta local derivada de python-for-android (commit 3762c88c56e3443efb8eba2a02a2604b680240fd).
# Cambios: versiones de compilación fijadas y --no-isolation para que pip no resuelva
# en 2026 herramientas incompatibles con Python 3.11 / numpy 2.3.0 / pandas 2.3.0.
from pythonforandroid.recipe import MesonRecipe


class ContourpyRecipe(MesonRecipe):
    version = "1.3.2"
    url = "https://github.com/contourpy/contourpy/archive/refs/tags/v{version}.tar.gz"
    depends = ["numpy"]
    hostpython_prerequisites = ["build==1.3.0", "pip==25.2", "setuptools==80.9.0", "wheel==0.45.1", "meson-python==0.18.0", "numpy==2.3.0", "pybind11==3.0.1"]
    need_stl_shared = True
    extra_build_args = ["--no-isolation", "--skip-dependency-check"]
    meson_version = "1.9.1"
    ninja_version = "1.13.0"


recipe = ContourpyRecipe()
