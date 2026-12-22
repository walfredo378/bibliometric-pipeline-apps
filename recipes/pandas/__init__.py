# Receta local derivada de python-for-android (commit 3762c88c56e3443efb8eba2a02a2604b680240fd).
# Cambios: versiones de compilación fijadas y --no-isolation para que pip no resuelva
# en 2026 herramientas incompatibles con Python 3.11 / numpy 2.3.0 / pandas 2.3.0.
from os.path import join
from pythonforandroid.recipe import MesonRecipe


class PandasRecipe(MesonRecipe):
    version = 'v2.3.0'
    url = 'git+https://github.com/pandas-dev/pandas'
    depends = ['numpy', 'libbz2', 'liblzma']
    hostpython_prerequisites = ["build==1.3.0", "pip==25.2", "setuptools==80.9.0", "wheel==0.45.1", "Cython==3.0.12", "meson-python==0.18.0", "numpy==2.3.0", "versioneer[toml]==0.29"]
    patches = ['fix_numpy_includes.patch']
    python_depends = ['python-dateutil==2.9.0.post0', 'pytz==2025.2']
    need_stl_shared = True
    extra_build_args = ["--no-isolation", "--skip-dependency-check"]
    meson_version = "1.9.1"
    ninja_version = "1.13.0"

    def get_recipe_env(self, arch, **kwargs):
        env = super().get_recipe_env(arch, **kwargs)
        # we need the includes from our installed numpy at site packages
        # because we need some includes generated at numpy's compile time

        env['NUMPY_INCLUDES'] = join(
            self.ctx.get_python_install_dir(arch.arch), "numpy/_core/include",
        )
        env["PYTHON_INCLUDE_DIR"] = self.ctx.python_recipe.include_root(arch)

        # this flag below is to fix a runtime error:
        #   ImportError: dlopen failed: cannot locate symbol
        #   "_ZTVSt12length_error" referenced by
        #   "/data/data/org.test.matplotlib_testapp/files/app/_python_bundle
        #   /site-packages/pandas/_libs/window/aggregations.so"...
        env['LDFLAGS'] += f' -landroid  -l{self.stl_lib_name}'
        return env

    def build_arch(self, arch):
        super().build_arch(arch)
        self.restore_hostpython_prerequisites(["cython"])


recipe = PandasRecipe()
