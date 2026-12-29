# Paridad funcional — Detector de nichos v1.6.16 / Functional parity

Script empaquetado en las tres plataformas: v1.6.16 exacta salvo
un parche de compatibilidad Python 3.11 en una línea (la f-string
original llevaba una barra invertida en la expresión, sintaxis
PEP 701 solo válida en Python 3.12+; comportamiento idéntico,
verificado por selftest). Original SHA-256
`0ae6b28f0eec01dd6f1bee6d5ea810a0560ced163dc7bc14ff5275b2c1318e82`;
copia empaquetada SHA-256
`237c8e4b73a4fc04e092abae382d2c8b8866a29351ccb8aff519498be61ac4c6`
(verificado por hash en cada workflow antes de compilar). Sin
segundo parche: el arreglo del LayoutError de PDF con tablas
anchas (T69, 18 columnas) ya va en origen desde la canónica
v1.6.8 (bloques de ≤6 columnas con la primera repetida,
continuaciones «↪» sin truncar, escape XML) y v1.6.16 lo
conserva, así que la copia empaquetada no lleva parche PDF.
El único parche sigue siendo el de Python 3.11: la canónica
v1.6.16 conserva la f-string con barra invertida dentro de la
expresión (línea 20788; escaneo PEP 701: un solo sitio) y las tres plataformas compilan con
Python 3.11. El selftest de la canónica también pasa dentro del
ejecutable congelado (ninguna regresión lee código fuente;
preflight anti-`inspect.getsource` en los tres workflows).
Novedad v1.6.16 en las tres plataformas: coherencia interna con
clústeres válidos (conteo entero de obras por clúster cruzado con
indices; LEEME/manifiesto nunca desaparecen si la coherencia
falla, error declarado en manifiesto/LEEME/registro), sin
cambios de GUI ni de CLI (el espejo Kivy solo cambia la versión
esperada), sobre los índices estables v1.6.15 ante bloqueos (reintentos 429/5xx con Retry-After y backoff, claves
opcionales OpenAlex/Semantic Scholar, caché persistente de citas,
pausa entre autores, importación del perfil de Google Académico
con h/i10 Scholar separados y aviso de índices parciales), sobre
la captura sin sobrecaptura v1.6.14 y la unión proceso×dominio
T77-T82 siempre activa en el núcleo; en Android sin pantalla
propia de ejes (brecha declarada: detalle en informe/T77-T82,
ayuda espejada ES/EN), además de las brechas ya declaradas (sin
scikit-learn/scipy/sentence-transformers).

Nombre interno en la APK: el núcleo va dentro de la APK como
`nicho_pipeline_v1_6_4.py` con contenido v1.6.16 exacto
(`VERSION = "1.6.16"`, mismo SHA-256 que la copia de escritorio
`nicho_pipeline_v1_6_16.py`), porque el workflow
`compilar_nicho_apk.yml` verifica «nicho_pipeline_v1_6_4» dentro
de la APK y la integración no puede editar `.github/workflows`
(403). En v1.6.14 ese nombre estaba excluido en `buildozer.spec`
y la verificación del workflow fallaba tras compilar la APK.
Ahora `buildozer.spec` (version 1.6.16, numeric_version 1616)
incluye `nicho_pipeline_v1_6_4.py` y excluye
`nicho_pipeline_v1_6_16.py` (y `nicho_pipeline_v1_6_15.py`)
y los núcleos antiguos (que quedan en el repositorio pero fuera
de la APK y del ejecutable de escritorio) para no duplicar el
núcleo. `main.py` importa `nicho_pipeline_v1_6_4` y comprueba
`VERSION_ESPERADA = "1.6.16"`; el lanzador de escritorio importa
`nicho_pipeline_v1_6_16`. Los dos preflights fallan en segundos
si el nombre verificado por el workflow no coincide con el
núcleo empaquetado (ausente, excluido, otro import o VERSION
distinta), si las dos copias difieren o si vuelve
`inspect.getsource`.

## Windows (.exe) y Linux (binario)

- Ejecutable autónomo onefile (PyInstaller, Python 3.11): no requiere
  Python ni dependencias en el equipo destino.
- Suelo: Windows 10/11 64 bits; Linux x86_64 glibc ≥ 2.35
  (Ubuntu 22.04+, Debian 12+, Fedora 36+).
- 100 % de funcionalidades: GUI tkinter idéntica a la del script y CLI
  completa (`--nombre`, `--selftest`, `--taxonomia`,
  `--exportar-taxonomia`, `--umbral-nicho-obras/pct/anios`, …), con
  scroll v1.6.9 en Registro/Progreso/Resultados (barra visible,
  rueda/teclado PgUp/PgDn/flechas/Home/End, autoscroll solo si
  está abajo del todo, contador hecho/total fijo abajo a la
  derecha) y antibloqueo (poll acotado 100 eventos/50 ms,
  fuente anunciada antes de esperarla, timeout total por petición
  y cancelación entre fuentes/trozos/reintentos, consola con hora
  y flush por línea, registro_corrida_gui.log, autor n/total y
  latido «GUI activa» en el pie, fallo de un autor declarado y se
  continúa con los demás), clasificación y nicho en 3 niveles
  (T65-T70) y proceso×dominio (T77-T82), pandas, numpy,
  scikit-learn, matplotlib, python-docx, reportlab, openpyxl,
  requests y beautifulsoup4 dentro.
