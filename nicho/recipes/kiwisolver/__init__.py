# Receta local derivada de python-for-android (commit 3762c88c56e3443efb8eba2a02a2604b680240fd).
# Cambios: dependencias fijadas según el pyproject de kiwisolver 1.4.5,
# incluido setuptools_scm[toml]>=3.4.3. Con --no-isolation, omitirlo
# produce «ERROR Missing dependencies».
from pythonforandroid.recipe import PyProjectRecipe


class KiwiSolverRecipe(PyProjectRecipe):
    site_packages_name = 'kiwisolver'
    version = '1.4.5'
    url = 'git+https://github.com/nucleic/kiwi'
    depends = ['cppy']
    need_stl_shared = True
    hostpython_prerequisites = ["build==1.3.0", "pip==25.2", "setuptools==80.9.0", "wheel==0.45.1", "cppy==1.3.0", "setuptools_scm[toml]==8.3.1"]
    extra_build_args = ["--no-isolation", "--skip-dependency-check"]

    def get_recipe_env(self, arch, **kwargs):
        """Override compile and linker flags, refs: #3115 and #3122"""
        env = super().get_recipe_env(arch, **kwargs)
        flags = " -I" + self.ctx.python_recipe.include_root(arch.arch)
        env["CFLAGS"] += flags
        env["CPPFLAGS"] += flags
        env["LDFLAGS"] += " -shared"
        return env


recipe = KiwiSolverRecipe()
