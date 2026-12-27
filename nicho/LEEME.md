# Detector de nichos v1.6.4 — aplicaciones / Niche detector apps

Ejecutables autónomos de `nicho_pipeline_v1_6_4.py` (v1.6.4 con
parche de compatibilidad Python 3.11 en una línea; original
SHA-256 `5471aaa4…3033`, copia empaquetada `aac052f9…4c0b`) para Windows, Linux y Android, compilados en
GitHub Actions. Paridad y límites en `PARIDAD_FUNCIONAL.md`.

- Windows/Linux: PyInstaller onefile desde `escritorio/`
  (`Nicho.spec`, lanzador y requirements fijados). Sin argumentos
  abre la GUI; con argumentos es la CLI completa.
- Android: Buildozer/python-for-android desde `buildozer.spec` con
  lanzador Kivy `main.py` que replica la GUI de Windows y ejecuta el
  mismo núcleo. Variantes completa y basica.
- Workflows: `.github/workflows/compilar_nicho_{windows,linux,apk}.yml`
  en la raíz del repositorio; se disparan al tocar `nicho/**`.
