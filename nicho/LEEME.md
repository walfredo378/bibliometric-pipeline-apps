# Detector de nichos v1.6.7 — aplicaciones / Niche detector apps

Ejecutables autónomos de `nicho_pipeline_v1_6_7.py` (v1.6.7 con
parche de compatibilidad Python 3.11 en una línea; original
SHA-256 `6aebe56f…7b0d`, copia empaquetada `1057f691…96f2`) para Windows, Linux y Android,
compilados en GitHub Actions. Novedades: clasificación y nicho en 3 niveles (T65-T70),
taxonomía cargable/exportable, umbral mínimo de nicho y, en
clusterización opcional como cuarta opción independiente
(T71-T76, G26-G27) y, en v1.6.7, regla objeto-disciplina
universal (aprendizaje/enseñanza de X) con taxonomía 11/53/116,
en GUI/CLI y en Android. Paridad y límites en `PARIDAD_FUNCIONAL.md`.

- Windows/Linux: PyInstaller onefile desde `escritorio/`
  (`Nicho.spec`, lanzador y requirements fijados). Sin argumentos
  abre la GUI; con argumentos es la CLI completa.
- Android: Buildozer/python-for-android desde `buildozer.spec` con
  lanzador Kivy `main.py` que replica la GUI de Windows y ejecuta el
  mismo núcleo. Variantes completa y basica.
- Workflows: `.github/workflows/compilar_nicho_{windows,linux,apk}.yml`
  en la raíz del repositorio; se disparan al tocar `nicho/**`.
