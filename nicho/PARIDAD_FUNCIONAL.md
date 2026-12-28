# Paridad funcional — Detector de nichos v1.6.14 / Functional parity

Script empaquetado en las tres plataformas: v1.6.14 exacta salvo
un parche de compatibilidad Python 3.11 en una línea (la f-string
original llevaba una barra invertida en la expresión, sintaxis
PEP 701 solo válida en Python 3.12+; comportamiento idéntico,
verificado por selftest). Original SHA-256
`a34d4ec3d1292618c29a9423dc8e71ec2bd9525f117a19fc397bdd3325e9ad15`;
copia empaquetada SHA-256
`1e764558ef8f522e254c044dd8f61a7893e7d32dd35cf29f354761239edf1291`
(verificado por hash en cada workflow antes de compilar). Sin
segundo parche: el arreglo del LayoutError de PDF con tablas
anchas (T69, 18 columnas) ya va en origen desde la canónica
v1.6.8 (bloques de ≤6 columnas con la primera repetida,
continuaciones «↪» sin truncar, escape XML) y v1.6.14 lo
conserva, así que la copia empaquetada no lleva parche PDF.
El único parche sigue siendo el de Python 3.11: la canónica
v1.6.14 conserva la f-string con barra invertida dentro de la
expresión (línea 16572) y las tres plataformas compilan con
Python 3.11. Selftest de la canónica: 95/95, también dentro del ejecutable
congelado (v1.6.14: ninguna regresión lee código fuente). Novedad v1.6.14 en las tres plataformas: unión proceso×dominio T77-T82 siempre activa en el núcleo (nicho compuesto al mismo umbral que L3, facetas, programas, veredicto unificado) en informe Word/PDF, tablas y manifiesto; en Android sin pantalla propia de ejes (brecha declarada: detalle en informe/T77-T82, ayuda espejada ES/EN), además de las brechas ya declaradas (sin scikit-learn/scipy/sentence-transformers).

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
  derecha) y antibloqueo v1.6.14 (poll acotado 100 eventos/50 ms,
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
  mismo núcleo v1.6.14 con los mismos argumentos CLI, incluidos los
  botones Cargar/Exportar taxonomía 3 niveles (JSON/CSV, espejo de
  escritorio en Datos), los campos del umbral mínimo de nicho
  (artículos / % clasificado / años, defecto 5/10/3) y la cuarta
  opción independiente clusterización opcional (Preguntar/Sí/No,
  diálogo al ejecutar si queda en Preguntar, también con un autor).
  Espejo v1.6.9/v1.6.14 en Android: barras de scroll visibles
  (bars+content) en todas las pestañas, Registro y Ayuda/selector;
  el registro sigue en vivo solo si está abajo del todo (si sube a
  leer no se le arrastra y se conserva su posición, también al
  cambiar el idioma); pie siempre visible fuera del scroll con
  barra de progreso, autor/informe n/total, latido «GUI activa ·
  última actividad hace Xs», porcentaje y contador hecho/total
  abajo a la derecha; pintado por lotes (solo si el registro
  cambió, sondeo 0,5 s) sin saturar el hilo principal; cada fuente
  se anuncia en Registro/Progreso antes de esperarla (núcleo
  v1.6.14, timeout total acotado); todo paso/registro/progreso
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


v1.6.14 captura: variantes de firma (apellido compuesto guionado + inicial), perfiles partidos fusionados y cobertura declarada ante bloqueos; espejo Android sin pantalla propia de ejes proceso×dominio (brecha declarada, núcleo completo).
