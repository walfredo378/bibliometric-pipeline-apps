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
Descarga el artifact `Sentimientos-APK-completa`, instala la APK
(permite «instalar aplicaciones desconocidas» si lo pide). Copia tus
archivos (exportación de WhatsApp `.txt`/`.zip`, CSV/JSON/Excel de
cualquier red) a **Descargas**, abre la app, añádelos con «Buscar en
Descargas», activa anonimizar si vas a compartir, y ejecuta. Los
resultados quedan en `Descargas/Sentimientos_<fecha>` (HTML, Excel,
Word y PNG). Si la completa no compilara, existe la variante
`basica` (sin Word/VADER).
Download the `Sentimientos-APK-completa` artifact and install the APK.
Copy your files (WhatsApp `.txt`/`.zip` export, CSV/JSON/Excel from
any network) to **Downloads**, add them in the app, optionally
anonymise, and run. Results land in `Download/Sentimientos_<date>`.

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
