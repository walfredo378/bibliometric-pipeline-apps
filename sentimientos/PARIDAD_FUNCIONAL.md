# Paridad funcional — Sentimientos v4.0 por plataforma
# Functional parity — Sentimientos v4.0 by platform

El núcleo es el mismo `sentimientos.py` (copia exacta de
`Sentiments4.py` v4.0, SHA-256
`9b76d7845d571a010f0e9c7cda6ecf05a1b57265044ed396eab3cc9a4c97e64b`)
en las cuatro plataformas. Lo que cambia es qué dependencias opcionales
existen en cada una; `sentimientos.py` degrada con elegancia y lo
declara en el registro/informe. Nada de esto está compilado todavía:
es el proyecto verificado en local, listo para compilar en Actions.
The core is the same `sentimientos.py` (exact copy of
`Sentiments4.py` v4.0) on all four platforms. What changes is which
optional dependencies exist on each; `sentimientos.py` degrades
gracefully and states it. Nothing is compiled yet: this is the locally
verified project, ready to build in Actions.

| Funcionalidad / Feature | Windows/Linux | Android (completa) | Android (basica) | iOS |
|---|---|---|---|---|
| Cualquier red: Excel/CSV/TSV/JSON/JSONL/TXT/ZIP | ✅ | ✅ | ✅ | ✅ |
| Entrada .ods / .xls (odfpy/xlrd) | ✅ | ✅ | ❌ declarado | ✅ |
| Entrada HTML (lxml) | ✅ | ✅ | ✅ parser stdlib (tabla o texto) | ✅ parser stdlib |
| Entrada Parquet (pyarrow) | ❌ declarado | ❌ | ❌ | ❌ |
| WhatsApp individual y grupal (.txt/.zip) | ✅ | ✅ | ✅ | ✅ |
| Anonimizar P01… y orden de fecha | ✅ | ✅ | ✅ | ✅ |
| Conversación por participante / interacciones | ✅ | ✅ | ✅ | ✅ |
| Comparativa entre fuentes | ✅ | ✅ | ✅ | ✅ |
| Polaridad/emociones/aspectos/intención/urgencia | ✅ | ✅ | ✅ | ✅ |
| VADER (inglés) | ✅ | ✅ | ❌ léxico básico | ✅ |
| Nubes de palabras (wordcloud) | ✅ | ❌ barras | ❌ barras | ❌ barras |
| ML scikit-learn (clasificación/clústeres/temas/pronóstico/anomalías) | ✅ | ❌ omitido (`--sin-ml`) | ❌ | ❌ omitido (`--sin-ml`) |
| Pruebas estadísticas (scipy) | ✅ | ❌ omitidas | ❌ | ❌ omitidas |
| Informe HTML / Excel / PNG | ✅ | ✅ | ✅ | ✅ |
| Informe Word .docx (python-docx) | ✅ | ✅ | ❌ omitido declarado antes de ejecutar, resto sí | ❌ desactivado (`--sin-word`) |
| Config YAML (`--config`) | ✅ | ❌ sin PyYAML | ❌ | ❌ sin PyYAML |
| Transformers/torch | ❌ excluido siempre | ❌ | ❌ | ❌ |
| GUI Tkinter completa | ✅ | ❌ lanzador Kivy | ❌ lanzador Kivy | ❌ lanzador Toga |
| CLI completa / opciones avanzadas | ✅ argv | ✅ campo «Opciones avanzadas» | ✅ | ✅ campo «Opciones avanzadas» |
| Autoprueba `--selftest` | ✅ | ✅ botón | ✅ botón | ✅ botón |
| Selector de archivos | ✅ diálogo Tkinter | ✅ lista de Descargas + ruta manual | ✅ | ✅ documentos de la app (Archivos) + nombre manual |
| Resultados | carpeta elegida | `Descargas/Sentimientos_<fecha>` | igual | documentos de la app (Archivos) |
| Idioma de la interfaz lanzadora | GUI propia del script | ES/EN/bilingüe en vivo | igual | ES/EN/bilingüe en vivo |

## Suelos honestos / Honest floors
- **Windows**: 10/11 de 64 bits (Python 3.11 no corre en Windows 7/8).
  Ejecutable onefile sin instalar nada; consola visible tras la GUI
  (mismo fichero para GUI y CLI). SmartScreen avisará por no estar
  firmado: «Más información → Ejecutar de todas formas».
- **Linux**: x86_64 con glibc ≥ 2.35 (Ubuntu 22.04+, Debian 12+,
  Fedora 36+). `chmod +x Sentimientos` antes de ejecutar.
- **Android**: arm64-v8a, API ≥ 24 (Android 7+), APK debug sin firmar
  para Play Store (instalable directamente). Sin permiso de Internet:
  el análisis es local.
- **iOS**: IPA **sin firmar**; hay que firmarla con tu Apple ID
  (Xcode/AltStore/Sideloadly). Cuenta gratuita: caduca a los **7 días**;
  cuenta de desarrollador: 1 año/TestFlight. Python 3.11 con wheels
  BeeWare antiguas (pandas 1.5.3, matplotlib 3.6.0): alguna API nueva
  de pandas/matplotlib podría fallar en iOS y se vería en el registro.

## Notas / Notes
- En móvil el lanzador pasa siempre `--sin-ml` (Android e iOS) y
  `--sin-word` (iOS): no es un descuido, es la paridad declarada.
- La variante Android `basica` existe por si la completa fallara al
  compilar (lxml/Word/VADER fuera); conserva el núcleo completo de
  análisis con matplotlib+Excel.
- `--transformers` existe en la CLI pero ningún ejecutable incluye
  torch/transformers: activarlo degrada al léxico híbrido + VADER.

## Corrección Android 1.0.2 / Android 1.0.2 fix
- Una fuente ilegible o sin mensajes válidos ya no tumba las demás:
  se declara en el registro y en la tabla «Fuentes con error», y el
  resto se analiza y exporta. Solo si ninguna fuente sirve hay error,
  con el motivo real visible en la pantalla de Ejecución (no solo rc=1)
  y traceback completo en el registro/`log_consola.txt`.
- HTML sin lxml/html5lib (variante básica): parser de la biblioteca
  estándar, tabla o párrafos como mensajes.
- Word en básica: se detecta antes de ejecutar y se omite declarado
  (sin intento de pip en el móvil); HTML/Excel/PNG se generan.
- `.xls`/`.ods`/Parquet sin librería: mensaje bilingüe que dice qué
  falta y qué hacer, en vez del error críptico de pandas.
