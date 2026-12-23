# Biblio Pipeline v3.39.6 — Android + iOS

Repo único multiplataforma. Sube **el contenido de este ZIP a la raíz** del
repositorio (sin carpeta contenedora) y haz commit a `main`, o lanza los
workflows a mano en **Actions**.

Upload **the contents of this ZIP to the repository root** and push to
`main`, or run the workflows manually under **Actions**.

## Android (APK)
- Workflow **Compilar APK / Build APK**: dos variantes en paralelo
  (`completa` con gráficas/Word/redes y `basica` núcleo), artifacts
  `BiblioPipeline-APK-completa`, `BiblioPipeline-APK-basica` y logs
  `log-completa-completa` / `log-completa-basica`.
- Instala el `.apk` en Android 7.0+ arm64 permitiendo orígenes desconocidos.
- Sin scikit-learn/scipy/PyMuPDF/wordcloud: clustering, KMeans y MDS se
  omiten con fallback declarado en el informe. Sí van reportlab, plotly
  y thefuzz (auditoría de paridad 2026-12-22).

## iOS (app/IPA sin firmar)
- Workflow **Compilar iOS / Build iOS** (runner macOS, Briefcase + Toga,
  Python 3.11 con wheels iOS BeeWare: pandas 1.5.3, numpy 1.26.2,
  matplotlib 3.6.0). Artifact `BiblioPipeline-iOS-sin-firmar` con
  `.ipa` y `.app` **sin firmar** y log `log-completa-ios`.
- iOS no instala apps sin firmar. Firma con tu Apple ID:
  - **Cuenta gratuita**: AltStore o Sideloadly en un ordenador, o Xcode
    con tu Apple ID (Personal Team). La app caduca a los **7 días** y
    hay que reinstalarla; máximo 3 apps por dispositivo.
  - **Cuenta de desarrollador (99 USD/año)**: firma por **1 año**,
    TestFlight y App Store.
- Sin scikit-learn/scipy/PyMuPDF/wordcloud ni python-docx/lxml:
  clustering/KMeans/MDS se omiten y el Word se
  sustituye por `.md`, declarado en el informe. kivy-ios no tiene
  receta de pandas; por eso iOS usa Briefcase, que sí tiene wheel.

## Estructura / Layout
```text
.github/workflows/compilar_apk.yml   Android (Buildozer/Kivy)
.github/workflows/compilar_ios.yml   iOS (Briefcase/Toga, macOS)
main.py + pipeline.py                lanzador Android + pipeline v3.39.6
buildozer.spec, recipes/, constraints-build.txt, verificar_repo_apk.py
pyproject.toml + src/bibliopipeline/ lanzador iOS + pipeline v3.39.6 (idéntico)
verificar_ios.py
```

## Windows y Linux (ejecutables autónomos / standalone executables)
- Workflows **Compilar Windows / Build Windows** y **Compilar Linux /
  Build Linux** (PyInstaller onefile, Python 3.11, dependencias
  completas fijadas en `escritorio/requirements-escritorio.txt`,
  incluidas scikit-learn, scipy, PyMuPDF, reportlab, wordcloud y
  plotly). Artifacts `BiblioPipeline-Windows-x64`
  (`BiblioPipeline.exe` + SHA-256) y `BiblioPipeline-Linux-x64`
  (`BiblioPipeline` + SHA-256), con logs `log-completa-windows` /
  `log-completa-linux`.
- **Sin instalar nada**: ni Python ni dependencias en el equipo
  destino. Doble clic (o ejecutar sin argumentos) abre la GUI
  tkinter del propio pipeline, ES/EN/bilingüe; con argumentos es la
  CLI completa (`--help`, `--selftest`, análisis). En Windows se ve
  una consola detrás de la GUI: es el mismo fichero para GUI y CLI.
- **Suelo de compatibilidad honesto / honest compatibility floor**:
  Windows **10/11 de 64 bits** (Windows 7/8/8.1 no soportados:
  Python moderno ya no corre en ellos; no hay un `.exe` actual para
  «cualquier versión de Windows») y Linux **x86_64 con glibc ≥ 2.35**
  (Ubuntu 22.04+, Debian 12+, Fedora 36+; compilado en ubuntu-22.04
  para bajar el suelo). En Linux, si falta el permiso de ejecución:
  `chmod +x BiblioPipeline`.
- Sin sentence-transformers/transformers/torch locales (muy pesados);
  los embeddings densos van por Ollama/API (ver abajo) o TF-IDF+LSA
  declarado. / No local sentence-transformers/transformers/torch;
  dense embeddings run via Ollama/API (below) or stated TF-IDF+LSA.
- **Nothing to install**: no Python or dependencies on the target
  machine. Double-click (or run with no arguments) opens the
  pipeline's own tkinter GUI, ES/EN/bilingual; with arguments it is
  the full CLI. Windows floor is **64-bit Windows 10/11** (7/8/8.1
  unsupported); Linux floor is **x86_64, glibc ≥ 2.35**.

## Embeddings v3.39.6 (similitud conceptual, método 04)
- **Windows/Linux**: ventana completa de proveedores por país en la GUI
  tkinter del pipeline (clave enmascarada, no se guarda) y CLI
  `--embeddings-proveedor/-modelo/-pais`, `--definicion` repetible,
  `--definiciones fichero`, `--listar-proveedores-embeddings`.
  Proveedores: Ollama/LM Studio locales y OpenAI, Gemini, Mistral,
  Cohere, Voyage, Jina, Together, OpenRouter, Hugging Face y
  personalizado (catálogo 2026-12-22; verificar país y nivel gratis).
- **Android/iOS**: selector simple degradado — proveedor, modelo, país
  ISO y clave enmascarada (por `EMBEDDINGS_API_KEY`, nunca por argv ni
  guardada) más campo de definiciones (una por línea, `[es]`/`[en]`).
  Sin ventana por país, sin prueba de conexión y sin abrir la web de
  creación de clave: eso queda en escritorio/CLI. Ollama/LM Studio
  apuntan a `localhost` = el propio dispositivo; para un servidor en tu
  red local usa Opciones avanzadas (`--embeddings-ollama-url http://IP:11434`).
- Sin ninguna vía disponible, el método 04 degrada a coseno TF-IDF y el
  pipeline lo declara en el registro y el informe. A una API online solo
  se envían título + resumen + palabras clave truncados, nunca el PDF
  completo; la cuota y el coste son de tu plan.
- Embeddings need no new dependencies (urllib) on any platform.
