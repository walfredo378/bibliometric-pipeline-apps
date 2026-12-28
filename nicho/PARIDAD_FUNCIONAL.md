# Paridad funcional — Detector de nichos v1.6.5 / Functional parity

Script empaquetado en las tres plataformas: v1.6.5 exacta salvo
un parche de compatibilidad Python 3.11 en una línea (la f-string
original llevaba una barra invertida en la expresión, sintaxis
PEP 701 solo válida en Python 3.12+; comportamiento idéntico,
verificado por selftest). Original SHA-256
`71e6deeaaa8b3d146395ef46cf73f3a56618b468f64e104990f3b0f6231b599e`;
copia empaquetada SHA-256
`08ba505bb3798079200c897e5dae4b84c84eaa7ab98cd9622a3cb6347d260f66`
(verificado por hash en cada workflow antes de compilar). Segundo parche declarado, solo en la copia empaquetada: tablas PDF
de más de 10 columnas (T69, 18) con fuente menor y texto acotado,
porque con reportlab la v1.6.5 canónica aborta el PDF con
LayoutError y su selftest da 86/87; con el parche, 87/87. La
canónica en Drive no lleva este arreglo: pendiente de corregir
en origen (v1.6.6).

## Windows (.exe) y Linux (binario)

- Ejecutable autónomo onefile (PyInstaller, Python 3.11): no requiere
  Python ni dependencias en el equipo destino.
- Suelo: Windows 10/11 64 bits; Linux x86_64 glibc ≥ 2.35
  (Ubuntu 22.04+, Debian 12+, Fedora 36+).
- 100 % de funcionalidades: GUI tkinter idéntica a la del script y CLI
  completa (`--nombre`, `--selftest`, `--taxonomia`,
  `--exportar-taxonomia`, `--umbral-nicho-obras/pct/anios`, …), con
  clasificación y nicho en 3 niveles (T65-T70), pandas, numpy,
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
  mismo núcleo v1.6.5 con los mismos argumentos CLI, incluidos los
  botones Cargar/Exportar taxonomía 3 niveles (JSON/CSV, espejo de
  escritorio en Datos) y los campos del umbral mínimo de nicho
  (artículos / % clasificado / años, defecto 5/10/3).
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
