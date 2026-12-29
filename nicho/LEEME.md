# Detector de nichos v1.6.16 — aplicaciones / Niche detector apps

Ejecutables autónomos de `nicho_pipeline_v1_6_16.py` (v1.6.16 con
parche de compatibilidad Python 3.11 en una línea; original
SHA-256 `0ae6b28f…e82`, copia empaquetada `237c8e4b…ac4c6`) para
Windows, Linux y Android, compilados en GitHub Actions. Novedad
v1.6.16: coherencia interna con clústeres válidos (conteo entero
de obras por clúster cruzado con indices; LEEME/manifiesto nunca
desaparecen si la coherencia falla, error declarado en
manifiesto/LEEME/registro; sin cambios de GUI ni de CLI), sobre
los índices estables v1.6.15 ante bloqueos (reintentos HTTP 429/5xx con
backoff exponencial+jitter y respeto de Retry-After, tope declarado
de 120 s por petición; claves API opcionales de OpenAlex y Semantic
Scholar en GUI enmascarada y CLI, nunca escritas en informes,
registro, manifiesto ni caché; caché persistente de citas por obra
con fecha declarada por fuente; pausa cortés entre autores;
importación del perfil de Google Académico en texto/HTML/BibTeX/
RIS/CSV con h/i10 Scholar separados; aviso visible bilingüe cuando
los índices son parciales por bloqueo y el h no es el h real
completo), sobre la captura sin sobrecaptura v1.6.14 (inicial solo
con apellido compuesto guionado o corroboración; variantes de firma,
perfiles partidos fusionados y cobertura declarada ante bloqueos),
la unión proceso×dominio T77-T82 (nicho compuesto al mismo umbral
≥5/≥10 %/≥3 años junto al L3, facetas, programas y veredicto
unificado), el selftest apto para ejecutable congelado (sin leer
código fuente en tiempo de ejecución), el antibloqueo GUI/consola
(poll acotado por lote, cada fuente anunciada antes de esperarla con
timeout total acotado y cancelación entre fuentes/trozos/reintentos,
consola en vivo con hora y flush, registro_corrida_gui.log, autor
n/total y latido en el pie, fallo de un autor declarado y se continúa
con los demás), el scroll real en Registro/Progreso/Resultados, la
corrección en origen del LayoutError de PDF con tablas anchas
(bloques de columnas y continuaciones «↪», sin truncar), la
clasificación y nicho en 3 niveles (T65-T70), la clusterización
opcional como cuarta opción independiente (T71-T76, G26-G27) y la
regla objeto-disciplina universal con taxonomía 11/53/116. Sin
parche PDF en la copia empaquetada: ya no hace falta. Paridad y
límites en `PARIDAD_FUNCIONAL.md`.

- Windows/Linux: PyInstaller onefile desde `escritorio/`
  (`Nicho.spec`, lanzador y requirements fijados) importando
  `nicho_pipeline_v1_6_16.py`. Sin argumentos abre la GUI; con
  argumentos es la CLI completa.
- Android: Buildozer/python-for-android desde `buildozer.spec` con
  lanzador Kivy `main.py` que replica la GUI de Windows (incluidos
  los campos v1.6.15 de claves OpenAlex/Semantic Scholar, caché de
  citas, reintentos, pausa entre autores y botón de perfil Google
  Académico) y ejecuta el mismo núcleo. Variantes completa y basica.
  Dentro de la APK el núcleo se llama `nicho_pipeline_v1_6_4.py`
  pero su contenido es la v1.6.16 exacta (`VERSION = "1.6.16"`,
  mismo SHA-256 que la copia de escritorio): el workflow
  `compilar_nicho_apk.yml` verifica ese nombre interno dentro de la
  APK y la integración no puede editar `.github/workflows` (403).
  En v1.6.14 ese fichero estaba excluido de la APK y la verificación
  del workflow fallaba tras compilar; ahora `buildozer.spec` incluye
  `nicho_pipeline_v1_6_4.py` y excluye la copia de escritorio
  `nicho_pipeline_v1_6_16.py` y los núcleos antiguos (incluido
  `nicho_pipeline_v1_6_15.py`, que queda en el repositorio) para no
  duplicar el núcleo. Los preflights
  (`verificar_repo_apk.py` y `escritorio/verificar_escritorio.py`)
  fallan en segundos si el nombre verificado no coincide con el
  núcleo empaquetado o si vuelve `inspect.getsource`.
- Workflows: `.github/workflows/compilar_nicho_{windows,linux,apk}.yml`
  en la raíz del repositorio; se disparan al tocar `nicho/**`.
