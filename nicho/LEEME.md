# Detector de nichos v1.6.14 — aplicaciones / Niche detector apps

Ejecutables autónomos de `nicho_pipeline_v1_6_14.py` (v1.6.14 con
parche de compatibilidad Python 3.11 en una línea; original
SHA-256 `a34d4ec3…ad15`, copia empaquetada `1e764558…1291`) para Windows, Linux y Android,
compilados en GitHub Actions. Novedades v1.6.14: unión proceso×dominio (T77-T82, nicho compuesto al mismo umbral ≥5/≥10 %/≥3 años junto al L3, facetas, programa enseñanza-aprendizaje×dominio y programa de dominio, veredicto unificado, auditoría sin clasificar; selftest 95/95) sobre selftest apto para ejecutable congelado
(sin leer código fuente en tiempo de ejecución; regresiones de
scroll/antibloqueo conductuales) sobre el antibloqueo
GUI/consola (poll acotado por lote, cada fuente anunciada antes
de esperarla con timeout total acotado y cancelación entre
fuentes/trozos/reintentos, consola en vivo con hora y flush,
registro_corrida_gui.log, autor n/total y latido en el pie,
fallo de un autor declarado y se continúa con los demás) y
scroll real v1.6.9 en Registro/Progreso/Resultados (barra
visible, rueda/teclado, autoscroll solo si está abajo del todo,
contador hecho/total fijo abajo a la derecha; selftest 95/95),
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


v1.6.14 captura: variantes de firma (apellido compuesto guionado + inicial), perfiles partidos fusionados y cobertura declarada ante bloqueos; espejo Android sin pantalla propia de ejes proceso×dominio (brecha declarada, núcleo completo).
