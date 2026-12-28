# Detector de nichos v1.6.8 — aplicaciones / Niche detector apps

Ejecutables autónomos de `nicho_pipeline_v1_6_8.py` (v1.6.8 con
parche de compatibilidad Python 3.11 en una línea; original
SHA-256 `97bc938d…cd1`, copia empaquetada `ac36e650…9f56`) para Windows, Linux y Android,
compilados en GitHub Actions. Novedades v1.6.8: corrección en
origen del LayoutError de PDF con tablas anchas (bloques de
columnas y continuaciones «↪», sin truncar; selftest 90/90),
sobre la clasificación y nicho en 3 niveles (T65-T70), la
clusterización opcional como cuarta opción independiente
(T71-T76, G26-G27) y la regla objeto-disciplina universal
(aprendizaje/enseñanza de X) con taxonomía 11/53/116 de
v1.6.7, en GUI/CLI y en Android. Sin parche PDF en la copia
empaquetada: ya no hace falta. Paridad y límites en
`PARIDAD_FUNCIONAL.md`.

- Windows/Linux: PyInstaller onefile desde `escritorio/`
  (`Nicho.spec`, lanzador y requirements fijados). Sin argumentos
  abre la GUI; con argumentos es la CLI completa.
- Android: Buildozer/python-for-android desde `buildozer.spec` con
  lanzador Kivy `main.py` que replica la GUI de Windows y ejecuta el
  mismo núcleo. Variantes completa y basica.
- Workflows: `.github/workflows/compilar_nicho_{windows,linux,apk}.yml`
  en la raíz del repositorio; se disparan al tocar `nicho/**`.
