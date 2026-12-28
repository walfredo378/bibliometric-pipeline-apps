# Detector de nichos v1.6.6 — aplicaciones / Niche detector apps

Ejecutables autónomos de `nicho_pipeline_v1_6_6.py` (v1.6.6 con
parche de compatibilidad Python 3.11 en una línea; original
SHA-256 `5527d271…7ba`, copia empaquetada `926a0b83…0afb`) para Windows, Linux y Android,
compilados en GitHub Actions. Novedades: clasificación y nicho en 3 niveles (T65-T70),
taxonomía cargable/exportable, umbral mínimo de nicho y, en
v1.6.6, clusterización opcional como cuarta opción independiente
(T71-T76, G26-G27) en GUI/CLI y en Android. Paridad y límites en `PARIDAD_FUNCIONAL.md`.

- Windows/Linux: PyInstaller onefile desde `escritorio/`
  (`Nicho.spec`, lanzador y requirements fijados). Sin argumentos
  abre la GUI; con argumentos es la CLI completa.
- Android: Buildozer/python-for-android desde `buildozer.spec` con
  lanzador Kivy `main.py` que replica la GUI de Windows y ejecuta el
  mismo núcleo. Variantes completa y basica.
- Workflows: `.github/workflows/compilar_nicho_{windows,linux,apk}.yml`
  en la raíz del repositorio; se disparan al tocar `nicho/**`.
