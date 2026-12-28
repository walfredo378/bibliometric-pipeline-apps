# Detector de nichos v1.6.11 — aplicaciones / Niche detector apps

Ejecutables autónomos de `nicho_pipeline_v1_6_11.py` (v1.6.11 con
parche de compatibilidad Python 3.11 en una línea; original
SHA-256 `550a3a70…bb5d`, copia empaquetada `8d0b1d24…0f1a`) para Windows, Linux y Android,
compilados en GitHub Actions. Novedades v1.6.11: selftest apto para ejecutable congelado
(sin leer código fuente en tiempo de ejecución; regresiones de
scroll/antibloqueo conductuales) sobre el antibloqueo
GUI/consola (poll acotado por lote, cada fuente anunciada antes
de esperarla con timeout total acotado y cancelación entre
fuentes/trozos/reintentos, consola en vivo con hora y flush,
registro_corrida_gui.log, autor n/total y latido en el pie,
fallo de un autor declarado y se continúa con los demás) y
scroll real v1.6.9 en Registro/Progreso/Resultados (barra
visible, rueda/teclado, autoscroll solo si está abajo del todo,
contador hecho/total fijo abajo a la derecha; selftest 92/92),
sobre la corrección en origen del LayoutError de PDF con tablas
anchas de v1.6.8 (bloques de columnas y continuaciones «↪»,
sin truncar),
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
