# Sentimientos v4.0 — aplicaciones multiplataforma
# Sentimientos v4.0 — multiplatform apps

Análisis de sentimientos de **cualquier red social** y de **WhatsApp**
(chat entre dos personas o grupo), a partir de los archivos que ya
exportaste. El mismo `sentimientos.py` v4.0 en Windows, Linux,
Android e iOS. Paridad honesta por plataforma en
`PARIDAD_FUNCIONAL.md`; estructura de subida al repo en
`LEEME_subida.md`.
Sentiment analysis for **any social network** and **WhatsApp**
(one-to-one or group chat), from files you already exported. The same
`sentimientos.py` v4.0 on Windows, Linux, Android and iOS. Honest
per-platform parity in `PARIDAD_FUNCIONAL.md`; repo upload layout in
`LEEME_subida.md`.

## Windows
Descarga el artifact `Sentimientos-Windows-x64`, descomprime y ejecuta
`Sentimientos.exe` (Windows 10/11 64 bits, sin instalar nada). Sin
argumentos abre la GUI; también es CLI:
`Sentimientos.exe --headless --whatsapp "Grupo=chat.zip" --salida resultados\`
SmartScreen puede avisar por no estar firmado: «Más información →
Ejecutar de todas formas».
Download the `Sentimientos-Windows-x64` artifact, unzip and run
`Sentimientos.exe` (64-bit Windows 10/11, nothing to install). No
arguments opens the GUI; it is also a CLI. SmartScreen may warn
because it is unsigned: “More info → Run anyway”.

## Linux
Descarga `Sentimientos-Linux-x64`, y:
```bash
chmod +x Sentimientos
./Sentimientos            # GUI / GUI
./Sentimientos --selftest # autoprueba / self-test
```
x86_64 con glibc ≥ 2.35 (Ubuntu 22.04+, Debian 12+, Fedora 36+).

## Android
Descarga el artifact `Sentimientos-APK-completa`, descomprime el ZIP
e instala la APK de dentro (permite «instalar aplicaciones
desconocidas» si lo pide). Abre la app: la interfaz es la misma que en Windows
(1 · Redes, chats y archivos → 2 · Opciones de análisis →
3 · Ejecución → 4 · Carpeta de salida → Registro). Con
**«Añadir red/chat…»** (diálogo como el de Windows, con
«Examinar…») o **«Varios archivos…»** puedes navegar por todo el almacenamiento (accesos directos a
Descargas, Documentos y WhatsApp, subir nivel, marcar varios
archivos). La primera vez la app te pedirá activar «Permitir acceso
a todos los archivos» en Ajustes para poder ver tus carpetas; sin
ese permiso solo se ven algunas. Añade tus exportaciones (WhatsApp
`.txt`/`.zip`, CSV/JSON/Excel de cualquier red), ajusta el nombre de
cada fuente si quieres, activa anonimizar si vas a compartir, y
ejecuta. Los resultados quedan en `Descargas/Sentimientos_<fecha>`
(HTML, Excel, Word y PNG). Si la completa no compilara, existe la
variante `basica` (sin Word/VADER; HTML se lee con parser propio y una fuente ilegible no pierde las demás desde la 1.0.2).
Download the `Sentimientos-APK-completa` artifact, unzip it and
install the APK inside. Open the app: the interface matches Windows
(1 · Networks, chats & files → 2 · Analysis options →
3 · Execution → 4 · Output folder → Log). With
**“Add network/chat…”** (Windows-like dialog, with
“Browse…”) or **“Several files…”** you can browse the whole storage (shortcuts to Downloads, Documents and
WhatsApp, up one level, mark several files). The first time, the app
will ask you to enable “Allow access to all files” in Settings so it
can see your folders. Add your exports, optionally anonymise, and
run. Results land in `Download/Sentimientos_<date>`.

## iOS
El artifact `Sentimientos-iOS-sin-firmar` trae un IPA **sin firmar**:
fírmalo con tu Apple ID (Xcode, AltStore o Sideloadly). Con cuenta
gratuita la firma **caduca a los 7 días** y hay que reinstalar; con
cuenta de desarrollador dura 1 año/TestFlight. Copia tus archivos a
la carpeta de la app en **Archivos**, añádelos en la app y ejecuta;
los resultados quedan en esa carpeta (HTML, Excel y PNG; sin Word
en iOS, declarado).
The `Sentimientos-iOS-sin-firmar` artifact contains an **unsigned**
IPA: sign it with your Apple ID (Xcode, AltStore or Sideloadly). Free
accounts expire after **7 days**; developer accounts last 1
year/TestFlight. Copy files into the app folder in **Files**, add
them in the app and run; results stay there (HTML, Excel, PNG; no
Word on iOS, stated).

## Uso común / Common use
- Una fuente por archivo; si añades varias (p. ej. un grupo de
  WhatsApp + TikTok + Instagram) obtienes cada informe y la
  **comparativa** entre fuentes.
- WhatsApp: en el teléfono, chat o grupo → Exportar chat → guarda el
  `.txt`/`.zip` y selecciónalo. El nombre de la fuente es automático
  y editable.
- «Opciones avanzadas» acepta los argumentos CLI de
  `sentimientos.py --help` (p. ej. `--sin-png --ventana-respuesta 30`).
- Botón **Autoprueba** en todas las plataformas (`--selftest`).