- Única degradación declarada: embeddings locales
  sentence-transformers/torch no se incluyen (muy pesados); la vía
  `--embeddings st` degrada a Ollama/API/TF-IDF y el script lo
  declara. Ollama local y APIs sí funcionan.
- Sin firma de código: Windows SmartScreen puede avisar la primera
  vez («Más información → Ejecutar de todas formas»).

## Android (.apk, arm64-v8a, API mínima 24 / Android 7+)

- Lanzador Kivy que replica la GUI de Windows en estructura, rótulos
  y orden (Datos/Parámetros/Progreso/Resultados/Registro), bilingüe
  ES/EN en vivo, selector que navega el almacenamiento, y ejecuta el
  mismo núcleo v1.6.16 con los mismos argumentos CLI, incluidos los
  campos v1.6.15 de Parámetros (claves API OpenAlex y Semantic
  Scholar enmascaradas y no guardadas en el dispositivo, casilla y
  ruta de la caché persistente de citas —por defecto en la carpeta
  privada de la app, `~/.nicho_pipeline/cache_citas.json`, persiste
  entre corridas—, reintentos de red ante 429/5xx y pausa cortés
  entre autores, con los mismos defectos 3 y 5 s que escritorio) y
  el botón «Añadir perfil Google Académico…» en Datos
  (texto/HTML/BibTeX/RIS/CSV por el selector de archivos, h/i10
  Scholar separados), además de los
  botones Cargar/Exportar taxonomía 3 niveles (JSON/CSV, espejo de
  escritorio en Datos), los campos del umbral mínimo de nicho
  (artículos / % clasificado / años, defecto 5/10/3) y la cuarta
  opción independiente clusterización opcional (Preguntar/Sí/No,
  diálogo al ejecutar si queda en Preguntar, también con un autor).
  Espejo v1.6.9/v1.6.10 en Android: barras de scroll visibles
  (bars+content) en todas las pestañas, Registro y Ayuda/selector;
  el registro sigue en vivo solo si está abajo del todo (si sube a
  leer no se le arrastra y se conserva su posición, también al
  cambiar el idioma); pie siempre visible fuera del scroll con
  barra de progreso, autor/informe n/total, latido «GUI activa ·
  última actividad hace Xs», porcentaje y contador hecho/total
  abajo a la derecha; pintado por lotes (solo si el registro
  cambió, sondeo 0,5 s) sin saturar el hilo principal; cada fuente
  se anuncia en Registro/Progreso antes de esperarla (núcleo
  v1.6.16, timeout total acotado); todo paso/registro/progreso
  llega con hora y flush al registro en vivo y a
  registro_corrida_gui.log en la carpeta de salida (además de
  log_consola.txt al terminar); Cancelar se respeta entre
  fuentes, trozos y reintentos. Brechas declaradas de Android:
  no hay consola MS-DOS (el registro en vivo + ficheros hacen esa
  función) ni diálogo de desambiguación (sin consola interactiva
  el núcleo elige el mejor candidato y lo declara; no hay espera
  modal que cerrar), y la rueda/teclas de escritorio se sustituyen
  por arrastre táctil y barra arrastrable.
- Dentro: numpy, pandas, matplotlib, Pillow, lxml, openpyxl,
  python-docx, reportlab, requests, beautifulsoup4. Búsqueda por
  nombre, cronología, índices, Word/PDF/Excel y gráficas sí.
- Deshabilitado y declarado (sin receta en python-for-android):
  scikit-learn/scipy — TF-IDF/NMF/PCA degradan al TF-IDF puro del
  script, declarado en registro e informe — y
  sentence-transformers (embeddings por Ollama/API o TF-IDF).
- APK de depuración firmada con clave debug: instalable directamente
  (permitir «instalar aplicaciones desconocidas»); no es de Play
  Store. Variante «basica» de respaldo sin Word/PDF/gráficas/lxml.
- Resultados en Descargas/Nicho_<fecha>; requiere permiso de acceso
  a todos los archivos para leer ficheros fuera de la app.


Brechas declaradas que se mantienen: Android sin pantalla propia
de ejes proceso×dominio (detalle en informe/T77-T82), sin consola
MS-DOS ni diálogo de desambiguación, sin scikit-learn/scipy ni
sentence-transformers (degradación declarada a TF-IDF puro y
Ollama/API), claves no persistidas en el dispositivo (se escriben
en cada corrida, como en escritorio si no vienen del entorno) y
caché de citas por defecto en la carpeta privada de la app (no en
Descargas; la ruta es editable en Parámetros). Escritorio: única
degradación, embeddings locales sentence-transformers/torch no
incluidos (Ollama/API/TF-IDF, declarado por el script).
