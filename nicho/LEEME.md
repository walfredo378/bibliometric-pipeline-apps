# Detector de nichos v1.6.5 — aplicaciones / Niche detector apps

Ejecutables autónomos de `nicho_pipeline_v1_6_5.py` (v1.6.5 con
parche de compatibilidad Python 3.11 en una línea; original
SHA-256 `71e6deea…599e`, copia empaquetada `08ba505b…0f66`) para Windows, Linux y Android,
compilados en GitHub Actions. Novedades v1.6.5: clasificación y
nicho en 3 niveles (T65-T70), taxonomía cargable/exportable y
umbral mínimo de nicho configurable en GUI/CLI y en Android. Paridad y límites en `PARIDAD_FUNCIONAL.md`.

- Windows/Linux: PyInstaller onefile desde `escritorio/`
  (`Nicho.spec`, lanzador y requirements fijados). Sin argumentos
  abre la GUI; con argumentos es la CLI completa.
- Android: Buildozer/python-for-android desde `buildozer.spec` con
  lanzador Kivy `main.py` que replica la GUI de Windows y ejecuta el
  mismo núcleo. Variantes completa y basica.
- Workflows: `.github/workflows/compilar_nicho_{windows,linux,apk}.yml`
  en la raíz del repositorio; se disparan al tocar `nicho/**`.
