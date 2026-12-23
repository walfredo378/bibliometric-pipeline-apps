# Estructura exacta de subida al repo existente
# Exact upload layout for the existing repo

Destino: repo **`walfredo378/bibliometric-pipeline-apps`** (el mismo del
pipeline). El proyecto de Sentimientos va **bajo la carpeta
`sentimientos/`** y los workflows van en la **raíz**
`.github/workflows/` del repo (GitHub solo descubre workflows ahí).
No se toca nada del pipeline: sus workflows y ficheros quedan como
están; los de Sentimientos tienen nombres distintos y solo se disparan
con cambios en `sentimientos/**` o en su propio workflow
(`paths:`), además de `workflow_dispatch` manual.

## Qué fichero va dónde / What goes where

En la **raíz del repo** (junto a los workflows del pipeline):
```
.github/workflows/compilar_sentimientos_windows.yml   ← proyecto/.github/workflows/…
.github/workflows/compilar_sentimientos_linux.yml
.github/workflows/compilar_sentimientos_apk.yml
.github/workflows/compilar_sentimientos_ios.yml
```

Bajo **`sentimientos/`** (todo el resto del proyecto, tal cual):
```
sentimientos/
├── sentimientos.py                  (copia exacta de Sentiments4.py v4.0)
├── main.py                          (lanzador Android Kivy)
├── buildozer.spec
├── constraints-build.txt
├── pyproject.toml                   (Briefcase iOS)
├── LICENSE.txt
├── verificar_repo_apk.py
├── verificar_ios.py
├── LEEME.md
├── LEEME_subida.md
├── PARIDAD_FUNCIONAL.md
├── recipes/                         (recetas locales p4a probadas)
│   ├── Pillow/  contourpy/  kivy/  kiwisolver/
│   └── lxml/    matplotlib/  numpy/  pandas/
├── escritorio/
│   ├── lanzador_escritorio.py
│   ├── Sentimientos.spec
│   ├── requirements-escritorio.txt
│   └── verificar_escritorio.py
└── src/sentimientos/
    ├── __init__.py
    ├── __main__.py                  (lanzador iOS Toga)
    └── sentimientos.py              (copia exacta, idéntica a la de arriba)
```

## Reglas que los workflows ya cumplen / Rules already honoured
- Todos los pasos operativos usan `working-directory: sentimientos`
  (APK: `dir=sentimientos` fijo en el paso «Localizar el proyecto»).
- Cachés y artifacts con rutas `sentimientos/…` y nombres propios
  (`Sentimientos-Windows-x64`, `Sentimientos-Linux-x64`,
  `Sentimientos-APK-completa|basica`, `Sentimientos-iOS-sin-firmar`,
  logs `log-sentimientos-*`): no pisan los artifacts del pipeline.
- Preflight fail-fast en cada workflow (verificadores + py_compile)
  antes de instalar/compilar; log completo como artifact siempre.
- Ningún workflow referencia rutas del pipeline (`pipeline.py`,
  `BiblioPipeline`, …): verificado por grep en local.

## Orden sugerido / Suggested order
1. Subir `sentimientos/` completa y los 4 workflows en un mismo commit.
2. Lanzar primero Windows y Linux (rápidos), luego iOS y por último la
   APK (la más larga; variante `basica` en paralelo como respaldo).
3. Si algo falla, descargar el artifact `log-sentimientos-*` de esa
   corrida: trae el log completo, no solo el fragmento del error.
