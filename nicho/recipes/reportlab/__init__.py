# Receta local: la de p4a descarga de hg.reportlab.com (403 en Actions,
# corrida 51047719322). Se usa el sdist oficial de PyPI.
from pythonforandroid.recipe import PyProjectRecipe


class ReportLabRecipe(PyProjectRecipe):
    site_packages_name = 'reportlab'
    version = '4.2.5'
    url = 'https://files.pythonhosted.org/packages/source/r/reportlab/reportlab-{version}.tar.gz'
    depends = ['pillow']
    hostpython_prerequisites = ["setuptools", "wheel"]
    extra_build_args = ["--no-isolation", "--skip-dependency-check"]


recipe = ReportLabRecipe()
