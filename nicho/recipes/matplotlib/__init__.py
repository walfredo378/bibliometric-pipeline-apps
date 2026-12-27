# Receta local derivada de python-for-android (commit 3762c88c56e3443efb8eba2a02a2604b680240fd).
# Cambios: dependencias fijadas a los rangos del pyproject de matplotlib
# 3.10.7, en particular meson-python<0.17.0. Con --no-isolation, usar
# meson-python 0.18 produce «ERROR Missing dependencies».
from pythonforandroid.recipe import MesonRecipe
from pythonforandroid.logger import shprint

from os.path import join
import sh


class MatplotlibRecipe(MesonRecipe):
    version = '3.10.7'
    url = 'https://github.com/matplotlib/matplotlib/archive/v{version}.zip'
    depends = ['contourpy', 'kiwisolver', 'numpy', 'pillow']
    python_depends = ['cycler==0.12.1', 'fonttools==4.59.1', 'packaging==25.0', 'pyparsing==3.2.3', 'python-dateutil==2.9.0.post0']
    hostpython_prerequisites = ["build==1.3.0", "pip==25.2", "setuptools==80.9.0", "wheel==0.45.1", "meson-python==0.16.0", "numpy==2.3.0", "pybind11==3.0.1", "setuptools_scm==8.3.1"]
    patches = ["meson.patch"]
    need_stl_shared = True
    extra_build_args = ["--no-isolation", "--skip-dependency-check"]
    meson_version = "1.9.1"
    ninja_version = "1.13.0"

    def get_recipe_env(self, arch, **kwargs):
        env = super().get_recipe_env(arch, **kwargs)
        env['CXXFLAGS'] += ' -Wno-c++11-narrowing'
        return env

    def build_arch(self, arch):
        python_path = join(self.ctx.python_recipe.get_build_dir(arch), "android-build", "python3")
        self.extra_build_args += [f'-Csetup-args=-Dpython3_program={python_path}']
        shprint(sh.cp, self.real_hostpython_location, python_path)
        super().build_arch(arch)


recipe = MatplotlibRecipe()
