#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
nicho_pipeline_v1.py  ·  v1.6.5 CANÓNICA (clasificación y nicho en 3 niveles: área > subárea > especialidad, T65-T70, taxonomía curada bilingüe exportable/importable, 27-12-2026) sobre v1.6.4 CANÓNICA (búsqueda solo por nombre completo + cronología temática redactada + informe ES→EN con foto/índices/fuentes + cienciometría ampliada T56-T64, 27-12-2026) sobre v1.6.3 CANÓNICA (botón GUI para HTML de Google Académico + bibliografía BibTeX/RIS/CSV estructurada, 27-12-2026) sobre v1.6.2 CANÓNICA (consolida v1.6.1 + parche OpenAlex institucional de 2026-12-27: User-Agent ASCII «+academic», conceptos OpenAlex desde x_concepts o topics, obras institucionales por filter=institutions.id) sobre v1.6.1 (correcciones de auditoría sobre v1.6.0.1: obras ORCID de 4 tuplas, Rao-Stirling en [0,1], homónimos en T54, motivo T54 veraz, similitud coseno T27/G11 calculada, anti-inyección de fórmulas Excel/CSV, rangos T01-T54) — base v1.5.0 (DETECTOR DE NICHOS DE CONOCIMIENTO · perfiles académicos de autores e
instituciones · 26-12-2026) — primer lanzamiento.

>>> v1.6.4: CANÓNICA 27-12-2026 — CORRECCIÓN FUNDAMENTAL pedida por Walfredo tras tres informes
    con perfiles pegados y 0 obras recuperadas (nichos genéricos «superior»/«virtual»/«desarrollo»,
    veredicto sin_evidencia, sin cronología): (1) BÚSQUEDA SOLO POR NOMBRE COMPLETO (GUI visible al
    abrir en Datos y CLI --nombre/--name): OpenAlex (authors search + works paginados), ORCID
    (expanded-search + works), Semantic Scholar (author search + papers paginados), Crossref
    (query.author con filtro fuerte), Europe PMC y Google Académico solo por la vía directa ya
    existente con bloqueo declarado; desambiguación con puntuación explicable y homónimos
    descartados con motivo (ambigüedad: pregunta en GUI/CLI interactivo, si no elige el mejor y lo
    declara); TODOS los artículos recuperables paginando con tope declarado de 1000 por fuente,
    deduplicación por DOI/título tras enriquecer, detalle por obra (autores, año, revista, citas y
    su fuente, DOI, resumen, keywords/topics, OA, percentil, posición, instituciones/países, ODS);
    disciplina 429 (se para ese proveedor y se sigue con los demás, declarado). Perfil pegado/
    fichero con nombre y sin obras fechadas se ENRIQUECE automáticamente por búsqueda
    (--sin-buscar-autores / casilla GUI para desactivarlo). (2) NICHO OPERANTE: términos genéricos
    solos penalizados a fondo, áreas temáticas con evidencia de obras y línea base de campo desde
    topics OpenAlex cuando existe. (3) CRONOLOGÍA DETALLADA Y REDACTADA año × área (T58) con
    narrativa determinista ES/EN por fases e hitos, visible en Word/PDF sin exigir LLM, más gráfica
    G25 año×área. (4) INFORME REORDENADO: PARTE I en ESPAÑOL completo y PARTE II en inglés (también
    el bilingüe de mensajes/cabeceras pasa a español primero); al inicio foto pública del perfil si
    se obtuvo lícitamente (o recuadro declarado + --foto/selector), tabla de índices cienciométricos
    (T56), método y tras él «Fuentes de información / Information sources» (T59: todos los sitios
    consultados por autor, incluidos bloqueos/429). (5) CIENCIOMETRÍA AMPLIADA (informe de
    funcionalidades añadidas aparte): artículos más citados top-20 y áreas desde ellos vs corpus
    (T57), impacto normalizado por campo/año top-10 %/top-1 %, núcleo h, Gini/concentración,
    velocidad de citas recientes (T60), coautoría/colaboración internacional/posición/intermediación
    (T61), revistas núcleo Bradford/diversidad/OA/DOI (T62), trayectoria quinquenal y emergencia
    temática (T63) y perfil institucional (SI por macroárea, excelencia, concentración 50 %,
    diversidad, ODS) (T64). Tablas T01-T70. Sin funcionalidades eliminadas; tres opciones entre
    profesores, botón Scholar HTML y BibTeX/RIS/CSV intactos.
>>> v1.6.3: CANÓNICA 27-12-2026 — (1) BOTÓN GUI «Añadir HTML de Google Académico…»
    (y carpeta) en la pestaña Datos: las páginas de la búsqueda de autores de una
    universidad guardadas desde el navegador (Ctrl+S / Guardar como) entran en la cola
    como fuente scholar_html, se pueden quitar y alimentan cfg.scholar_html igual que
    el CLI --scholar-html; sin URL institucional asociada se avisa qué falta en vez de
    ignorarlas en silencio. (2) BIBLIOGRAFÍA EXPORTADA BibTeX/RIS/CSV (p. ej. de Google
    Académico o un gestor bibliográfico) como fuente estructurada: CLI
    --bibliografia/--bibliography, detección por extensión en --ficheros (.bib/.ris/
    .csv/.tsv) y botón GUI «Añadir bibliografía BibTeX/RIS/CSV…»; parsers puros sin
    dependencias nuevas (llaves anidadas y acentos LaTeX básicos en BibTeX, etiquetas
    RIS, cabeceras ES/EN y delimitador , ; o tabulador en CSV, utf-8-sig/latin-1).
    Cada fichero es un perfil autor con obras estructuradas (título, autores, año,
    revista, resumen, palabras clave, DOI y citas si el fichero las trae) que alimentan
    cronología/veredicto/T54/T55; registros leídos/omitidos con motivo en el registro.
    Sin funcionalidades eliminadas; las tres opciones entre profesores de v1.6.2 y el
    --scholar-html de CLI quedan intactos.
>>> v1.6.2: CANÓNICA 27-12-2026 — consolida la v1.6.1 corregida de auditoría y el parche
    OpenAlex institucional probado el mismo día (selftest 83/83). (1) User-Agent ASCII
    «+academic» en vez de «+académico», cuyo acento rechazaba un proxy estricto y hacía
    fallar las peticiones a OpenAlex aunque el presupuesto estuviera disponible.
    (2) Nuevo _oa_conceptos(): la API actual de OpenAlex devuelve x_concepts vacío y
    topics con datos; se usa x_concepts si viene y, si no, topics (peso = count),
    aplicado a institución, autor y autores de muestra, para que el perfil institucional
    y la línea base de campo no queden sin conceptos. (3) Obras recientes de la
    institución por filter=institutions.id:I… en vez de buscar la cadena de afiliación
    en bruto, que podía traer obras de instituciones homónimas. Sin funcionalidades
    eliminadas; el original v1.6.0.1 y la v1.6.1 entregada quedan intactos como historia.
    Además: fuera el parámetro mailto de las URL de OpenAlex (el polite pool terminó y
    sin clave descuenta doble presupuesto) y los fallos de autores/obras institucionales
    ya se registran con su causa en vez de dejar 0 autores/0 obras en silencio.
    (4) TRES OPCIONES INDEPENDIENTES ENTRE PROFESORES (peticiones de Walfredo,
    27-12-2026): entrar varios autores ya NO obliga a nada entre ellos. El script ofrece
    por separado, en la pestaña Datos del GUI y en CLI, (a) COMPARAR autores
    (--comparar-autores/--compare-authors): métricas relativas entre personas
    (especificidad entre pares, SI contra el resto del lote, similitud/ranking entre
    autores T14/T26-T28/T37/T38, veredicto dependiente del lote); (b) EXPLORAR ÁREAS
    COMUNES / puntos de contacto (--areas-comunes/--common-areas): temas compartidos,
    convergencias y puentes temáticos en la nueva T55 y su sección en Word/PDF, SIN
    comparar ni rankear personas y sin lenguaje de ganador/perdedor; y (c) TAREAS ENTRE
    VARIOS T54 (--tareas-entre-varios/--joint-tasks): propuestas conjuntas, activables
    con comparar=no apoyándose en las áreas comunes, y desactivables aunque se compare
    o se exploren áreas comunes. Cada opción vale {preguntar,si,no} (ask/yes/no);
    defecto «preguntar»: en uso interactivo se pregunta y en no interactivo NO se
    activa, declarándolo en registro, LEEME, manifiesto, T39 e informes («no
    solicitado / not requested»). Si tareas=sí pero áreas=no, el cálculo interno de
    temas compartidos necesario para proponer la tarea se hace, pero la salida se
    limita a las tareas y su motivo, declarando esa dependencia. Con comparar=no cada
    autor se analiza individualmente (régimen unico por persona, línea base
    propio/campo, sin SI de lote). No se desactiva el análisis institucional
    (convergencia/masa crítica, ranking por macroáreas T50-T53, tareas «Universidad»)
    ni la consistencia entre perfiles de la MISMA persona. Límite declarado: las tablas
    agregadas del corpus aportado (vocabulario global, temas, co-ocurrencia de términos)
    describen el conjunto de documentos y no comparan personas ni alimentan el nicho o
    el veredicto individual. Tablas T01-T55 desde esta versión.
>>> v1.5.0: UNIVERSIDADES — CORRECCIONES SEGÚN PRUEBAS REALES 26-12-2026 — (1) GOOGLE ACADÉMICO:
    parser robusto a los formatos actuales de la búsqueda de autores (bloques gsc_1usr, gs_scl,
    gs_ai_t y troceo por gs_ai_name), paginación tanto por el enlace «Siguiente» como por el BOTÓN
    gs_btnPR (cursor after_author con escapes \x3d), las URL con before_author se normalizan a la
    primera página y, si la página llega (HTTP 200) pero NO se reconoce ningún autor, se guarda el
    HTML en diagnostico/ y se explica la causa; nueva opción --scholar-html para IMPORTAR páginas
    guardadas desde el navegador (Guardar como…) y obtener la lista completa aunque Google bloquee
    el script. (2) ORCID: la búsqueda por afiliación se amplía con la consulta text: (1223+1012
    registros para «Universidad de Matanzas»), la afiliación de cada candidato ORCID se VERIFICA en
    sus employments/educations con variantes ES/EN («University of Matanzas»), los ORCID indicados
    por el usuario (--orcid) se INTEGRAN en la lista unificada con prioridad y sin duplicar perfiles,
    y el sondeo cuenta obras y verifica afiliación en la misma pasada; los registros sin la
    universidad verificada quedan SOLO LISTADOS (T50) y no entran en los perfiles profundos.
    (3) RANKING POR ÍNDICE h Y MACROÁREAS: cada investigador se asigna a UNA macroárea
    universitaria (11 grandes áreas ES/EN + código UNESCO de nivel 1; p. ej. «Administración de
    empresas») y el ranking de cada área ordena POR ÍNDICE h (Google Académico; a falta de h,
    citas/obras calculadas), con top 1 histórico y del año en curso (T51), ranking completo (T52)
    y la asignación de áreas con su evidencia (T53); G24 adaptada.
    (4) INFORME REESTRUCTURADO: PARTE I — INFORME COMPLETO EN INGLÉS y después PARTE II — INFORME
    COMPLETO EN ESPAÑOL (Word y PDF), con sección «Cómo leer este informe» (lenguaje llano + mapa
    de tablas T01-T54), ficha completa POR AUTOR (datos de disponibilidad, cronología obra por obra,
    PALABRAS CLAVE separadas de COAUTORES, obras, veredicto en lenguaje llano) y resumen del método
    reescrito sin tecnicismos (el detalle técnico queda en el anexo/tablas).

>>> v1.4.0: UNIVERSIDADES — UNIFICACIÓN DE PERFILES Y RANKING POR ÁREAS 26-12-2026 — con una URL de
    BÚSQUEDA institucional (view_op=search_authors&mauthors=universidad+…) el script RECORRE TODAS
    LAS PÁGINAS de autores (enlace «Siguiente» de Google Académico; lista completa también vía
    OpenAlex u ORCID por afiliación cuando Google bloquea), UNIFICA los perfiles de Google
    Académico + ResearchGate + ORCID (+ OpenAlex si se conoce el ID) de CADA investigador en un
    solo perfil por persona, y calcula el RANKING TOP 1 de cada área universitaria (UNESCO CCDE)
    con las obras del AÑO EN CURSO y del HISTÓRICO: tablas T50 (lista completa de investigadores),
    T51 (top 1 por área) y T52 (ranking completo por área), gráfica G24 y nueva sección en los
    informes Word/PDF. Parámetros nuevos: --tope-investigadores (40 por defecto; la LISTA siempre
    es completa), --tope-paginas-scholar (50) y --sin-unificar.

>>> v1.3.1: BÚSQUEDAS DE AUTORES INSTITUCIONALES DE GOOGLE ACADÉMICO 26-12-2026 — las URL de
    tipo «citations?view_op=search_authors&mauthors=universidad+de+…» (la vía INSTITUCIONAL de
    Google Académico) se reconocen y se procesan como fuente institucional: primero descarga
    directa de la página (autores, afiliación, intereses, citas); si Google la bloquea (CAPTCHA/403,
    típico desde redes de servidores), el perfil de la institución se RECONSTRUYE en OpenAlex con
    la misma consulta (conceptos, autores por líneas temáticas, obras recientes). Perfil de autor
    «citations?user=…» sin cambios (descarga directa → nombre vía Wikidata/Bing/DuckDuckGo/pista →
    reconstrucción con Semantic Scholar/Crossref/ORCID).

>>> v1.3.0: EVALUACIÓN DE EXISTENCIA DE NICHO EN LOS CUATRO REGÍMENES 26-12-2026 (bloque V1-J; ver
    más abajo) — «¿posee realmente un nicho académico?» con SI relativo, línea base por régimen,
    mapa de Callon, persistencia, Mann-Kendall puro, Rao-Stirling, convergencia institucional y
    consistencia entre perfiles: tablas T47-T49 y gráfica G23 nuevas; párrafo interpretativo del
    veredicto con el motor LLM (V1-L) marcado para verificación humana <<<<

>>> v1.2.0: ANÁLISIS CRONOLÓGICO DEL NICHO + MOTOR LLM CON API KEY Y URL DEL SERVICIO 26-12-2026
    (bloques V1-C y V1-L; ver más abajo) — tablas T43-T46 y gráficas G21-G22 <<<<

>>> v1.0.0: VERSIÓN INICIAL 26-12-2026 (interfaz, motor de análisis y entregables al estilo del
    bibliometric_pipeline; ver bloques V1-N, V1-M, V1-E y V1-S) <<<

  · V1-C (CRONOLOGÍA, v1.2.0): análisis cronológico del nicho PERTINENTE Y VIABLE porque las fuentes con
    metadatos (Semantic Scholar, Crossref, ORCID, OpenAlex, Scopus) aportan el AÑO de cada obra. Parte
    estadística (siempre disponible con obras fechadas): T43 (emergencia, año pico, último año y tendencia
    de cada concepto), T44 (fases por terciles cronológicos con divergencia 1 − Jaccard entre fases),
    G21 (evolución término-año) y G22 (obras por fase). Parte semántica (OPCIONAL, motor LLM [V1-L]):
    T45 (definiciones de los conceptos clave y su rol en el nicho), T46 (aportes por obra con tipo:
    teórico/metodológico/aplicado/revisión), síntesis de fases/evolución/hitos en la sección 6 del Word y 3
    del PDF. Contenido interpretativo marcado para verificación humana; sin motor la corrida sigue completa
    en lo estadístico.
  · V1-J (JUICIO DEL NICHO, v1.3.0): la pregunta «¿posee realmente un nicho académico?» se responde en
    LOS CUATRO REGÍMENES (unico, varios, instituciones, auto) con once funciones puras y documentadas:
    SI relativo = (X_s/X_T)/(N_s/N_T) frente a una LÍNEA BASE POR RÉGIMEN (resto del lote, conceptos de
    campo OpenAlex o «propio» no comparable), selectividad/amplitud del autor (S y A), diversidad de
    Rao-Stirling con cuadrantes (nicho fuerte/multi-nicho/mainstream/fragmentado), mapa estratégico de
    Callon por clúster (densidad y centralidad, cuadrantes nicho/motor/básico/emergente), test de
    Mann-Kendall PURO (sin scipy) con corrección por empates, persistencia temporal del nicho (>= 0,6),
    trayectoria exploración→explotación, CONVERGENCIA INSTITUCIONAL por masa crítica (>= 3 autores y
    >= 20 % de la plantilla) y CONSISTENCIA ENTRE PERFILES del mismo autor (>= 60 % = señal fuerte).
    El VEREDICTO (fuerte/moderado/emergente/débil/sin_evidencia) combina tres condiciones —continuidad,
    distinción e impacto— y NUNCA cuenta un None como TRUE: si faltan datos, se declara en «razones»
    (T47), con T48 (nichos institucionales), T49 (consistencia entre perfiles), G23 (mapa de Callon) y
    un párrafo interpretativo opcional del motor LLM marcado para verificación humana.
  · V1-L (MOTOR LLM OPCIONAL, v1.2.0): como en el analizador semántico de referencia, el script PIDE LA
    API KEY del modelo a utilizar (pestaña Parámetros → «Motor LLM» con prueba de conexión real; CLI
    --llm + --api-key o petición por teclado con getpass; variables NICHOS_API_KEY o del proveedor,
    p. ej. GROQ_API_KEY) y acepta la URL DEL SERVICIO (--api-url o campo del GUI) igual que las
    URLs de los backends del analizador adjunto: Ollama (http://localhost:11434), LM Studio
    (http://localhost:1234/v1) y compatibles OpenAI (Groq, OpenRouter, Cerebras, NVIDIA, SambaNova,
    Mistral, Together, xAI) además de Anthropic y Gemini. La clave NUNCA se escribe en log,
    manifiesto ni informes; a la API solo viajan títulos/años/revistas/términos del nicho.

v1.0.0 (DETECTOR DE NICHOS DE CONOCIMIENTO · 26-12-2026 · inspirado en bibliometric_pipeline_v3.40.0:
        misma filosofía de interfaz tkinter bilingüe, mismo motor de mensajes, mismos entregables
        CSV/Excel/Word/PDF y mismo estilo de validación --selftest)

  · ENCARGO: «crear un script que detecte el nicho de conocimiento de un autor a partir de la entrada de
    varios perfiles de la misma persona, y también detectar el nicho de conocimientos de una institución
    a partir de varios de sus perfiles académicos» · fuentes: texto pegado a mano, conjunto de URLs,
    IDs de ORCID, ResearchGate, LinkedIn «todos los posibles» · diferenciar si se quiere UN ÚNICO AUTOR,
    VARIOS AUTORES o VARIAS INSTITUCIONES · para cada caso calcular la mayor cantidad de estadísticas
    posibles y los nichos en diversos formatos de tablas y gráficas guardados en un PDF y un Word que se
    guarden en una carpeta con nombre de la fecha · interfaz parecida al bibliometric_pipeline.

  · V1-N (NICHOS): el nicho de conocimiento se calcula con un SCORE de términos compuesto por cuatro
    componentes: (1) peso TF-IDF del término en los documentos del perfil; (2) CONSISTENCIA: en cuántos
    perfiles de la misma entidad aparece el término (los nichos reales se repiten en varios perfiles;
    un término presente solo en un perfil es un tema puntual); (3) ESPECIFICIDAD: qué tan distintivo es
    el término frente a los demás perfiles del análisis (modo varios autores / instituciones); y
    (4) LONGITUD: los n-gramas largos («minería de datos», «cell cycle checkpoint») son más informativos
    que unigramas genéricos. Términos académicos genéricos («investigación», «study», «universidad») se
    penalizan con una lista curada. El nicho principal es el término/n-grama con mayor score; los
    secundarios, los siguientes, agrupados por afinidad semántica (co-ocurrencia).
  · V1-M (MODOS): «Un autor» (todos los perfiles se funden en UNA entidad; avisa si los nombres difieren),
    «Varios autores» (desambiguación por ORCID exacto, si no por nombre normalizado + afiliación con
    Jaccard >= 0.6), «Instituciones» (cada perfil/ID es una institución; en OpenAlex se recogen además
    conceptos, autores y obras recientes de la institución) y «Automático» (el tipo se infiere de cada
    fuente). Un nicho institucional = tema donde CONVERGEN varios autores (masa crítica).
  · V1-E (ENTRADAS): texto pegado (bloques separados por líneas «----» o cabeceras «PERFIL:/PROFILE:»;
    las líneas que son SOLO URLs se enrutan automáticamente a la adquisición), ficheros .txt/.md, IDs
    de ORCID (API pública v3.0: datos personales, biography, afiliaciones, palabras clave, obras —
    títulos, revistas, años), IDs/URLs de OpenAlex de autor y de institución (obras con resumen
    reconstruido desde abstract_inverted_index, conceptos y keywords), URLs arbitrarias de webs
    académicas e institucionales (descarga + extracción de texto), ResearchGate (intento directo; el
    anti-bot devuelve 403 y se avisa con la sugerencia de pegar el texto), GOOGLE ACADÉMICO [V1-G]:
    URL de perfil de cualquier TLD («scholar.google.…/citations?user=ID»); primero se intenta la
    descarga directa del HTML (nombre, afiliación, correo, intereses, citas, h, i10 y hasta 400
    obras paginando); si Google la bloquea (CAPTCHA/403, típico desde redes de servidores), se
    resuelve el NOMBRE del autor con el ID (Wikidata P4012 → Bing → DuckDuckGo → pista de nombre
    opcional del usuario: CLI --nombre-hint o campo del GUI) y se RECONSTRUYE el perfil con las
    obras de Semantic Scholar, Crossref y ORCID; si nada funciona, se aborta con FALLO.txt bilingüe
    y sugerencias concretas, sin generar entregables vacíos. Scopus por AU-ID con clave Elsevier y
    LinkedIn DESCARTADO POR DISEÑO: sus condiciones de uso no permiten el raspado automatizado; se
    registra un aviso bilingüe y se sugiere pegar el texto. Desambiguación: ORCID como ancla;
    nombre+afiliación en su defecto (Jaccard 0.6).
  · V1-A (ANÁLISIS): tokenización ES/EN con acentos, lematización ligera (reglas ES + plurales EN),
    unigramas/bigramas/trigramas, TF-IDF puro en Python (siempre disponible) y scikit-learn
    (TF-IDF + NMF + PCA) cuando está instalado; co-ocurrencia, similitud coseno, Jaccard, diversidad
    Shannon/Simpson/TT, temas NMF (o clústeres por co-ocurrencia sin sklearn), taxonomía con mapeo a
    UNESCO (CCDE 2020, ~26 campos) y ANZSRC Fields of Research (~24 divisiones) por solapamiento de
    términos, y EMBEDDINGS OPCIONALES por las mismas vías del bibliometric_pipeline: Ollama local,
    API compatible con OpenAI (OpenAI, Gemini, Mistral, Voyage, Jina, Together, OpenRouter, LM Studio,
    Hugging Face o personalizado), sentence-transformers local, con degradación declarada a coseno
    TF-IDF y caché en disco (tempfile/nicho_cache) — nunca se rompe la corrida.
  · V1-S (SALIDAS): carpeta «AAAA-MM-DD_HHMM_Nichos» (nombre de la fecha; sufijo -2, -3 si existe),
    con 49 TABLAS numeradas (CSV utf-8-sig), libro Excel consolidado, ~23 GRÁFICAS PNG, informe Word
    (.docx) e informe PDF con TODAS las tablas y TODAS las gráficas incrustadas + lecturas automáticas
    bilingües, LEEME.txt, manifiesto JSON (parámetros y hash del corpus) y ejecucion.log. Si la
    adquisición NO consigue ningún perfil la corrida aborta: se escribe FALLO.txt bilingüe con el
    diagnóstico y las sugerencias, y NO se generan tablas ni informes vacíos.
  · V1-I (INTERFAZ): GUI tkinter con las MISMAS secciones del bibliometric_pipeline: cabecera, botones
    Ejecutar/Cancelar/Ayuda, selector «Idioma / Language» con efecto inmediato (bilingüe «inglés ‖
    español» con el español primero [v1.6.4] — y en los widgets «español encima, inglés debajo»—, español o
    inglés), pestañas Datos / Parámetros / Progreso / Resultados / Registro, trabajo en hilo de fondo
    con barra de progreso y árbol de pasos, registro retraducible en vivo, y CLI completa (--idioma
    bilingue|es|en, NICHOS_IDIOMA en el entorno). Motor de mensajes msg_idioma idempotente que nunca
    lanza; desempate determinista _mc_det para resultados reproducibles entre ejecuciones.
  · V1-V (VALIDACIÓN): --selftest con ~75 pruebas sobre las funciones puras (tokenización, lematización,
    score de nicho, desambiguación, taxonomías, diversidad, motor bilingüe, parsers, carpeta con fecha,
    degradación sin sklearn y generación real de entregables en carpeta temporal cuando hay
    dependencias); las pruebas que requieren componentes opcionales se OMITEN con motivo, como en el
    bibliometric_pipeline.

USO
  Sin argumentos abre la interfaz gráfica. En consola:
    python nicho_pipeline_v1.py --autor unico --orcid 0000-0002-1825-0097 --pegado perfil.txt
    python nicho_pipeline_v1.py --autor varios --pegado a1.txt a2.txt --orcid 0000-0001-... ,0000-0003-...
    python nicho_pipeline_v1.py --autor instituciones --openalex-institucion I123456789 I987654321
    python nicho_pipeline_v1.py --url https://web-institucional/departamento --researchgate perfil
    python nicho_pipeline_v1.py --scopus-autor 57200123456 --scopus-key SU_CLAVE
    python nicho_pipeline_v1.py --idioma en --embeddings api --embeddings-proveedor openai --embeddings-api-key ...
    python nicho_pipeline_v1.py --llm groq --api-key SU_CLAVE          # definiciones y aportes (T45/T46)
    python nicho_pipeline_v1.py --llm ollama --api-url http://localhost:11434 --modelo llama3.1:8b
  Variable de entorno NICHOS_IDIOMA (bilingue|es|en) como en BIBLIO_IDIOMA.

DEPENDENCIAS
  Obligatorias: ninguna (el núcleo analítico es Python puro). Recomendadas: pandas, numpy,
  scikit-learn, matplotlib, python-docx, reportlab, openpyxl, requests, beautifulsoup4.
  Sin pandas/word/pdf/excel el script SIGUE funcionando: tablas en CSV puro, informe Word y PDF
  generados con los módulos disponibles y avisos declarados; el selftest lo verifica.
"""

import argparse
import csv
import hashlib
import html as _html
import io
import itertools
import json
import math
import os
import platform
import queue as _queue
import re
import sys
import tempfile
import threading
import time
import traceback
import unicodedata
import urllib.parse
import webbrowser
from collections import Counter, OrderedDict
import dataclasses
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

# ------------------------------------------------------------------ dependencias opcionales
try:
    import pandas as pd
    HAVE_PANDAS = True
except Exception:  # noqa: BLE001
    HAVE_PANDAS = False
try:
    import numpy as np
    HAVE_NUMPY = True
except Exception:  # noqa: BLE001
    HAVE_NUMPY = False
try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.decomposition import NMF, PCA
    HAVE_SKLEARN = True
except Exception:  # noqa: BLE001
    HAVE_SKLEARN = False
try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.font_manager as _fm
    HAVE_MPL = True
except Exception:  # noqa: BLE001
    HAVE_MPL = False
try:
    import docx
    from docx.shared import Cm as _Cm, Pt as _Pt
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    HAVE_DOCX = True
except Exception:  # noqa: BLE001
    HAVE_DOCX = False
try:
    import reportlab
    from reportlab.lib.pagesizes import A4 as _A4
    from reportlab.lib.units import cm as _cm
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.enums import TA_LEFT, TA_CENTER
    from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                    Image as RLImage, PageBreak, KeepTogether)
    HAVE_RL = True
except Exception:  # noqa: BLE001
    HAVE_RL = False
try:
    import openpyxl
    HAVE_XLSX = True
except Exception:  # noqa: BLE001
    HAVE_XLSX = False
try:
    import requests
    HAVE_REQ = True
except Exception:  # noqa: BLE001
    HAVE_REQ = False
try:
    from bs4 import BeautifulSoup
    HAVE_BS4 = True
except Exception:  # noqa: BLE001
    HAVE_BS4 = False

VERSION = "1.6.5"
NOMBRE_APP = "nicho_pipeline"
FEC_DOC = "26-12-2026"
_SEP_IDIOMA = " ‖ "

# ------------------------------------------------------------------ motor bilingüe [V1-I]
_IDIOMA_MODOS = ("bilingue", "es", "en")
_ESTADO_IDIOMA = {"modo": "bilingue", "origen": "defecto"}


def _modo_normalizado(valor):
    """Normaliza un modo de idioma (alias en/lang/bilingual incluidos); None si no es válido."""
    if valor is None:
        return None
    v = str(valor).strip().lower()
    alias = {"bilingue": "bilingue", "bilingüe": "bilingue", "bilingual": "bilingue", "bi": "bilingue",
             "en": "en", "english": "en", "ingles": "en", "inglés": "en", "es": "es", "spanish": "es",
             "español": "es", "espanol": "es"}
    return alias.get(v)


def normalizar_comparar_autores(valor):
    """[v1.6.2] Elección de comparación entre autores individuales: preguntar|si|no
    (alias ask/yes/true/sí incluidos). Valor no reconocido → «preguntar» (nunca compara
    por defecto sin que el usuario lo elija)."""
    v = str(valor or "").strip().lower()
    if v in ("si", "sí", "yes", "true", "1", "comparar"):
        return "si"
    if v in ("no", "false", "0", "no-comparar", "sin-comparar"):
        return "no"
    return "preguntar"


def resolver_comparacion_autores(eleccion, n_autores, preguntar=None):
    """[v1.6.2] (comparar: bool, origen) para la comparación entre PERSONAS distintas.
    Con menos de 2 autores no aplica. «si»/«no» explícitos mandan; «preguntar» usa el
    callback interactivo si existe y, si no hay forma de preguntar (no interactivo),
    el defecto es NO comparar. Pura salvo el callback."""
    if not n_autores or int(n_autores) < 2:
        return False, "no_aplica"
    e = normalizar_comparar_autores(eleccion)
    if e == "si":
        return True, "elegida_si"
    if e == "no":
        return False, "elegida_no"
    if preguntar is not None:
        try:
            return (True, "preguntada_si") if preguntar() else (False, "preguntada_no")
        except Exception:  # noqa: BLE001 — si preguntar falla, no se compara sin elección
            return False, "defecto_no_interactivo"
    return False, "defecto_no_interactivo"


_OPCIONES_ENTRE_PROFESORES = ("comparar_autores", "explorar_areas_comunes", "tareas_entre_varios")


def _opcion_ctx(ctx, clave):
    """[v1.6.2] ¿Está activada esta opción independiente entre profesores en la corrida?"""
    v = getattr(ctx, clave, None)
    if isinstance(v, bool):
        return v
    return normalizar_comparar_autores(getattr(getattr(ctx, "cfg", None), clave, "")) == "si"


def _estado_opcion(ctx, clave):
    if _n_autores_ctx(ctx) < 2:
        return "no aplica / not applicable"
    origen = (getattr(ctx, "opciones_origen", None) or {}).get(clave, "")
    return ("sí, solicitado / yes, requested" if _opcion_ctx(ctx, clave)
            else "no solicitado / not requested") + f" ({origen})"


def _declaracion_opciones(ctx):
    """[v1.6.2] (es, en) con el estado de las tres opciones independientes."""
    if _n_autores_ctx(ctx) < 2:
        return ("Opciones entre profesores (comparar autores / áreas comunes / tareas entre "
                "varios): no aplican (menos de dos autores individuales).",
                "Between-researcher options (author comparison / common areas / joint tasks): "
                "not applicable (fewer than two individual authors).")
    def est(clave, es, en):
        on = _opcion_ctx(ctx, clave)
        return (f"{es}: {'sí, solicitado' if on else 'no solicitado'}",
                f"{en}: {'yes, requested' if on else 'not requested'}")
    partes = [est("comparar_autores", "Comparar autores", "Author comparison"),
              est("explorar_areas_comunes", "Áreas comunes/puntos de contacto",
                  "Common areas/contact points"),
              est("tareas_entre_varios", "Tareas entre varios", "Joint tasks")]
    dep_es = (" (las tareas conjuntas usan internamente los temas compartidos aunque el "
              "informe de áreas comunes no se pidiera)" if _opcion_ctx(ctx, "tareas_entre_varios")
              and not _opcion_ctx(ctx, "explorar_areas_comunes") else "")
    dep_en = (" (joint tasks use shared topics internally even though the common-areas "
              "report was not requested)" if _opcion_ctx(ctx, "tareas_entre_varios")
              and not _opcion_ctx(ctx, "explorar_areas_comunes") else "")
    return ("Opciones entre profesores — " + "; ".join(a for a, _ in partes) + "." + dep_es,
            "Between-researcher options — " + "; ".join(b for _, b in partes) + "." + dep_en)


def _comparar_autores_ctx(ctx):
    """[v1.6.2] ¿Esta corrida compara personas distintas? Lee lo resuelto en el contexto
    (o la elección explícita de la configuración si aún no se resolvió)."""
    v = getattr(ctx, "comparar_autores", None)
    if isinstance(v, bool):
        return v
    return normalizar_comparar_autores(getattr(getattr(ctx, "cfg", None), "comparar_autores", "")) == "si"


def _n_autores_ctx(ctx):
    return sum(1 for e in (getattr(ctx, "entidades", None) or [])
               if str((e or {}).get("tipo", "autor")) == "autor")


def _declaracion_comparacion(ctx):
    """[v1.6.2] (es, en) de la declaración de comparación para registro/LEEME/informes."""
    if _n_autores_ctx(ctx) < 2:
        return ("Comparación entre autores: no aplica (menos de dos autores individuales).",
                "Author comparison: not applicable (fewer than two individual authors).")
    if _comparar_autores_ctx(ctx):
        return ("Comparación entre autores: sí, solicitada por el usuario (especificidad, SI "
                "contra el resto del lote, similitud entre personas y tareas entre varios).",
                "Author comparison: yes, requested by the user (specificity, SI against the rest "
                "of the batch, cross-person similarity and between-researchers tasks).")
    return ("Comparación entre autores: no solicitada; cada autor se analiza individualmente "
            "(régimen unico por persona, línea base propio/campo, sin SI contra el resto del "
            "lote ni tareas entre varios). Use --comparar-autores si para compararlos.",
            "Author comparison: not requested; each author is analysed individually (single-author "
            "regime per person, own/field baseline, no SI against the rest of the batch and no "
            "between-researchers tasks). Use --compare-authors yes to compare them.")


def fijar_idioma(modo, origen=""):
    """[V1-I] Fija el modo de idioma de TODOS los mensajes: bilingue (por defecto), es o en.
    Un valor no reconocido NO cambia el modo actual."""
    m = _modo_normalizado(modo)
    if m is None:
        return modo_idioma()
    _ESTADO_IDIOMA["modo"] = m
    _ESTADO_IDIOMA["origen"] = origen or "parámetro"
    return m


def modo_idioma():
    """[V1-I] Modo activo: "bilingue" (español ‖ inglés, español primero [v1.6.4]), "es" o "en"."""
    m = _ESTADO_IDIOMA.get("modo")
    return m if m in _IDIOMA_MODOS else "bilingue"


_UI_MODOS_ETIQUETAS = {"bilingue": ("Bilingüe (ES+EN)", "Bilingual (ES+EN)"),
                       "es": ("Español", "Spanish"), "en": ("English", "English")}


def _etiqueta_modo(modo, contexto=None):
    """[V1-I] Etiqueta del selector de idioma escrita en el idioma del contexto (como v3.39):
    bilingue → «español ‖ inglés» (español primero) [v1.6.4] en una línea."""
    par = _UI_MODOS_ETIQUETAS.get(_modo_normalizado(modo) or "bilingue", ("Bilingüe (ES+EN)", "Bilingual (ES+EN)"))
    m = _modo_normalizado(contexto) or modo_idioma()
    if m == "es":
        return par[0]
    if m == "en":
        return par[1]
    return f"{par[0]}{_SEP_IDIOMA}{par[1]}" if par[0] != par[1] else par[1]


def texto_idioma(es, en):
    """[V1-I] Texto según el modo activo: es → español; en → inglés; bilingue → «español ‖ inglés» [v1.6.4]."""
    m = modo_idioma()
    if m == "es":
        return es
    if m == "en":
        return en
    return es if en == es else f"{es}{_SEP_IDIOMA}{en}"


def texto_idioma_ui(es, en=None):
    """[V1-I] Texto de INTERFAZ: en bilingue apila «español\ninglés» (español ENCIMA, inglés DEBAJO) [v1.6.4]."""
    try:
        es = str(es)
        if en is None:
            en = UI_ES_EN.get(es)
        if not en or en == es:
            en = es
        m = modo_idioma()
        if m == "es":
            return es
        if m == "en":
            return en
        return es if en == es else f"{es}\n{en}"
    except Exception:  # noqa: BLE001 — la capa de idioma es puramente presentacional
        return es if isinstance(es, str) else str(es)


def ui_apilar(texto):
    """[V1-I] Convierte «español ‖ inglés» en DOS líneas apiladas (español encima) [v1.6.4] para widgets."""
    try:
        if isinstance(texto, str) and _SEP_IDIOMA in texto:
            return texto.replace(_SEP_IDIOMA, "\n")
        return texto if isinstance(texto, str) else str(texto)
    except Exception:  # noqa: BLE001
        return texto if isinstance(texto, str) else str(texto)


def msg_ui(texto):
    """[V1-I] Mensaje dinámico para cuadros y registro de la GUI: msg_idioma + apilado. Nunca lanza."""
    try:
        return ui_apilar(msg_idioma(texto))
    except Exception:  # noqa: BLE001
        return texto if isinstance(texto, str) else str(texto)


# [V1-I] motor de traducción de mensajes dinámicos: (regex sobre el español, plantilla inglesa con {0})
TR_EN = [
    (r"^Modo de autor: (.+)$", "Author mode: {0}"),
    (r"^No se indicó ningún perfil de entrada\.$", "No input profile was provided."),
    (r"^Perfil pegado ([0-9]+) aceptado \(([0-9]+) caracteres\)$", "Pasted profile {0} accepted ({1} characters)"),
    (r"^Perfil pegado ([0-9]+) aceptado \((.*?)\)$", "Pasted profile {0} accepted ({1})"),
    (r"^Fichero (.+?) leído \((.*)\)$", "File {0} read ({1})"),
    (r"^Fichero (.+?) NO válido: (.+)$", "File {0} invalid: {1}"),
    (r"^Bibliografía (.+?) \((.+?)\): ([0-9]+) obras leídas, ([0-9]+) registros omitidos "
     r"\(etiqueta «(.+?)»: autor más frecuente del fichero; ([0-9]+) obras con citas en el fichero\)$",
     "Bibliography {0} ({1}): {2} works read, {3} records skipped (label «{4}»: most frequent "
     "author in the file; {5} works with citations in the file)"),
    (r"^Bibliografía (.+?) \((.+?)\): ([0-9]+) obras leídas, ([0-9]+) registros omitidos "
     r"\(etiqueta «(.+?)»: nombre del fichero \(sin autores en los registros\); "
     r"([0-9]+) obras con citas en el fichero\)$",
     "Bibliography {0} ({1}): {2} works read, {3} records skipped (label «{4}»: file name "
     "(no authors in the records); {5} works with citations in the file)"),
    (r"^Bibliografía (.+?) \((.+?)\): límite de ([0-9]+) registros aplicado$",
     "Bibliography {0} ({1}): limit of {2} records applied"),
    (r"^Bibliografía (.+?) NO válida: (.+)$", "Bibliography {0} invalid: {1}"),
    (r"^HTML de Google Académico sin URL institucional asociada: las páginas guardadas son de la "
     r"búsqueda de autores de una universidad y necesitan también la URL de esa búsqueda "
     r"\(citations\?view_op=search_authors&mauthors=…\) para saber de qué universidad son; "
     r"añádala en URLs y vuelva a ejecutar\. Sin ella no se usan\.$",
     "Google Scholar HTML without an associated institutional URL: the saved pages come from a "
     "university author search and also need that search URL "
     "(citations?view_op=search_authors&mauthors=…) to know which university they belong to; "
     "add it under URLs and run again. Without it they are not used."),
    (r"^ORCID (.+?) no disponible: (.+)$", "ORCID {0} unavailable: {1}"),
    (r"^ORCID (.+?) adquirido: (.+?) \(([0-9]+) caracteres\)$", "ORCID {0} acquired: {1} ({2} characters)"),
    (r"^ORCID (.+?) adquirido: (.+)$", "ORCID {0} acquired: {1}"),
    (r"^OpenAlex autor (.+?) adquirido: (.+)$", "OpenAlex author {0} acquired: {1}"),
    (r"^OpenAlex autor (.+?) no disponible: (.+)$", "OpenAlex author {0} unavailable: {1}"),
    (r"^OpenAlex institución (.+?) adquirida: (.+)$", "OpenAlex institution {0} acquired: {1}"),
    (r"^([0-9]+) perfiles? cargado[s]? desde fuentes externas$", "{0} profile(s) loaded from external sources"),
    (r"^OpenAlex institución (.+?) no disponible: (.+)$", "OpenAlex institution {0} unavailable: {1}"),
    (r"^URL (.+?) descargada \(([0-9]+) caracteres\)$", "URL {0} downloaded ({1} characters)"),
    (r"^URL (.+?) descargada \((.*?)\)$", "URL {0} downloaded ({1})"),
    (r"^URL (.+?) NO descargada: (.+)$", "URL {0} NOT downloaded: {1}"),
    (r"^ResearchGate (.+?) descargado \(([0-9]+) caracteres\)$", "ResearchGate {0} downloaded ({1} characters)"),
    (r"^ResearchGate (.+?) descargado \((.*?)\)$", "ResearchGate {0} downloaded ({1})"),
    (r"^ResearchGate (.+?) bloqueado \(anti-bot (403|401|429)\): pegue el texto manualmente$",
     "ResearchGate {0} blocked (anti-bot {1}): paste the text manually"),
    (r"^ResearchGate (.+?) no disponible: (.+)$", "ResearchGate {0} unavailable: {1}"),
    (r"^Scopus autor (.+?) adquirido: (.+)$", "Scopus author {0} acquired: {1}"),
    (r"^Scopus autor (.+?) no disponible: (.+)$", "Scopus author {0} unavailable: {1}"),
    (r"^LinkedIn NO se consulta: sus condiciones de uso no permiten el raspado automatizado\.$",
     "LinkedIn is NOT queried: its terms of service do not allow automated scraping."),
    (r"^LinkedIn solicitado; se descarta por sus condiciones de uso\. Pegue el texto del perfil\.$",
     "LinkedIn requested; discarded due to its terms of service. Paste the profile text."),
    (r"^LinkedIn descartado por diseño \(condiciones de uso\)\. Fuente (.+?) omitida\.$",
     "LinkedIn discarded by design (terms of use). Source {0} skipped."),
    (r"^Sin internet o sin módulo requests: fuentes en vivo omitidas$", "No internet or missing requests module: live sources skipped"),
    (r"^Entidades detectadas: ([0-9]+) \((.*)\)$", "Entities detected: {0} ({1})"),
    (r"^Perfiles sin entidad asignada: ([0-9]+)$", "Profiles without entity: {0}"),
    (r"^Vocabulario: ([0-9]+) términos únicos de ([0-9]+) ocurrencias$", "Vocabulary: {0} unique terms out of {1} occurrences"),
    (r"^TF-IDF calculado vía (.+)$", "TF-IDF computed via {0}"),
    (r"^Nichos calculados por perfil \(([0-9]+) perfiles\)$", "Niches computed per profile ({0} profiles)"),
    (r"^Nichos calculados por entidad \(([0-9]+) entidades\)$", "Niches computed per entity ({0} entities)"),
    (r"^Temas (NMF|co-ocurrencia) generados: ([0-9]+)$", "{0} themes generated: {1}"),
    (r"^Co-ocurrencia calculada \(([0-9]+) términos\)$", "Co-occurrence computed ({0} terms)"),
    (r"^Similitud coseno calculada \(([0-9]+)×[0-9]+\)$", "Cosine similarity computed ({0}x{0})"),
    (r"^Embeddings vía (.+?) modelo (.+?) disponible[s]? para ([0-9]+)/([0-9]+) documentos$",
     "Embeddings via {0} model {1} available for {2}/{3} documents"),
    (r"^Embeddings no disponibles \((.+)\): se usa similitud coseno TF-IDF$",
     "Embeddings unavailable ({0}): TF-IDF cosine similarity used instead"),
    (r"^La vía (.+?) de embeddings falló \((.+?)\); se prueba la siguiente$", "The {0} embeddings route failed ({1}); trying the next one"),
    (r"^Mapeo taxonómico UNESCO: ([0-9]+) categorías con evidencia$", "UNESCO taxonomy mapping: {0} categories with evidence"),
    (r"^Mapeo taxonómico Fields of Research: ([0-9]+) divisiones con evidencia$", "Fields of Research mapping: {0} divisions with evidence"),
    (r"^Tabla ([0-9A-Za-z_]+) omitida: (.+)$", "Table {0} skipped: {1}"),
    (r"^Gráfica ([0-9A-Za-z_]+) omitida: (.+)$", "Figure {0} skipped: {1}"),
    (r"^Excel consolidado generado \(([0-9]+) hojas\)$", "Consolidated Excel generated ({0} sheets)"),
    (r"^Informe Word generado$", "Word report generated"),
    (r"^Informe PDF generado$", "PDF report generated"),
    (r"^Carpeta de resultados: (.+)$", "Results folder: {0}"),
    (r"^La carpeta de resultados ya existía: se crea (.+)$", "The results folder already existed: created {0}"),
    (r"^Ejecución cancelada por el usuario$", "Run cancelled by the user"),
    (r"^Corrida terminada con ([0-9]+) error(?:es)? internos$", "Run finished with {0} internal error(s)"),
    (r"^Perfil ([0-9]+): idioma detectado (.+)$", "Profile {0}: language detected {1}"),
    (r"^Perfil ([0-9]+) sin texto suficiente \(([0-9]+) caracteres\); se excluye del análisis$",
     "Profile {0} without enough text ({1} characters); excluded from the analysis"),
    (r"^Desambiguación: ORCID como ancla \(([0-9]+) grupo[s]?\)$", "Disambiguation: ORCID as anchor ({0} group(s))"),
    (r"^Aviso: los perfiles muestran nombres distintos \((.+)\); se fusionan por el modo «Un autor»$",
     "Warning: profiles show different names ({0}); they are merged because of «Single author» mode"),
    (r"^Institución (.+?): ([0-9]+) autores y ([0-9]+) obras recientes recuperadas$",
     "Institution {0}: {1} authors and {2} recent works retrieved"),
    (r"^Términos genéricos académicos penalizados: ([0-9]+)$", "Generic academic terms penalized: {0}"),
    (r"^Google Académico \(([A-Za-z0-9_\-]+)\): perfil descargado directamente \((.+?)\)$",
     "Google Scholar ({0}): profile downloaded directly ({1})"),
    (r"^Google Académico \(([A-Za-z0-9_\-]+)\): descarga directa no disponible \((.+?)\); se resuelve el autor por nombre$",
     "Google Scholar ({0}): direct download unavailable ({1}); resolving the author by name"),
    (r"^Google Académico \(([A-Za-z0-9_\-]+)\): autor «(.+?)» en Semantic Scholar \(([0-9]+) obras, h=([0-9]*), citas=([0-9]*)\)$",
     "Google Scholar ({0}): author «{1}» in Semantic Scholar ({2} works, h={3}, citations={4})"),
    (r"^Google Académico \(([A-Za-z0-9_\-]+)\): perfil reconstruido con ([0-9]+) obras \(Semantic Scholar: ([0-9]+), Crossref: ([0-9]+)\)$",
     "Google Scholar ({0}): profile rebuilt with {1} works (Semantic Scholar: {2}, Crossref: {3})"),
    (r"^Google Académico \(([A-Za-z0-9_\-]+)\): nombre «(.+?)» resuelto pero sin obras recuperables; pegue el texto del perfil$",
     "Google Scholar ({0}): name «{1}» resolved but no recoverable works; paste the profile text"),
    (r"^Google Académico \(([A-Za-z0-9_\-]+)\): Google bloqueó el acceso automático y no se resolvió el nombre del autor \(Wikidata, Bing y DuckDuckGo sin resultado\); indique la pista de nombre o pegue el texto del perfil$",
     "Google Scholar ({0}): Google blocked automated access and the author name could not be resolved (Wikidata, Bing and DuckDuckGo gave no result); provide the name hint or paste the profile text"),
    (r"^Resolución de nombre \((.+?)\): «(.+?)»$", "Name resolution ({0}): «{1}»"),
    (r"^ORCID de Wikidata consultado: ([0-9X\-]+) \((.+?)\)$", "ORCID from Wikidata consulted: {0} ({1})"),
    (r"^ORCID ([0-9X\-]+) adquirido desde URL \(([0-9]+) caracteres\)$", "ORCID {0} acquired from URL ({1} characters)"),
    (r"^URL pegada detectada y enviada a adquisición: (.+)$", "Pasted URL detected and sent to acquisition: {0}"),
    (r"^No se adquirió ningún perfil de las fuentes indicadas: (.+)$", "No profile was acquired from the given sources: {0}"),
    (r"^FALLO\.txt escrito: la corrida abortó sin generar entregables$",
     "FALLO.txt written: run aborted without deliverables"),
    (r"^Google Académico \((.+)\): error interno de resolución \((\w+): (.+?)\); pegue el texto del perfil$",
     "Google Scholar ({0}): internal resolution error ({1}: {2}); paste the profile text"),
    (r"^URL (.+): error interno \((\w+): (.+?)\)$", "URL {0}: internal error ({1}: {2})"),
    (r"^Clave Elsevier ausente: perfiles de Scopus omitidos \((.*)\)$", "Missing Elsevier key: Scopus profiles skipped ({0})"),
    (r"^Scopus: respuesta ([0-9]+)$", "Scopus: response {0}"),
    (r"^Pausa cortés: la fuente (.+?) limita peticiones \((.+?)\)$", "Polite pause: source {0} limits requests ({1})"),
    (r"^Disambiguación insuficiente: perfiles sin nombre se dejan como entidades independientes$",
     "Insufficient disambiguation: profiles without name are kept as independent entities"),
    (r"^([0-9]+) tabla[s]? generada[s]?$", "{0} table(s) generated"),
    (r"^([0-9]+) gráfica[s]? generada[s]?$", "{0} figure(s) generated"),
    (r"^Paso ([0-9]+)\. (.+)$", "Step {0}. {1}"),
    (r"^— (.+)$", "— {0}"),
    # [v1.3.0] evaluación de existencia de nicho [V1-J]
    (r"^([0-9]+) entidades? evaluada[s]? con veredicto de nicho$", "{0} entity(ies) evaluated with niche verdict"),
    (r"^Motor LLM no configurado: el veredicto se entrega sin párrafo interpretativo$",
     "LLM engine not configured: the verdict is delivered without an interpretive paragraph"),
    (r"^Párrafo interpretativo del veredicto omitido \((.+)\)$", "Verdict interpretive paragraph skipped ({0})"),
    (r"^Párrafo interpretativo del veredicto generado para ([0-9]+)/([0-9]+) entidades$",
     "Verdict interpretive paragraph generated for {0}/{1} entities"),
    (r"^Evaluación del nicho \(entidad ([0-9]+)\): (\w+): (.+)$", "Niche assessment (entity {0}): {1}: {2}"),
    (r"^Motor LLM \(veredicto\): (.+)$", "LLM engine (verdict): {0}"),
    (r"^PRIVACIDAD: al motor LLM «(.+?)» viajan SOLO los indicadores del veredicto "
     r"\(no el texto de los perfiles ni la API Key\)\.$",
     "PRIVACY: only the verdict indicators travel to the LLM engine «{0}» (not the profile text nor the API key)."),
    # [v1.3.1] búsquedas de autores institucionales de Google Académico
    (r"^Google Académico \(búsqueda «(.+?)»\): página descargada \(([0-9]+) autores\)$",
     "Google Scholar (search «{0}»): page downloaded ({1} authors)"),
    (r"^Google Académico \(búsqueda «(.+?)»\): descarga directa no disponible "
     r"\((CAPTCHA/403 o sin red)\); se reconstruye la institución en OpenAlex$",
     "Google Scholar (search «{0}»): direct download unavailable ({1}); the institution is rebuilt in OpenAlex"),
    (r"^Google Académico \(búsqueda «(.+?)»\): error interno directo \((\w+): (.+?)\); se prueba OpenAlex$",
     "Google Scholar (search «{0}»): internal direct error ({1}: {2}); trying OpenAlex"),
    (r"^Google Académico \(búsqueda «(.+?)»\): institución «(.+?)» reconstruida vía OpenAlex \((.+?)\)$",
     "Google Scholar (search «{0}»): institution «{1}» rebuilt via OpenAlex ({2})"),
]


def _tr_en(texto):
    """[V1-I] Traduce un mensaje dinámico (español → inglés) con los patrones TR_EN."""
    for pat, tpl in TR_EN:
        try:
            m = re.match(pat, texto)
            if m:
                grupos = [g if g is not None else "" for g in m.groups()]
                return tpl.format(*grupos)
        except Exception:  # noqa: BLE001
            continue
    return texto


def msg_idioma(texto):
    """[V1-I] Capa de idioma de TODOS los mensajes dinámicos. Idempotente y que nunca lanza:
    bilingue → «español ‖ inglés» (español primero) [v1.6.4]; en → inglés si hay patrón; es → texto original."""
    try:
        t = texto if isinstance(texto, str) else str(texto)
        if _SEP_IDIOMA in t:
            return t   # ya traducido (idempotencia)
        m = modo_idioma()
        if m == "es":
            return t
        en = _tr_en(t)
        if m == "en":
            return en
        return t if en == t else f"{t}{_SEP_IDIOMA}{en}"
    except Exception:  # noqa: BLE001 — la capa de idioma es puramente presentacional
        return texto if isinstance(texto, str) else str(texto)


def _mc_det(contador, n=None):
    """[V1-I] most_common con desempate determinista (-frecuencia, clave en minúsculas, clave), como
    el FIX-V392-01 del bibliometric_pipeline: rankings reproducibles entre ejecuciones y máquinas."""
    items = sorted(contador.items(), key=lambda kv: (-kv[1], str(kv[0]).casefold(), str(kv[0])))
    return items if n is None else items[:n]


# ------------------------------------------------------------------ utilidades base
def _quitar_html(texto):
    """Elimina etiquetas HTML/entidades y devuelve texto plano."""
    try:
        texto = _html.unescape(str(texto or ""))
        texto = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", texto, flags=re.S | re.I)
        texto = re.sub(r"<[^>]+>", " ", texto)
        return texto
    except Exception:  # noqa: BLE001
        return str(texto or "")


def _limpiar_espacios(texto):
    try:
        return re.sub(r"[ \t\xa0]+", " ", re.sub(r"\r\n?", "\n", str(texto or ""))).strip()
    except Exception:  # noqa: BLE001
        return str(texto or "")


def _normalizar_clave(texto):
    """Clave de comparación: minúsculas sin acentos ni signos, espacios simples."""
    try:
        t = unicodedata.normalize("NFD", str(texto or "").casefold())
        t = "".join(c for c in t if not unicodedata.combining(c))
        return re.sub(r"[^a-z0-9]+", " ", t).strip()
    except Exception:  # noqa: BLE001
        return str(texto or "").casefold()


def _slug(texto, largo=60):
    t = _normalizar_clave(texto).replace(" ", "_")
    return (t[:largo].rstrip("_") or "perfil")


def _hash_texto(texto, n=10):
    return hashlib.sha1(str(texto).encode("utf-8", "ignore")).hexdigest()[:n]


def _safe_name(nombre, largo=80):
    t = re.sub(r"[^\w .\-]+", "", str(nombre or ""), flags=re.U).strip().replace(" ", "_")
    return (t[:largo].rstrip("._") or "salida")


def _fmt_num(x, dec=2):
    """Número formateado; NaN/vacío → «—»."""
    try:
        if x is None:
            return "—"
        fx = float(x)
        if math.isnan(fx):
            return "—"
        s = f"{fx:.{dec}f}"
        return s.rstrip("0").rstrip(".") if "." in s else s
    except Exception:  # noqa: BLE001
        return "—"


def _pct(x, dec=1):
    try:
        return f"{float(x) * 100:.{dec}f}%"
    except Exception:  # noqa: BLE001
        return "—"


# ------------------------------------------------------------------ stopwords y vocabulario académico
STOP_ES = {
    "a", "al", "algo", "algunas", "algunos", "ante", "antes", "aqui", "así", "asi", "aun", "aunque",
    "bien", "cada", "como", "con", "contra", "cual", "cuando", "de", "del", "desde", "donde", "dos",
    "el", "ella", "ellas", "ellos", "en", "entre", "era", "eran", "eres", "es", "esa", "esas", "ese",
    "eso", "esos", "esta", "estaba", "estan", "están", "estas", "este", "esto", "estos", "estoy",
    "fue", "fueron", "ha", "ha sido", "han", "hasta", "hay", "la", "las", "le", "les", "lo", "los",
    "mas", "más", "me", "mi", "mis", "mucho", "muy", "nada", "ni", "no", "nos", "nuestro", "o", "os",
    "otra", "otras", "otro", "otros", "para", "pero", "poco", "por", "porque", "que", "quien", "quienes",
    "se", "sea", "sean", "segun", "según", "ser", "si", "sido", "sin", "sobre", "son", "solo", "sólo",
    "só", "su", "sus", "tal", "tambien", "también", "tanto", "te", "tiene", "tienen", "toda", "todas",
    "todo", "todos", "tu", "tus", "un", "una", "unas", "unos", "usted", "ustedes", "va", "van", "varios",
    "y", "ya", "yo", "entre", "sobre", "tras", "versus", "vs", "etc", "etcétera", "puede", "pueden",
    "debe", "deben", "cuyo", "cuya", "cuales", "hacia", "durante", "mediante", "ademas", "además",
    "ambos", "ambas", "casi", "solo", "tan", "tanto", "tendra", "tendrá", "podra", "podrá", "hecho",
    "hacer", "hace", "cada", "parte", "partes", "asi", "aqui", "allí", "alli", "luego", "despues",
    "después", "antes", "mientras", "porque", "pues", "según", "sino", "como", "entre", "tal", "vez",
}
STOP_EN = {
    "a", "about", "above", "after", "again", "against", "all", "am", "an", "and", "any", "are", "as",
    "at", "be", "because", "been", "before", "being", "below", "between", "both", "but", "by", "can",
    "cannot", "could", "did", "do", "does", "doing", "down", "during", "each", "few", "for", "from",
    "further", "had", "has", "have", "having", "he", "her", "here", "hers", "him", "his", "how", "i",
    "if", "in", "into", "is", "it", "its", "itself", "me", "more", "most", "my", "no", "nor", "not",
    "of", "off", "on", "once", "only", "or", "other", "our", "ours", "out", "over", "own", "same",
    "she", "should", "so", "some", "such", "than", "that", "the", "their", "theirs", "them", "then",
    "there", "these", "they", "this", "those", "through", "to", "too", "under", "until", "up", "very",
    "was", "we", "were", "what", "when", "where", "which", "while", "who", "whom", "why", "will",
    "with", "would", "you", "your", "yours", "also", "may", "might", "must", "shall", "us", "per",
    "via", "using", "used", "use", "based", "toward", "towards", "within", "without", "among", "across",
    "however", "therefore", "thus", "hence", "namely", "et", "al",
}
# Términos académicos genéricos: aparecen en TODOS los perfiles y no describen ningún nicho [V1-N]
GENERICOS_ACADEMICOS = {
    "investigación", "investigaciones", "investigador", "investigadores", "estudio", "estudios",
    "artículo", "artículos", "publicación", "publicaciones", "universidad", "universidades",
    "facultad", "departamento", "instituto", "centro", "ciencia", "ciencias", "conocimiento",
    "académico", "académica", "profesor", "profesora", "doctor", "doctora", "phd", "prof", "dr",
    "licenciado", "magister", "maestría", "doctorado", "posgrado", "grado", "estudiante", "estudiantes",
    "tesis", "trabajo", "trabajos", "proyecto", "proyectos", "resultados", "métrica", "métricas",
    "research", "studies", "study", "paper", "papers", "article", "articles", "journal", "journals",
    "revista", "revistas", "boletín", "magazine",
    "publication", "publications", "university", "college", "school", "faculty", "department",
    "institute", "center", "centre", "science", "sciences", "knowledge", "academic", "professor",
    "student", "students", "thesis", "project", "projects", "results", "method", "methods",
    "methodology", "analysis", "approach", "review", "literature", "conference", "proceedings",
    "keywords", "keyword", "abstract", "author", "authors", "orcid", "scholar", "researchgate",
    "linkedin", "scopus", "profile", "profiles", "perfil", "perfiles", "curriculum", "cv",
    "sciences", "field", "fields", "area", "areas", "área", "áreas", "tema", "temas", "topic",
    "topics", "interest", "interests", "interés", "intereses", "afiliación", "affiliation",
    "experiencia", "experience", "habilidades", "skills", "education", "educación", "formación",
    "citas", "citations", "citation", "h-index", "indice", "índice", "index", "impacto", "impact",
    "biografía", "biography", "afiliación", "afiliaciones", "affiliation", "affiliations",
    "palabra", "palabras", "clave", "claves", "keyword", "keywords", "obra", "obras", "works",
    "concepto", "conceptos", "concepts", "país", "línea", "líneas", "interesado", "interesada",
    "interesados", "interesadas", "investigo", "investiga", "investigan", "investigadora",
    "titular", "reciente", "recientes", "retrieved", "cited", "citado", "citada", "citados",
    "citadas", "resumen", "resúmenes", "score", "sísmica", "aplicada",
    "aplicadas", "aplicado", "aplicados", "basado", "basada", "basados", "basadas",
}
STOP_TOTAL = {t for t in (STOP_ES | STOP_EN | GENERICOS_ACADEMICOS) if " " not in t}
# [v1.6.4] genéricos que solos no describen un nicho (con contexto en n-grama sí pueden)
_GENERICO_NICHO_V164_NORM = {_normalizar_clave(g) for g in (
    "superior", "virtual", "desarrollo", "general", "nuevo", "nueva", "actual", "proceso",
    "procesos", "sistema", "sistemas", "modelo", "modelos", "herramienta", "herramientas",
    "estrategia", "estrategias", "propuesta", "alternativa", "perspectiva", "enfoque",
    "higher", "development", "new", "current", "process", "system", "systems", "model",
    "models", "tool", "tools", "strategy", "approach", "perspective")}


# ------------------------------------------------------------------ taxonomías [V1-N · términos+taxonomía]
# UNESCO - Nomenclatura Internacional para Campos de la Ciencia y la Tecnología (CCDE 2020), campos
# principales con palabras clave ES/EN de evidencia (lista curada; el mapeo es por solapamiento).
TAX_UNESCO = [
    ("01", "Educación", "Education", ["educación", "pedagogía", "enseñanza", "aprendizaje", "docencia", "currículo", "evaluación educativa", "education", "teaching", "learning", "pedagogy", "curriculum", "didactics"]),
    ("02", "Artes y humanidades", "Arts and humanities", ["humanidades", "filosofía", "historia", "literatura", "arte", "lingüística", "música", "teología", "humanities", "philosophy", "history", "literature", "arts", "linguistics", "music"]),
    ("03", "Psicología", "Psychology", ["psicología", "psicoterapia", "cognición", "conducta", "psicometría", "psicología clínica", "psychology", "cognitive", "behavioral", "psychotherapy"]),
    ("04", "Economía y negocios", "Economics and business", ["economía", "macroeconomía", "finanzas", "gestión", "emprendimiento", "contabilidad", "marketing", "economia", "economics", "finance", "management", "business", "accounting"]),
    ("05", "Ciencias sociales y del comportamiento", "Social and behavioral sciences", ["sociología", "ciencias sociales", "política", "demografía", "antropología", "desarrollo social", "sociology", "political science", "social", "anthropology", "governance"]),
    ("06", "Medios de comunicación y documentación", "Media and communication", ["comunicación", "periodismo", "biblioteca", "biblioteca", "información", "documentación", "communication", "journalism", "library", "information science"]),
    ("07", "Informática", "Computer and information sciences", ["informática", "computación", "algoritmo", "inteligencia artificial", "aprendizaje automático", "minería de datos", "bases de datos", "software", "redes neuronales", "visión por computador", "machine learning", "computer science", "artificial intelligence", "deep learning", "data mining", "algorithm", "software", "neural", "computing", "natural language processing"]),
    ("08", "Ingeniería y tecnología", "Engineering and technology", ["ingeniería", "tecnología", "robotica", "robótica", "automatización", "nanotecnología", "materiales", "control", "engineering", "technology", "robotics", "automation", "nanotechnology", "materials", "control systems"]),
    ("09", "Agricultura, silvicultura y pesca", "Agriculture, forestry and fisheries", ["agricultura", "agronomía", "cultivo", "suelo", "forestal", "pesca", "ganadería", "agriculture", "agronomy", "crop", "soil", "forestry", "fisheries", "livestock", "farming"]),
    ("10", "Ciencias veterinarias", "Veterinary sciences", ["veterinaria", "veterinarias", "patología animal", "sanidad animal", "veterinary", "animal health"]),
    ("11", "Ciencias médicas básicas", "Basic medicine", ["anatomía", "fisiología", "bioquímica", "farmacología", "genética", "biología celular", "patología", "anatomy", "physiology", "biochemistry", "pharmacology", "genetics", "cell biology", "pathology", "microbiology", "immunology"]),
    ("12", "Salud pública y ciencias de la salud", "Health sciences", ["salud", "salud pública", "epidemiología", "enfermería", "medicina", "clínica", "nutrición", "sanidad", "health", "public health", "epidemiology", "nursing", "clinical", "medicine", "nutrition"]),
    ("13", "Ciencias naturales", "Natural sciences", ["física", "química", "biología", "matemática", "astronomía", "geología", "ciencias naturales", "physics", "chemistry", "biology", "mathematics", "mathematical", "astronomy", "geology", "natural"]),
    ("14", "Matemáticas", "Mathematics", ["matemática", "matemáticas", "estadística", "probabilidad", "álgebra", "geometría", "análisis numérico", "optimización", "mathematics", "statistics", "statistical", "probability", "algebra", "geometry", "optimization", "numerical"]),
    ("15", "Física y astronomía", "Physics and astronomy", ["física", "fisica", "cuántica", "cuantica", "óptica", "optica", "astronomía", "astronomia", "astrofísica", "partículas", "fotónica", "physics", "quantum", "optics", "astronomy", "astrophysics", "particle", "photonics", "cosmology"]),
    ("16", "Química", "Chemistry", ["química", "quimica", "polímeros", "catalisis", "catálisis", "electroquímica", "química orgánica", "chemistry", "polymer", "catalysis", "electrochemistry", "organic", "inorganic", "spectroscopy"]),
    ("17", "Biología y ciencias afines", "Biological and related sciences", ["biología", "biologia", "ecología", "ecologia", "genómica", "genomica", "proteómica", "evolución", "microbiología", "botánica", "zoología", "biotecnología", "molecular", "biology", "ecology", "genomics", "proteomics", "evolution", "microbiology", "biotechnology", "molecular biology", "bioinformatics"]),
    ("18", "Ciencias de la tierra y medio ambiente", "Earth and environmental sciences", ["medio ambiente", "clima", "geografía", "geociencias", "contaminación", "sostenibilidad", "recursos", "environment", "climate", "geography", "earth", "pollution", "sustainability", "environmental", "geosciences", "hydrology"]),
    ("19", "Ingeniería civil y de la construcción", "Civil engineering", ["civil", "construcción", "construccion", "estructuras", "estructura", "geotecnia", "geotécnico", "hidráulica", "transporte", "carreteras", "hormigón", "hormigon", "puente", "puentes", "cimentación", "cimentaciones", "túnel", "túneles", "sismo", "sísmico", "construction", "structures", "structural", "geotechnical", "hydraulic", "transportation", "infrastructure", "concrete", "bridge", "bridges", "foundation", "foundations", "tunnel", "seismic"]),
    ("20", "Ingeniería eléctrica, electrónica y de la energía", "Electrical, electronic and energy engineering", ["eléctrica", "electrica", "electrónica", "electronica", "energía", "energia", "renovables", "solar", "eléctrico", "telecomunicaciones", "antenas", "electrical", "electronic", "energy", "renewable", "solar", "power", "telecommunications", "antenna"]),
    ("21", "Ingeniería mecánica y de procesos", "Mechanical engineering", ["mecánica", "mecanica", "termodinámica", "maquinaria", "manufactura", "procesos industriales", "fluidos", "mechanical", "thermodynamics", "machinery", "manufacturing", "fluid", "industrial processes"]),
    ("22", "Ingeniería de los materiales", "Materials engineering", ["materiales", "cerámica", "compuestos", "metalurgia", "recubrimientos", "nanomateriales", "materials", "ceramic", "composites", "metallurgy", "coatings", "nanomaterials"]),
    ("23", "Ingeniería médica", "Medical engineering", ["biomédica", "biomedica", "prótesis", "imagen médica", "dispositivos médicos", "biomedical", "prosthetics", "medical imaging", "medical devices", "biomechanics"]),
    ("24", "Energías alternativas y medio ambiente industrial", "Environmental engineering", ["medioambiental", "residuos", "tratamiento de agua", "emisiones", "remediación", "environmental engineering", "waste", "water treatment", "emissions", "remediation", "recycling"]),
]
# ANZSRC 2020 - Fields of Research (divisiones), misma mecánica de mapeo
TAX_FR = [
    ("01", "Mathematical sciences", "Ciencias matemáticas", ["mathematical", "statistics", "numerical", "algebra", "geometry", "probability", "optimization", "matemática", "estadística"]),
    ("02", "Physical sciences", "Ciencias físicas", ["physics", "quantum", "optics", "astronomy", "astrophysics", "particle", "condensed matter", "física", "astronomía"]),
    ("03", "Chemical sciences", "Ciencias químicas", ["chemistry", "polymer", "catalysis", "electrochemistry", "spectroscopy", "organic chemistry", "química"]),
    ("04", "Earth sciences", "Ciencias de la tierra", ["geology", "geophysics", "seismology", "oceanography", "atmospheric", "geology", "geociencias", "geología"]),
    ("05", "Environmental sciences", "Ciencias ambientales", ["environmental", "climate", "ecology", "conservation", "biodiversity", "sustainability", "ambiental", "clima", "ecología"]),
    ("06", "Biological sciences", "Ciencias biológicas", ["biology", "genetics", "genomics", "proteomics", "cell", "molecular", "microbiology", "physiology", "neuroscience", "bioinformatics", "biología", "genética", "genómica", "molecular"]),
    ("07", "Agricultural and veterinary sciences", "Ciencias agrícolas y veterinarias", ["agriculture", "agronomy", "crop", "horticulture", "soil science", "veterinary", "livestock", "agricultura", "agronomía", "veterinaria"]),
    ("08", "Information and computing sciences", "Ciencias de la información y la computación", ["computer science", "artificial intelligence", "machine learning", "data mining", "information systems", "software engineering", "algorithms", "computer vision", "natural language", "inteligencia artificial", "aprendizaje automático", "informática", "minería de datos"]),
    ("09", "Engineering", "Ingeniería", ["engineering", "mechanical", "civil", "electrical", "electronic", "materials", "aerospace", "manufacturing", "control", "structural", "geotechnical", "concrete", "bridge", "seismic", "ingeniería", "eléctrica", "mecánica", "materiales", "hormigón", "puente", "cimentación", "estructura"]),
    ("10", "Technology", "Tecnología", ["technology", "nanotechnology", "telecommunications", "photonics", "semiconductor", "tecnología", "nanotecnología", "telecomunicaciones"]),
    ("11", "Medical and health sciences", "Ciencias médicas y de la salud", ["medicine", "clinical", "epidemiology", "public health", "nursing", "pharmacology", "oncology", "cardiology", "neurology", "dentistry", "medicina", "salud", "epidemiología", "enfermería", "clínica"]),
    ("12", "Built environment and design", "Entorno construido y diseño", ["architecture", "urban planning", "design", "construction", "arquitectura", "urbanismo", "diseño", "construcción"]),
    ("13", "Education", "Educación", ["education", "pedagogy", "teaching", "curriculum", "educational", "educación", "pedagogía", "enseñanza"]),
    ("14", "Economics", "Economía", ["economics", "econometrics", "macroeconomics", "microeconomics", "labor", "economía", "econometría"]),
    ("15", "Commerce, management, tourism and services", "Comercio, gestión, turismo y servicios", ["management", "business", "marketing", "accounting", "tourism", "logistics", "gestión", "negocios", "marketing", "turismo"]),
    ("16", "Studies in human society", "Estudios de la sociedad humana", ["sociology", "anthropology", "demography", "social policy", "sociología", "antropología", "demografía"]),
    ("17", "Psychology and cognitive sciences", "Psicología y ciencias cognitivas", ["psychology", "cognitive", "psychotherapy", "behavioral", "psicología", "cognición", "conducta"]),
    ("18", "Law and legal studies", "Derecho y estudios jurídicos", ["law", "legal", "jurisprudence", "criminology", "derecho", "jurídico", "criminología"]),
    ("19", "Studies in creative arts and writing", "Estudios de artes creativas y escritura", ["creative arts", "creative writing", "art", "music", "drama", "poetry", "artes", "música", "poesía"]),
    ("20", "Language, communication and culture", "Lenguaje, comunicación y cultura", ["linguistics", "language", "communication", "culture", "media", "lingüística", "comunicación", "cultura", "medios"]),
    ("21", "History and archaeology", "Historia y arqueología", ["history", "archaeology", "historical", "historia", "arqueología"]),
    ("22", "Philosophy and religious studies", "Filosofía y estudios religiosos", ["philosophy", "ethics", "religion", "theology", "filosofía", "ética", "religión", "teología"]),
    ("23", "Social sciences", "Ciencias sociales", ["social sciences", "political science", "international relations", "development studies", "ciencias sociales", "ciencia política", "relaciones internacionales"]),
    ("24", "Multidisciplinary", "Multidisciplinar", ["multidisciplinary", "interdisciplinary", "transdisciplinary", "multidisciplinar", "interdisciplinar"]),
]

# ------------------------------------------------------------------ catálogo de proveedores de embeddings [V1-A]
PROVEEDORES_EMB = {
    "ollama":       dict(tipo="ollama", url="http://127.0.0.1:11434", modelo="nomic-embed-text", gratis=True, nota="Local y gratuito; requiere Ollama en marcha (ollama pull nomic-embed-text)."),
    "lmstudio":     dict(tipo="openai", url="http://127.0.0.1:1234/v1", modelo="text-embedding-nomic-embed-text-v1.5", gratis=True, nota="LM Studio local sin clave; servidor de embeddings activo."),
    "openai":       dict(tipo="openai", url="https://api.openai.com/v1", modelo="text-embedding-3-small", gratis=False, nota="De pago; clave OPENAI_API_KEY. Texto enviado a la API (revise su política de privacidad)."),
    "gemini":       dict(tipo="gemini", url="https://generativelanguage.googleapis.com/v1beta", modelo="text-embedding-004", gratis="freemium", nota="Clave GEMINI_API_KEY; batchEmbedContents. Texto enviado a la API."),
    "mistral":      dict(tipo="openai", url="https://api.mistral.ai/v1", modelo="mistral-embed", gratis="freemium", nota="Clave MISTRAL_API_KEY; compatible OpenAI."),
    "voyage":       dict(tipo="openai", url="https://api.voyageai.com/v1", modelo="voyage-3-lite", gratis="freemium", nota="Clave VOYAGE_API_KEY; compatible OpenAI."),
    "jina":         dict(tipo="openai", url="https://api.jina.ai/v1", modelo="jina-embeddings-v3", gratis="freemium", nota="Clave JINA_API_KEY; compatible OpenAI."),
    "together":     dict(tipo="openai", url="https://api.together.xyz/v1", modelo="togethercomputer/m2-bert-80M-8k-retrieval", gratis="freemium", nota="Clave TOGETHER_API_KEY; compatible OpenAI."),
    "openrouter":   dict(tipo="openai", url="https://openrouter.ai/api/v1", modelo="openai/text-embedding-3-small", gratis=False, nota="Clave OPENROUTER_API_KEY; compatible OpenAI."),
    "huggingface":  dict(tipo="hf", url="https://api-inference.huggingface.co/pipeline-feature-extraction", modelo="sentence-transformers/all-MiniLM-L6-v2", gratis=True, nota="Clave HF_TOKEN; capa gratuita con límites. Texto enviado a la API."),
    "personalizado": dict(tipo="openai", url="", modelo="", gratis=False, nota="Servidor compatible con OpenAI propio: indique URL base y modelo."),
}



# ================================================================== [V1-E] PERFILES Y FUENTES
# fuentes válidas de entrada
FUENTES_VALIDAS = ("pegado", "fichero", "bibliografia", "orcid", "openalex_autor", "openalex_institucion", "url",
                   "google_scholar", "researchgate", "scopus", "linkedin",
                   "institucional_unificada", "orcid_institucion", "busqueda_nombre")
_ETIQUETA_FUENTE = {
    "pegado": "Pegado", "fichero": "Fichero", "orcid": "ORCID", "openalex_autor": "OpenAlex (autor)",
    "openalex_institucion": "OpenAlex (institución)", "url": "URL", "google_scholar": "Google Académico",
    "researchgate": "ResearchGate", "scopus": "Scopus", "linkedin": "LinkedIn",
    "institucional_unificada": "Investigador unificado", "orcid_institucion": "ORCID (institución)",
    "bibliografia": "Bibliografía (BibTeX/RIS/CSV)", "busqueda_nombre": "Búsqueda por nombre completo",
}
_PAT_ORCID = re.compile(r"\b(\d{4}-\d{3,4}[-X\d]\d{3}[\dX])\b", re.I)
_PAT_OA = re.compile(r"\b(I\d{6,})\b", re.I)
_PAT_AUID = re.compile(r"\b(\d{8,12})\b")
_UMBRAL_JACCARD = 0.6
_MIN_CHARS = 120   # perfil con menos caracteres se excluye del análisis (aviso)


@dataclass
class Perfil:
    """[V1-E] Un perfil de entrada: el texto disponible y su procedencia."""
    fuente: str                  # pegado|fichero|orcid|openalex_autor|openalex_institucion|url|researchgate|scopus
    etiqueta: str                # nombre declarado por el usuario (identificador corto)
    texto: str = ""
    tipo: str = "autor"          # autor|institucion|desconocido
    entidad_hint: str = ""       # nombre normalizado de persona/institución detectado
    afiliaciones: list = field(default_factory=list)
    nombre_detectado: str = ""
    orcid: str = ""
    obras: list = field(default_factory=list)      # [(título, año, revista, citas)] cuando hay metadatos
    obras_detalle: list = field(default_factory=list)  # [v1.6.3] dicts por obra (autores/resumen/kw/doi) si la fuente los trae
    autores_institucion: list = field(default_factory=list)
    conceptos: list = field(default_factory=list)  # [(nombre, score)] de OpenAlex
    estado: str = "pendiente"    # ok|aviso|error|excluido
    error: str = ""
    idioma: str = ""
    uid: str = ""
    # [v1.4.0] campos de la unificación institucional (universidades)
    investigadores: list = field(default_factory=list)   # lista COMPLETA de investigadores hallados (T50)
    unif_via: str = ""                                   # vía de unificación usada (GS/OpenAlex/ORCID)
    autores_oa: list = field(default_factory=list)       # [(nombre, id OpenAlex, obras, citas)] de la institución
    # [v1.6.4] búsqueda por nombre, foto pública/aportada y fuentes de información
    foto_url: str = ""                                   # foto pública del perfil accesible (declarada)
    foto_fuente: str = ""                                # de dónde salió la foto
    foto_ruta: str = ""                                  # foto aportada por el usuario (--foto/selector)
    fuentes_info: list = field(default_factory=list)     # sitios consultados (T59 Fuentes de información)
    busqueda: dict = field(default_factory=dict)         # resumen de la búsqueda por nombre

    def __post_init__(self):
        if not self.uid:
            self.uid = f"P{Perfil._secuencia[0]}"
            Perfil._secuencia[0] += 1

    _secuencia = [1]   # contador determinista por corrida


def _http_get(url, timeout=25, intentos=2, cabeceras=None, pausa=1.0):
    """[V1-E] GET tolerante con reintentos y pausa cortés. Devuelve (texto_html, estado, mensaje).
    Nunca lanza: un fallo de red se convierte en un estado legible."""
    if not HAVE_REQ:
        return None, "error", "requests no está instalado (pip install requests)"
    cab = {"User-Agent": "Mozilla/5.0 (compatible; nicho-pipeline/{0}; +academic)".format(VERSION)}
    if cabeceras:
        cab.update(cabeceras)
    ultimo = ""
    clave_oa = os.environ.get("OPENALEX_API_KEY", "").strip() if url.startswith("https://api.openalex.org") else ""
    if clave_oa:
        url += ("&" if "?" in url else "?") + "api_key=" + urllib.parse.quote(clave_oa)
    for i in range(intentos):
        try:
            r = requests.get(url, headers=cab, timeout=timeout)
            if r.status_code == 429:
                # [v1.3.1] 429 = límite de peticiones TRANSITORIO (OpenAlex/S2): espera cortés
                # creciente y reintento; solo si se agotan los intentos se reporta el bloqueo
                ultimo = "HTTP 429"
                if i < intentos - 1:
                    time.sleep(max(pausa, 3.0) * (i + 1))
                    continue
                return None, "bloqueo", ultimo
            if r.status_code in (403, 401):
                return None, "bloqueo", f"HTTP {r.status_code}"
            if r.status_code >= 400:
                return None, "error", f"HTTP {r.status_code}"
            try:
                return r.text, "ok", ""
            except Exception as e:  # noqa: BLE001
                return None, "error", str(e)
        except Exception as e:  # noqa: BLE001
            ultimo = f"{type(e).__name__}: {e}"
            if clave_oa:
                ultimo = ultimo.replace(urllib.parse.quote(clave_oa), "***")
            if i < intentos - 1:
                time.sleep(pausa)
    return None, "error", ultimo


def _texto_html(html):
    """HTML → texto plano con saltos de línea entre bloques (BeautifulSoup si está, regex si no)."""
    html = HTML_NO_TEXTO(html)
    if HAVE_BS4:
        try:
            soup = BeautifulSoup(html, "html.parser")
            for tag in soup(["script", "style", "nav", "footer", "header", "aside", "noscript"]):
                tag.decompose()
            texto = soup.get_text(separator="\n")
            return _limpiar_espacios(texto)
        except Exception:  # noqa: BLE001
            pass
    texto = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<[^>]+>", "\n", texto)
    return _limpiar_espacios(_html.unescape(texto))


def HTML_NO_TEXTO(html):
    """Elimina las zonas del HTML que no aportan texto de perfil (menús, pies, formularios)."""
    return re.sub(r"<(script|style|nav|footer|aside|noscript|form)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)


# ------------------------------------------------------------------ ORCID (API pública v3.0, sin clave)
def _orcid_client(orcid, log=None):
    """Descarga datos de una persona ORCID y monta un Perfil con el texto reconstruido."""
    orcid = (orcid or "").strip()
    if not _PAT_ORCID.match(orcid):
        return None, "error", f"ORCID {orcid} no tiene formato válido (XXXX-XXXX-XXXX-XXXX)"
    base = f"https://pub.orcid.org/v3.0/{orcid}"
    cab = {"Accept": "application/json"}
    partes, afil, obras, nombre = [], [], [], ""
    texto_json, est, err = _http_get(base + "/personal-details", cabeceras=cab, pausa=1.2)
    if est != "ok" or not texto_json:
        return None, "error", f"{err or 'sin respuesta'}"
    try:
        d = json.loads(texto_json)
        n = d.get("name") or {}
        dado, familia = (n.get("given-names") or {}).get("value", ""), (n.get("family-name") or {}).get("value", "")
        nombre = " ".join(x for x in (dado, familia) if x).strip() or (d.get("other-names") or [{}])[0].get("value", "")
        bio = ((d.get("biography") or {}).get("value")) or ""
        if nombre:
            partes.append(f"Nombre: {nombre}")
        if bio:
            partes.append(f"Biografía: {bio}")
    except Exception as e:  # noqa: BLE001
        return None, "error", f"JSON de personal-details inválido: {e}"
    texto_json, est2, _ = _http_get(base + "/employments", cabeceras=cab, pausa=1.2)
    if est2 == "ok" and texto_json:
        try:
            for g in (json.loads(texto_json).get("affiliation-group") or []):
                for s in (g.get("summaries") or []):
                    emp = list(s.values())[0] if s else {}
                    org = ((emp.get("organization") or {}).get("name")) or ""
                    rol = emp.get("role-title") or ""
                    fch = (emp.get("start-date") or {}).get("year") or ""
                    if isinstance(fch, dict):     # [v1.5.0] el año llega como {"value": "2016"}
                        fch = fch.get("value") or ""
                    if org:
                        afil.append(f"{org} ({rol}, {fch})".replace(" (, )", "").replace(" (,)", "").replace(" ()", ""))
        except Exception:  # noqa: BLE001
            pass
    if afil:
        partes.append("Afiliaciones: " + "; ".join(dict.fromkeys(afil)))
    texto_json, est3, _ = _http_get(base + "/keywords", cabeceras=cab, pausa=1.2)
    if est3 == "ok" and texto_json:
        try:
            kws = [k.get("content") for k in (json.loads(texto_json).get("keyword") or []) if k.get("content")]
            if kws:
                partes.append("Palabras clave: " + "; ".join(kws))
        except Exception:  # noqa: BLE001
            pass
    texto_json, est4, _ = _http_get(base + "/works", cabeceras=cab, pausa=1.2, intentos=3)
    if est4 == "ok" and texto_json:
        try:
            for g in (json.loads(texto_json).get("group") or []):
                for s in (g.get("work-summary") or [])[:1]:
                    # [v1.5.0] CORRECCIÓN: en ORCID v3.0 g["work-summary"] es la LISTA de objetos
                    # work-summary (NO vienen envueltos en {"work": …}); el antiguo
                    # list(s.values())[0] tomaba el primer valor (p. ej. put-code, un entero) y
                    # descartaba TODAS las obras. Se acepta también la variante envuelta.
                    w = s
                    if isinstance(w, dict) and isinstance(w.get("work"), dict):
                        w = w["work"]
                    if not isinstance(w, dict):
                        continue
                    tit = ((w.get("title") or {}).get("title") or {}).get("value") or ""
                    anio = (w.get("publication-date") or {}).get("year") or ""
                    if isinstance(anio, dict):
                        anio = anio.get("value") or ""
                    rev = ((w.get("journal-title") or {}).get("value")) or ""
                    if tit:
                        obras.append((tit, str(anio or ""), rev, 0))
        except Exception as e:  # noqa: BLE001
            if log:
                log(f"ORCID {orcid}: /works con JSON parcialmente inválido ({type(e).__name__}: {e})", "aviso")
    if obras:
        partes.append("Obras (" + str(len(obras)) + "): " + " | ".join(t for t, _, _, _ in obras[:80]))
    texto = "\n".join(partes)
    p = Perfil(fuente="orcid", etiqueta=nombre or orcid, texto=texto, tipo="autor",
               entidad_hint=_normalizar_clave(nombre or orcid), afiliaciones=afil,
               nombre_detectado=nombre, orcid=orcid, obras=obras,
               estado="ok" if texto.strip() else "aviso",
               error="" if texto.strip() else "sin texto útil (persona sin obras ni biography públicas)")
    return p, "ok", ""


# ------------------------------------------------------------------ OpenAlex (sin clave; pausa cortés)
_OA_BASE = "https://api.openalex.org"
_OA_SELECT = "authorships,id,doi,title,publication_year,cited_by_count,primary_location,keywords,concepts,abstract_inverted_index"
_pausa_oa = [0.0]


def _oa_pause():
    if _pausa_oa[0] > 0:
        time.sleep(min(1.2, _pausa_oa[0]))


def _oa_reconstruir_abstract(invertido):
    """Reconstruye el resumen desde abstract_inverted_index (posiciones → texto)."""
    if not invertido:
        return ""
    try:
        pares = [(pos, pal) for pal, poses in invertido.items() for pos in poses]
        pares.sort()
        return " ".join(pal for _, pal in pares)
    except Exception:  # noqa: BLE001
        return ""


_OA_COAUTORES = {}


def _oa_conceptos(d, tope=25):
    """Conceptos OpenAlex con respaldo a topics (x_concepts ya viene vacío en la API actual).
    Devuelve [(nombre, peso)]; en topics el peso es count (proporcional, apto para la línea base)."""
    salida = []
    for c in (d.get("x_concepts") or [])[:tope]:
        if c.get("display_name"):
            salida.append((c["display_name"], c.get("score") or 0))
    if salida:
        return salida
    for t in (d.get("topics") or [])[:tope]:
        if t.get("display_name"):
            salida.append((t["display_name"], t.get("count") or t.get("score") or 0))
    return salida


def _oa_obras_de_autor(author_id, tope=120, log=None):
    """Obras de un autor OpenAlex: título, año, revista, citas y resumen reconstruido."""
    obras, resumenes = [], []
    cursor = "*"
    for _ in range(4):
        _oa_pause()
        url = (f"{_OA_BASE}/works?filter=author.id:{author_id}&select={_OA_SELECT}"
               f"&per-page=50&cursor={cursor}&sort=publication_date:desc")
        txt, est, err = _http_get(url, pausa=1.0)
        if est != "ok" or not txt:
            break
        try:
            d = json.loads(txt)
        except Exception:  # noqa: BLE001
            break
        for w in (d.get("results") or []):
            tit = w.get("title") or ""
            if not tit:
                continue
            loc = (w.get("primary_location") or {}).get("source") or {}
            obras.append((tit, str(w.get("publication_year") or ""), loc.get("display_name") or "", w.get("cited_by_count") or 0))
            _OA_COAUTORES.setdefault(author_id, []).extend(
                (a.get("author") or {}).get("display_name") or "" for a in (w.get("authorships") or [])
                if not str((a.get("author") or {}).get("id") or "").endswith("/" + author_id))
            ab = _oa_reconstruir_abstract(w.get("abstract_inverted_index"))
            if ab:
                resumenes.append(ab)
        if len(obras) >= tope or not d.get("meta", {}).get("next_cursor"):
            break
        cursor = d["meta"]["next_cursor"]
    return obras[:tope], resumenes


def _oa_autor(orcid_o_id, log=None):
    """Perfil de OpenAlex por ID de autor (A...) o por ORCID."""
    aid = (orcid_o_id or "").strip()
    if aid.startswith("http"):
        aid = aid.rstrip("/").split("/")[-1]
    if _PAT_ORCID.match(aid) and not aid.startswith(("A", "https")):
        filtro = f"orcid:{aid}"
        clave = aid
    else:
        filtro = f"ids.openalex:{aid if aid.startswith('A') else aid}" if aid.startswith("A") else f"orcid:{aid}"
        clave = aid
    _oa_pause()
    url = f"{_OA_BASE}/authors?filter={filtro}&per-page=1"
    txt, est, err = _http_get(url, pausa=1.0)
    if est != "ok" or not txt:
        return None, "error", err or "sin respuesta"
    try:
        res = json.loads(txt).get("results") or []
        if not res:
            return None, "error", "sin coincidencias en OpenAlex"
        a = res[0]
    except Exception as e:  # noqa: BLE001
        return None, "error", f"JSON inválido: {e}"
    nombre = a.get("display_name") or clave
    obras, resumenes = _oa_obras_de_autor(a.get("id", "").rstrip("/").split("/")[-1])
    partes = [f"Nombre: {nombre}"]
    co = _coautores_sin_propio([x for x in _OA_COAUTORES.get(str(a.get("id", "")).rstrip("/").split("/")[-1], [])
                                if x], nombre)
    if co:
        partes.append("Coautores (publicaciones): " + "; ".join(co[:40]))
    if a.get("last_known_institutions"):
        afil = [i.get("display_name") for i in a["last_known_institutions"] if i]
        if afil:
            partes.append("Afiliaciones: " + "; ".join(afil))
    conceptos = _oa_conceptos(a, 20)
    if conceptos:
        partes.append("Conceptos: " + "; ".join(f"{n} ({s})" for n, s in conceptos if n))
    kw = [k.get("display_name") for k in (a.get("topics") or [])[:10]]
    if kw:
        partes.append("Temas: " + "; ".join(x for x in kw if x))
    if obras:
        partes.append("Obras (" + str(len(obras)) + "): " + " | ".join(t for t, _, _, _ in obras))
    if resumenes:
        partes.append("Resúmenes: " + " ".join(resumenes[:30]))
    p = Perfil(fuente="openalex_autor", etiqueta=nombre, texto="\n".join(partes), tipo="autor",
               entidad_hint=_normalizar_clave(nombre),
               afiliaciones=[i.get("display_name") or "" for i in (a.get("last_known_institutions") or [])],
               nombre_detectado=nombre, obras=[(t, y, r, c) for t, y, r, c in obras],
               conceptos=conceptos, estado="ok")
    return p, "ok", ""


def _oa_institucion(iid, log=None):
    """Perfil de una institución OpenAlex: datos + conceptos + autores de muestra + obras recientes."""
    iid = (iid or "").strip()
    if iid.startswith("http"):
        iid = iid.rstrip("/").split("/")[-1]
    if not iid.startswith("I") and not _PAT_OA.match(iid):
        iid = f"I{iid}" if iid.isdigit() else iid
    _oa_pause()
    url = f"{_OA_BASE}/institutions/{iid}"
    txt, est, err = _http_get(url, pausa=1.0)
    if est != "ok" or not txt:
        return None, "error", err or "sin respuesta"
    try:
        d = json.loads(txt)
    except Exception as e:  # noqa: BLE001
        return None, "error", f"JSON inválido: {e}"
    nombre = d.get("display_name") or iid
    partes = [f"Institución: {nombre}"]
    if d.get("country_code"):
        partes.append("País: " + str(d.get("country_code")))
    conceptos = _oa_conceptos(d, 25)
    if conceptos:
        partes.append("Conceptos: " + "; ".join(f"{n} ({s})" for n, s in conceptos if n))
    # autores de muestra (nombres + conceptos de su perfil) → masa crítica institucional
    # [v1.3.1] endpoint CORRECTO: /authors?filter=last_known_institutions.id:I… (el antiguo
    # /institutions/I…/authors devuelve 404 y dejaba las instituciones sin autores)
    autores = []
    _oa_pause()
    url2 = (f"{_OA_BASE}/authors?filter=last_known_institutions.id:{iid}"
            "&per-page=100&sort=cited_by_count:desc")
    txt2, est2, err2 = _http_get(url2, pausa=1.5)
    if est2 != "ok" and log:
        log(f"OpenAlex autores de {nombre}: {err2 or est2} (sin autores de muestra en esta corrida)", "aviso")
    if est2 == "ok" and txt2:
        try:
            for a in (json.loads(txt2).get("results") or [])[:100]:
                an = a.get("display_name") or ""
                cs = [n for n, _ in _oa_conceptos(a, 5)]
                ao_id = (a.get("id") or "").rstrip("/").split("/")[-1]
                autores.append((an, a.get("works_count") or 0, a.get("cited_by_count") or 0, cs, ao_id))
        except Exception:  # noqa: BLE001
            pass
    if autores:
        partes.append("Autores (" + str(len(autores)) + "): " + "; ".join(a[0] for a in autores if a[0]))
        for a in autores:
            if a[0]:
                partes.append(f"Líneas de {a[0]}: " + "; ".join(x for x in a[3] if x))
    # obras recientes de la institución
    _oa_pause()
    url3 = f"{_OA_BASE}/works?filter=institutions.id:{iid}&select={_OA_SELECT}&per-page=40&sort=publication_date:desc"
    txt3, est3, err3 = _http_get(url3, pausa=1.0)
    if est3 != "ok" and log:
        log(f"OpenAlex obras de {nombre}: {err3 or est3} (sin obras recientes en esta corrida)", "aviso")
    obras = []
    if est3 == "ok" and txt3:
        try:
            for w in (json.loads(txt3).get("results") or []):
                tit = w.get("title") or ""
                if tit:
                    obras.append((tit, str(w.get("publication_year") or ""), "", w.get("cited_by_count") or 0))
        except Exception:  # noqa: BLE001
            pass
    if obras:
        partes.append("Obras recientes (" + str(len(obras)) + "): " + " | ".join(t for t, _, _, _ in obras))
    p = Perfil(fuente="openalex_institucion", etiqueta=nombre, texto="\n".join(partes), tipo="institucion",
               entidad_hint=_normalizar_clave(nombre), afiliaciones=[nombre],
               nombre_detectado=nombre, obras=obras, autores_institucion=[a[0] for a in autores],
               autores_oa=[(a[0], a[4], a[1], a[2]) for a in autores if a[0]],
               conceptos=conceptos, estado="ok")
    return p, "ok", f"{len(autores)} autores, {len(obras)} obras"


# ------------------------------------------------------------------ URL genérica, ResearchGate, Scopus
def _perfil_url(url, fuente="url", log=None):
    """Descarga una URL y extrae el texto visible; ResearchGate puede responder anti-bot (403)."""
    txt, est, err = _http_get(url, timeout=30, intentos=2)
    if est == "bloqueo":
        return None, "bloqueo", f"HTTP {err}"
    if est != "ok" or not txt:
        return None, "error", err or "sin respuesta"
    texto = _texto_html(txt)
    if len(texto) < _MIN_CHARS:
        return None, "error", f"el HTML no contiene texto suficiente ({len(texto)} caracteres)"
    nombre = ""
    m = re.search(r"<title[^>]*>(.*?)</title>", txt, re.I | re.S)
    if m:
        nombre = _limpiar_espacios(_quitar_html(m.group(1)))[:80]
    tipo = "institucion" if re.search(r"(universidad|instituto|facultad|centro|university|institute|faculty|laboratorio|laboratory|escuela|school)", texto[:4000], re.I) else "autor"
    p = Perfil(fuente=fuente, etiqueta=nombre or url, texto=texto, tipo=tipo,
               entidad_hint=_normalizar_clave(nombre), estado="ok")
    # [v1.6.4] foto pública SOLO si la página aportada por el usuario la sirve (og:image); sin raspado extra
    try:
        p.foto_url = _foto_de_html(txt, url)
        if p.foto_url:
            p.foto_fuente = f"{fuente} (og:image de la URL aportada por el usuario: {url})"
    except Exception:  # noqa: BLE001
        pass
    return p, "ok", ""


# ------------------------------------------------------------------ Google Académico [V1-G] (v1.1)
_PAT_SCHOLAR_USER = re.compile(r"[?&]user=([A-Za-z0-9_\-]{8,})")
_PAT_SCHOLAR_BUSQ = re.compile(r"scholar\.google\.[a-z.]{2,6}/citations\?[^#]*?view_op=search_authors", re.I)
_CAB_NAVEGADOR = {
    "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                   "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "es-ES,es;q=0.9,en;q=0.8",
}
_MARCAS_CAPTCHA = ("unusual traffic", "g-recaptcha", "recaptcha", "not a robot", "no es un robot",
                   "detected unusual traffic", "human verification")


def _es_url_scholar(texto):
    """[V1-G] URL de perfil de Google Académico (cualquier TLD nacional) → ID de usuario; «» si no lo es."""
    u = str(texto or "").strip()
    if not re.search(r"scholar\.google\.[a-z.]{2,6}/citations", u, re.I):
        return ""
    m = _PAT_SCHOLAR_USER.search(u)
    return m.group(1) if m else ""


def _es_url_scholar_busqueda(texto):
    """[V1-G] [v1.3.1] URL de BÚSQUEDA de autores de Google Académico
    (…/citations?view_op=search_authors&mauthors=…) → TEXTO de la consulta (p. ej. «universidad de
    Matanzas»); «» si no lo es. Es la vía INSTITUCIONAL de Google Académico: la página lista los
    autores con su afiliación y, cuando Google la bloquea (CAPTCHA/403, típico desde redes de
    servidores), el perfil de la institución se RECONSTRUYE en OpenAlex con la misma consulta."""
    u = str(texto or "").strip()
    if not re.search(r"scholar\.google\.[a-z.]{2,6}/citations", u, re.I):
        return ""
    if not _PAT_SCHOLAR_BUSQ.search(u):
        return ""
    m = re.search(r"[?&]mauthors=([^&#]+)", u, re.I)
    if not m:
        return ""
    try:
        consulta = _limpiar_espacios(urllib.parse.unquote_plus(m.group(1)))
    except Exception:  # noqa: BLE001
        consulta = _limpiar_espacios(m.group(1).replace("+", " "))
    return consulta


def _es_captcha(html):
    """[V1-G] Detecta la página de CAPTCHA/anti-bot de Google (función pura)."""
    h = (html or "")[:20000].lower()
    return any(m in h for m in _MARCAS_CAPTCHA)


def _es_login_google(html):
    """[v1.5.1] ¿Google devolvió su página de INICIO DE SESIÓN en vez de resultados (pura)?
    Desde 2025 la búsqueda de autores exige cuenta y un programa anónimo recibe ese formulario."""
    h = html or ""
    if "gs_ai_name" in h or 'id="gsc_prf_in"' in h:
        return False
    m = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    titulo = (m.group(1) if m else "").lower()
    return (any(x in titulo for x in ("cuentas de google", "google accounts", "iniciar sesión", "sign in", "inicia sesión"))
            or 'action="https://accounts.google.com' in h)


def _scholar_parse_perfil(html):
    """[V1-G] Parser del HTML de un perfil de Google Académico (función pura, sin red)."""
    d = {"nombre": "", "afiliacion": "", "correo": "", "intereses": [], "estadisticas": [], "foto": ""}
    m = re.search(r'id="gsc_prf_in"[^>]*>([^<]+)<', html)
    if m:
        d["nombre"] = _limpiar_espacios(_quitar_html(m.group(1)))
    m = re.search(r'class="gsc_prf_il"[^>]*>([^<]+)<', html)
    if m:
        d["afiliacion"] = _limpiar_espacios(_quitar_html(m.group(1)))
    m = re.search(r'class="gsc_prf_ivh"[^>]*>([^<]+)<', html)
    if m:
        d["correo"] = _limpiar_espacios(_quitar_html(m.group(1)))
    d["intereses"] = [_limpiar_espacios(_quitar_html(x)) for x in
                      re.findall(r'class="gsc_prf_int[^"]*"[^>]*>([^<]+)<', html) if _limpiar_espacios(x)]
    d["estadisticas"] = [int(re.sub(r"\D", "", x) or 0) for x in
                         re.findall(r'class="gsc_rsb_std"[^>]*>([^<]+)<', html)]
    try:
        d["foto"] = _foto_de_html(html, "https://scholar.google.com")
    except Exception:  # noqa: BLE001
        d["foto"] = ""
    return d


def _scholar_parse_obras(html):
    """[V1-G] Filas de la tabla de obras de un perfil de Google Académico (función pura)."""
    obras = []
    for fila in re.split(r'<tr[^>]*class="gsc_a_tr"', html)[1:]:
        m = re.search(r'class="gsc_a_at[^"]*"[^>]*>([^<]+)<', fila)
        titulo = _limpiar_espacios(_quitar_html(m.group(1))) if m else ""
        if not titulo:
            continue
        grises = [_limpiar_espacios(_quitar_html(g)) for g in re.findall(r'<div class="gs_gray">([^<]*)</div>', fila)]
        revista = grises[-1] if grises else ""
        m = re.search(r'class="gsc_a_h[^"]*"[^>]*>\s*(\d{4})', fila)
        anio = m.group(1) if m else ""
        m = re.search(r'class="gsc_a_c[^"]*"[^>]*>\s*(?:Cited by|Citado por)\s*(\d+)', fila, re.I)
        citas = int(m.group(1)) if m else 0
        obras.append((titulo, anio, revista, citas))
    return obras


def _nombre_plausible(nombre):
    """[V1-G] Nombre de persona razonable: 2-6 palabras, sin dígitos, longitud acotada."""
    n = _limpiar_espacios(nombre or "")
    if not n or len(n) > 80:
        return False
    palabras = n.split()
    return 1 < len(palabras) <= 6 and not any(ch.isdigit() for ch in n)


def _perfil_scholar_directo(uid, log=None):
    """[V1-G] Descarga directa del perfil de Google Académico (funciona desde redes domésticas;
    desde redes de servidores Google suele responder CAPTCHA/403). Devuelve (Perfil|None, estado, msg)."""
    obras, inf, pag, paginas_html, autores_obra = [], None, 0, [], []
    while pag < 4:   # hasta 400 obras (pagesize máx. 100 × 4 páginas)
        url = (f"https://scholar.google.com/citations?hl=es&user={uid}"
               f"&view_op=list_works&sort=citedby&cstart={pag * 100}&pagesize=100")
        txt, est, err = _http_get(url, timeout=30, intentos=2, cabeceras=_CAB_NAVEGADOR, pausa=2.0)
        if est != "ok" or not txt:
            return None, ("bloqueo" if est == "bloqueo" else "error"), f"HTTP {err or 'sin respuesta'}"
        if _es_captcha(txt):
            return None, "bloqueo", "CAPTCHA/anti-bot de Google"
        if inf is None:
            inf = _scholar_parse_perfil(txt)
            paginas_html.append(txt)     # [v1.5.0] primera página: de aquí salen los coautores
        nuevas = _scholar_parse_obras(txt)
        for fila in re.split(r'<tr[^>]*class="gsc_a_tr"', txt)[1:]:
            g = re.search(r'<div class="gs_gray">(.*?)</div>', fila, re.S)
            if g:
                autores_obra.extend(x.strip(" .…") for x in _quitar_html(g.group(1)).split(","))
        obras.extend(nuevas)
        if len(nuevas) < 100:
            break
        pag += 1
        time.sleep(1.5)
    if not inf or not inf["nombre"]:
        return None, "error", "el HTML no contiene el bloque del perfil"
    # [v1.5.0] coautores del perfil (columna lateral de Google Académico: enlaces gsc_rsb_aa)
    coautores = [_limpiar_espacios(_quitar_html(x)) for x in
                 re.findall(r'class="gsc_rsb_(?:aa|a_desc)"[^>]*>\s*<a[^>]*>([^<]+)</a>',
                            paginas_html[0] if paginas_html else "")]
    coautores = [c for c in coautores if c and _nombre_plausible(c)]
    coautores = _coautores_sin_propio(coautores + [a for a in autores_obra if len(a) >= 5], inf["nombre"])
    partes = [f"Nombre: {inf['nombre']}"]
    if inf["afiliacion"]:
        partes.append(f"Afiliación: {inf['afiliacion']}")
    if inf["correo"]:
        partes.append(f"Correo verificado: {inf['correo']}")
    if inf["intereses"]:
        partes.append("Intereses declarados en Google Académico: " + "; ".join(inf["intereses"]))
    ests = inf["estadisticas"]
    if len(ests) >= 5:
        partes.append(f"Citas totales (Google Académico): {ests[0]}; índice h: {ests[2]}; i10: {ests[4]}")
    if coautores:
        partes.append("Coautores (Google Académico): " + "; ".join(dict.fromkeys(coautores)))
    if obras:
        partes.append(f"Obras ({len(obras)}):")
        partes.extend(f"{t}. {r} ({a})." for t, a, r, c in obras)
    p = Perfil(fuente="google_scholar", etiqueta=inf["nombre"], texto="\n".join(partes), tipo="autor",
               entidad_hint=_normalizar_clave(inf["nombre"]),
               afiliaciones=[inf["afiliacion"]] if inf["afiliacion"] else [],
               nombre_detectado=inf["nombre"], obras=obras, estado="ok")
    if inf.get("foto"):
        p.foto_url = inf["foto"]
        p.foto_fuente = "Google Académico (foto pública del perfil)"
    return p, "ok", f"{len(obras)} obras"


def _wikidata_scholar(uid):
    """[V1-G] Resuelve el nombre del perfil vía Wikidata (P4012 = ID de Google Scholar). Devuelve (nombre, orcid).
    La consulta SPARQL lleva llaves literales: se construye por CONCATENACIÓN, nunca con .format()."""
    q = ('SELECT ?itemLabel ?orcid WHERE { ?item wdt:P4012 "' + str(uid) + '". '
         'OPTIONAL { ?item wdt:P496 ?orcid } '
         'SERVICE wikibase:label { bd:serviceParam wikibase:language "es,en". } }')
    url = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q)
    txt, est, _ = _http_get(url, timeout=30, intentos=1, pausa=0,
                            cabeceras={"User-Agent": "nicho-pipeline/1.1 (detector de nichos académicos)",
                                       "Accept": "application/json"})
    if est != "ok" or not txt:
        return "", ""
    try:
        enlaces = json.loads(txt).get("results", {}).get("bindings", [])
        if enlaces:
            return _limpiar_espacios(enlaces[0].get("itemLabel", {}).get("value", "")), \
                _limpiar_espacios(enlaces[0].get("orcid", {}).get("value", ""))
    except Exception:  # noqa: BLE001
        pass
    return "", ""


def _buscador_nombre_scholar(uid):
    """[V1-G] Resuelve el nombre buscando el ID en Bing/DuckDuckGo: el título del resultado de un
    perfil de Google Académico es «Nombre — Google Scholar» o «… — Google Académico»."""
    consultas = (("Bing", "https://www.bing.com/search?q=%22{0}%22+%22Google+Scholar%22"),
                 ("Bing", "https://www.bing.com/search?q=%22{0}%22+Google+Acad%C3%A9mico"),
                 ("DuckDuckGo", "https://html.duckduckgo.com/html/?q=%22{0}%22+Google+Scholar"))
    for motor, plantilla in consultas:
        txt, est, _ = _http_get(plantilla.format(uid), timeout=20, intentos=1, pausa=0,
                                cabeceras=_CAB_NAVEGADOR)
        if est != "ok" or not txt:
            continue
        titulos = re.findall(r"<h2[^>]*><a[^>]*>(.*?)</a></h2>", txt, re.S) + \
            re.findall(r'class="result__a"[^>]*>(.*?)</a>', txt, re.S)
        for bruto in titulos:
            titulo = _limpiar_espacios(_quitar_html(bruto))
            m = re.match(r"^(.{6,80}?)\s*[-\u2013\u2014]\s*Google (?:Scholar|Acad[ée]mico)$", titulo, re.I)
            if m and _nombre_plausible(m.group(1)):
                return motor, _limpiar_espacios(m.group(1))
        time.sleep(1.0)
    return "", ""


def _tokens_nombre(nombre):
    """Tokens de un nombre de persona (≥3 letras, sin acentos) para comparar candidatos."""
    return [t for t in _normalizar_clave(nombre).split() if len(t) >= 3]


def _elegir_autor_s2(nombre, candidatos):
    """[V1-G] Elige el autor de Semantic Scholar más parecido al nombre (pura, determinista).
    Guardas de homónimos: exige ≥2 tokens compartidos y que el candidato contenga el nombre de pila
    (primer token) o un solapamiento casi total; evita elegir «María González Hernández» buscando a
    «Walfredo González Hernández» aunque comparta los apellidos y tenga más obras."""
    blancos = _tokens_nombre(nombre)
    if not blancos:
        return None
    bset = set(blancos)
    mejor, mejor_p = None, 0.0
    for c in candidatos:
        cand = set(_tokens_nombre(c.get("name") or ""))
        if not cand:
            continue
        inter = len(bset & cand)
        j = inter / max(1, len(bset | cand))
        if inter < min(2, len(bset)) or (blancos[0] not in cand and j < 0.9):
            continue
        p = j + min(0.15, (c.get("paperCount") or 0) / 2000.0)
        if p > mejor_p:
            mejor, mejor_p = c, p
    return mejor if (mejor is not None and mejor_p >= 0.5) else None


def _s2_buscar_autor(nombre, intentos=3):
    """[V1-G] Búsqueda de autor en Semantic Scholar (API pública, sin clave). Devuelve lista de candidatos.
    La API limita peticiones (429): se reintenta con pausa creciente antes de rendirse."""
    url = ("https://api.semanticscholar.org/graph/v1/author/search?query=" + urllib.parse.quote(nombre)
           + "&fields=name,paperCount,citationCount,hIndex")
    for i in range(intentos):
        txt, est, _ = _http_get(url, timeout=25, intentos=1, pausa=0, cabeceras={"Accept": "application/json"})
        if est == "ok" and txt:
            try:
                return json.loads(txt).get("data") or []
            except Exception:  # noqa: BLE001
                return []
        time.sleep(2.5 + 2.0 * i)
    return []


def _s2_obras_autor(author_id, intentos=3, coautores=None):
    """[V1-G] Obras (título, año, revista, citas) y resúmenes de un autor de Semantic Scholar.
    Reintenta con pausa creciente ante 429."""
    if not author_id:
        return [], []
    url = (f"https://api.semanticscholar.org/graph/v1/author/{author_id}/papers"
           "?fields=title,year,venue,citationCount,abstract,authors&limit=100")
    txt, est = "", "bloqueo"
    for i in range(intentos):
        txt, est, _ = _http_get(url, timeout=40, intentos=1, pausa=0, cabeceras={"Accept": "application/json"})
        if est == "ok" and txt:
            break
        time.sleep(2.5 + 2.0 * i)
    if est != "ok" or not txt:
        return [], []
    obras, resumenes = [], []
    try:
        for x in json.loads(txt).get("data") or []:
            titulo = _limpiar_espacios(x.get("title") or "")
            if not titulo:
                continue
            obras.append((titulo, str(x.get("year") or ""), _limpiar_espacios(x.get("venue") or ""),
                          x.get("citationCount") or 0))
            if coautores is not None:
                coautores.extend(a.get("name") or "" for a in (x.get("authors") or []))
            res = _limpiar_espacios(x.get("abstract") or "")
            if res and len(resumenes) < 30:
                resumenes.append(res[:600])
    except Exception:  # noqa: BLE001
        pass
    return obras, resumenes


def _clave_obra(titulo):
    """Clave de desduplicación de títulos de obras (minúsculas, sin acentos, signos ni años sueltos)."""
    t = re.sub(r"\b\d+\b", " ", _normalizar_clave(titulo))
    return re.sub(r"\s+", " ", t).strip()[:64]


def _crossref_obras(nombre, claves_existentes=(), coautores=None):
    """[V1-G] Obras de Crossref por nombre de autor, sin repetir las ya conocidas (títulos distintos)."""
    url = ("https://api.crossref.org/works?query.author=" + urllib.parse.quote(nombre)
           + "&rows=80&select=title,author,container-title,published,is-referenced-by-count"
           "&mailto=nichos@ejemplo.org")
    txt, est, _ = _http_get(url, timeout=30, intentos=1, pausa=0, cabeceras={"Accept": "application/json"})
    if est != "ok" or not txt:
        return []
    blancos = set(_tokens_nombre(nombre))
    existentes = {_clave_obra(t) for t, _, _, _ in (claves_existentes or [])}
    salidas = []
    try:
        for it in json.loads(txt).get("message", {}).get("items") or []:
            autores = " ".join((a.get("family") or "") + " " + (a.get("given") or "")
                               for a in (it.get("author") or []))
            cand = set(_tokens_nombre(autores))
            if sum(1 for t in blancos if t in cand) < min(2, max(1, len(blancos))):
                continue
            titulo = _limpiar_espacios((it.get("title") or [""])[0])
            if not titulo or _clave_obra(titulo) in existentes:
                continue
            if coautores is not None:
                coautores.extend(_limpiar_espacios(f"{a.get('given') or ''} {a.get('family') or ''}")
                                 for a in (it.get("author") or []))
            anio = ""
            dp = (it.get("published") or {}).get("date-parts") or [[""]]
            if dp and dp[0]:
                anio = str(dp[0][0] or "")
            salidas.append((titulo, anio, _limpiar_espacios((it.get("container-title") or [""])[0]),
                            it.get("is-referenced-by-count") or 0))
    except Exception:  # noqa: BLE001
        pass
    return salidas


def _partir_urls(valores):
    """[v1.5.3] Separa URL escritas juntas con comas, «;», espacios o líneas (pura), sin repetidas.
    Solo corta delante de «http», así que las comas propias de una URL se respetan."""
    sal = []
    for v in (valores or []):
        for u in re.split(r"[,;\s]+(?=https?://)", str(v or "").strip()):
            u = u.strip().rstrip(",;")
            if u and u not in sal:
                sal.append(u)
    return sal


def _pista_para(url, urls, pista):
    """[v1.5.3] Pista de nombre que corresponde a UN perfil (pura). Varias pistas separadas por «;»
    siguen el orden de las URL de perfiles; una sola pista nunca se reparte entre varias personas."""
    perfiles = [u for u in urls if _es_url_scholar(u)]
    pistas = [x.strip() for x in str(pista or "").split(";")]
    if len(perfiles) <= 1:
        return pistas[0]
    if len(pistas) != len(perfiles) or url not in perfiles:
        return ""
    return pistas[perfiles.index(url)]


def _perfil_scholar(ident, nombre_hint="", log=None):
    """[V1-G] Perfil de Google Académico → Perfil. Cadena de resolución completa:
    (1) descarga directa del HTML del perfil (nombre, afiliación, intereses, citas, h, i10, obras);
    (2) si Google la bloquea (CAPTCHA/403), se resuelve el NOMBRE con el ID: Wikidata P4012 →
    Bing → DuckDuckGo → pista de nombre del usuario; (3) con el nombre, el perfil se RECONSTRUYE
    con las obras de Semantic Scholar y Crossref (y ORCID si Wikidata lo aporta, que el llamador
    descarga aparte). Devuelve (Perfil|None, estado, mensaje). NUNCA lanza: cualquier error interno
    se convierte en un estado legible."""
    L = log or (lambda *a, **k: None)
    try:
        return _perfil_scholar_interno(ident, nombre_hint, L)
    except Exception as e:  # noqa: BLE001
        L(f"Google Académico ({ident}): error interno de resolución ({type(e).__name__}: {e}); "
          "pegue el texto del perfil", "error")
        return None, "error", f"error interno: {type(e).__name__}"


def _perfil_scholar_interno(ident, nombre_hint, L):
    crudo = str(ident or "").strip()
    uid = _es_url_scholar(crudo) or (crudo if re.fullmatch(r"[A-Za-z0-9_\-]{8,}", crudo) else "")
    if not uid:
        return None, "error", "la entrada no es una URL ni un ID de Google Académico"
    if HAVE_REQ:
        p, est, err = _perfil_scholar_directo(uid, log=L)
        if est == "ok" and p:
            L(f"Google Académico ({uid}): perfil descargado directamente ({err})", "info")
            return p, "ok", err
        L(f"Google Académico ({uid}): descarga directa no disponible ({err}); se resuelve el autor por nombre", "aviso")
    # resolución del NOMBRE a partir del ID
    orcid_wd = ""
    nombre = _limpiar_espacios(nombre_hint or "")
    via = "pista de nombre del usuario" if nombre else ""
    if not nombre:
        n_wd, orcid_wd = _wikidata_scholar(uid)
        if _nombre_plausible(n_wd):
            nombre, via = n_wd, "Wikidata (P4012)"
    if not nombre:
        motor, n_bus = _buscador_nombre_scholar(uid)
        if _nombre_plausible(n_bus):
            nombre, via = n_bus, f"buscador {motor}"
    if not nombre:
        L(f"Google Académico ({uid}): Google bloqueó el acceso automático y no se resolvió el nombre del autor "
          "(Wikidata, Bing y DuckDuckGo sin resultado); indique la pista de nombre o pegue el texto del perfil", "error")
        return None, "bloqueo", "sin nombre resoluble"
    L(f"Resolución de nombre ({via}): «{nombre}»", "info")
    # reconstrucción del perfil con las APIs académicas abiertas
    obras, resumenes, s2_n, elegido, co = [], [], 0, None, []
    if HAVE_REQ:
        elegido = _elegir_autor_s2(nombre, _s2_buscar_autor(nombre) or [])
        if elegido:
            obras, resumenes = _s2_obras_autor(elegido.get("authorId") or "", coautores=co)
            s2_n = len(obras)
            if obras:
                L(f"Google Académico ({uid}): autor «{elegido.get('name')}» en Semantic Scholar ({s2_n} obras, "
                  f"h={elegido.get('hIndex', '')}, citas={elegido.get('citationCount', '')})", "info")
        else:
            L(f"Google Académico ({uid}): sin coincidencia en Semantic Scholar; se usa Crossref", "aviso")
        time.sleep(1.0)
        obras.extend(_crossref_obras(nombre, claves_existentes=obras, coautores=co))
    if not obras:
        L(f"Google Académico ({uid}): nombre «{nombre}» resuelto pero sin obras recuperables; pegue el texto del perfil", "error")
        return None, "bloqueo", "sin obras recuperables"
    texto = [f"Nombre: {nombre}",
             f"Fuente: Google Académico ID {uid}; nombre resuelto vía {via} (Google bloqueó la descarga directa)"]
    if elegido:
        texto.append(f"Citas acumuladas (Semantic Scholar): {elegido.get('citationCount', 0)}; "
                     f"índice h: {elegido.get('hIndex', '')}")
    co = _coautores_sin_propio([x for x in co if x], nombre)
    if co:
        texto.append("Coautores (publicaciones): " + "; ".join(co[:40]))
    texto.append(f"Obras ({len(obras)}):")
    texto.extend(f"{t}. {r} ({a})." for t, a, r, c in obras)
    if resumenes:
        texto.append("Resúmenes: " + " ".join(resumenes[:20]))
    p = Perfil(fuente="google_scholar", etiqueta=nombre, texto="\n".join(texto), tipo="autor",
               entidad_hint=_normalizar_clave(nombre), nombre_detectado=nombre, orcid=orcid_wd,
               obras=obras, estado="aviso")
    L(f"Google Académico ({uid}): perfil reconstruido con {len(obras)} obras "
      f"(Semantic Scholar: {s2_n}, Crossref: {len(obras) - s2_n})", "info")
    return p, "aviso", f"{len(obras)} obras"


# ------------------------------------ búsquedas de autores institucionales [V1-G] (v1.3.1)
def _scholar_parse_busqueda(html):
    """[V1-G] [v1.5.0] Parser del HTML de una BÚSQUEDA de autores de Google Académico (función pura,
    sin red): cada bloque de autor aporta nombre, afiliación, correo, intereses, citas y el ID de
    usuario del enlace del nombre (para unificar y descargar su perfil). Google cambia el HTML a
    menudo: se prueban CUATRO contenedores (gsc_1usr, gs_scl, gs_ai_t y troceo por gs_ai_name),
    de modo que 0 autores signifique de verdad «la página no trae autores» y no «el contenedor
    cambió de nombre». Devuelve (autores, contenedor_usado)."""
    sal = []
    contenedor = ""
    bloques, contenedor = _bloques_autores_scholar(html)
    for bloque in bloques:
        d = {"nombre": "", "afiliacion": "", "correo": "", "intereses": [], "citas": "", "user": ""}
        m = re.search(r'class="gs_ai_name"[^>]*>\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', bloque, re.S)
        if m:
            d["nombre"] = _limpiar_espacios(_quitar_html(m.group(2)))
            mu = _PAT_SCHOLAR_USER.search(m.group(1))
            if mu:
                d["user"] = mu.group(1)
        else:
            m = re.search(r'class="gs_ai_name"[^>]*>(.*?)</(?:div|h3|span)>', bloque, re.S)
            if m:
                d["nombre"] = _limpiar_espacios(_quitar_html(m.group(1)))
        m = re.search(r'class="gs_ai_aff"[^>]*>(.*?)</div>', bloque, re.S)
        if not m:
            m = re.search(r'class="gs_ai_aff"[^>]*>([^<]+)<', bloque)
        if m:
            d["afiliacion"] = _limpiar_espacios(_quitar_html(m.group(1)))
        m = re.search(r'class="gs_ai_eml"[^>]*>([^<]+)<', bloque)
        if m:
            d["correo"] = _limpiar_espacios(_quitar_html(m.group(1)))
        m = re.search(r'class="gs_ai_cby"[^>]*>(?:Cited by|Citado por)\s*([0-9]+)', bloque, re.I)
        if m:
            d["citas"] = m.group(1)
        d["intereses"] = [_limpiar_espacios(_quitar_html(x)) for x in
                          re.findall(r'class="gs_ai_one_int"[^>]*>([^<]+)<', bloque)]
        if d["nombre"]:
            sal.append(d)
    return sal, contenedor


def _bloques_autores_scholar(html):
    """[v1.5.0] Extrae los BLOQUES de autor de una página de búsqueda de Google Académico (pura):
    prueba contenedores conocidos en orden y, si ninguno aparece pero hay nombres de autor, trocea
    por el propio nombre. Devuelve (lista de bloques, nombre del contenedor usado; «» si ninguno)."""
    h = html or ""
    patrones = [
        (r'<div class="gsc_1usr".*?(?=<div class="gsc_1usr"|</ol>|$)', "gsc_1usr"),
        (r'<div class="gs_scl".*?(?=<div class="gs_scl"|</ol>|$)', "gs_scl"),
        (r'<div class="gs_ai_t".*?(?=<div class="gs_ai_t"|$)', "gs_ai_t"),
    ]
    for pat, nombre in patrones:
        bloques = re.findall(pat, h, re.S)
        if bloques:
            return bloques, nombre
    if re.search(r'class="gs_ai_name"', h):
        partes = re.split(r'(?=class="gs_ai_name")', h, flags=re.S)
        return [p for p in partes[1:]], "gs_ai_name"
    return [], ""


# ------------------------------------------------------- [v1.4.0] unificación institucional (puras)
def _scholar_parse_siguiente(html, url_actual=""):
    """[v1.4.0] URL de la PÁGINA SIGUIENTE de una búsqueda de autores de Google Académico (función
    pura). Tres variantes: (1) enlace «Siguiente/Next» (clase gs_ai_pnext, aria-label o texto);
    (2) el BOTÓN gs_btnPR, cuyo onclick lleva el cursor after_author y astart con escapes \x3d/\x26;
    (3) cualquier onclick con after_author. La URL se construye sobre la PRIMERA página de la misma
    búsqueda (url_actual) para no arrastrar cursores anteriores. «» si no hay más páginas."""
    h = html or ""
    m = (re.search(r'<a[^>]+class="[^"]*gs_ai_pnext[^"]*"[^>]*href="([^"]+)"', h, re.I)
         or re.search(r'<a[^>]+href="([^"]+)"[^>]*class="[^"]*gs_ai_pnext[^"]*"', h, re.I)
         or re.search(r'<a[^>]+aria-label="(?:Siguiente|Next)"[^>]*href="([^"]+)"', h, re.I)
         or re.search(r'<a[^>]+href="([^"]+)"[^>]*>\s*(?:Siguiente|Next)\s*<', h, re.I | re.S))
    if m:
        return _html.unescape(m.group(1))
    base = _scholar_url_base_busqueda(url_actual)
    for onclick in re.findall(r'onclick="([^"]+)"', h, re.I):
        oc = onclick.replace("\\x3d", "=").replace("\\x26", "&").replace("\\3d", "=").replace("\\26", "&")
        ma = re.search(r"after_author=([A-Za-z0-9_+\-]+)", oc)
        ms = re.search(r"astart=(\d+)", oc)
        if base and ma:
            extra = "&after_author=" + ma.group(1)
            if ms:
                extra += "&astart=" + ms.group(1)
            return base + extra
    return ""


def _scholar_url_base_busqueda(url):
    """[v1.4.0] URL de la PRIMERA página de la MISMA búsqueda (pura): quita after_author,
    before_author y astart para empezar en astart=0 y recorrer la cadena completa desde el
    principio (una URL de página avanzada o de «página anterior» no debe sesgar la lista)."""
    u = str(url or "").strip()
    m = re.match(r'(https?://scholar\.google\.[a-z.]{2,6}/citations)\?([^#]*)', u, re.I)
    if not m:
        return ""
    pares = []
    for p in m.group(2).split("&"):
        if not p:
            continue
        if p.split("=", 1)[0].lower() in ("after_author", "before_author", "astart"):
            continue
        pares.append(p)
    return m.group(1) + "?" + "&".join(pares)


def _scholar_diagnostico(html):
    """[v1.5.0] Diagnóstico de una página de búsqueda de Google Académico SIN autores reconocidos
    (pura): cuenta los marcadores conocidos para explicar en el registro POR QUÉ no se detectaron
    autores (verificación/CAPTCHA, página de consentimiento, cambio de formato o página vacía)."""
    h = html or ""
    m = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    titulo = _limpiar_espacios(_quitar_html(m.group(1)))[:140] if m else ""
    return dict(bytes=len(h), gsc_1usr=h.count('class="gsc_1usr"'), gs_scl=h.count('class="gs_scl"'),
                gs_ai_name=h.count("gs_ai_name"), captcha=int(bool(_es_captcha(h))), titulo=titulo)


def _autores_dedupe(autores):
    """[v1.4.0] Deduplicación determinista de los autores de una búsqueda (pura): clave = ID de
    Google Académico si lo hay, si no nombre normalizado; conserva el orden de aparición."""
    vistos, sal = set(), []
    for a in autores or []:
        if not isinstance(a, dict) or not (a.get("nombre") or "").strip():
            continue
        clave = (a.get("user") or "").strip() or _normalizar_clave(a.get("nombre", ""))
        if clave in vistos:
            continue
        vistos.add(clave)
        sal.append(a)
    return sal


def _coincide_nombre(nombre_a, nombre_b, umbral=0.6):
    """[v1.4.0] ¿Dos cadenas se refieren a la misma persona? (pura, determinista): Jaccard de los
    tokens del nombre (>= 3 letras, sin acentos) por encima del umbral, o contención casi total
    (>= 2 tokens compartidos y un nombre contenido en el otro: «Yusef El-Assafiri O.» ⊂ completo)."""
    ta, tb = set(_tokens_nombre(nombre_a)), set(_tokens_nombre(nombre_b))
    if not ta or not tb:
        return False
    if len(ta & tb) / len(ta | tb) >= umbral:
        return True
    return len(ta & tb) >= 2 and (ta <= tb or tb <= ta)


def _rg_parse_busqueda(html):
    """[v1.4.0] Parser de la búsqueda de investigadores de ResearchGate (pura): primeros enlaces
    /profile/<slug> con el texto del enlace. Lista vacía si la página está bloqueada o sin resultados."""
    sal = []
    for m in re.finditer(r'href="(/profile/[^"?#+]+)"[^>]*>([^<]{3,120})<', html or "", re.I):
        slug = _limpiar_espacios(m.group(1))
        texto = _limpiar_espacios(_quitar_html(m.group(2)))
        if slug and all(s != slug for s, _ in sal):
            sal.append((slug, texto))
        if len(sal) >= 10:
            break
    return sal


def _area_dominante(lista_unesco):
    """[v1.4.0] Área universitaria dominante de una entidad (pura): la primera categoría de su
    mapeo UNESCO (mapear_taxonomia devuelve las categorías ordenadas por score acumulado).
    Devuelve (código, nombre ES, nombre EN); ("", "", "") si no hay evidencia taxonómica."""
    for cod, n1, n2, _sc, _ev in (lista_unesco or []):
        if cod:
            return str(cod), str(n1), str(n2)
    return "", "", ""


# ------------------------------------------------------------------ [v1.5.0] macroáreas universitarias
# Grandes áreas universitarias (las áreas UNESCO finas fragmentaban el ranking: nombres repetidos en
# áreas diminutas). Cada una con palabras clave ES/EN de evidencia; el orden es el de desempate.
MACROAREAS = (
    ("adm", "Administración de empresas", "Business administration",
     ("administración", "administracion", "gestión", "gestion", "gerencia", "empresa", "empresas", "negocios",
      "marketing", "contabilidad", "auditoría", "auditoria", "capital humano", "liderazgo", "empresarial",
      "management", "business", "accounting", "entrepreneurship", "logística", "logistica", "turismo",
      "organizacional", "comercialización", "comercializacion", "recursos humanos")),
    ("eco", "Economía y finanzas", "Economics and finance",
     ("economía", "economia", "finanzas", "financiero", "financiera", "inversión", "inversion", "banca",
      "tributación", "tributacion", "fiscal", "economics", "finance", "macroeconomía", "microeconomía",
      "comercio exterior", "desarrollo económico", "desarrollo economico", "moneda")),
    ("edu", "Educación", "Education",
     ("educación", "educacion", "pedagogía", "pedagogia", "enseñanza", "ensenanza", "docencia", "formación",
      "formacion", "aprendizaje", "currículo", "curriculo", "didáctica", "didactica", "education",
      "teaching", "learning", "higher education", "estudiantes", "alumnos")),
    ("ing", "Ingeniería y tecnología", "Engineering and technology",
     ("ingeniería", "ingenieria", "mecánica", "mecanica", "eléctrica", "electrica", "electrónica",
      "electronica", "metalurgia", "materiales", "maquinaria", "mantenimiento", "energía", "energia",
      "construcción", "construccion", "mecatrónica", "hidráulica", "engineering", "manufacturing",
      "thermodynamics", "robot", "automatización", "automatizacion", "nanotecnología", "soldadura")),
    ("inf", "Informática", "Computer science",
     ("informática", "informatica", "computación", "computacion", "software", "redes", "algoritmo",
      "inteligencia artificial", "aprendizaje automático", "aprendizaje automatico", "programación",
      "programacion", "ciberseguridad", "computer", "computing", "machine learning", "big data",
      "minería de datos", "mineria de datos", "bases de datos")),
    ("sal", "Ciencias médicas y de la salud", "Medical and health sciences",
     ("salud", "medicina", "médico", "medico", "clínica", "clinica", "enfermería", "enfermeria",
      "estomatología", "estomatologia", "odontología", "odontologia", "pacientes", "diagnóstico",
      "diagnostico", "terapéutica", "terapeutica", "health", "medical", "nursing", "dentistry",
      "epidemiología", "epidemiologia", "farmacia", "nutrición", "nutricion", "psicología clínica")),
    ("nat", "Ciencias naturales", "Natural sciences",
     ("matemática", "matematica", "matemáticas", "física", "fisica", "química", "quimica", "biología",
      "biologia", "geología", "geologia", "astronomía", "astronomia", "botánica", "zoología", "ecología",
      "ecologia", "genética", "mathematics", "physics", "chemistry", "biology", "statistics",
      "estadística", "estadistica", "bioquímica")),
    ("soc", "Ciencias sociales y jurídicas", "Social sciences and law",
     ("sociología", "sociologia", "derecho", "jurídico", "juridico", "legal", "política", "politica",
      "psicología", "psicologia", "criminología", "comunidad", "sociology", "law", "psychology",
      "political science", "demografía", "demografia", "género", "genero", "antropología",
      "desarrollo local", "gobernanza")),
    ("hum", "Humanidades y artes", "Humanities and arts",
     ("historia", "filosofía", "filosofia", "lengua", "lingüística", "linguistica", "literatura",
      "cultura", "arte", "artes", "patrimonio", "traducción", "traduccion", "idiomas", "teología",
      "history", "philosophy", "literature", "linguistics", "arts", "cultural", "música", "musica")),
    ("agr", "Agricultura, ganadería y veterinaria", "Agriculture, forestry and veterinary",
     ("agricultura", "agropecuaria", "agronomía", "agronomia", "ganadería", "ganaderia", "veterinaria",
      "cultivos", "suelos", "forestal", "pastos", "forraje", "agricultural", "veterinary", "crop",
      "livestock", "pecuaria")),
)
MACROAREA_OTRA = ("otra", "Otras ciencias", "Other sciences")

# código UNESCO (TAX_UNESCO del script) → macroárea
_UNESCO_MACRO = {"01": "edu", "02": "hum", "03": "soc", "04": "adm", "05": "soc", "06": "hum",
                 "07": "inf", "08": "ing", "09": "agr", "10": "agr", "11": "sal", "12": "sal",
                 "13": "nat", "14": "nat", "15": "nat", "16": "nat", "17": "nat", "18": "nat",
                 "19": "ing", "20": "ing", "21": "ing", "22": "ing", "23": "ing", "24": "ing"}


def _macroarea_de_texto(texto, contexto=""):
    """[v1.5.0] Macroárea de un bloque de texto (pura): cuenta las apariciones de las palabras clave
    ES/EN de cada macroárea y devuelve la de MAYOR recuento (empate → orden de la lista; sin
    coincidencias → MACROAREA_OTRA)."""
    t = _normalizar_clave(str(texto or ""))
    if not t:
        return MACROAREA_OTRA, {}
    votos = {}
    for cod, es, en, kws in MACROAREAS:
        n = 0
        for kw in kws:
            k = _normalizar_clave(kw)
            if k and k in t:
                n += t.count(k)
        if n:
            votos[cod] = n
    if votos.get("adm") and _contexto_educativo(contexto or t):
        n = sum(t.count(g) for g in ("gestion", "gerencia", "administracion", "management"))
        n = min(n, votos["adm"])
        if n:
            votos["adm"] -= n
            votos["edu"] = votos.get("edu", 0) + n
            votos = {k: v for k, v in votos.items() if v > 0}
    if _es_investigacion_educativa(contexto):
        votos["edu"] = max(list(votos.values()) + [0]) + 1
    if not votos:
        return MACROAREA_OTRA, votos
    cod = sorted(votos.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
    es, en = next(((es, en) for c, es, en, _k in MACROAREAS if c == cod), MACROAREA_OTRA[1:])
    return (cod, es, en), votos


def _macroarea_entidad(ctx, eid):
    """[v1.5.0] Macroárea dominante de UNA ENTIDAD AUTOR (lee el contexto, determinista): votan
    (1) los términos de su nicho (peso = score del término), (2) sus palabras clave e intereses
    declarados (ORCID/Google Académico) y (3) el código UNESCO de nivel 1 del mapeo taxonómico
    (+2 votos). Una persona queda en UNA gran área — así el ranking no repite nombres en áreas
    diminutas. Devuelve ((cod, es, en), votos dict, texto de evidencia)."""
    partes = []
    for f in (ctx.nichos_ent.get(eid) or [])[:30]:
        peso = max(1, int(round(float(f.get("score") or 0) * 4)))
        partes.append((f.get("termino") or "") + " ")  # presencia; el peso real entra como repeticiones
        partes.append(" ".join([f.get("termino") or ""] * peso) + " ")
    for p in (ctx.por_entidad.get(eid) or []):
        for linea in (p.texto or "").split("\n"):
            if linea.startswith(("Palabras clave", "Intereses")):
                partes.append(linea + " ")
    texto = " ".join(partes)
    (cod, es, en), votos = _macroarea_de_texto(
        texto, _contexto_de(ctx.por_entidad.get(eid)))
    for fila_u in (ctx.unesco.get(eid) or [])[:3]:
        m = _UNESCO_MACRO.get(str(fila_u[0])[:2] if fila_u[0] else "")
        if m:
            votos[m] = votos.get(m, 0) + 2
    if votos and votos.get(cod, 0) < max(votos.values()):
        cod = sorted(votos.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
        es, en = next(((es2, en2) for c, es2, en2, _k in MACROAREAS if c == cod), MACROAREA_OTRA[1:])
    evidencia = "; ".join(f"{k}:{v}" for k, v in sorted(votos.items(), key=lambda kv: (-kv[1], kv[0]))[:4])
    return (cod, es, en), votos, evidencia


# ------------------------------------------------------------------ [v1.6.5] taxonomía 3 niveles
# Nivel 1 área amplia > Nivel 2 subárea > Nivel 3 especialidad/nicho fino. Taxonomía curada
# bilingüe ES/EN incorporada (desarrollada en Educación/Psicología/Informática y extensible);
# cada nodo L3 trae sinónimos y expresiones multipalabra. Lo no clasificado queda declarado
# «sin clasificar en nivel 3», nunca forzado. Exportable/importable JSON/CSV (--taxonomia).
# Formato: (L1_es, L1_en, L2_es, L2_en, L3_es, L3_en, términos ES/EN)
_TAX3 = (
 # --- Educación > Aprendizaje
 ("Educación","Education","Aprendizaje","Learning","Aprendizaje desarrollador","Developmental learning",
  ("aprendizaje desarrollador","developmental learning","aprendizaje desarrollante","enfoque desarrollador","desarrollo de la personalidad en el aprendizaje")),
 ("Educación","Education","Aprendizaje","Learning","Aprendizaje creativo y creatividad","Creative learning and creativity",
  ("aprendizaje creativo","creative learning","creatividad","creativity","pensamiento creativo","creative thinking","desarrollo de la creatividad","creativity development")),
 ("Educación","Education","Aprendizaje","Learning","Competencias","Competencies",
  ("competencia","competencias","competency","competencies","competence","enfoque por competencias","competency based","competence based")),
 ("Educación","Education","Aprendizaje","Learning","Habilidades","Skills",
  ("habilidad","habilidades","skill","skills","habilidad modelar","desarrollo de habilidades","skills development")),
 ("Educación","Education","Aprendizaje","Learning","Aprendizaje autorregulado y metacognición","Self-regulated learning and metacognition",
  ("autorregulado","autorregulación","self regulated","metacognición","metacognition","estrategias de aprendizaje","learning strategies")),
 ("Educación","Education","Aprendizaje","Learning","Aprendizaje colaborativo","Collaborative learning",
  ("aprendizaje colaborativo","collaborative learning","aprendizaje cooperativo","cooperative learning","trabajo colaborativo","trabajo en equipo")),
 ("Educación","Education","Aprendizaje","Learning","Motivación y compromiso del estudiante","Student motivation and engagement",
  ("motivación","motivation","compromiso del estudiante","student engagement","interés por el aprendizaje","actitud hacia")),
 ("Educación","Education","Aprendizaje","Learning","Subjetividad y configuración subjetiva","Subjectivity and subjective configuration",
  ("subjetividad","subjectivity","configuración subjetiva","subjective configuration","sentido subjetivo","espacios de aprendizaje")),
 # --- Educación > Enseñanza/Didáctica
 ("Educación","Education","Enseñanza y didáctica","Teaching and didactics","Didáctica de la informática","Didactics of informatics",
  ("didáctica de la informática","didactica de la informatica","enseñanza de la informática","informatics teaching","teaching informatics","enseñanza de la computación","didáctica de la computación","informatics didactics","proceso de enseñanza aprendizaje de la informática","aprendizaje desarrollador de la informática")),
 ("Educación","Education","Enseñanza y didáctica","Teaching and didactics","Didáctica general","General didactics",
  ("didáctica","didactica","didactics","leyes de la didáctica","proceso de enseñanza aprendizaje","teaching learning process","enseñanza aprendizaje")),
 ("Educación","Education","Enseñanza y didáctica","Teaching and didactics","Enseñanza de la programación","Teaching programming",
  ("enseñanza de la programación","teaching programming","aprendizaje de la programación","programming learning","programación en la enseñanza")),
 ("Educación","Education","Enseñanza y didáctica","Teaching and didactics","Aprendizaje basado en proyectos","Project-based learning",
  ("aprendizaje basado en proyectos","project based learning","project focus","enfoque de proyecto","enfoque de proyectos","método de proyectos")),
 ("Educación","Education","Enseñanza y didáctica","Teaching and didactics","Métodos y estrategias de enseñanza","Teaching methods and strategies",
  ("método de enseñanza","métodos de enseñanza","estrategia didáctica","estrategias didácticas","teaching method","teaching strategy","sistema de tareas","tareas docentes")),
 ("Educación","Education","Enseñanza y didáctica","Teaching and didactics","Diseño instruccional","Instructional design",
  ("diseño instruccional","instructional design","diseño didáctico","secuencia didáctica","planificación de la enseñanza")),
 # --- Educación > Formación de profesores
 ("Educación","Education","Formación de profesores","Teacher education","Formación inicial docente","Initial teacher education",
  ("formación inicial de profesores","formación de profesores","formación docente","teacher education","teacher training","formación de maestros","carrera pedagógica")),
 ("Educación","Education","Formación de profesores","Teacher education","Formación permanente del profesorado","Continuing teacher development",
  ("formación permanente","superación profesional","desarrollo profesional docente","professional development of teachers","capacitación docente")),
 ("Educación","Education","Formación de profesores","Teacher education","Competencias docentes","Teaching competencies",
  ("competencia docente","competencias docentes","competencias del profesor","teaching competence","desempeño docente","desempeño profesional pedagógico")),
 ("Educación","Education","Formación de profesores","Teacher education","Práctica pedagógica","Teaching practice",
  ("práctica pedagógica","práctica docente","teaching practice","práctica laboral","práctica preprofesional")),
 # --- Educación > Formación de profesionales
 ("Educación","Education","Formación de profesionales","Professional education","Formación del profesional informático","Education of computing professionals",
  ("profesional informático","formación del informático","ingeniero informático","computer engineering students","formación de ingenieros informáticos","carrera de informática")),
 ("Educación","Education","Formación de profesionales","Professional education","Educación superior","Higher education",
  ("educación superior","higher education","enseñanza universitaria","university teaching","formación universitaria","estudiantes universitarios","educación universitaria")),
 ("Educación","Education","Formación de profesionales","Professional education","Formación profesional y técnica","Vocational and technical education",
  ("formación profesional","enseñanza técnica","educación técnica","vocational education","formación de profesionales","professional training")),
 # --- Educación > Tecnología educativa
 ("Educación","Education","Tecnología educativa","Educational technology","Entornos virtuales de aprendizaje","Virtual learning environments",
  ("entorno virtual","entornos virtuales","virtual learning environment","aula virtual","plataforma virtual","foros virtuales","virtual forum","moodle","aprendizaje virtual","virtual learning","educación virtual")),
 ("Educación","Education","Tecnología educativa","Educational technology","Alfabetización digital","Digital literacy",
  ("alfabetización digital","digital literacy","competencia digital","digital competence","cultura digital","brecha digital")),
 ("Educación","Education","Tecnología educativa","Educational technology","Alfabetización en IA","AI literacy",
  ("alfabetización en ia","alfabetización en inteligencia artificial","ai literacy","artificial intelligence literacy","competencia en ia")),
 ("Educación","Education","Tecnología educativa","Educational technology","Inteligencia artificial en educación","Artificial intelligence in education",
  ("inteligencia artificial en la educación","inteligencia artificial en educación","artificial intelligence in education","ia generativa","generative ai","chatgpt en educación","tutor inteligente")),
 ("Educación","Education","Tecnología educativa","Educational technology","Recursos educativos digitales y multimedia","Digital and multimedia learning resources",
  ("recurso educativo","recursos educativos","multimedia","herramienta informática","software educativo","educational software","objeto de aprendizaje","learning object","medio de enseñanza")),
 ("Educación","Education","Tecnología educativa","Educational technology","Educación a distancia","Distance education",
  ("educación a distancia","distance education","educación en línea","online learning","aprendizaje en línea","e learning","b learning","educación híbrida")),
 ("Educación","Education","Tecnología educativa","Educational technology","Analíticas de aprendizaje y datos educativos","Learning analytics and educational data",
  ("analíticas de aprendizaje","learning analytics","minería de datos educativos","educational data mining","datos educativos")),
 ("Educación","Education","Tecnología educativa","Educational technology","Pensamiento computacional","Computational thinking",
  ("pensamiento computacional","computational thinking","pensamiento algorítmico","algorithmic thinking")),
 # --- Educación > Evaluación / Currículo / Gestión / Investigación
 ("Educación","Education","Evaluación educativa","Educational assessment","Evaluación formativa","Formative assessment",
  ("evaluación formativa","formative assessment","retroalimentación","feedback educativo")),
 ("Educación","Education","Evaluación educativa","Educational assessment","Evaluación de competencias y del aprendizaje","Competency and learning assessment",
  ("evaluación de competencias","evaluación del aprendizaje","evaluar las interacciones","assessment of learning","evaluación de habilidades")),
 ("Educación","Education","Evaluación educativa","Educational assessment","Instrumentos de evaluación","Assessment instruments",
  ("instrumento de evaluación","instrumento y herramienta","cuestionario de evaluación","rúbrica","rubric","escala de valoración")),
 ("Educación","Education","Currículo","Curriculum","Diseño y desarrollo curricular","Curriculum design and development",
  ("currículo","curriculo","curriculum","diseño curricular","plan de estudios","programa de asignatura","desarrollo curricular")),
 ("Educación","Education","Gestión educativa","Educational management","Gestión universitaria y calidad","University management and quality",
  ("gestión universitaria","gestión educativa","calidad educativa","calidad de la educación","university management","educational management","acreditación")),
 ("Educación","Education","Gestión educativa","Educational management","Liderazgo y dirección educativa","Educational leadership",
  ("liderazgo educativo","dirección educativa","educational leadership","gestión escolar","dirección escolar")),
 ("Educación","Education","Investigación educativa","Educational research","Metodología de la investigación educativa","Educational research methodology",
  ("investigación educativa","investigación pedagógica","educational research","tesis doctoral","ciencias pedagógicas","pedagogical sciences")),
 ("Educación","Education","Investigación educativa","Educational research","Cienciometría y bibliometría","Scientometrics and bibliometrics",
  ("cienciometría","bibliometría","scientometrics","bibliometrics","análisis de citas","citation analysis","citacion","citación")),
 ("Educación","Education","Enseñanza y didáctica","Teaching and didactics","Didáctica de la matemática","Mathematics education",
  ("enseñanza de la matemática","aprendizaje de la matemática","matemática superior","geometría plana","geometría analítica","mathematics education","enseñanza de la geometría","evaluación desarrolladora de los conocimientos matemáticos","conocimientos matemáticos")),
 ("Educación","Education","Educación especial e inclusiva","Special and inclusive education","Atención a la diversidad y discapacidad","Diversity and disability support",
  ("educación especial","retardo en el desarrollo psíquico","discapacidad","inclusión educativa","special education","necesidades educativas especiales")),
 ("Educación","Education","Gestión educativa","Educational management","Gestión de la formación profesional e investigativa","Management of professional and research training",
  ("gestión de la formación profesional","actividad investigativa","trabajo científico estudiantil","gestión de la internacionalización","formación doctoral","research activity management","student research activity")),
 ("Educación","Education","Gestión educativa","Educational management","Calidad y diagnóstico universitario","University quality and diagnosis",
  ("calidad de las universidades","diagnóstico de la calidad","calidad institucional","calidad percibida","university quality")),
 # --- Psicología
 ("Psicología","Psychology","Psicología educativa","Educational psychology","Psicología del aprendizaje","Psychology of learning",
  ("psicología del aprendizaje","psychology of learning","psicología educativa","educational psychology","psicopedagogía")),
 ("Psicología","Psychology","Psicología educativa","Educational psychology","Desarrollo psicológico y personalidad","Psychological development and personality",
  ("desarrollo psicológico","personalidad","personality","desarrollo de la personalidad","psicología del desarrollo","developmental psychology")),
 ("Psicología","Psychology","Psicología clínica","Clinical psychology","Salud mental y psicoterapia","Mental health and psychotherapy",
  ("salud mental","mental health","psicoterapia","psychotherapy","ansiedad","depresión","trastorno")),
 ("Psicología","Psychology","Psicología social","Social psychology","Actitudes y comportamiento social","Attitudes and social behaviour",
  ("psicología social","social psychology","actitudes","representaciones sociales","comportamiento social")),
 ("Psicología","Psychology","Psicometría","Psychometrics","Medición y validación de instrumentos","Measurement and instrument validation",
  ("psicometría","psychometrics","validez","confiabilidad","validación de instrumento","análisis factorial")),
 # --- Informática
 ("Informática","Computer science","Inteligencia artificial","Artificial intelligence","Aprendizaje automático","Machine learning",
  ("aprendizaje automático","machine learning","redes neuronales","neural network","aprendizaje profundo","deep learning")),
 ("Informática","Computer science","Inteligencia artificial","Artificial intelligence","Procesamiento del lenguaje natural","Natural language processing",
  ("procesamiento del lenguaje natural","natural language processing","análisis de sentimientos","sentiment analysis","modelo de lenguaje")),
 ("Informática","Computer science","Ciencia de datos","Data science","Minería de datos y grandes datos","Data mining and big data",
  ("minería de datos","data mining","big data","ciencia de datos","data science","bases de datos","database")),
 ("Informática","Computer science","Ingeniería de software","Software engineering","Desarrollo de software y sistemas web","Software and web systems development",
  ("desarrollo de software","software development","sistemas web","web systems","ingeniería de software","software engineering","aplicación web")),
 ("Informática","Computer science","Redes y seguridad","Networks and security","Ciberseguridad y redes","Cybersecurity and networks",
  ("ciberseguridad","cybersecurity","redes de computadoras","computer networks","seguridad informática")),
 ("Informática","Computer science","Interacción persona-ordenador","Human-computer interaction","Usabilidad y experiencia de usuario","Usability and user experience",
  ("usabilidad","usability","experiencia de usuario","user experience","interfaz de usuario","user interface")),
 # --- Otras áreas (extensible; sin forzar lo que no encaje)
 ("Administración de empresas","Business administration","Gestión empresarial","Business management","Gestión y organización empresarial","Business management and organisation",
  ("gestión empresarial","administración de empresas","business management","gestión organizacional","organizational management","dirección estratégica","inteligencia empresarial","empresas de clase","imagen empresarial","creación de empresas","emprendedores")),
 ("Administración de empresas","Business administration","Gestión empresarial","Business management","Capital humano y liderazgo","Human capital and leadership",
  ("capital humano","human capital","recursos humanos","human resources","liderazgo organizacional")),
 ("Administración de empresas","Business administration","Marketing y emprendimiento","Marketing and entrepreneurship","Marketing","Marketing",
  ("marketing","mercadotecnia","comercialización")),
 ("Administración de empresas","Business administration","Marketing y emprendimiento","Marketing and entrepreneurship","Emprendimiento e innovación","Entrepreneurship and innovation",
  ("emprendimiento","entrepreneurship","innovación empresarial","turismo","tourism")),
 ("Economía y finanzas","Economics and finance","Economía","Economics","Macroeconomía y desarrollo económico","Macroeconomics and economic development",
  ("macroeconomía","desarrollo económico","economic development","economía cubana")),
 ("Economía y finanzas","Economics and finance","Finanzas","Finance","Finanzas y contabilidad","Finance and accounting",
  ("finanzas","finance","contabilidad","accounting","auditoría","inversión")),
 ("Ciencias médicas y de la salud","Medical and health sciences","Medicina clínica","Clinical medicine","Diagnóstico y terapéutica","Diagnosis and therapeutics",
  ("diagnóstico clínico","clinical diagnosis","terapéutica","tratamiento","pacientes","clínica")),
 ("Ciencias médicas y de la salud","Medical and health sciences","Salud pública","Public health","Epidemiología y prevención","Epidemiology and prevention",
  ("epidemiología","epidemiology","salud pública","public health","prevención")),
 ("Ciencias médicas y de la salud","Medical and health sciences","Enfermería y estomatología","Nursing and dentistry","Enfermería","Nursing",
  ("enfermería","nursing","estomatología","odontología","dentistry")),
 ("Ciencias naturales","Natural sciences","Matemática y estadística","Mathematics and statistics","Matemática aplicada y estadística","Applied mathematics and statistics",
  ("matemática","mathematics","estadística","statistics","modelación matemática")),
 ("Ciencias naturales","Natural sciences","Física y química","Physics and chemistry","Física","Physics",
  ("física","physics","química","chemistry","bioquímica")),
 ("Ciencias naturales","Natural sciences","Biología y ecología","Biology and ecology","Biología y medio ambiente","Biology and environment",
  ("biología","biology","ecología","ecology","medio ambiente","environment","genética")),
 ("Ciencias sociales y jurídicas","Social sciences and law","Sociología y comunidad","Sociology and community","Desarrollo local y comunidad","Local development and community",
  ("desarrollo local","local development","comunidad","community","sociología","sociology","gobernanza")),
 ("Ciencias sociales y jurídicas","Social sciences and law","Derecho","Law","Derecho y normas jurídicas","Law and legal norms",
  ("derecho","law","jurídico","legal","normativa")),
 ("Humanidades y artes","Humanities and arts","Historia y cultura","History and culture","Historia y patrimonio","History and heritage",
  ("historia","history","patrimonio","heritage","cultura","culture")),
 ("Humanidades y artes","Humanities and arts","Lengua y literatura","Language and literature","Lingüística y literatura","Linguistics and literature",
  ("lingüística","linguistics","literatura","literature","lengua española","idiomas")),
 ("Ingeniería y tecnología","Engineering and technology","Ingeniería mecánica y materiales","Mechanical engineering and materials","Mecánica, materiales y mantenimiento","Mechanics, materials and maintenance",
  ("ingeniería mecánica","mechanical engineering","materiales","mantenimiento","metalurgia","maquinaria")),
 ("Ingeniería y tecnología","Engineering and technology","Energía y automatización","Energy and automation","Energía y automatización","Energy and automation",
  ("energía","energy","automatización","automation","robótica","robotics")),
 ("Agricultura, ganadería y veterinaria","Agriculture, forestry and veterinary","Producción agropecuaria","Agricultural production","Cultivos y suelos","Crops and soils",
  ("agricultura","agriculture","cultivos","suelos","agropecuaria","crop")),
 ("Agricultura, ganadería y veterinaria","Agriculture, forestry and veterinary","Producción agropecuaria","Agricultural production","Ganadería y veterinaria","Livestock and veterinary",
  ("ganadería","livestock","veterinaria","veterinary","pastos","forraje")),
)
_TAX3_ACTIVA = None  # None = incorporada; lista cargada por --taxonomia/GUI si el usuario la aporta
_TAX3_ORIGEN = "incorporada v1.6.5 / built-in v1.6.5"
# Umbral mínimo de nicho nivel 3 (configurable GUI/CLI): >=5 artículos en la especialidad,
# >=10 % del corpus clasificado y persistencia en >=3 años distintos. Justificación: con 2-3
# artículos cualquier coincidencia temática parece línea; 5 obras con persistencia temporal es
# el mínimo para hablar de especialidad sostenida y no de episodio. Por debajo: temática
# presente/emergente, y puede existir AUTOR SIN NICHO (distinto de sin evidencia por captura).
UMBRAL_NICHO3 = dict(obras=5, pct=10.0, anios=3)


def _tax3_nodos(tax=None):
    return list(tax if tax is not None else (_TAX3_ACTIVA or _TAX3))


def taxonomia3_resumen(tax=None):
    """Nodos por nivel y ramas principales de la taxonomía activa (pura)."""
    nodos = _tax3_nodos(tax)
    return dict(nivel1=len({n[0] for n in nodos}), nivel2=len({(n[0], n[2]) for n in nodos}),
                nivel3=len(nodos), ramas=sorted({n[0] for n in nodos}),
                origen=_TAX3_ORIGEN)


def exportar_taxonomia3(ruta, tax=None):
    """Exporta la taxonomía 3 niveles a JSON o CSV (según extensión) para editarla. Devuelve ruta."""
    nodos = _tax3_nodos(tax)
    ruta = str(ruta)
    if ruta.lower().endswith(".csv"):
        with open(ruta, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["nivel1_es", "nivel1_en", "nivel2_es", "nivel2_en", "nivel3_es",
                        "nivel3_en", "terminos"])
            for n in nodos:
                w.writerow(list(n[:6]) + ["|".join(n[6])])
    else:
        datos = [dict(nivel1_es=n[0], nivel1_en=n[1], nivel2_es=n[2], nivel2_en=n[3],
                      nivel3_es=n[4], nivel3_en=n[5], terminos=list(n[6])) for n in nodos]
        Path(ruta).write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    return ruta


def cargar_taxonomia3(ruta):
    """Carga taxonomía propia JSON/CSV y la activa. Formato: el de exportar_taxonomia3.
    Devuelve (n_nodos, error). Sin eval; filas incompletas se omiten y se cuentan en el error."""
    global _TAX3_ACTIVA, _TAX3_ORIGEN
    try:
        txt = Path(str(ruta)).read_text(encoding="utf-8-sig")
    except Exception as e:  # noqa: BLE001
        return 0, f"no se pudo leer / could not read: {e}"
    nodos, omitidas = [], 0
    try:
        if str(ruta).lower().endswith(".csv"):
            filas = list(csv.DictReader(io.StringIO(txt), delimiter=";"))
            if filas and "nivel1_es" not in (filas[0] or {}):
                filas = list(csv.DictReader(io.StringIO(txt)))
            for f in filas:
                terminos = tuple(t.strip() for t in str(f.get("terminos") or "").split("|") if t.strip())
                vals = [str(f.get(k) or "").strip() for k in
                        ("nivel1_es", "nivel1_en", "nivel2_es", "nivel2_en", "nivel3_es", "nivel3_en")]
                if vals[0] and vals[2] and vals[4] and terminos:
                    nodos.append(tuple(vals) + (terminos,))
                else:
                    omitidas += 1
        else:
            for f in json.loads(txt):
                terminos = tuple(str(t).strip() for t in (f.get("terminos") or []) if str(t).strip())
                vals = [str(f.get(k) or "").strip() for k in
                        ("nivel1_es", "nivel1_en", "nivel2_es", "nivel2_en", "nivel3_es", "nivel3_en")]
                if vals[0] and vals[2] and vals[4] and terminos:
                    nodos.append(tuple(vals) + (terminos,))
                else:
                    omitidas += 1
    except Exception as e:  # noqa: BLE001
        return 0, f"formato no válido / invalid format: {e}"
    if not nodos:
        return 0, "sin nodos válidos / no valid nodes"
    _TAX3_ACTIVA = tuple(nodos)
    _TAX3_ORIGEN = f"propia cargada de {ruta} / user-loaded from {ruta}"
    return len(nodos), (f"{omitidas} filas omitidas / rows skipped" if omitidas else "")


def _ruta3(nodo, m="es"):
    k = 0 if m != "en" else 1
    return f"{nodo[k]} > {nodo[2 + k]} > {nodo[4 + k]}"


def clasificar_obra3(obra, tax=None):
    """[v1.6.5] Clasificación 3 niveles de UNA obra (pura, multietiqueta ponderada):
    título ×3, keywords/topics ×2,5, resumen ×1, revista ×0,5; expresión multipalabra suma
    bonus por longitud. Conserva hasta 3 rutas con score >= máx(2; 35 % del mejor), peso
    fraccionado normalizado (suma 1), evidencia (términos que dispararon) y confianza.
    Sin evidencia suficiente devuelve [] («sin clasificar en nivel 3», declarado)."""
    o = obra or {}
    campos = ((_normalizar_clave(o.get("titulo") or ""), 3.0),
              (_normalizar_clave(" ".join(list(o.get("keywords") or []) +
                                           list(o.get("temas") or []))), 2.5),
              (_normalizar_clave(o.get("resumen") or ""), 1.0),
              (_normalizar_clave(o.get("revista") or ""), 0.5))
    temas_j = o.get("temas_jerarquia") or []
    texto_j = _normalizar_clave(" ".join(str(x) for t in temas_j if isinstance(t, dict)
                                         for x in (t.get("domain"), t.get("field"),
                                                   t.get("subfield"), t.get("topic")) if x))
    cands = []
    for nodo in _tax3_nodos(tax):
        score, evidencia = 0.0, []
        for termino in nodo[6]:
            k = _normalizar_clave(termino)
            if not k:
                continue
            bonus = 1.0 + 0.6 * (len(k.split()) - 1)
            for texto, peso in campos:
                if texto and k in texto:
                    score += peso * bonus * min(2, texto.count(k))
                    if termino not in evidencia:
                        evidencia.append(termino)
                    break
        if score > 0:
            fuente = "taxonomía curada"
            if texto_j and any(_normalizar_clave(t) in texto_j for t in nodo[6]):
                score += 2.0
                fuente = "taxonomía curada + topics OpenAlex"
            cands.append(dict(nodo=nodo, ruta_es=_ruta3(nodo, "es"), ruta_en=_ruta3(nodo, "en"),
                              nivel1_es=nodo[0], nivel1_en=nodo[1], nivel2_es=nodo[2],
                              nivel2_en=nodo[3], nivel3_es=nodo[4], nivel3_en=nodo[5],
                              score=round(score, 3), evidencia=evidencia[:6], fuente=fuente))
    if not cands:
        return []
    cands.sort(key=lambda c: (-c["score"], c["ruta_es"]))
    umbral = max(2.0, 0.35 * cands[0]["score"])
    sel = [c for c in cands if c["score"] >= umbral][:3]
    total = sum(c["score"] for c in sel) or 1.0
    for c in sel:
        c["peso"] = round(c["score"] / total, 4)
        c["confianza"] = round(min(0.99, c["score"] / (c["score"] + 4.0)), 3)
    return sel


def perfil_especializacion3(obras, tax=None):
    """[v1.6.5] Agregación 3 niveles de un conjunto de obras (pura): por ruta L3 y rollup
    L2/L1 con conteo fraccionado (cada obra suma 1 entre sus rutas), obras enteras tocadas,
    citas fraccionadas, años, evidencia y denominadores (clasificadas/total)."""
    obras = list(obras or [])
    rutas, roll2, roll1 = {}, {}, {}
    clasificadas = 0
    _top20 = {id(o) for o in _mas_citadas(obras, 20)}
    _anios_autor = {int(o["anio"]) for o in obras if str(o.get("anio") or "").isdigit()}
    for o in obras:
        sel = clasificar_obra3(o, tax)
        if not sel:
            continue
        clasificadas += 1
        anio = int(o["anio"]) if str(o.get("anio") or "").isdigit() else None
        citas = int(o.get("citas") or 0)
        for c in sel:
            for destino, clave in ((rutas, c["ruta_es"]), (roll2, (c["nivel1_es"], c["nivel2_es"])),
                                   (roll1, c["nivel1_es"])):
                d = destino.setdefault(clave, dict(clave=clave, peso=0.0, obras=0, citas=0.0,
                                                   anios=set(), evidencia=set(), fuentes=set(),
                                                   nodo=c["nodo"], top20=0, top20_citas=0.0,
                                                   quinquenios={}))
                d["peso"] += c["peso"]
                d["obras"] += 1
                d["citas"] += citas * c["peso"]
                if anio:
                    d["anios"].add(anio)
                d["evidencia"].update(c["evidencia"])
                d["fuentes"].add(c["fuente"])
                if id(o) in _top20:
                    d["top20"] += 1
                    d["top20_citas"] += citas * c["peso"]
                if anio:
                    q = f"{anio // 5 * 5}-{anio // 5 * 5 + 4}"
                    d["quinquenios"][q] = round(d["quinquenios"].get(q, 0.0) + c["peso"], 3)
    def _cerrar(d):
        anios = sorted(d.pop("anios"))
        d["peso"] = round(d["peso"], 3)
        d["citas"] = round(d["citas"], 1)
        d["emergencia"] = anios[0] if anios else None
        d["ultimo"] = anios[-1] if anios else None
        d["anios_activos"] = len(anios)
        d["evidencia"] = sorted(d["evidencia"])[:8]
        d["fuentes"] = sorted(d["fuentes"])
        d["top20_citas"] = round(d.get("top20_citas", 0.0), 1)
        d["persistencia"] = round(len(anios) / len(_anios_autor), 3) if _anios_autor else 0.0
        serie = {a: 1 for a in anios}
        d["tendencia"] = _tendencia_serie(serie) if len(anios) >= 3 else "estable"
        return d
    lista = sorted((_cerrar(dict(d)) for d in rutas.values()),
                   key=lambda d: (-d["peso"], -d["citas"], d["clave"]))
    for d in lista:
        d["ruta_es"], d["ruta_en"] = _ruta3(d["nodo"], "es"), _ruta3(d["nodo"], "en")
        d["pct_clasificadas"] = round(100.0 * d["peso"] / clasificadas, 1) if clasificadas else 0.0
        d["pct_total"] = round(100.0 * d["peso"] / len(obras), 1) if obras else 0.0
    return dict(total=len(obras), clasificadas=clasificadas,
                sin_clasificar=len(obras) - clasificadas, rutas=lista,
                nivel2=sorted((_cerrar(dict(d)) for d in roll2.values()),
                              key=lambda d: (-d["peso"], str(d["clave"]))),
                nivel1=sorted((_cerrar(dict(d)) for d in roll1.values()),
                              key=lambda d: (-d["peso"], str(d["clave"]))))


def nicho_nivel3(obras, tax=None, umbral=None):
    """[v1.6.5] Nicho fino por especialidad L3 (pura): SI frente a distribución uniforme entre
    las rutas L3 observadas (línea base declarada), persistencia (años activos y rango),
    impacto (citas fraccionadas/obra) y veredicto por especialidad. El nicho principal se
    declara en nivel 3 si hay >=2 obras fraccionadas y >=5 % de las clasificadas; si no,
    rollup declarado a nivel 2 o 1. Nunca un término genérico L1 habiendo L3 con evidencia."""
    umbral = dict(UMBRAL_NICHO3, **(umbral or {}))
    perfil = perfil_especializacion3(obras, tax)
    rutas = perfil["rutas"]
    n_rutas = max(1, len(rutas))
    total_citas = sum(d["citas"] for d in rutas) or 0.0
    for i, d in enumerate(sorted(rutas, key=lambda x: (-x["peso"], -x["citas"], x["clave"])), 1):
        d["rank_recurrencia"] = i
    for i, d in enumerate(sorted(rutas, key=lambda x: (-x["citas"], -x["peso"], x["clave"])), 1):
        d["rank_citas"] = i
    for d in rutas:
        cuota = d["peso"] / perfil["clasificadas"] if perfil["clasificadas"] else 0.0
        d["si"] = round(cuota / (1.0 / n_rutas), 3) if cuota else 0.0
        d["citas_por_obra"] = round(d["citas"] / d["peso"], 2) if d["peso"] else 0.0
        rango = (d["ultimo"] - d["emergencia"] + 1) if d["emergencia"] and d["ultimo"] else 0
        if d["peso"] >= 5 and d["anios_activos"] >= 4 and d["citas"] > 0:
            ver = "fuerte"
        elif d["peso"] >= 3 and d["anios_activos"] >= 3:
            ver = "moderado"
        elif d["peso"] >= 2 and d["anios_activos"] >= 2:
            ver = "emergente"
        elif d["peso"] >= 1:
            ver = "débil"
        else:
            ver = "sin_evidencia"
        d["pct_citas"] = round(100.0 * d["citas"] / total_citas, 1) if total_citas else 0.0
        # doble mirada: recurrencia (cuota de obras) + citas (cuota) + persistencia
        d["score_nicho"] = round(0.5 * cuota + 0.3 * (d["citas"] / total_citas if total_citas else 0.0)
                                 + 0.2 * d.get("persistencia", 0.0), 4)
        d["condiciones"] = dict(
            obras=d["obras"] >= umbral["obras"], cuota=d["pct_clasificadas"] >= umbral["pct"],
            persistencia=d["anios_activos"] >= umbral["anios"],
            citas="n/d (sin percentil campo/año)" if not total_citas else
                  ("cumple" if d["citas"] > 0 else "sin citas registradas"))
        d["supera_umbral"] = bool(d["obras"] >= umbral["obras"]
                                  and d["pct_clasificadas"] >= umbral["pct"]
                                  and d["anios_activos"] >= umbral["anios"])
        if not d["supera_umbral"]:
            ver = "emergente" if (d["obras"] >= 3 and d["tendencia"] == "ascendente") else "sin_nicho"
        d["veredicto"] = ver
        d["rango_anios"] = rango
    candidatas = [d for d in rutas if d.get("supera_umbral")]
    principal, nivel_alcanzado = None, 0
    if candidatas:
        principal = sorted(candidatas, key=lambda d: (-d["score_nicho"], -d["peso"], d["clave"]))[0]
        nivel_alcanzado = 3
    elif perfil["nivel2"] and perfil["nivel2"][0]["obras"] >= umbral["obras"] \
            and perfil["nivel2"][0]["anios_activos"] >= umbral["anios"]:
        principal, nivel_alcanzado = perfil["nivel2"][0], 2
    elif perfil["nivel1"] and perfil["nivel1"][0]["obras"] >= umbral["obras"]:
        principal, nivel_alcanzado = perfil["nivel1"][0], 1
    # veredicto global: sin_nicho (hay datos, ninguna especialidad supera el umbral) vs
    # sin_evidencia (captura insuficiente para juzgar)
    if nivel_alcanzado == 3:
        veredicto_global = principal["veredicto"]
    elif perfil["clasificadas"] < umbral["obras"]:
        veredicto_global = "sin_evidencia"
    else:
        veredicto_global = "sin_nicho"
    recurrente = min(rutas, key=lambda d: d["rank_recurrencia"]) if rutas else None
    citada = min(rutas, key=lambda d: d["rank_citas"]) if rutas else None
    return dict(perfil=perfil, rutas=rutas, principal=principal, nivel=nivel_alcanzado,
                umbral=umbral, veredicto_global=veredicto_global,
                mas_recurrente=recurrente, mas_citada=citada)


def _umbral_ctx(ctx):
    cfg = getattr(ctx, "cfg", None)
    return dict(obras=int(getattr(cfg, "umbral_nicho_obras", UMBRAL_NICHO3["obras"]) or UMBRAL_NICHO3["obras"]),
                pct=float(getattr(cfg, "umbral_nicho_pct", UMBRAL_NICHO3["pct"]) or UMBRAL_NICHO3["pct"]),
                anios=int(getattr(cfg, "umbral_nicho_anios", UMBRAL_NICHO3["anios"]) or UMBRAL_NICHO3["anios"]))


def cronologia_nivel3(obras, tax=None):
    """[v1.6.5] Cronología año × especialidad L3 (y rollup L2) con conteo fraccionado (pura)."""
    por = {}
    for o in obras or []:
        if not str(o.get("anio") or "").isdigit():
            continue
        anio = int(o["anio"])
        for c in clasificar_obra3(o, tax):
            for nivel, ruta_es, ruta_en in ((3, c["ruta_es"], c["ruta_en"]),
                                            (2, f"{c['nivel1_es']} > {c['nivel2_es']}",
                                             f"{c['nivel1_en']} > {c['nivel2_en']}")):
                d = por.setdefault((nivel, anio, ruta_es),
                                   dict(nivel=nivel, anio=anio, ruta_es=ruta_es, ruta_en=ruta_en,
                                        peso=0.0, obras=0, citas=0.0))
                d["peso"] += c["peso"]
                d["obras"] += 1
                d["citas"] += int(o.get("citas") or 0) * c["peso"]
    filas = sorted(por.values(), key=lambda d: (d["nivel"], d["anio"], -d["peso"], d["ruta_es"]))
    for d in filas:
        d["peso"] = round(d["peso"], 3)
        d["citas"] = round(d["citas"], 1)
    return filas


def _h_index_de_citas(citas):
    """[v1.5.0] ÍNDICE h (pura): el mayor h con h obras citadas al menos h veces. Admite enteros y
    cadenas; ignora valores no numéricos."""
    vals = []
    for c in (citas or []):
        try:
            vals.append(int(c or 0))
        except Exception:  # noqa: BLE001
            continue
    vals.sort(reverse=True)
    h = 0
    for i, c in enumerate(vals, 1):
        if c >= i:
            h = i
        else:
            break
    return h


def _h_entidad(ctx, eid):
    """[v1.5.0] ÍNDICE h de una entidad AUTOR y su fuente (lee el contexto): (1) el «índice h» que
    Google Académico declara en el perfil (texto «índice h: N» / «h-index: N»); (2) el h calculado
    con las citas por obra recuperadas (Google Académico/OpenAlex). Gana el mayor; la fuente explica
    de dónde sale. Devuelve (h o None, fuente, citas_totales_texto)."""
    citas, h_txt, citas_txt = [], 0, 0
    for p in (ctx.por_entidad.get(eid) or []):
        for o in (p.obras or []):
            c = o[3] if len(o) > 3 else 0
            try:
                citas.append(int(c or 0))
            except Exception:  # noqa: BLE001
                continue
        t = p.texto or ""
        for m in re.finditer(r"(?:índice h|h-index)\s*[:\s]\s*(\d+)", t, re.I):
            h_txt = max(h_txt, int(m.group(1)))
        for m in re.finditer(r"Citas totales \(Google Académico\)\s*[:\s]\s*(\d+)", t, re.I):
            citas_txt = max(citas_txt, int(m.group(1)))
    h_obras = _h_index_de_citas(citas)
    h = max(h_txt, h_obras)
    if not h:
        return None, "", citas_txt
    fuente = ("perfil de Google Académico" if h_txt >= h_obras else
              "citas por obra recuperadas (Google Académico/OpenAlex)")
    return h, fuente, citas_txt


def ranking_top1_areas(filas, anio_curso, umbral_obras=1):
    """[v1.5.0] RANKING POR ÁREA UNIVERSITARIA ORDENADO POR ÍNDICE h (pura, determinista).
    filas: lista de dicts con autor, area_cod, area_es, area_en, h_index, h_fuente, citas_historico,
    obras_historico, obras_anio_curso y veredicto. Por cada macroárea ordena:
      · HISTÓRICO: índice h (los sin h al final); desempate citas → obras → alfabético. Si NADIE del
        área tiene h, el orden pasa a citas totales y luego obras (criterio declarado).
      · AÑO EN CURSO: obras publicadas en anio_curso; desempate índice h → citas → alfabético.
    Devuelve (top1, completo): top1 = el top 1 de cada área en ambos períodos; completo = el ranking
    entero con la posición dentro del área. SOLO se clasifican los investigadores con al menos
    umbral_obras fechadas; las áreas sin nadie clasificable se omiten. Empates → alfabético."""
    por_area = {}
    for f in filas or []:
        if not isinstance(f, dict) or not f.get("area_cod"):
            continue
        if int(f.get("obras_historico") or 0) < max(1, int(umbral_obras or 1)):
            continue
        por_area.setdefault(str(f["area_cod"]), []).append(f)
    top1, completo = [], []
    for cod in sorted(por_area):
        grupo = por_area[cod]
        hay_h = any(f.get("h_index") for f in grupo)
        if hay_h:
            g_hist = sorted(grupo, key=lambda f: (0 if f.get("h_index") else 1, -(int(f.get("h_index") or 0)),
                                                  -int(f.get("citas_historico") or 0),
                                                  -int(f.get("obras_historico") or 0),
                                                  str(f.get("autor") or "").casefold()))
            criterio = "índice h"
        else:
            g_hist = sorted(grupo, key=lambda f: (-int(f.get("citas_historico") or 0),
                                                  -int(f.get("obras_historico") or 0),
                                                  str(f.get("autor") or "").casefold()))
            criterio = "citas (sin índice h disponible)"
        g_cur = sorted(grupo, key=lambda f: (-int(f.get("obras_anio_curso") or 0),
                                             -(int(f.get("h_index") or 0)),
                                             -int(f.get("citas_historico") or 0),
                                             str(f.get("autor") or "").casefold()))
        for pos, f in enumerate(g_hist, 1):
            completo.append(dict(f, posicion=pos, criterio_historico=criterio))
        mejor, top = g_hist[0], g_cur[0]
        if not int(top.get("obras_anio_curso") or 0):
            top = dict(autor="—", obras_anio_curso=0, h_index=None)
        if int(mejor.get("obras_historico") or 0) < umbral_obras:
            continue
        top1.append(dict(area_cod=cod, area_es=mejor.get("area_es") or "", area_en=mejor.get("area_en") or "",
                         autor_historico=mejor.get("autor") or "",
                         h_historico=mejor.get("h_index"), h_fuente=mejor.get("h_fuente") or "",
                         citas_historico=int(mejor.get("citas_historico") or 0),
                         obras_historico=int(mejor.get("obras_historico") or 0), criterio=criterio,
                         autor_anio=top.get("autor") or "", obras_anio=int(top.get("obras_anio_curso") or 0),
                         h_anio=top.get("h_index"),
                         veredicto_historico=mejor.get("veredicto") or ""))
    return top1, completo


def _filas_ranking(ctx, anio_curso):
    """[v1.5.0] Filas de entrada del ranking por MACROÁREAS: un dict por ENTIDAD AUTOR con su gran
    área universitaria dominante (_macroarea_entidad), su ÍNDICE h (_h_entidad), obras históricas
    (todas las fechadas de sus perfiles unificados), citas acumuladas, obras del año en curso y su
    veredicto T47. Solo lee el contexto ya calculado; nunca lanza (las entidades sin datos quedan
    fuera del ranking y se declaran en T50)."""
    sal = []
    for eid in sorted(ctx.por_entidad):
        ent = ctx.entidades[eid] if eid < len(ctx.entidades) else {}
        if str(ent.get("tipo", "autor")) != "autor":
            continue
        (cod, nom_es, nom_en), _votos, _ev = _macroarea_entidad(ctx, eid)
        if not cod:
            continue
        obras_hist, citas_hist, obras_cur = 0, 0, 0
        for a, _t, _r, c in ((ctx.crono.get(eid) or {}).get("obras") or []):
            obras_hist += 1
            try:
                citas_hist += int(c or 0)
            except Exception:  # noqa: BLE001
                pass
            if str(a) == str(anio_curso):
                obras_cur += 1
        ver = (ctx.veredictos.get(eid) or {}).get("veredicto") or ""
        h, h_fuente, _ct = _h_entidad(ctx, eid)
        sal.append(dict(autor=str(ent.get("nombre") or f"E{eid}"), area_cod=str(cod),
                        area_es=nom_es, area_en=nom_en, h_index=h, h_fuente=h_fuente,
                        obras_historico=obras_hist, citas_historico=citas_hist,
                        obras_anio_curso=obras_cur, veredicto=ver))
    return sal



# ================================================================== [v1.6.4] BÚSQUEDA POR NOMBRE COMPLETO
# Corrección fundamental pedida por Walfredo (27-12-2026): pegar un perfil NO basta. Con solo el
# nombre completo el script busca a la persona en fuentes públicas lícitas (OpenAlex, ORCID,
# Semantic Scholar, Crossref, Europe PMC y Google Académico solo por la vía directa ya existente),
# captura TODOS los artículos recuperables paginando con topes declarados, desambigua homónimos con
# puntuación explicable (nunca mezcla en silencio), deduplica por DOI/título tras enriquecer y
# declara en «Fuentes de información» (T59) cada sitio consultado, incluidos bloqueos/429.
# Disciplina 429: ante HTTP 429 de un proveedor se PARA ese proveedor en el intento y se sigue con
# los demás, declarándolo. ResearchGate/LinkedIn: sin raspado contra sus condiciones; solo URL
# aportada por el usuario y, si la página pública sirve og:image, esa foto declarada.
_TOPE_OBRAS_BUSQUEDA = 1000          # tope de seguridad por fuente y persona (declarado en T59)
_PROVEEDORES_429 = set()             # proveedores parados por 429 en ESTA corrida
_GENERICOS_NICHO_V164 = {
    "superior", "virtual", "desarrollo", "general", "nuevo", "nueva", "actual", "proceso",
    "procesos", "sistema", "sistemas", "modelo", "modelos", "herramienta", "herramientas",
    "estrategia", "estrategias", "propuesta", "alternativa", "perspectiva", "enfoque",
    "higher", "virtual", "development", "general", "new", "current", "process", "system",
    "systems", "model", "models", "tool", "tools", "strategy", "approach", "perspective",
}


def _proveedor_parado(nombre):
    return nombre in _PROVEEDORES_429


def _get_fuente(proveedor, url, cabeceras=None, timeout=30):
    """GET de una fuente de búsqueda con disciplina 429: un solo intento; si responde 429 el
    proveedor queda parado para el resto de la corrida. Devuelve (texto, estado, mensaje)."""
    if _proveedor_parado(proveedor):
        return None, "bloqueo", "proveedor parado tras HTTP 429 en esta corrida"
    txt, est, err = _http_get(url, timeout=timeout, intentos=1, pausa=0, cabeceras=cabeceras)
    if est == "bloqueo" and "429" in str(err):
        _PROVEEDORES_429.add(proveedor)
    return txt, est, err


def _variantes_nombre(nombre):
    """Variantes de búsqueda de un nombre completo (pura): tal cual, sin acentos, apellidos+nombre,
    inicial+apellidos. Determinista, sin repetidas."""
    n = _limpiar_espacios(nombre or "")
    if not n:
        return []
    sin = _normalizar_clave(n)
    toks = [t for t in n.split() if t]
    sal = [n]
    if sin and sin != n.lower():
        sal.append(sin)
    if len(toks) >= 3:
        sal.append(" ".join(toks[1:]) + ", " + toks[0])              # apellidos, nombre
        sal.append(toks[0][:1] + " " + " ".join(toks[1:]))          # inicial + apellidos
    elif len(toks) == 2:
        sal.append(toks[1] + " " + toks[0])
        sal.append(toks[0][:1] + " " + toks[1])
    return list(dict.fromkeys(s for s in sal if s.strip()))


def _puntuar_candidato(nombre, candidato):
    """Puntuación explicable de un candidato a ser la persona buscada (pura): coincidencia de
    nombre (tokens, nombre de pila obligatorio salvo solapamiento casi total), ORCID, afiliación
    declarada, temas y nº de obras como desempate menor. Devuelve (score 0-1, motivos, aceptable)."""
    blancos = _tokens_nombre(nombre)
    bset = set(blancos)
    cand = set(_tokens_nombre(candidato.get("nombre") or ""))
    motivos = []
    if not bset or not cand:
        return 0.0, ["sin nombre comparable"], False
    inter = len(bset & cand)
    j = inter / max(1, len(bset | cand))
    cobertura = inter / max(1, len(bset))
    score = 0.55 * cobertura + 0.25 * j
    motivos.append(f"nombre: {inter}/{len(bset)} tokens (Jaccard {_fmt_num(j, 2)})")
    pila_ok = bool(blancos) and blancos[0] in cand
    if pila_ok:
        score += 0.10
        motivos.append("nombre de pila presente")
    else:
        motivos.append("nombre de pila ausente (posible homónimo de apellidos)")
    if candidato.get("orcid"):
        score += 0.05
        motivos.append("ORCID declarado")
    if candidato.get("afiliaciones"):
        score += 0.03
        motivos.append("afiliación declarada: " + "; ".join(candidato["afiliaciones"][:2])[:90])
    if candidato.get("temas"):
        score += 0.02
        motivos.append("temas declarados")
    score += min(0.05, (int(candidato.get("obras") or 0)) / 4000.0)
    # [v1.6.4] apellidos: con nombre completo de 3+ tokens se exigen los dos apellidos, o
    # nombre de pila + un apellido con Jaccard alto (evita homónimos tipo «Lourdes Lozano Vilano»
    # para «Lourdes Tarifa Lozano», detectado en la corrida real)
    apellidos_ok = len(set(blancos[1:]) & cand)
    corroborado = bool(candidato.get("orcid") or candidato.get("afiliaciones")
                       or candidato.get("temas"))
    if len(blancos) >= 3:
        # nombre + un solo apellido solo con corroboración (afiliación/temas/ORCID): sin ella
        # es indistinguible de un homónimo (p. ej. «Lourdes Lozano» ictióloga)
        apellidos_suficientes = apellidos_ok >= 2 or (
            pila_ok and apellidos_ok >= 1 and j >= 0.6 and corroborado)
    else:
        apellidos_suficientes = apellidos_ok >= 1 or j >= 0.9
    aceptable = (inter >= min(2, len(bset)) and (pila_ok or j >= 0.9) and score >= 0.45
                 and apellidos_suficientes)
    if not aceptable:
        motivos.append("descartado: coincidencia insuficiente u homónimo probable")
    return round(min(1.0, score), 4), motivos, aceptable


def _elegir_candidatos(nombre, candidatos, preguntar=None):
    """Elige el candidato de UNA fuente (pura salvo el callback de pregunta): puntúa todos, descarta
    homónimos con motivo y, si hay ambigüedad real (dos aceptables a <=0,05), pregunta si hay
    callback; si no, elige el mejor y declara la ambigüedad. Devuelve (elegido|None, evaluados)."""
    evaluados = []
    for c in candidatos or []:
        sc, motivos, ok = _puntuar_candidato(nombre, c)
        evaluados.append(dict(c, score=sc, motivos=motivos, aceptable=ok))
    evaluados.sort(key=lambda c: (-c["score"], str(c.get("nombre") or "").casefold(),
                                  str(c.get("id") or "")))
    aceptables = [c for c in evaluados if c["aceptable"]]
    if not aceptables:
        return None, evaluados
    elegido = aceptables[0]
    if len(aceptables) > 1 and aceptables[1]["score"] >= elegido["score"] - 0.05:
        elegido = dict(elegido, ambiguedad=[f"{c.get('nombre')} ({c.get('id') or 's/id'}, "
                                            f"score {_fmt_num(c['score'], 2)})" for c in aceptables[:4]])
        if preguntar:
            try:
                idx = preguntar(nombre, aceptables[:4])
            except Exception:  # noqa: BLE001
                idx = None
            if isinstance(idx, int) and 0 <= idx < min(4, len(aceptables)):
                elegido = dict(aceptables[idx], ambiguedad=elegido["ambiguedad"],
                               eleccion_usuario=True)
    return elegido, evaluados


def _doi_limpio(valor):
    d = str(valor or "").strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d.strip(" .;,")


def _obra_detalle(titulo, anio="", revista="", citas=0, autores=(), resumen="", keywords=(),
                  doi="", url="", fuente="", oa=None, oa_tipo="", percentil=None, posicion="",
                  instituciones=(), paises=(), temas=(), sdg=(), citas_por_anio=None):
    """Registro estructurado de una obra capturada (v1.6.4): todo lo que la fuente declara, con la
    fuente de las citas; lo que no consta queda vacío/None (n/d honesto, nunca inventado)."""
    try:
        citas_i = int(citas or 0)
    except Exception:  # noqa: BLE001
        citas_i = 0
    return dict(titulo=_limpiar_espacios(titulo or ""), anio=str(anio or "").strip(),
                revista=_limpiar_espacios(revista or ""), citas=citas_i,
                citas_fuente=fuente, autores=[_limpiar_espacios(a) for a in (autores or []) if a],
                resumen=_limpiar_espacios(resumen or "")[:1500],
                keywords=[_limpiar_espacios(k) for k in (keywords or []) if k],
                doi=_doi_limpio(doi), url=str(url or ""), fuente=fuente, oa=oa,
                oa_tipo=str(oa_tipo or ""), percentil=percentil, posicion=str(posicion or ""),
                instituciones=[_limpiar_espacios(i) for i in (instituciones or []) if i],
                paises=[str(p).upper() for p in (paises or []) if p],
                temas=[_limpiar_espacios(t) for t in (temas or []) if t], temas_jerarquia=[],
                sdg=[_limpiar_espacios(s) for s in (sdg or []) if s],
                citas_por_anio=dict(citas_por_anio or {}),
                citas_por_fuente={fuente: citas_i} if fuente else {})


def _fusionar_obras(listas):
    """Deduplica obras de varias fuentes por DOI y título normalizado (pura, determinista):
    coalescencia de campos (gana el valor no vacío; citas = máximo con su fuente; se conserva el
    desglose citas_por_fuente). Devuelve la lista fusionada ordenada por año y título."""
    por_clave = {}
    orden = []
    for lista in listas or []:
        for o in lista or []:
            if not isinstance(o, dict) or not (o.get("titulo") or "").strip():
                continue
            clave_doi = ("doi:" + o["doi"]) if o.get("doi") else ""
            clave_tit = "tit:" + _clave_obra(o["titulo"])
            clave = clave_doi if clave_doi in por_clave else (
                clave_tit if clave_tit in por_clave else (clave_doi or clave_tit))
            if clave not in por_clave:
                por_clave[clave] = dict(o)
                orden.append(clave)
                if clave_doi:
                    por_clave.setdefault(clave_doi, por_clave[clave])
                por_clave.setdefault(clave_tit, por_clave[clave])
                continue
            base = por_clave[clave]
            for campo in ("anio", "revista", "resumen", "doi", "url", "oa_tipo", "posicion"):
                if not base.get(campo) and o.get(campo):
                    base[campo] = o[campo]
            for campo in ("autores", "keywords", "instituciones", "paises", "temas", "sdg",
                          "temas_jerarquia"):
                for v in o.get(campo) or []:
                    if v not in base.setdefault(campo, []):
                        base[campo].append(v)
            if base.get("oa") is None and o.get("oa") is not None:
                base["oa"] = o["oa"]
            if base.get("percentil") is None and o.get("percentil") is not None:
                base["percentil"] = o["percentil"]
            for fte, c in (o.get("citas_por_fuente") or {}).items():
                base.setdefault("citas_por_fuente", {})[fte] = max(
                    int(base["citas_por_fuente"].get(fte) or 0), int(c or 0))
            if int(o.get("citas") or 0) > int(base.get("citas") or 0):
                base["citas"] = int(o["citas"])
                base["citas_fuente"] = o.get("citas_fuente") or o.get("fuente") or ""
            for anio_c, n_c in (o.get("citas_por_anio") or {}).items():
                base.setdefault("citas_por_anio", {})[str(anio_c)] = max(
                    int(base["citas_por_anio"].get(str(anio_c)) or 0), int(n_c or 0))
            fuentes = set(str(base.get("fuente") or "").split("+")) | {str(o.get("fuente") or "")}
            base["fuente"] = "+".join(sorted(f for f in fuentes if f))
    unicas, vistos = [], set()
    for clave in orden:
        o = por_clave[clave]
        if id(o) in vistos:
            continue
        vistos.add(id(o))
        unicas.append(o)
    unicas.sort(key=lambda o: (0 if str(o.get("anio") or "").isdigit() else 1,
                               int(o["anio"]) if str(o.get("anio") or "").isdigit() else 9999,
                               str(o.get("titulo") or "").casefold()))
    return unicas


def _mas_citadas(obras, tope=20):
    """Artículos más citados (pura): citas desc, desempate año desc y título alfabético."""
    return sorted(obras or [], key=lambda o: (-int(o.get("citas") or 0),
                                               -(int(o["anio"]) if str(o.get("anio") or "").isdigit() else 0),
                                               str(o.get("titulo") or "").casefold()))[:tope]


def _fuente_info(fuente, url, consulta, estado="ok", candidatos=(), elegidos=(), obras=0,
                 total=None, aporto="", fecha=None):
    return dict(fuente=fuente, url=url, consulta=consulta,
                fecha=fecha or datetime.now().strftime("%Y-%m-%d %H:%M"),
                estado=estado, candidatos=list(candidatos), elegidos=list(elegidos),
                obras=int(obras or 0), total=total, aporto=aporto)


# ---- OpenAlex: búsqueda de autores + obras paginadas con metadatos ricos
_OA_SELECT_V164 = ("authorships,id,doi,title,publication_year,cited_by_count,primary_location,"
                   "keywords,topics,primary_topic,open_access,abstract_inverted_index,cited_by_percentile_year,"
                   "counts_by_year,sustainable_development_goals")


def _oa_obra_detalle(w, nombre_propio=""):
    loc = (w.get("primary_location") or {}).get("source") or {}
    autores, insts, paises, posicion = [], [], [], ""
    for a in w.get("authorships") or []:
        nom = (a.get("author") or {}).get("display_name") or ""
        if nom:
            autores.append(nom)
            if nombre_propio and _coincide_nombre(nom, nombre_propio):
                posicion = a.get("author_position") or ""
        for ins in a.get("institutions") or []:
            if ins.get("display_name"):
                insts.append(ins["display_name"])
            if ins.get("country_code"):
                paises.append(ins["country_code"])
    oa = w.get("open_access") or {}
    _jer = []
    for _t in ([w.get("primary_topic")] + list(w.get("topics") or [])):
        if isinstance(_t, dict) and _t.get("display_name"):
            _jer.append(dict(topic=_t.get("display_name") or "",
                             subfield=((_t.get("subfield") or {}).get("display_name") or ""),
                             field=((_t.get("field") or {}).get("display_name") or ""),
                             domain=((_t.get("domain") or {}).get("display_name") or "")))
    perc = w.get("cited_by_percentile_year") or {}
    return _obra_detalle(
        w.get("title") or "", w.get("publication_year") or "", loc.get("display_name") or "",
        w.get("cited_by_count") or 0, autores, _oa_reconstruir_abstract(w.get("abstract_inverted_index")),
        [k.get("display_name") for k in (w.get("keywords") or [])], w.get("doi") or "",
        w.get("id") or "", "OpenAlex", oa.get("is_oa"), oa.get("oa_status") or "",
        perc.get("max") if isinstance(perc, dict) else None, posicion, insts, paises,
        [t.get("display_name") for t in (w.get("topics") or [])],
        [(s.get("display_name") or "") for s in (w.get("sustainable_development_goals") or [])],
        {str(c.get("year")): c.get("cited_by_count") or 0 for c in (w.get("counts_by_year") or [])
         if c.get("year")}) | {"temas_jerarquia": _jer}


def _buscar_openalex(nombre, preguntar=None, log=None):
    """OpenAlex authors search + works paginados (cursor) del candidato elegido."""
    url = f"{_OA_BASE}/authors?search={urllib.parse.quote(nombre)}&per-page=25"
    txt, est, err = _get_fuente("OpenAlex", url)
    if est != "ok" or not txt:
        return [], _fuente_info("OpenAlex", "https://api.openalex.org/authors", nombre,
                                estado=f"{est}: {err}", aporto="nada (bloqueo/error declarado)")
    try:
        res = json.loads(txt).get("results") or []
    except Exception:  # noqa: BLE001
        res = []
    candidatos = [dict(nombre=a.get("display_name") or "",
                       id=(a.get("id") or "").rstrip("/").split("/")[-1],
                       orcid=_doi_limpio(a.get("orcid") or "").replace("https://orcid.org/", ""),
                       afiliaciones=[i.get("display_name") for i in (a.get("last_known_institutions") or []) if i],
                       temas=[n for n, _ in _oa_conceptos(a, 5)],
                       obras=a.get("works_count") or 0, citas=a.get("cited_by_count") or 0,
                       conceptos=_oa_conceptos(a, 25)) for a in res]
    elegido, evaluados = _elegir_candidatos(nombre, candidatos, preguntar)
    desc = [f"{c['nombre']} ({c['id']}, score {_fmt_num(c['score'], 2)}: {'; '.join(c['motivos'])})"
            for c in evaluados]
    if not elegido:
        return [], _fuente_info("OpenAlex", "https://api.openalex.org/authors", nombre,
                                candidatos=desc, aporto="sin candidato aceptable (homónimos descartados)")
    obras, cursor, total = [], "*", None
    while len(obras) < _TOPE_OBRAS_BUSQUEDA:
        url_w = (f"{_OA_BASE}/works?filter=author.id:{elegido['id']}&select={_OA_SELECT_V164}"
                 f"&per-page=200&cursor={urllib.parse.quote(str(cursor))}")
        txt, est, err = _get_fuente("OpenAlex", url_w, timeout=40)
        if est != "ok" or not txt:
            info = _fuente_info("OpenAlex", "https://api.openalex.org/works",
                                f"author.id:{elegido['id']}", estado=f"{est}: {err}",
                                candidatos=desc, elegidos=[f"{elegido['nombre']} ({elegido['id']})"],
                                obras=len(obras), total=total,
                                aporto=f"{len(obras)} obras antes del bloqueo")
            info["conceptos"] = elegido.get("conceptos") or []
            info["orcid"] = elegido.get("orcid") or ""
            return obras, info
        d = json.loads(txt)
        total = (d.get("meta") or {}).get("count", total)
        for w in d.get("results") or []:
            if w.get("title"):
                obras.append(_oa_obra_detalle(w, nombre))
        cursor = (d.get("meta") or {}).get("next_cursor")
        if not cursor or not (d.get("results") or []):
            break
    info = _fuente_info("OpenAlex", "https://api.openalex.org/authors + /works", nombre,
                        candidatos=desc, elegidos=[f"{elegido['nombre']} ({elegido['id']}, "
                                                   f"score {_fmt_num(elegido['score'], 2)})"],
                        obras=len(obras), total=total,
                        aporto="obras con citas, percentil por año, OA, topics, instituciones/países, ODS")
    info["conceptos"] = elegido.get("conceptos") or []
    info["orcid"] = elegido.get("orcid") or ""
    if elegido.get("ambiguedad"):
        info["aporto"] += "; AMBIGÜEDAD declarada: " + " | ".join(elegido["ambiguedad"])
    return obras, info


# ---- ORCID: expanded-search + works del registro elegido
def _buscar_orcid(nombre, preguntar=None, log=None):
    toks = [t for t in nombre.split() if t]
    if len(toks) >= 2:
        q = f"given-names:{toks[0]} AND family-name:{' '.join(toks[1:])}"
    else:
        q = f"text:{nombre}"
    url = ("https://pub.orcid.org/v3.0/expanded-search/?q=" + urllib.parse.quote(q) + "&rows=50")
    txt, est, err = _get_fuente("ORCID", url, cabeceras={"Accept": "application/json"})
    if est != "ok" or not txt:
        return [], _fuente_info("ORCID", "https://pub.orcid.org/v3.0/expanded-search", q,
                                estado=f"{est}: {err}", aporto="nada (bloqueo/error declarado)")
    try:
        res = json.loads(txt).get("expanded-result") or []
    except Exception:  # noqa: BLE001
        res = []
    candidatos = [dict(nombre=_limpiar_espacios(f"{r.get('given-names') or ''} {r.get('family-names') or r.get('family-name') or ''}"),
                       id=r.get("orcid-id") or "", orcid=r.get("orcid-id") or "",
                       afiliaciones=list(r.get("institution-name") or [])[:3],
                       temas=list(r.get("keywords") or [])[:5], obras=0) for r in res]
    elegido, evaluados = _elegir_candidatos(nombre, candidatos, preguntar)
    desc = [f"{c['nombre']} ({c['id']}, score {_fmt_num(c['score'], 2)}: {'; '.join(c['motivos'])})"
            for c in evaluados]
    if not elegido:
        return [], _fuente_info("ORCID", "https://pub.orcid.org/v3.0/expanded-search", q,
                                candidatos=desc, aporto="sin candidato aceptable")
    obras = []
    txt, est, err = _get_fuente("ORCID", f"https://pub.orcid.org/v3.0/{elegido['id']}/works",
                                cabeceras={"Accept": "application/json"}, timeout=40)
    if est == "ok" and txt:
        try:
            for g in json.loads(txt).get("group") or []:
                for s in (g.get("work-summary") or [])[:1]:
                    w = s.get("work") if isinstance(s, dict) and isinstance(s.get("work"), dict) else s
                    if not isinstance(w, dict):
                        continue
                    tit = ((w.get("title") or {}).get("title") or {}).get("value") or ""
                    anio = (w.get("publication-date") or {}).get("year") or ""
                    if isinstance(anio, dict):
                        anio = anio.get("value") or ""
                    rev = ((w.get("journal-title") or {}).get("value")) or ""
                    doi = ""
                    for eid in ((w.get("external-ids") or {}).get("external-id") or []):
                        if str(eid.get("external-id-type") or "").lower() == "doi":
                            doi = eid.get("external-id-value") or ""
                    if tit:
                        obras.append(_obra_detalle(tit, anio, rev, 0, (), "", (), doi,
                                                   f"https://orcid.org/{elegido['id']}", "ORCID"))
        except Exception:  # noqa: BLE001
            pass
    info = _fuente_info("ORCID", "https://pub.orcid.org/v3.0/expanded-search + /works", q,
                        estado="ok" if est == "ok" else f"{est}: {err}", candidatos=desc,
                        elegidos=[f"{elegido['nombre']} ({elegido['id']})"], obras=len(obras),
                        aporto="obras declaradas en el registro (sin citas: ORCID no las da)")
    info["orcid"] = elegido["id"]
    return obras, info


# ---- Semantic Scholar: author search + papers paginados
def _buscar_s2(nombre, preguntar=None, log=None):
    url = ("https://api.semanticscholar.org/graph/v1/author/search?query="
           + urllib.parse.quote(nombre)
           + "&fields=name,paperCount,citationCount,hIndex,affiliations,externalIds,homepage")
    txt, est, err = _get_fuente("Semantic Scholar", url, cabeceras={"Accept": "application/json"})
    if est != "ok" or not txt:
        return [], _fuente_info("Semantic Scholar", "https://api.semanticscholar.org/graph/v1/author/search",
                                nombre, estado=f"{est}: {err}", aporto="nada (bloqueo/429 declarado)")
    try:
        res = json.loads(txt).get("data") or []
    except Exception:  # noqa: BLE001
        res = []
    candidatos = [dict(nombre=a.get("name") or "", id=str(a.get("authorId") or ""),
                       orcid=str((a.get("externalIds") or {}).get("ORCID") or ""),
                       afiliaciones=list(a.get("affiliations") or [])[:3], temas=[],
                       obras=a.get("paperCount") or 0, citas=a.get("citationCount") or 0,
                       h=a.get("hIndex")) for a in res]
    elegido, evaluados = _elegir_candidatos(nombre, candidatos, preguntar)
    desc = [f"{c['nombre']} ({c['id']}, score {_fmt_num(c['score'], 2)}: {'; '.join(c['motivos'])})"
            for c in evaluados]
    if not elegido:
        return [], _fuente_info("Semantic Scholar", "https://api.semanticscholar.org/graph/v1/author/search",
                                nombre, candidatos=desc, aporto="sin candidato aceptable")
    obras, offset, total = [], 0, elegido.get("obras")
    while len(obras) < _TOPE_OBRAS_BUSQUEDA:
        url_p = (f"https://api.semanticscholar.org/graph/v1/author/{elegido['id']}/papers"
                 "?fields=title,year,venue,citationCount,abstract,authors,externalIds,"
                 f"fieldsOfStudy,openAccessPdf,url&limit=100&offset={offset}")
        txt, est, err = _get_fuente("Semantic Scholar", url_p,
                                    cabeceras={"Accept": "application/json"}, timeout=40)
        if est != "ok" or not txt:
            break
        datos = json.loads(txt).get("data") or []
        if not datos:
            break
        for x in datos:
            if not (x.get("title") or "").strip():
                continue
            autores = [a.get("name") or "" for a in (x.get("authors") or [])]
            posicion = ""
            for i, a_nom in enumerate(autores):
                if _coincide_nombre(a_nom, nombre):
                    posicion = "first" if i == 0 else ("last" if i == len(autores) - 1 else "middle")
            obras.append(_obra_detalle(
                x.get("title") or "", x.get("year") or "", x.get("venue") or "",
                x.get("citationCount") or 0, autores, x.get("abstract") or "",
                x.get("fieldsOfStudy") or [], (x.get("externalIds") or {}).get("DOI") or "",
                x.get("url") or "", "Semantic Scholar",
                True if x.get("openAccessPdf") else None, "", None, posicion, (), (),
                x.get("fieldsOfStudy") or []))
        offset += len(datos)
        if len(datos) < 100:
            break
    info = _fuente_info("Semantic Scholar", "https://api.semanticscholar.org/graph/v1/author/search + /papers",
                        nombre, estado="ok" if est == "ok" else f"{est}: {err}", candidatos=desc,
                        elegidos=[f"{elegido['nombre']} ({elegido['id']})"], obras=len(obras),
                        total=total, aporto="obras con citas, resúmenes, campos de estudio y posición de autoría")
    return obras, info


# ---- Crossref: works query.author con filtro fuerte de autor
def _buscar_crossref(nombre, log=None):
    url = ("https://api.crossref.org/works?query.author=" + urllib.parse.quote(nombre)
           + "&rows=200&select=title,author,container-title,published,is-referenced-by-count,"
             "DOI,abstract,subject,URL")
    txt, est, err = _get_fuente("Crossref", url, cabeceras={"Accept": "application/json"}, timeout=40)
    if est != "ok" or not txt:
        return [], _fuente_info("Crossref", "https://api.crossref.org/works", f"query.author={nombre}",
                                estado=f"{est}: {err}", aporto="nada (bloqueo/error declarado)")
    blancos = set(_tokens_nombre(nombre))
    obras, descartadas = [], 0
    try:
        items = json.loads(txt).get("message", {}).get("items") or []
        total = json.loads(txt).get("message", {}).get("total-results")
    except Exception:  # noqa: BLE001
        items, total = [], None
    for it in items:
        autores = [_limpiar_espacios(f"{a.get('given') or ''} {a.get('family') or ''}")
                   for a in (it.get("author") or [])]
        # filtro fuerte: UNA persona de la lista debe coincidir (nombre de pila + apellidos),
        # no basta que los tokens aparezcan repartidos entre coautores distintos
        coincide = any(_puntuar_candidato(nombre, dict(nombre=a))[2] for a in autores if a)
        if not coincide:
            descartadas += 1
            continue
        titulo = _limpiar_espacios((it.get("title") or [""])[0])
        if not titulo:
            continue
        dp = (it.get("published") or {}).get("date-parts") or [[""]]
        anio = str(dp[0][0] or "") if dp and dp[0] else ""
        posicion = ""
        for i, a_nom in enumerate(autores):
            if _coincide_nombre(a_nom, nombre):
                posicion = "first" if i == 0 else ("last" if i == len(autores) - 1 else "middle")
        obras.append(_obra_detalle(
            titulo, anio, _limpiar_espacios((it.get("container-title") or [""])[0]),
            it.get("is-referenced-by-count") or 0, autores,
            _limpiar_espacios(_quitar_html(it.get("abstract") or "")),
            it.get("subject") or [], it.get("DOI") or "", it.get("URL") or "", "Crossref",
            None, "", None, posicion))
    return obras, _fuente_info("Crossref", "https://api.crossref.org/works", f"query.author={nombre}",
                               candidatos=[f"{len(items)} registros devueltos; {descartadas} descartados "
                                           "por no coincidir ninguna persona de la lista de autores"],
                               obras=len(obras), total=total,
                               aporto="obras con DOI y citas Crossref (filtro de autor fuerte)")


# ---- Europe PMC: AUTH:"nombre" paginado por cursor
def _buscar_europepmc(nombre, log=None):
    consulta = f'AUTH:"{nombre}"'
    obras, cursor, total, est, err = [], "*", None, "ok", ""
    while len(obras) < _TOPE_OBRAS_BUSQUEDA:
        url = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query="
               + urllib.parse.quote(consulta)
               + f"&format=json&pageSize=100&resultType=core&cursorMark={urllib.parse.quote(cursor)}")
        txt, est, err = _get_fuente("Europe PMC", url, cabeceras={"Accept": "application/json"},
                                    timeout=40)
        if est != "ok" or not txt:
            break
        d = json.loads(txt)
        total = d.get("hitCount", total)
        resultados = (d.get("resultList") or {}).get("result") or []
        for x in resultados:
            if not (x.get("title") or "").strip():
                continue
            autores = [a.strip() for a in str(x.get("authorString") or "").split(",") if a.strip()]
            if not any(_puntuar_candidato(nombre, dict(nombre=a))[2] for a in autores):
                continue
            kws = ((x.get("keywordList") or {}).get("keyword") or [])
            obras.append(_obra_detalle(
                x.get("title") or "", x.get("pubYear") or "",
                ((x.get("journalInfo") or {}).get("journal") or {}).get("title") or "",
                x.get("citedByCount") or 0, autores, x.get("abstractText") or "", kws,
                x.get("doi") or "", "", "Europe PMC",
                str(x.get("isOpenAccess") or "").upper() == "Y" if x.get("isOpenAccess") else None))
        cursor = d.get("nextCursorMark") or ""
        if not cursor or not resultados:
            break
    return obras, _fuente_info("Europe PMC", "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                               consulta, estado="ok" if est == "ok" else f"{est}: {err}",
                               obras=len(obras), total=total,
                               aporto="obras biomédicas/salud con citas y OA" if obras else
                               "sin obras de esta persona en Europe PMC")


# ---- Google Académico: solo intento directo ya existente (búsqueda de autores por nombre)
def _buscar_scholar(nombre, log=None):
    """Intento directo en la búsqueda de autores de Google Académico (mauthors=nombre): si Google
    responde, se elige el perfil cuyo nombre coincide y se descarga con la vía directa existente
    (obras + foto pública del perfil). Bloqueo/CAPTCHA se declara; no se evade nada."""
    url = ("https://scholar.google.com/citations?view_op=search_authors&mauthors="
           + urllib.parse.quote(nombre) + "&hl=es")
    txt, est, err = _get_fuente("Google Académico", url, cabeceras=_CAB_NAVEGADOR, timeout=30)
    if est != "ok" or not txt or _es_captcha(txt):
        return [], _fuente_info("Google Académico", "https://scholar.google.com/citations",
                                f"mauthors={nombre}",
                                estado=f"bloqueo: {err or 'CAPTCHA/anti-bot'}",
                                aporto="nada: Google bloquea al script desde esta red (declarado)")
    autores, _cont = _scholar_parse_busqueda(txt)
    candidatos = [dict(nombre=a.get("nombre") or "", id=a.get("user") or "",
                       afiliaciones=[a.get("afiliacion")] if a.get("afiliacion") else [],
                       temas=list(a.get("intereses") or []), obras=0,
                       citas=a.get("citas") or 0) for a in autores]
    elegido, evaluados = _elegir_candidatos(nombre, candidatos)
    desc = [f"{c['nombre']} ({c['id']}, score {_fmt_num(c['score'], 2)})" for c in evaluados]
    if not elegido or not elegido.get("id"):
        return [], _fuente_info("Google Académico", "https://scholar.google.com/citations",
                                f"mauthors={nombre}", candidatos=desc,
                                aporto="sin perfil coincidente en la búsqueda de autores")
    p, est2, det = _perfil_scholar_directo(elegido["id"], log=log)
    if est2 != "ok" or not p:
        return [], _fuente_info("Google Académico", "https://scholar.google.com/citations",
                                f"user={elegido['id']}", estado=f"{est2}: {det}", candidatos=desc,
                                elegidos=[f"{elegido['nombre']} ({elegido['id']})"],
                                aporto="perfil localizado pero no descargable (bloqueo declarado)")
    obras = [_obra_detalle(t, a, r, c, (), "", (), "", f"https://scholar.google.com/citations?user={elegido['id']}",
                           "Google Académico") for t, a, r, c in (p.obras or [])]
    info = _fuente_info("Google Académico", "https://scholar.google.com/citations",
                        f"mauthors={nombre} → user={elegido['id']}", candidatos=desc,
                        elegidos=[f"{elegido['nombre']} ({elegido['id']})"], obras=len(obras),
                        aporto="obras con citas de Google Académico y foto pública del perfil si la sirve")
    info["perfil_scholar"] = p
    return obras, info


def _foto_de_html(html, base_url=""):
    """Foto pública declarada en una página de perfil accesible (pura): imagen del perfil de
    Google Académico (gsc_prf_pup) u og:image. Sin reconocimiento facial ni búsqueda de terceros."""
    if not html:
        return ""
    m = re.search(r'id="gsc_prf_pup"[^>]*src="([^"]+)"', html) or \
        re.search(r'<img[^>]+class="[^"]*gsc_prf_pup[^"]*"[^>]+src="([^"]+)"', html) or \
        re.search(r'<meta[^>]+property="og:image"[^>]+content="([^"]+)"', html) or \
        re.search(r'<meta[^>]+content="([^"]+)"[^>]+property="og:image"', html)
    if not m:
        return ""
    foto = _html.unescape(m.group(1)).strip()
    if foto.startswith("//"):
        foto = "https:" + foto
    elif foto.startswith("/") and base_url:
        foto = urllib.parse.urljoin(base_url, foto)
    return foto if foto.startswith("http") else ""


def buscar_autor_por_nombre(nombre, preguntar=None, log=None, foto_usuario=""):
    """[v1.6.4] Búsqueda completa SOLO por nombre completo en todas las fuentes lícitas.
    Devuelve un Perfil «busqueda_nombre» con obras deduplicadas, detalle por obra, conceptos de
    campo (línea base), foto pública si una fuente accesible la sirve y fuentes_info completo."""
    L = log or (lambda *a, **k: None)
    nombre = _limpiar_espacios(nombre or "")
    listas, infos, conceptos, orcid_id, foto_url, foto_fuente = [], [], [], "", "", ""
    afiliaciones = []
    for buscar in (_buscar_openalex, _buscar_orcid, _buscar_s2):
        try:
            obras, info = buscar(nombre, preguntar=preguntar, log=L)
        except Exception as e:  # noqa: BLE001 — una fuente caída no detiene la búsqueda
            obras, info = [], _fuente_info(buscar.__name__, "", nombre,
                                           estado=f"error: {type(e).__name__}: {e}",
                                           aporto="nada (error declarado)")
        listas.append(obras)
        infos.append(info)
        conceptos.extend(info.pop("conceptos", []) or [])
        orcid_id = orcid_id or info.pop("orcid", "") or ""
        L(f"Búsqueda «{nombre}» en {info['fuente']}: {info['obras']} obras ({info['estado']})", "info")
    for buscar in (_buscar_crossref, _buscar_europepmc, _buscar_scholar):
        try:
            obras, info = buscar(nombre, log=L)
        except Exception as e:  # noqa: BLE001
            obras, info = [], _fuente_info(buscar.__name__, "", nombre,
                                           estado=f"error: {type(e).__name__}: {e}",
                                           aporto="nada (error declarado)")
        listas.append(obras)
        infos.append(info)
        p_scholar = info.pop("perfil_scholar", None)
        if p_scholar is not None:
            afiliaciones.extend(p_scholar.afiliaciones or [])
            if getattr(p_scholar, "foto_url", ""):
                foto_url, foto_fuente = p_scholar.foto_url, "Google Académico (foto pública del perfil)"
        L(f"Búsqueda «{nombre}» en {info['fuente']}: {info['obras']} obras ({info['estado']})", "info")
    obras = _fusionar_obras(listas)
    coautores = []
    for o in obras:
        coautores.extend(o.get("autores") or [])
    coautores = _coautores_sin_propio(coautores, nombre)
    partes = [f"Nombre: {nombre}"]
    if orcid_id:
        partes.append(f"ORCID: {orcid_id}")
    if afiliaciones:
        partes.append("Afiliaciones: " + "; ".join(dict.fromkeys(afiliaciones)))
    temas = Counter()
    for o in obras:
        for t in (o.get("temas") or []) + (o.get("keywords") or []):
            temas[t] += 1
    if temas:
        partes.append("Temas: " + "; ".join(t for t, _ in _mc_det(temas, 15)))
    if coautores:
        partes.append("Coautores (publicaciones): " + "; ".join(coautores[:40]))
    if obras:
        partes.append(f"Obras ({len(obras)}): " + " | ".join(o["titulo"] for o in obras[:200]))
        resumenes = [o["resumen"] for o in obras if o.get("resumen")]
        if resumenes:
            partes.append("Resúmenes: " + " ".join(resumenes[:30]))
    p = Perfil(fuente="busqueda_nombre", etiqueta=nombre, texto="\n".join(partes), tipo="autor",
               entidad_hint=_normalizar_clave(nombre), afiliaciones=list(dict.fromkeys(afiliaciones)),
               nombre_detectado=nombre, orcid=orcid_id,
               obras=[(o["titulo"], o["anio"], o["revista"], o["citas"]) for o in obras],
               obras_detalle=obras, conceptos=conceptos[:25],
               estado="ok" if obras else "aviso",
               error="" if obras else "la búsqueda por nombre no recuperó obras en ninguna fuente")
    p.fuentes_info = infos
    p.foto_url = foto_url
    p.foto_fuente = foto_fuente
    p.foto_ruta = foto_usuario or ""
    p.busqueda = dict(nombre=nombre, obras_deduplicadas=len(obras),
                      por_fuente={i["fuente"]: i["obras"] for i in infos})
    return p


def _enriquecer_perfil_por_nombre(p, cfg, log=None, preguntar=None):
    """[v1.6.4] Si un perfil pegado/fichero trae nombre detectado y NO trae obras fechadas, se
    enriquece automáticamente buscándolo por nombre (defecto; --sin-buscar-autores lo desactiva).
    Las obras/fuentes/foto se adjuntan AL MISMO perfil: no se crea una entidad duplicada."""
    L = log or (lambda *a, **k: None)
    nombre = _limpiar_espacios(getattr(p, "nombre_detectado", "") or "")
    if not nombre or not _nombre_plausible(nombre):
        return False
    fechadas = sum(1 for o in (p.obras or []) if str(o[1] or "").isdigit())
    if fechadas >= 3:
        return False
    L(f"Perfil «{nombre}» sin obras fechadas suficientes ({fechadas}): se busca por nombre completo "
      "para capturar sus artículos (desactivable con --sin-buscar-autores / casilla del GUI)", "info")
    q = buscar_autor_por_nombre(nombre, preguntar=preguntar, log=L)
    if not q.obras:
        p.fuentes_info = list(getattr(p, "fuentes_info", []) or []) + list(q.fuentes_info)
        L(f"Búsqueda de «{nombre}»: sin obras recuperadas; se declara en Fuentes de información", "aviso")
        return False
    p.obras = _fusionar_obras([[_obra_detalle(t, a, r, c, (), "", (), "", "", p.fuente)
                                for t, a, r, c in (p.obras or [])], q.obras_detalle])
    p.obras_detalle = list(p.obras)
    p.obras = [(o["titulo"], o["anio"], o["revista"], o["citas"]) for o in p.obras_detalle]
    p.fuentes_info = list(getattr(p, "fuentes_info", []) or []) + list(q.fuentes_info)
    p.conceptos = list(p.conceptos or []) + list(q.conceptos or [])
    p.orcid = p.orcid or q.orcid
    if q.foto_url and not getattr(p, "foto_url", ""):
        p.foto_url, p.foto_fuente = q.foto_url, q.foto_fuente
    p.texto = (p.texto or "") + "\n" + q.texto
    p.busqueda = q.busqueda
    L(f"Perfil «{nombre}» enriquecido: {len(p.obras)} obras deduplicadas con año/citas", "info")
    return True


# ================================================================== [v1.6.4] CIENCIOMETRÍA AMPLIADA
# Indicadores calculables SOLO desde los metadatos capturados, con denominador y fuente; n/d
# honesto cuando el dato no consta. Sin inferir género ni atributos sensibles; sin rankear
# personas salvo la opción «comparar» ya existente.
def _obras_detalle_entidad(ctx, eid):
    """Obras estructuradas deduplicadas de una entidad (desde obras_detalle; si un perfil solo trae
    tuplas, se convierten). Determinista."""
    listas = []
    for p in (ctx.por_entidad.get(eid) or []):
        if getattr(p, "obras_detalle", None):
            listas.append([o for o in p.obras_detalle if isinstance(o, dict)])
        elif p.obras:
            listas.append([_obra_detalle(t, a, r, c, (), "", (), "", "", p.fuente)
                           for t, a, r, c in p.obras])
    return _fusionar_obras(listas)


def _mediana(valores):
    vals = sorted(float(v) for v in valores or [])
    if not vals:
        return None
    n = len(vals)
    return vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2.0


def _gini(valores):
    """Coeficiente de Gini de una distribución (pura): 0 = igualdad total, →1 concentración total."""
    vals = sorted(float(v) for v in valores or [] if float(v) >= 0)
    n = len(vals)
    if not n or sum(vals) <= 0:
        return None
    acum = sum((i + 1) * v for i, v in enumerate(vals))
    return round((2.0 * acum) / (n * sum(vals)) - (n + 1.0) / n, 4)


def _indice_g(citas):
    """Índice g de Egghe (pura): mayor g con g obras cuyas citas suman al menos g²."""
    vals = sorted((int(c or 0) for c in citas or []), reverse=True)
    suma, g = 0, 0
    for i, c in enumerate(vals, 1):
        suma += c
        if suma >= i * i:
            g = i
    return g


def indices_entidad(ctx, eid, anio_actual=None):
    """[v1.6.4] Tabla de índices cienciométricos más usados de una entidad, cada uno con fuente y
    denominador; n/d honesto si falta el dato. Devuelve lista de dicts (indice_es, indice_en,
    valor, fuente_es, fuente_en)."""
    anio_actual = anio_actual or datetime.now().year
    obras = _obras_detalle_entidad(ctx, eid)
    citas = [int(o.get("citas") or 0) for o in obras]
    anios = sorted(int(o["anio"]) for o in obras if str(o.get("anio") or "").isdigit())
    h, h_fuente, citas_txt = _h_entidad(ctx, eid)
    total_citas = sum(citas)
    fuentes_citas = sorted({o.get("citas_fuente") or o.get("fuente") or "" for o in obras
                            if int(o.get("citas") or 0) > 0} - {""})
    f_citas = "+".join(fuentes_citas) if fuentes_citas else "sin citas por obra"
    coautores = set()
    for o in obras:
        for a in o.get("autores") or []:
            coautores.add(_normalizar_clave(a))
    propio = _normalizar_clave(ctx.entidades[eid]["nombre"]) if eid < len(ctx.entidades) else ""
    coautores.discard(propio)
    revistas = {o["revista"] for o in obras if o.get("revista")}
    con_oa = [o for o in obras if o.get("oa") is not None]
    nd = "n/d"
    filas = []

    def add(es, en, valor, f_es, f_en):
        filas.append(dict(indice_es=es, indice_en=en, valor=valor, fuente_es=f_es, fuente_en=f_en))

    add("Obras recuperadas (deduplicadas)", "Retrieved works (deduplicated)", len(obras),
        "búsqueda por nombre + fuentes de entrada (T59)", "name search + input sources (T59)")
    add("Obras con año", "Works with year", len(anios), "metadatos de las obras", "work metadata")
    add("Citas totales (suma por obra)", "Total citations (per-work sum)",
        total_citas if obras else nd, f_citas, f_citas)
    if citas_txt and citas_txt != total_citas:
        add("Citas totales declaradas en el perfil", "Total citations declared in the profile",
            citas_txt, "perfil de Google Académico", "Google Scholar profile")
    add("Índice h", "h-index", h if h else nd, h_fuente or "ninguna fuente lo declara ni se puede calcular",
        h_fuente or "no source declares it and it cannot be computed")
    add("Índice i10 (obras con ≥10 citas)", "i10-index (works with ≥10 citations)",
        sum(1 for c in citas if c >= 10) if obras else nd, f_citas, f_citas)
    add("Índice g (Egghe)", "g-index (Egghe)", _indice_g(citas) if obras else nd, f_citas, f_citas)
    add("Cociente m (h / años desde la primera obra)", "m quotient (h / years since first work)",
        _fmt_num(h / max(1, anio_actual - anios[0] + 1), 3) if (h and anios) else nd,
        "h y primer año recuperado", "h and first retrieved year")
    add("Citas por obra (media)", "Citations per work (mean)",
        _fmt_num(total_citas / len(obras), 2) if obras else nd, f_citas, f_citas)
    med = _mediana(citas)
    add("Mediana de citas por obra", "Median citations per work",
        _fmt_num(med, 1) if med is not None else nd, f_citas, f_citas)
    add("% de obras citadas (≥1 cita)", "% of cited works (≥1 citation)",
        _pct(sum(1 for c in citas if c >= 1) / len(obras)) if obras else nd, f_citas, f_citas)
    add("Primer año / último año", "First year / last year",
        f"{anios[0]} / {anios[-1]}" if anios else nd, "obras fechadas", "dated works")
    add("Años activos (con ≥1 obra)", "Active years (≥1 work)", len(set(anios)) if anios else nd,
        "obras fechadas", "dated works")
    add("Coautores distintos (en obras capturadas)", "Distinct co-authors (in captured works)",
        len(coautores) if obras else nd, "listas de autores de las obras", "work author lists")
    add("Fuentes/revistas distintas", "Distinct sources/journals",
        len(revistas) if revistas else nd, "metadato de fuente de cada obra", "per-work source metadata")
    add("% acceso abierto (OA)", "% open access (OA)",
        (_pct(sum(1 for o in con_oa if o.get("oa")) / len(con_oa)) +
         f" ({sum(1 for o in con_oa if o.get('oa'))}/{len(con_oa)} con dato OA)") if con_oa else nd,
        "OpenAlex/Europe PMC (is_oa)", "OpenAlex/Europe PMC (is_oa)")
    add("% obras con DOI", "% works with DOI",
        _pct(sum(1 for o in obras if o.get("doi")) / len(obras)) if obras else nd,
        "metadatos de las obras", "work metadata")
    return filas


def areas_de_obras(obras, tope=8):
    """Áreas temáticas fundamentales de un conjunto de obras (pura): macroárea por obra según
    título+keywords+topics; devuelve [(cod, es, en, n_obras, citas)] ordenado por obras/citas."""
    cuenta = {}
    for o in obras or []:
        texto = " ".join([o.get("titulo") or ""] + list(o.get("keywords") or []) +
                         list(o.get("temas") or []))
        (cod, es, en), _votos = _macroarea_de_texto(texto)
        d = cuenta.setdefault(cod, dict(cod=cod, es=es, en=en, obras=0, citas=0))
        d["obras"] += 1
        d["citas"] += int(o.get("citas") or 0)
    return sorted(cuenta.values(), key=lambda d: (-d["obras"], -d["citas"], d["cod"]))[:tope]


def cronologia_areas(obras):
    """[v1.6.4] Cronología año × área temática fundamental (pura): por año, obras y citas por
    macroárea; y por área emergencia/pico/último año/tendencia. Determinista."""
    por_anio_area = {}
    for o in obras or []:
        if not str(o.get("anio") or "").isdigit():
            continue
        anio = int(o["anio"])
        texto = " ".join([o.get("titulo") or ""] + list(o.get("keywords") or []) +
                         list(o.get("temas") or []))
        (cod, es, en), _v = _macroarea_de_texto(texto)
        d = por_anio_area.setdefault((anio, cod), dict(anio=anio, cod=cod, es=es, en=en,
                                                       obras=0, citas=0))
        d["obras"] += 1
        d["citas"] += int(o.get("citas") or 0)
    filas = sorted(por_anio_area.values(), key=lambda d: (d["anio"], -d["obras"], d["cod"]))
    resumen = {}
    for d in filas:
        r = resumen.setdefault(d["cod"], dict(cod=d["cod"], es=d["es"], en=d["en"], obras=0,
                                              citas=0, serie={}))
        r["obras"] += d["obras"]
        r["citas"] += d["citas"]
        r["serie"][d["anio"]] = r["serie"].get(d["anio"], 0) + d["obras"]
    for r in resumen.values():
        serie = r["serie"]
        r["emergencia"] = min(serie) if serie else None
        r["ultimo"] = max(serie) if serie else None
        r["pico"] = max(sorted(serie), key=lambda a: (serie[a], -a)) if serie else None
        r["tendencia"] = _tendencia_serie(serie)
    return filas, sorted(resumen.values(), key=lambda r: (-r["obras"], -r["citas"], r["cod"]))


def narrativa_cronologia(nombre, obras, m):
    """[v1.6.4] Redacción determinista ES/EN de la cronología temática (sin exigir LLM): fases por
    terciles, área dominante por periodo, obras hito más citadas por fase, continuidad/abandono."""
    es = m != "en"
    fechadas = [o for o in obras or [] if str(o.get("anio") or "").isdigit()]
    if len(fechadas) < 3:
        return [("Cronología temática no redactable: menos de 3 obras fechadas recuperadas "
                 f"({len(fechadas)}); se declara el hueco y no se inventa ninguna fase.") if es else
                ("Thematic chronology cannot be written: fewer than 3 dated works retrieved "
                 f"({len(fechadas)}); the gap is declared and no phase is invented.")]
    fechadas.sort(key=lambda o: (int(o["anio"]), str(o.get("titulo") or "").casefold()))
    n = len(fechadas)
    bordes = [round(i * n / 3) for i in range(4)]
    fases = []
    for i in range(3):
        trozo = fechadas[bordes[i]:max(bordes[i + 1], bordes[i] + 1)]
        if trozo:
            fases.append(trozo)
    pars = []
    areas_tot = areas_de_obras(fechadas, 3)
    if areas_tot:
        lista = "; ".join(f"{a['es'] if es else a['en']} ({a['obras']} "
                          f"{'obras' if es else 'works'}, {a['citas']} {'citas' if es else 'citations'})"
                          for a in areas_tot)
        pars.append((f"Áreas temáticas fundamentales de {nombre} en todo el corpus fechado "
                     f"({n} obras, {fechadas[0]['anio']}–{fechadas[-1]['anio']}): {lista}.") if es else
                    (f"Fundamental thematic areas of {nombre} across the dated corpus "
                     f"({n} works, {fechadas[0]['anio']}–{fechadas[-1]['anio']}): {lista}."))
    dominantes = []
    for i, trozo in enumerate(fases, 1):
        areas = areas_de_obras(trozo, 2)
        dom = areas[0] if areas else None
        dominantes.append(dom["cod"] if dom else "")
        hito = _mas_citadas(trozo, 1)[0] if trozo else None
        ini, fin = trozo[0]["anio"], trozo[-1]["anio"]
        if es:
            txt = (f"Fase {i} ({ini}–{fin}, {len(trozo)} obras): domina "
                   f"{dom['es'] if dom else 'sin área clara'}"
                   + (f" ({dom['obras']} obras)" if dom else ""))
            if len(areas) > 1:
                txt += f", seguida de {areas[1]['es']} ({areas[1]['obras']} obras)"
            if hito:
                txt += (f". Obra hito por citas: «{hito['titulo']}» ({hito['anio']}, "
                        f"{hito['citas']} citas, fuente: {hito.get('citas_fuente') or hito.get('fuente')})")
            pars.append(txt + ".")
        else:
            txt = (f"Phase {i} ({ini}–{fin}, {len(trozo)} works): dominated by "
                   f"{dom['en'] if dom else 'no clear area'}"
                   + (f" ({dom['obras']} works)" if dom else ""))
            if len(areas) > 1:
                txt += f", followed by {areas[1]['en']} ({areas[1]['obras']} works)"
            if hito:
                txt += (f". Landmark work by citations: «{hito['titulo']}» ({hito['anio']}, "
                        f"{hito['citas']} citations, source: {hito.get('citas_fuente') or hito.get('fuente')})")
            pars.append(txt + ".")
    if len(dominantes) >= 2:
        if len(set(d for d in dominantes if d)) == 1:
            pars.append(("Continuidad: la misma área fundamental domina todas las fases; no se "
                         "observa abandono del tema central en las obras recuperadas.") if es else
                        ("Continuity: the same fundamental area dominates every phase; no abandonment "
                         "of the central topic is observed in the retrieved works."))
        else:
            pars.append(("Cambio de foco: el área dominante varía entre fases "
                         f"({' → '.join(d for d in dominantes if d)}); la tabla año × área (T58) "
                         "muestra en qué años emerge, alcanza su pico y deja de aparecer cada área.") if es else
                        ("Shift of focus: the dominant area changes across phases "
                         f"({' → '.join(d for d in dominantes if d)}); the year × area table (T58) "
                         "shows when each area emerges, peaks and stops appearing."))
    _nn = nicho_nivel3(fechadas)
    if _nn["rutas"]:
        lista3 = "; ".join(f"{d['ruta_es'] if es else d['ruta_en']} "
                           f"({d['peso']} {'obras fraccionadas' if es else 'fractional works'}, "
                           f"{d['veredicto'] if es else _celda_en(d['veredicto'])})"
                           for d in _nn["rutas"][:4])
        pars.append((f"Especialidades de nivel 3 (área > subárea > especialidad): {lista3}. "
                     f"Clasificadas {_nn['perfil']['clasificadas']} de {_nn['perfil']['total']} obras; "
                     f"{_nn['perfil']['sin_clasificar']} sin clasificar en nivel 3 (declarado, no forzado).")
                    if es else
                    (f"Level-3 specialities (area > sub-area > speciality): {lista3}. "
                     f"Classified {_nn['perfil']['clasificadas']} of {_nn['perfil']['total']} works; "
                     f"{_nn['perfil']['sin_clasificar']} unclassified at level 3 (declared, not forced)."))
    _filas, resumen = cronologia_areas(fechadas)
    for r in resumen[:4]:
        pars.append((f"Área {r['es']}: emerge en {r['emergencia']}, pico en {r['pico']}, "
                     f"última obra en {r['ultimo']}, tendencia {r['tendencia']} "
                     f"({r['obras']} obras, {r['citas']} citas).") if es else
                    (f"Area {r['en']}: emerges in {r['emergencia']}, peaks in {r['pico']}, "
                     f"last work in {r['ultimo']}, trend {_celda_en(r['tendencia'])} "
                     f"({r['obras']} works, {r['citas']} citations)."))
    return pars


def impacto_normalizado(obras):
    """[v1.6.4] Impacto normalizado por campo y año desde cited_by_percentile_year de OpenAlex
    (pura): media de percentiles, % en top 10 %/top 1 % con denominador declarado."""
    perc = [float(o["percentil"]) for o in obras or [] if o.get("percentil") is not None]
    if not perc:
        return dict(n=0, media=None, top10=None, top1=None)
    return dict(n=len(perc), media=round(sum(perc) / len(perc), 2),
                top10=round(100.0 * sum(1 for p in perc if p >= 90) / len(perc), 1),
                top1=round(100.0 * sum(1 for p in perc if p >= 99) / len(perc), 1))


def distribucion_citas(obras, anio_actual=None):
    """[v1.6.4] Distribución y velocidad de citas (pura): núcleo h, concentración top-5, Gini,
    citas recientes (últimos 5 años según counts_by_year de OpenAlex) frente a histórico."""
    anio_actual = anio_actual or datetime.now().year
    citas = sorted((int(o.get("citas") or 0) for o in obras or []), reverse=True)
    total = sum(citas)
    h = _h_index_de_citas(citas)
    nucleo = citas[:h]
    recientes, hay_serie = 0, False
    for o in obras or []:
        for anio_c, n_c in (o.get("citas_por_anio") or {}).items():
            hay_serie = True
            if str(anio_c).isdigit() and int(anio_c) > anio_actual - 5:
                recientes += int(n_c or 0)
    return dict(n=len(citas), total=total, h=h, nucleo_obras=h, nucleo_citas=sum(nucleo),
                nucleo_exceso=sum(c - h for c in nucleo),
                top5_pct=round(100.0 * sum(citas[:5]) / total, 1) if total else None,
                gini=_gini(citas), mediana=_mediana(citas),
                recientes=recientes if hay_serie else None,
                recientes_pct=round(100.0 * recientes / total, 1) if (hay_serie and total) else None)


def coautoria_entidad(obras, nombre_propio=""):
    """[v1.6.4] Red de coautoría desde las listas de autores capturadas (pura): coautores,
    colaborador más frecuente, instituciones/países colaboradores, % colaboración internacional
    (obras con >1 país), posición de autoría y autor único. Intermediación solo si el grafo de
    coautores tiene tamaño manejable (<=60 nodos); si no, n/d declarado."""
    cuenta, insts, paises = Counter(), Counter(), Counter()
    con_autores = con_paises = internacional = unico = 0
    posiciones = Counter()
    grafo = {}
    for o in obras or []:
        autores = [a for a in (o.get("autores") or []) if a]
        if autores:
            con_autores += 1
            if len(autores) == 1:
                unico += 1
            for a in autores:
                if not _coincide_nombre(a, nombre_propio):
                    cuenta[a] += 1
            claves = [_normalizar_clave(a) for a in autores]
            for x in claves:
                grafo.setdefault(x, set()).update(y for y in claves if y != x)
        for i in o.get("instituciones") or []:
            insts[i] += 1
        ps = set(o.get("paises") or [])
        for p_ in ps:
            paises[p_] += 1
        if ps:
            con_paises += 1
            if len(ps) > 1:
                internacional += 1
        if o.get("posicion"):
            posiciones[o["posicion"]] += 1
    intermediacion = None
    if 2 < len(grafo) <= 60:
        # intermediación de Brandes (pura, determinista) sobre el grafo de coautoría capturado
        cb = {v: 0.0 for v in grafo}
        for s in sorted(grafo):
            pila, pred = [], {v: [] for v in grafo}
            sigma = dict.fromkeys(grafo, 0.0)
            sigma[s] = 1.0
            dist = dict.fromkeys(grafo, -1)
            dist[s] = 0
            cola = [s]
            while cola:
                v = cola.pop(0)
                pila.append(v)
                for w in sorted(grafo[v]):
                    if dist[w] < 0:
                        cola.append(w)
                        dist[w] = dist[v] + 1
                    if dist[w] == dist[v] + 1:
                        sigma[w] += sigma[v]
                        pred[w].append(v)
            delta = dict.fromkeys(grafo, 0.0)
            while pila:
                w = pila.pop()
                for v in pred[w]:
                    if sigma[w]:
                        delta[v] += (sigma[v] / sigma[w]) * (1.0 + delta[w])
                if w != s:
                    cb[w] += delta[w]
        propio_clave = _normalizar_clave(nombre_propio)
        if propio_clave in cb:
            intermediacion = round(cb[propio_clave] / 2.0, 3)
    return dict(coautores=len(cuenta), mas_frecuente=_mc_det(cuenta, 3),
                instituciones=_mc_det(insts, 5), paises=_mc_det(paises, 8),
                internacional_pct=round(100.0 * internacional / con_paises, 1) if con_paises else None,
                obras_con_paises=con_paises, autor_unico=unico, con_autores=con_autores,
                posiciones=dict(posiciones), intermediacion=intermediacion,
                nodos_grafo=len(grafo))


def revistas_oa_doi(obras):
    """[v1.6.4] Revistas núcleo (concentración tipo Bradford), diversidad de fuentes, OA y DOI (pura)."""
    cuenta = Counter(o["revista"] for o in obras or [] if o.get("revista"))
    total = sum(cuenta.values())
    nucleo, acum = [], 0
    for rev, n in _mc_det(cuenta):
        nucleo.append((rev, n))
        acum += n
        if total and acum >= total / 3.0:
            break
    con_oa = [o for o in obras or [] if o.get("oa") is not None]
    tipos_oa = Counter(o.get("oa_tipo") or "sin tipo" for o in con_oa if o.get("oa"))
    return dict(revistas=len(cuenta), con_revista=total, nucleo=nucleo,
                nucleo_pct=round(100.0 * acum / total, 1) if total else None,
                diversidad_shannon=round(shannon(list(cuenta.values())), 3) if cuenta else None,
                oa_pct=round(100.0 * sum(1 for o in con_oa if o.get("oa")) / len(con_oa), 1)
                if con_oa else None,
                oa_n=len(con_oa), tipos_oa=_mc_det(tipos_oa, 6),
                doi_pct=round(100.0 * sum(1 for o in obras or [] if o.get("doi")) / len(obras), 1)
                if obras else None)


def trayectoria_quinquenal(obras):
    """[v1.6.4] Trayectoria por quinquenios de carrera (pura): obras y citas por periodo de 5 años
    desde la primera obra fechada, con área dominante de cada quinquenio."""
    fechadas = [o for o in obras or [] if str(o.get("anio") or "").isdigit()]
    if not fechadas:
        return []
    inicio = min(int(o["anio"]) for o in fechadas)
    grupos = {}
    for o in fechadas:
        q = (int(o["anio"]) - inicio) // 5
        grupos.setdefault(q, []).append(o)
    sal = []
    for q in range(0, max(grupos) + 1):  # quinquenios vacíos incluidos (hueco visible)
        trozo = grupos.get(q, [])
        areas = areas_de_obras(trozo, 1)
        sal.append(dict(periodo=f"{inicio + 5 * q}–{inicio + 5 * q + 4}", obras=len(trozo),
                        citas=sum(int(o.get("citas") or 0) for o in trozo),
                        area_es=areas[0]["es"] if areas else "n/d",
                        area_en=areas[0]["en"] if areas else "n/d"))
    return sal


def emergencia_tematica(obras, anio_actual=None):
    """[v1.6.4] Emergencia temática (pura): áreas que crecen/decrecen comparando la segunda mitad
    del periodo con la primera y ráfagas (año con >=3 obras del área y >=2× su media anual)."""
    _filas, resumen = cronologia_areas(obras)
    sal = []
    for r in resumen:
        serie = r["serie"]
        anios = sorted(serie)
        rafagas = []
        if anios:
            media = r["obras"] / max(1, (anios[-1] - anios[0] + 1))
            rafagas = [a for a in anios if serie[a] >= 3 and serie[a] >= 2 * media]
        sal.append(dict(es=r["es"], en=r["en"], obras=r["obras"], citas=r["citas"],
                        tendencia=r["tendencia"], emergencia=r["emergencia"], pico=r["pico"],
                        ultimo=r["ultimo"], rafagas=rafagas))
    return sal


def perfil_institucional(ctx, eid):
    """[v1.6.4] Perfil cienciométrico de una institución (o del conjunto de investigadores
    unificados): especialización SI por macroárea frente a línea base declarada (distribución
    uniforme entre macroáreas si no hay lote comparable — declarado, no disimulado), excelencia
    top-10 %, colaboración internacional, % OA, crecimiento anual, concentración de la producción
    entre autores (fracción que concentra el 50 %), diversidad temática y ODS si constan."""
    obras = _obras_detalle_entidad(ctx, eid)
    areas = areas_de_obras(obras, 11)
    total_obras_area = sum(a["obras"] for a in areas) or 1
    n_areas = len(MACROAREAS) + 1
    si_areas = [(a["es"], a["en"], round((a["obras"] / total_obras_area) / (1.0 / n_areas), 3),
                 a["obras"]) for a in areas]
    imp = impacto_normalizado(obras)
    coa = coautoria_entidad(obras, ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else "")
    rev = revistas_oa_doi(obras)
    por_anio = Counter(int(o["anio"]) for o in obras if str(o.get("anio") or "").isdigit())
    crecimiento = None
    if len(por_anio) >= 4:
        anios = sorted(por_anio)
        mitad = anios[len(anios) // 2]
        p1 = sum(v for a, v in por_anio.items() if a < mitad)
        p2 = sum(v for a, v in por_anio.items() if a >= mitad)
        crecimiento = round(100.0 * (p2 - p1) / p1, 1) if p1 else None
    # concentración entre autores: fracción de autores que concentra el 50 % de obras/citas
    por_autor_obras, por_autor_citas = Counter(), Counter()
    for o in obras:
        for a in o.get("autores") or []:
            por_autor_obras[_normalizar_clave(a)] += 1
            por_autor_citas[_normalizar_clave(a)] += int(o.get("citas") or 0)

    def fraccion_50(cuenta):
        total = sum(cuenta.values())
        if not total or not cuenta:
            return None
        acum = 0
        for i, (_k, v) in enumerate(sorted(cuenta.items(), key=lambda kv: (-kv[1], kv[0])), 1):
            acum += v
            if acum >= total / 2.0:
                return round(100.0 * i / len(cuenta), 1)
        return 100.0

    sdg = Counter()
    for o in obras:
        for s in o.get("sdg") or []:
            sdg[s] += 1
    diversidad = round(shannon([a["obras"] for a in areas]), 3) if areas else None
    return dict(obras=len(obras), si_areas=si_areas, excelencia_top10=imp["top10"],
                excelencia_n=imp["n"], internacional_pct=coa["internacional_pct"],
                oa_pct=rev["oa_pct"], crecimiento_pct=crecimiento,
                concentracion_obras_50=fraccion_50(por_autor_obras),
                concentracion_citas_50=fraccion_50(por_autor_citas),
                n_autores=len(por_autor_obras), diversidad_tematica=diversidad,
                sdg=_mc_det(sdg, 8), emergencia=emergencia_tematica(obras))


def _foto_entidad(ctx, eid):
    """Foto de una persona para el inicio del informe: aportada por el usuario (--foto/selector)
    o pública del perfil accesible, con fuente declarada. (ruta_o_url, fuente, es_local)."""
    for p in (ctx.por_entidad.get(eid) or []):
        if getattr(p, "foto_ruta", "") and Path(str(p.foto_ruta)).exists():
            return str(p.foto_ruta), "foto aportada por el usuario", True
    for p in (ctx.por_entidad.get(eid) or []):
        if getattr(p, "foto_url", ""):
            return str(p.foto_url), getattr(p, "foto_fuente", "") or "perfil público accesible", False
    return "", "", False


def _descargar_foto(url, carpeta):
    """Descarga la foto pública declarada a la carpeta de la corrida para incrustarla (solo la URL
    que el propio perfil sirve; valida tipo imagen por cabecera). Devuelve ruta o «»."""
    if not url or not HAVE_REQ:
        return ""
    try:
        r = requests.get(url, timeout=20, headers={"User-Agent":
                                                   f"Mozilla/5.0 (compatible; nicho-pipeline/{VERSION}; +academic)"})
        tipo = str(r.headers.get("Content-Type") or "")
        if r.status_code != 200 or not tipo.startswith("image/") or len(r.content) > 5_000_000:
            return ""
        ext = ".png" if "png" in tipo else ".jpg"
        ruta = Path(carpeta) / ("foto_perfil" + ext)
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_bytes(r.content)
        return str(ruta)
    except Exception:  # noqa: BLE001
        return ""



def _elegir_institucion_oa(txt, consulta):
    """[V1-G] [v1.3.1] Selección determinista de la MEJOR institución en una respuesta JSON de
    búsqueda de OpenAlex (función pura): entre las 10 primeras, la de mayor «cited_by_count» entre
    las que superan un Jaccard de nombre >= 0.4 con la consulta; si ninguna lo supera, la primera
    (más citada), que OpenAlex ya ordena por relevancia."""
    try:
        resultados = (json.loads(txt) or {}).get("results") or []
    except Exception:  # noqa: BLE001
        return None
    claves_q = _variantes_org(consulta) or [""]
    mejor, mejor_score, mejor_j = None, -1.0, -1.0
    for d in resultados[:10]:
        nombre = d.get("display_name") or ""
        if not nombre:
            continue
        j = max(_jaccard(q, _normalizar_clave(nombre)) for q in claves_q)
        cit = int(d.get("cited_by_count") or 0)
        if j >= 0.4 and (j > mejor_j or (j == mejor_j and cit > mejor_score)):
            mejor, mejor_j, mejor_score = d, j, cit
    if mejor is None and resultados:
        mejor = resultados[0]
    return mejor


def _oa_buscar_institucion(consulta, log=None):
    """[V1-G] [v1.3.1] Busca la institución en OpenAlex por TEXTO LIBRE (la consulta mauthors de la
    URL de Google Académico) y reconstruye su perfil completo con _oa_institucion (conceptos,
    autores por líneas temáticas y obras recientes). Devuelve (Perfil|None, estado, detalle)."""
    consulta_l = _limpiar_espacios(str(consulta or ""))
    if not consulta_l or not HAVE_REQ:
        return None, "error", "sin consulta o sin módulo requests"
    _oa_pause()
    url = (f"{_OA_BASE}/institutions?search={urllib.parse.quote(consulta_l)}"
           "&per-page=10")
    txt, est, err = _http_get(url, pausa=4.0, intentos=5)
    if est != "ok" or not txt:
        return None, "error", f"OpenAlex no disponible: {err}"
    elegida = _elegir_institucion_oa(txt, consulta_l)
    if not elegida:
        return None, "error", "OpenAlex sin resultados para la consulta"
    iid = ((elegida.get("ids") or {}).get("openalex") or elegida.get("id") or "").rstrip("/").split("/")[-1]
    p, estado, detalle = _oa_institucion(iid, log=log)
    if estado != "ok" or not p:
        return None, estado, f"OpenAlex ({elegida.get('display_name')}): {detalle}"
    return p, "ok", f"{elegida.get('display_name')}: {detalle}"


def _perfil_scholar_busqueda(url, log=None):
    """[V1-G] [v1.3.1] Perfil INSTITUCIONAL desde una URL de BÚSQUEDA de autores de Google Académico
    (view_op=search_authors&mauthors=…). Cadena de resolución:
    (1) descarga directa de la página y parsing de los autores listados (nombre, afiliación,
        correo, intereses y citas);
    (2) si Google la bloquea (CAPTCHA/403, típico desde redes de servidores) o no hay autores
        utilizables, se RECONSTRUYE el perfil de la institución en OpenAlex con la consulta
        mauthors= (conceptos, autores por líneas temáticas, obras recientes);
    (3) si nada funciona, estado «error» con sugerencia concreta (ID I… de OpenAlex o pegar texto).
    Devuelve (Perfil|None, estado, detalle). NUNCA lanza."""
    L = log or (lambda *a, **k: None)
    consulta = _es_url_scholar_busqueda(url)
    if not consulta:
        return None, "error", "la URL no es una búsqueda de autores de Google Académico (view_op=search_authors)"
    if HAVE_REQ:
        try:
            txt, est, err = _http_get(url, cabeceras=_CAB_NAVEGADOR, pausa=1.0)
            if est == "ok" and txt and not _es_captcha(txt):
                autores, _cont = _scholar_parse_busqueda(txt)
                if autores:
                    partes = [f"Institución: {consulta} (búsqueda de Google Académico)"]
                    partes.append("Autores (" + str(len(autores)) + "): " +
                                  "; ".join(a["nombre"] for a in autores if a["nombre"]))
                    for a in autores:
                        if a["nombre"]:
                            linea = f"Líneas de {a['nombre']}: " + "; ".join(a["intereses"][:6])
                            if a["afiliacion"]:
                                linea += f" | {a['afiliacion']}"
                            partes.append(linea)
                    p = Perfil(fuente="google_scholar", etiqueta=consulta, texto="\n".join(partes),
                               tipo="institucion", entidad_hint=_normalizar_clave(consulta),
                               afiliaciones=[a["afiliacion"] for a in autores if a["afiliacion"]][:5],
                               nombre_detectado=consulta, estado="ok")
                    L(f"Google Académico (búsqueda «{consulta}»): página descargada ({len(autores)} autores)", "info")
                    return p, "ok", f"{len(autores)} autores de la página de búsqueda"
        except Exception as e:  # noqa: BLE001 — nunca lanza
            L(f"Google Académico (búsqueda «{consulta}»): error interno directo "
              f"({type(e).__name__}: {e}); se prueba OpenAlex", "aviso")
    L(f"Google Académico (búsqueda «{consulta}»): descarga directa no disponible "
      "(CAPTCHA/403 o sin red); se reconstruye la institución en OpenAlex", "aviso")
    p, estado, detalle = _oa_buscar_institucion(consulta, log=log)
    if estado == "ok" and p:
        L(f"Google Académico (búsqueda «{consulta}»): institución «{p.etiqueta}» reconstruida "
          f"vía OpenAlex ({detalle})", "info")
        return p, "ok", f"OpenAlex: {detalle}"
    return None, "error", (f"sin resultado directo ni OpenAlex ({detalle}); indique el ID I… de "
                           "OpenAlex (--openalex-institucion) o pegue el texto del perfil")


# ------------------------------------------------ [v1.4.0] unificación institucional (con red)
def _scholar_busqueda_todas_paginas(url, tope_paginas=50, log=None, carpeta_diag=None):
    """[v1.4.0/v1.5.0] Recorre TODAS LAS PÁGINAS de una búsqueda de autores de Google Académico: una
    universidad suele listar sus autores en varias páginas y la lista debe ser COMPLETA. Empieza
    en la PRIMERA página (la URL sin after_author/before_author/astart) y sigue el enlace «Siguiente»
    o el botón gs_btnPR de cada página hasta agotarlo. Si una página llega (HTTP 200) pero NO se
    reconoce ningún autor, se guarda el HTML en carpeta_diag/diagnostico/ y se explica la causa
    (verificación/CAPTCHA, cambio de formato o página vacía) en vez de reportar un «0 autores»
    silencioso; la corrida puede continuar con --scholar-html usando páginas guardadas del navegador.
    Límite: tope_paginas páginas (10 autores por página en Google Académico). Devuelve (lista de
    autores, estado, detalle). NUNCA lanza: cada fallo de red se convierte en estado legible."""
    L = log or (lambda *a, **k: None)
    consulta = _es_url_scholar_busqueda(url)
    if not consulta:
        return [], "error", "la URL no es una búsqueda de autores de Google Académico"
    if not HAVE_REQ:
        return [], "error", "sin módulo requests"
    url0 = _scholar_url_base_busqueda(url)
    cadenas = [c for c in (url0, url) if c]
    if len(cadenas) == 2:
        cadenas = [url0]        # la cadena desde la primera página ya cubre las siguientes
    autores, bloqueo, paginas, sin_parseo = [], "", 0, ""
    for inicio in cadenas:
        u, saltos = inicio, 0
        while u and paginas < tope_paginas and saltos <= tope_paginas:
            txt, est, err = _http_get(u, timeout=30, intentos=2, cabeceras=_CAB_NAVEGADOR, pausa=1.5)
            paginas += 1
            if est != "ok" or not txt:
                bloqueo = bloqueo or (err or "sin respuesta")
                L(f"Búsqueda «{consulta}»: página {paginas} NO descargable ({bloqueo}); "
                  "si su navegador SÍ muestra autores, guarde la página (Guardar como…) y use --scholar-html", "aviso")
                break
            if _es_login_google(txt):
                bloqueo = bloqueo or "Google exige iniciar sesión para buscar autores"
                L(f"Búsqueda «{consulta}»: Google exige INICIAR SESIÓN para buscar autores; el programa no puede "
                  "ver la lista. En su navegador, con sesión iniciada, guarde cada página de resultados "
                  "(Ctrl+S) en una carpeta y use --scholar-html CARPETA", "aviso")
                break
            if _es_captcha(txt):
                bloqueo = bloqueo or "CAPTCHA/anti-bot"
                _scholar_guardar_diag(carpeta_diag, f"scholar_captcha_p{paginas}.html", txt)
                L(f"Búsqueda «{consulta}»: página {paginas} es una verificación/CAPTCHA de Google; "
                  "la lista por red se interrumpe. Guarde las páginas en el navegador y use --scholar-html", "aviso")
                break
            lista, contenedor = _scholar_parse_busqueda(txt)
            antes = len(autores)
            autores = _autores_dedupe(autores + lista)
            L(f"Búsqueda «{consulta}»: página {paginas} → {len(autores)} autores "
              f"({len(autores) - antes} nuevos) [contenedor {contenedor or 'no reconocido'}]", "info")
            if not lista:
                diag = _scholar_diagnostico(txt)
                ruta = _scholar_guardar_diag(carpeta_diag, f"scholar_sin_autores_p{paginas}.html", txt)
                causa = ("verificación/CAPTCHA" if diag["captcha"] else
                         "página sin bloques de autor reconocidos (posible cambio de formato o consentimiento)"
                         if diag["bytes"] > 20000 else "página vacía o error interno de Google")
                sin_parseo = (f"página {paginas} de {diag['bytes']} bytes sin autores ({causa}); "
                              f"título=«{diag['titulo']}»"
                              + (f"; HTML guardado en {ruta}" if ruta else ""))
                L(f"Búsqueda «{consulta}»: {sin_parseo}. Compruebe el HTML guardado o use "
                  "--scholar-html con la página guardada desde su navegador", "aviso")
                break
            sig = _scholar_parse_siguiente(txt, u)
            if not sig:
                break
            u = urllib.parse.urljoin(u, sig)
            saltos += 1
            time.sleep(1.0)
        if autores:
            break               # la primera cadena exitosa ya produjo la lista completa
    estado = "ok" if autores else ("bloqueo" if bloqueo or sin_parseo else "error")
    detalle = (f"{len(autores)} autores en {paginas} página(s)"
               + (f"; bloqueo: {bloqueo}" if bloqueo else "")
               + ("; " + sin_parseo if sin_parseo else ""))
    return autores, estado, detalle


def _scholar_guardar_diag(carpeta_diag, nombre, contenido):
    """[v1.5.0] Guarda HTML de diagnóstico (página de búsqueda de Google Académico) en
    carpeta_diag/diagnostico/ para revisión manual. Devuelve la ruta o «» si no hay carpeta/fallo."""
    if not carpeta_diag:
        return ""
    try:
        d = Path(carpeta_diag) / "diagnostico"
        d.mkdir(parents=True, exist_ok=True)
        ruta = d / nombre
        ruta.write_text(contenido or "", encoding="utf-8")
        return str(ruta)
    except Exception:  # noqa: BLE001
        return ""


def _scholar_html_importar(rutas, log=None, consulta=""):
    """[v1.5.0] IMPORTA páginas HTML de búsquedas de autores de Google Académico GUARDADAS desde el
    navegador (Guardar como…): ficheros .html/.htm o carpetas (recursivo). Sirve cuando Google
    bloquea el script pero el navegador sí muestra los autores: cada página aportada suma sus
    autores (deduplicados por ID/nombre) y la LISTA resultante es la misma que la del recorrido por
    red. Devuelve (lista de autores, estado, detalle). NUNCA lanza."""
    L = log or (lambda *a, **k: None)
    ficheros = []
    for r in (rutas or []):
        p = Path(str(r)).expanduser()
        if p.is_dir():
            ficheros.extend(sorted(x for x in p.rglob("*") if x.suffix.lower() in (".html", ".htm")))
        elif p.is_file():
            ficheros.append(p)
        else:
            L(f"--scholar-html: la ruta «{r}» no existe; se ignora", "aviso")
    if not ficheros:
        return [], "error", "ningún fichero .html/.htm válido en --scholar-html"
    autores = []
    for f in ficheros[:200]:
        try:
            txt = f.read_text(encoding="utf-8", errors="replace")
        except Exception as e:  # noqa: BLE001
            L(f"--scholar-html: {f.name} no legible ({type(e).__name__})", "aviso")
            continue
        de = {_normalizar_clave(urllib.parse.unquote_plus(x)) for x in
              re.findall(r"mauthors(?:=|\\x3d|\\u003d)([^&\"'\\\s<>]+)", txt)}
        if consulta and de and _normalizar_clave(consulta) not in de:
            L(f"--scholar-html «{f.name}»: es de otra búsqueda ({'; '.join(sorted(de))}); no se usa para "
              f"«{consulta}»", "info")
            continue
        lista, contenedor = _scholar_parse_busqueda(txt)
        antes = len(autores)
        autores = _autores_dedupe(autores + lista)
        L(f"--scholar-html «{f.name}»: {len(autores) - antes} autores nuevos "
          f"(total {len(autores)}) [contenedor {contenedor or 'no reconocido'}]", "info")
    estado = "ok" if autores else "error"
    detalle = f"{len(autores)} autores importados de {len(ficheros)} fichero(s)"
    return autores, estado, detalle


def _orcid_buscar_afiliacion(org, tope=1000, log=None):
    """[v1.4.0/v1.5.0] LISTA COMPLETA de investigadores de una institución vía la búsqueda pública de
    ORCID, con DOS consultas unidas y deduplicadas (la segunda captura registros que la primera
    ordena lejos o no indexa igual, p. ej. «Walfredo González» que solo aparece con text:):
      (1) affiliation-org-name:"org" (afiliaciones de empleo/educación declaradas);
      (2) text:"org" (texto completo del registro).
    Se paginan TODAS las páginas de cada consulta (bloques de 200 registros, hasta `tope` personas o
    10 000 registros por consulta). Devuelve (lista de dicts {orcid, nombre, obras_n, via}, estado,
    detalle). NUNCA lanza."""
    L = log or (lambda *a, **k: None)
    org_l = _limpiar_espacios(str(org or "")).replace('"', "")
    if not org_l or not HAVE_REQ:
        return [], "error", "sin consulta o sin módulo requests"
    consultas = [('affiliation-org-name:"%s"' % org_l, "afiliación")]
    if len(org_l) >= 8:
        consultas.append(('text:"%s"' % org_l, "texto completo"))
    for v in _variantes_org(org_l)[1:]:      # [v1.5.2] nombre en inglés («University of …»)
        consultas.insert(1, ('affiliation-org-name:"%s"' % v, "afiliación"))
    sal, vistos, ultimo_err = [], set(), ""
    conteos = []
    for q, etiqueta in consultas:
        offset, num_found, n_nuevos = 0, 0, 0
        while n_nuevos < tope and offset < 10000:
            url = (f"https://pub.orcid.org/v3.0/expanded-search/?q={urllib.parse.quote(q)}"
                   f"&rows=200&start={offset}")
            txt, est, err = _http_get(url, timeout=30, intentos=3, pausa=1.0,
                                      cabeceras={"Accept": "application/json"})
            if est != "ok" or not txt:
                ultimo_err = err or est
                L(f"ORCID ({etiqueta}) «{org_l}»: bloque de registros en {offset} no disponible ({ultimo_err})",
                  "aviso" if sal else "error")
                break
            try:
                d = json.loads(txt)
            except Exception:  # noqa: BLE001
                ultimo_err = "JSON inválido"
                break
            num_found = int(d.get("num-found") or num_found)
            res = d.get("expanded-result") or []
            for r in res:
                oid = (r.get("orcid-id") or "").strip()
                nom = _limpiar_espacios(f"{r.get('given-names') or ''} {r.get('family-names') or ''}")
                if oid and oid not in vistos:
                    vistos.add(oid)
                    sal.append(dict(orcid=oid, nombre=nom, obras_n=0, via=etiqueta))
                    n_nuevos += 1
            if len(res) < 200:
                break
            offset += 200
            time.sleep(0.4)
        conteos.append(f"{etiqueta}={num_found}")
        time.sleep(0.4)
    estado = "ok" if sal else ("bloqueo" if ultimo_err == "HTTP 429" else "error")
    detalle = (f"{len(sal)} investigadores en ORCID (" + " + ".join(conteos) + " registros encontrados)" if sal
               else (ultimo_err or "sin resultados en ORCID"))
    return sal, estado, detalle


def _variantes_org(org):
    """[v1.5.0] Variantes de nombre de INSTITUCIÓN para verificar afiliaciones (pura): nombre
    normalizado, variante en inglés «universidad de X → university of X» y «instituto superior
    pedagógico → university college» simplificado, y el nombre sin la partícula inicial. Los
    nombres de ORCID llegan en cualquiera de las dos lenguas («Universidad de Matanzas Camilo
    Cienfuegos», «University of Matanzas»). Devuelve lista de claves normalizadas."""
    o = _normalizar_clave(str(org or ""))
    if not o:
        return []
    sal = [o]
    m = re.match(r"universidad de (.+)$", o)
    if m:
        sal.append("university of " + m.group(1))
        sal.append("universitat de " + m.group(1))
    m = re.match(r"instituto superior (.+)$", o)
    if m:
        sal.append("university college " + m.group(1))
    return list(dict.fromkeys(sal))


def _org_afin(org_a, variantes):
    """[v1.5.0] ¿El nombre de una organización (ORCID/OpenAlex) corresponde a la institución buscada
    (pura)? Contención bidireccional sobre claves normalizadas con un mínimo de 8 caracteres para
    evitar falsos positivos («universidad de matanzas» ⊂ «universidad de matanzas camilo cienfuegos»,
    «university of matanzas» ⊂ variante EN)."""
    oa = _normalizar_clave(str(org_a or ""))
    if not oa:
        return False
    if re.search(_OTRA_UNI, oa) and not any(re.search(_OTRA_UNI, v or "") for v in (variantes or [])):
        return False          # [v1.6.0] «Catholic University of X» no es «University of X»
    for v in (variantes or []):
        if not v:
            continue
        if v in oa or (oa in v and len(oa) >= 8):
            return True
    return False


def _orcid_orgs_persona(oid, log=None, solo_actuales=False):
    """[v1.5.0] Nombres de organización declarados en el registro ORCID de UNA persona (petición
    ligera: employments + educations). Lista vacía si el registro no responde o no los declara."""
    if not HAVE_REQ or not (oid or "").strip():
        return []
    orgs = []
    # [v1.5.1] solo_actuales: únicamente empleos SIN fecha de fin (ni estudios ni empleos pasados)
    for endpoint in (("employments",) if solo_actuales else ("employments", "educations")):
        txt, est, _e = _http_get(f"https://pub.orcid.org/v3.0/{oid}/{endpoint}", timeout=20,
                                 intentos=3, pausa=1.0, cabeceras={"Accept": "application/json"})
        if est != "ok" or not txt:
            continue
        try:
            for g in (json.loads(txt).get("affiliation-group") or []):
                for s in (g.get("summaries") or []):
                    emp = list(s.values())[0] if s else {}
                    org = ((emp.get("organization") or {}).get("name")) or ""
                    if org and not (solo_actuales and emp.get("end-date")):
                        orgs.append(org)
        except Exception:  # noqa: BLE001
            continue
        time.sleep(0.5)
    return list(dict.fromkeys(orgs))


def _orcid_nombre(oid, log=None):
    """[v1.5.0] Nombre de una persona por su ORCID (petición ligera: personal-details). «» si falla."""
    if not HAVE_REQ or not (oid or "").strip():
        return ""
    txt, est, _e = _http_get(f"https://pub.orcid.org/v3.0/{oid}/personal-details", timeout=20,
                             intentos=2, pausa=0.8, cabeceras={"Accept": "application/json"})
    if est != "ok" or not txt:
        return ""
    try:
        d = json.loads(txt)
        n = d.get("name") or {}
        return _limpiar_espacios(" ".join(x for x in ((n.get("given-names") or {}).get("value", ""),
                                                       (n.get("family-name") or {}).get("value", "")) if x))
    except Exception:  # noqa: BLE001
        return ""


def _orcid_buscar_persona(nombre, org, log=None):
    """[v1.4.0] ORCID de UNA persona por nombre + institución (API pública, sin clave): busca en
    expanded-search con affiliation-org-name y valida el nombre con _coincide_nombre; si no hay
    resultados reintentla sin la institución. Devuelve (orcid|«», estado, detalle). NUNCA lanza."""
    L = log or (lambda *a, **k: None)
    if not HAVE_REQ:
        return "", "error", "sin módulo requests"
    nombre_l = _limpiar_espacios(str(nombre or "")).replace('"', "")
    if not nombre_l:
        return "", "error", "sin nombre"
    org_l = _limpiar_espacios(str(org or "")).replace('"', "")
    consultas = [f'affiliation-org-name:"{org_l}" AND "{nombre_l}"'] if org_l else []
    consultas.append(f'"{nombre_l}"')
    for q in consultas:
        url = ("https://pub.orcid.org/v3.0/expanded-search/?q=" + urllib.parse.quote(q) + "&rows=10")
        txt, est, err = _http_get(url, timeout=25, intentos=2, pausa=0.8,
                                  cabeceras={"Accept": "application/json"})
        if est != "ok" or not txt:
            continue
        try:
            res = json.loads(txt).get("expanded-result") or []
        except Exception:  # noqa: BLE001
            continue
        cands = []
        for r in res:
            oid = (r.get("orcid-id") or "").strip()
            nom = _limpiar_espacios(f"{r.get('given-names') or ''} {r.get('family-names') or ''}")
            if oid and _coincide_nombre(nombre_l, nom):
                cands.append(oid)
        if cands:
            elegido = sorted(cands)[0]      # determinista: entre empatados gana el ORCID menor
            L(f"ORCID de «{nombre_l}»: {elegido}", "info")
            return elegido, "ok", elegido
    return "", "error", "sin coincidencia de nombre en ORCID"


def _orcid_conta_obras(oid, log=None):
    """[v1.4.0] Número de obras PÚBLICAS de un registro ORCID (petición barata: cuenta los grupos
    del endpoint /works sin descargar los detalles). 0 si el registro no responde o está vacío.
    Reintento con pausa cortés: ORCID limita ~2 peticiones/segundo."""
    if not HAVE_REQ or not (oid or "").strip():
        return 0
    txt, est, _e = _http_get(f"https://pub.orcid.org/v3.0/{oid}/works", timeout=20, intentos=3,
                             pausa=2.0, cabeceras={"Accept": "application/json"})
    if est != "ok" or not txt:
        return 0
    try:
        return len(json.loads(txt).get("group") or [])
    except Exception:  # noqa: BLE001
        return 0


def _rg_buscar_persona(nombre, log=None):
    """[v1.4.0] Perfil de ResearchGate de una persona (MEJOR ESFUERZO: ResearchGate suele bloquear
    robots con 403/429). Busca por nombre y devuelve el primer perfil cuyo enlace coincide con el
    nombre. Devuelve (URL de perfil|«», estado, detalle). NUNCA lanza."""
    L = log or (lambda *a, **k: None)
    if not HAVE_REQ:
        return "", "error", "sin módulo requests"
    nombre_l = _limpiar_espacios(str(nombre or ""))
    if not nombre_l:
        return "", "error", "sin nombre"
    url = "https://www.researchgate.net/search/researcher?q=" + urllib.parse.quote(nombre_l)
    txt, est, err = _http_get(url, timeout=15, intentos=1, pausa=0.0, cabeceras=_CAB_NAVEGADOR)
    if est != "ok" or not txt or _es_captcha(txt):
        return "", "bloqueo", err or "anti-bot"
    pares = [(slug, t_nom) for slug, t_nom in _rg_parse_busqueda(txt) if _coincide_nombre(nombre_l, t_nom)]
    if not pares:
        return "", "error", "sin coincidencia en la búsqueda de ResearchGate"
    return "https://www.researchgate.net" + pares[0][0], "ok", pares[0][1]


def _perfil_investigador_unificado(nombre, afiliacion="", intereses=(), user_scholar="",
                                  id_openalex="", orcid_conocido="", tope_obras=120, log=None):
    """[v1.4.0] UNIFICA en UN SOLO Perfil los perfiles de Google Académico, ORCID, ResearchGate
    (y OpenAlex si se conoce el ID del autor) de UN investigador de la universidad. Cada fuente se
    intenta de forma INDEPENDIENTE: la que esté bloqueada se declara en el texto y en el meta sin
    interrumpir nada. Las obras se deduplican por título normalizado y las citas se acumulan de las
    obras únicas. Devuelve (Perfil|None, meta dict). NUNCA lanza."""
    L = log or (lambda *a, **k: None)
    nombre_l = _limpiar_espacios(str(nombre or ""))
    if not nombre_l:
        return None, {}
    partes = [f"Nombre: {nombre_l}"]
    if afiliacion:
        partes.append(f"Afiliación: {afiliacion}")
    if intereses:
        partes.append("Intereses: " + "; ".join([x for x in intereses if x][:8]))
    obras, afils, fuentes, orcid_id, citas_tot = [], [], [], "", 0
    # (1) Google Académico (perfil propio del investigador si se conoce su ID)
    if user_scholar:
        try:
            p, est, det = _perfil_scholar(user_scholar, nombre_hint=nombre_l, log=L)
        except Exception as e:  # noqa: BLE001
            p, est, det = None, "error", f"{type(e).__name__}"
        if est in ("ok", "aviso") and p:
            fuentes.append("Google Académico")
            partes.append(f"[Google Académico] {det}")
            partes.extend(l for l in (p.texto or "").split("\n") if l.startswith(
                ("Intereses", "Citas totales", "Coautores", "Correo")))
            obras.extend(p.obras or [])
            afils.extend(p.afiliaciones or [])
        else:
            partes.append(f"[Google Académico] no disponible ({est}: {det})")
        time.sleep(0.8)
    # (2) ORCID (por ID conocido de la lista o búsqueda por nombre + institución)
    if orcid_conocido:
        oid, est, det = orcid_conocido, "ok", orcid_conocido
    else:
        oid, est, det = _orcid_buscar_persona(nombre_l, afiliacion, log=L)
    if est == "ok" and oid:
        p_o, est_o, _d = _orcid_client(oid, log=L)
        if est_o == "ok" and p_o and (p_o.texto.strip() or p_o.obras):
            orcid_id = oid
            fuentes.append(f"ORCID ({oid})")
            lineas_o = [l for l in (p_o.texto or "").split("\n")
                        if l.startswith(("Afiliaciones", "Palabras clave", "Obras", "Biografía"))]
            partes.extend(lineas_o or ["[ORCID] registro descargado"])
            obras.extend(p_o.obras or [])
            afils.extend(p_o.afiliaciones or [])
        else:
            partes.append(f"[ORCID {oid}] registro sin datos públicos utilizables")
    else:
        partes.append("[ORCID] sin coincidencia con nombre e institución")
    # (3) ResearchGate (mejor esfuerzo: anti-bot habitual)
    try:
        url_rg, est_rg, det_rg = _rg_buscar_persona(nombre_l, log=L)
    except Exception as e:  # noqa: BLE001
        url_rg, est_rg, det_rg = "", "error", f"{type(e).__name__}"
    if est_rg == "ok" and url_rg:
        p_rg, est_rg2, det_rg2 = _perfil_url(url_rg, fuente="researchgate", log=L)
        if est_rg2 == "ok" and p_rg and p_rg.texto.strip():
            fuentes.append("ResearchGate")
            partes.append(f"[ResearchGate] {det_rg2}")
            obras.extend(p_rg.obras or [])
            afils.extend(p_rg.afiliaciones or [])
        else:
            partes.append(f"[ResearchGate] perfil localizado pero sin descarga ({est_rg2}: {det_rg2})")
    elif est_rg == "bloqueo":
        partes.append("[ResearchGate] bloqueado por anti-bot (403/429)")
    # (4) OpenAlex por ID (las instituciones vía OpenAlex conocen el ID de sus autores)
    if id_openalex or orcid_id:      # [v1.5.1] por ORCID aporta las CITAS que ORCID no da (índice h)
        try:
            p_oa, est_oa, det_oa = _oa_autor(id_openalex or orcid_id, log=L)
        except Exception as e:  # noqa: BLE001
            p_oa, est_oa, det_oa = None, "error", f"{type(e).__name__}"
        if est_oa == "ok" and p_oa and (p_oa.obras or p_oa.texto.strip()):
            fuentes.append("OpenAlex")
            partes.append(f"[OpenAlex] {det_oa}")
            partes.extend(l for l in (p_oa.texto or "").split("\n") if l.startswith("Coautores"))
            obras.extend(p_oa.obras or [])
            afils.extend(p_oa.afiliaciones or [])
        else:
            partes.append(f"[OpenAlex] no disponible ({est_oa}: {det_oa})")
    # deduplicación de obras por título normalizado; citas acumuladas SOLO de las obras únicas
    claves, obras_u = set(), []
    mas_citas = {}
    for o in obras:
        try:
            k = _clave_obra(o[0])
            mas_citas[k] = max(mas_citas.get(k, 0), int((o[3] if len(o) > 3 else 0) or 0))
        except Exception:  # noqa: BLE001
            continue
    for o in obras:
        try:
            if not o or not (o[0] or "").strip():
                continue
            k = _clave_obra(o[0])
            if k and k not in claves:
                claves.add(k)
                obras_u.append(tuple(o)[:4] if len(o) >= 4 else (o[0], o[1] if len(o) > 1 else "",
                                                                 o[2] if len(o) > 2 else "", 0))
                obras_u[-1] = obras_u[-1][:3] + (mas_citas.get(k, 0),)
                citas_tot += mas_citas.get(k, 0)
        except Exception:  # noqa: BLE001
            continue
    if obras_u:
        partes.append(f"Obras ({len(obras_u)}): " + " | ".join(t for t, _a, _r, _c in obras_u[:tope_obras]))
    if not fuentes:
        L(f"Investigador «{nombre_l}»: ninguna fuente accesible (queda solo listado)", "aviso")
        return None, dict(nombre=nombre_l, afiliacion=afiliacion, fuentes="", orcid="",
                          citas=0, obras=0, estado="lista")
    p = Perfil(fuente="institucional_unificada", etiqueta=nombre_l, texto="\n".join(partes),
               tipo="autor", entidad_hint=_normalizar_clave(nombre_l),
               afiliaciones=list(dict.fromkeys([a for a in afils if a])),
               nombre_detectado=nombre_l, orcid=orcid_id, obras=obras_u, estado="ok")
    meta = dict(nombre=nombre_l, afiliacion=afiliacion, fuentes=" + ".join(fuentes), orcid=orcid_id,
                citas=citas_tot, obras=len(obras_u), estado="ok", user=user_scholar or "",
                id_oa=id_openalex or "")
    return p, meta


_OTRA_UNI = (r"politecnic|polytechnic|catolic|catholic|internacional|international|europe[ao]|"
             r"ciencias medicas|medical|miguel hernandez|jaume i")


def _es_universidad_medica_ajena(afiliacion, consulta):
    """[v1.6.0] La búsqueda «universidad de X» lista también a OTRAS universidades de X (médica,
    politécnica, católica, internacional…). True si la afiliación nombra una de ellas y no la buscada."""
    a, c = _normalizar_clave(afiliacion), _normalizar_clave(consulta)
    antes = r"(?<!catholic )(?<!polytechnic )(?<!international )(?<!medical )(?<!european )"
    if any(re.search(antes + re.escape(v), a) for v in _variantes_org(consulta)) or re.search(_OTRA_UNI, c):
        return False
    return bool(re.search(r"universi\w*[^,;|]{0,30}?(" + _OTRA_UNI + r")|(" + _OTRA_UNI + r")[^,;|]{0,20}?universi", a))


def unificar_institucion(url, cfg, log=None):
    """[v1.4.0] Flujo UNIVERSIDADES para las URL de BÚSQUEDA de autores (view_op=search_authors):
      (1) recorre TODAS LAS PÁGINAS de la búsqueda en Google Académico y arma la LISTA COMPLETA de
          investigadores (nombre, afiliación, intereses, citas, ID de perfil);
      (2) si Google bloquea (típico en redes de servidores), reconstruye la institución y sus
          autores (con ID) en OpenAlex con la consulta mauthors=;
      (3) completa la lista con la búsqueda pública de ORCID por afiliación (TODAS las páginas).
    Después, PARA CADA INVESTIGADOR de la lista (hasta --tope-investigadores; la LISTA siempre es
    completa), descarga y UNIFICA sus perfiles de Google Académico, ORCID, ResearchGate y OpenAlex
    en un único Perfil (fuente «institucional_unificada»); quien no tenga ninguna fuente accesible
    queda solo listado (T50) sin inventar datos.
    Devuelve (Perfil institucional|None, [Perfil investigador], estado, detalle). NUNCA lanza."""
    L = log or (lambda *a, **k: None)
    consulta = _es_url_scholar_busqueda(url)
    if not consulta:
        return None, [], "error", "la URL no es una búsqueda de autores de Google Académico (view_op=search_authors)"
    tope_pag = max(1, int(getattr(cfg, "tope_paginas_scholar", 50) or 50))
    tope_inv = max(0, int(getattr(cfg, "tope_investigadores", 40) or 0))
    inv_lista = {}          # clave estable (user/ID OA/ORCID/nombre) → dict de la lista completa
    via = ""
    # (0) [v1.5.0] páginas HTML de la búsqueda guardadas desde el navegador (--scholar-html): si el
    # usuario las aporta, DAN LA LISTA COMPLETA y no hace falta el recorrido por red (Google suele
    # bloquear scripts aunque el navegador funcione). Con --scholar-html se omiten y priorizan.
    rutas_html = list(getattr(cfg, "scholar_html", []) or [])
    if rutas_html:
        autores, est_h, det_h = _scholar_html_importar(rutas_html, log=L, consulta=consulta)
        if est_h == "ok" and autores:
            via = f"Google Académico (páginas HTML importadas: {det_h})"
            est = "ok"
            for a in autores:
                clave = (a.get("user") or "").strip() or "n:" + _normalizar_clave(a.get("nombre", ""))
                inv_lista[clave] = dict(nombre=a.get("nombre") or "", afiliacion=a.get("afiliacion") or "",
                                        intereses=a.get("intereses") or [], fuentes="Google Académico",
                                        orcid="", citas=int(a.get("citas") or 0), obras=0, estado="lista",
                                        user=a.get("user") or "", id_oa="", verificado=True,
                                        verificacion="autor listado en la búsqueda de la universidad (HTML)")
            L(f"Lista de {len(inv_lista)} investigadores importada de páginas HTML guardadas (--scholar-html)", "info")
    # (1) Google Académico — todas las páginas
    est, det = "error", ""
    carpeta_diag = getattr(cfg, "carpeta_diag", None)
    if not inv_lista and HAVE_REQ and not getattr(cfg, "sin_unificar", False):
        autores, est, det = _scholar_busqueda_todas_paginas(url, tope_paginas=tope_pag, log=L,
                                                            carpeta_diag=carpeta_diag)
        if est == "ok" and autores:
            via = f"Google Académico ({det})"
            for a in autores:
                clave = (a.get("user") or "").strip() or "n:" + _normalizar_clave(a.get("nombre", ""))
                inv_lista[clave] = dict(nombre=a.get("nombre") or "", afiliacion=a.get("afiliacion") or "",
                                        intereses=a.get("intereses") or [], fuentes="Google Académico",
                                        orcid="", citas=int(a.get("citas") or 0), obras=0, estado="lista",
                                        user=a.get("user") or "", id_oa="", verificado=True,
                                        verificacion="autor listado en la búsqueda de la universidad")
        elif est == "bloqueo":
            L(f"Google Académico (búsqueda «{consulta}») bloqueado ({det}); se prueban OpenAlex y ORCID", "aviso")
    elif inv_lista:
        pass    # la lista ya la dio --scholar-html: el recorrido por red no hace falta
    else:
        L("Google Académico omitido (--sin-unificar o sin red); se prueban OpenAlex y ORCID", "aviso")
    # (2) OpenAlex — institución y sus autores con ID (se omite si --scholar-html ya dio la lista
    # completa y el usuario pidió sin OpenAlex; por defecto se usa solo como respaldo)
    p_inst = None
    if est != "ok":
        try:
            p_inst, est_oa, det_oa = _oa_buscar_institucion(consulta, log=L)
        except Exception as e:  # noqa: BLE001
            p_inst, est_oa, det_oa = None, "error", f"{type(e).__name__}"
        if est_oa == "ok" and p_inst:
            via = (via + " + " if via else "") + f"OpenAlex ({det_oa})"
            for nom, oid, obras_n, citas_n in (getattr(p_inst, "autores_oa", []) or []):
                if not nom:
                    continue
                clave = ("oa:" + oid) if oid else "n:" + _normalizar_clave(nom)
                reg = inv_lista.get(clave)
                if reg:
                    reg["id_oa"] = oid or reg.get("id_oa", "")
                    reg["obras"] = reg.get("obras") or int(obras_n or 0)
                    reg["citas"] = reg.get("citas") or int(citas_n or 0)
                    reg["fuentes"] = reg.get("fuentes") or "OpenAlex"
                else:
                    inv_lista[clave] = dict(nombre=nom, afiliacion=consulta, intereses=[], fuentes="OpenAlex",
                                            orcid="", citas=int(citas_n or 0), obras=int(obras_n or 0),
                                            estado="lista", user="", id_oa=oid or "")
        elif est_oa == "bloqueo":
            L(f"OpenAlex no disponible para «{consulta}» ({det_oa}); se prueba ORCID por afiliación", "aviso")
    # (3) ORCID por afiliación — lista completa (todas las páginas de ORCID, DOS consultas)
    if not inv_lista or est != "ok":
        inv_or, est_or, det_or = _orcid_buscar_afiliacion(consulta, tope=max(1000, tope_inv * 10), log=L)
        if est_or == "ok" and inv_or:
            via = (via + " + " if via else "") + f"ORCID afiliación ({det_or})"
            n_orcid = 0
            for r in inv_or:
                oid = (r.get("orcid") or "").strip()
                nom = r.get("nombre") or ""
                if not oid:
                    continue
                n_orcid += 1
                clave = "o:" + oid
                reg = inv_lista.get(clave)
                if not reg:
                    # empareja por nombre con los ya listados (GS/OpenAlex) sin ORCID, o añade uno nuevo
                    nc = _normalizar_clave(nom)
                    reg = (next((v for v in inv_lista.values()
                                 if v.get("nombre") and not v.get("orcid") and _coincide_nombre(nom, v["nombre"])),
                                None) if nc else None)
                    if reg is None:
                        reg = dict(nombre=nom, afiliacion=consulta, intereses=[], fuentes="ORCID",
                                   orcid=oid, citas=0, obras=0, estado="lista",
                                   user="", id_oa="")
                        inv_lista[clave] = reg
                if oid and not reg.get("orcid"):
                    reg["orcid"] = oid
                reg["fuentes"] = " + ".join(dict.fromkeys((reg.get("fuentes") or "").split(" + ") + ["ORCID"]))
                # [v1.5.0] los registros de la consulta affiliation-org-name YA declaran la institución
                # en sus afiliaciones ORCID: quedan verificados de origen; los de text: se verifican luego
                reg["via_orcid"] = r.get("via") or ""     # [v1.5.1] se verifica después (empleo actual)
            L(f"ORCID (afiliación «{consulta}»): {n_orcid} investigadores incorporados a la lista", "info")
        elif not p_inst:
            L(f"ORCID (afiliación «{consulta}») sin resultado: {det_or}", "aviso")
    # (4) [v1.5.0] ORCID indicados por el USUARIO (--orcid): se integran en la lista unificada con
    # prioridad máxima y NO se procesan luego como perfiles sueltos (evita duplicar la misma persona)
    for oid in [x.strip() for x in (getattr(cfg, "orcid", []) or []) if x.strip()]:
        if "o:" + oid in inv_lista:
            inv_lista["o:" + oid].update(usuario=True, verificado=True,
                                         verificacion="lista de ORCID del usuario")
            continue
        reg = None
        ncand = _orcid_nombre(oid, log=L)
        if ncand:
            reg = next((v for v in inv_lista.values()
                        if v.get("nombre") and not v.get("orcid") and _coincide_nombre(ncand, v["nombre"])), None)
        if reg is None:
            reg = dict(nombre=ncand or "ORCID " + oid, afiliacion=consulta, intereses=[], fuentes="ORCID",
                       orcid=oid, citas=0, obras=0, estado="lista", user="", id_oa="")
            inv_lista["o:" + oid] = reg
        reg["orcid"] = oid
        reg["usuario"] = True
        reg["verificado"] = True
        reg["verificacion"] = "lista de ORCID del usuario"
        reg["fuentes"] = "ORCID (lista del usuario)"
    if getattr(cfg, "orcid", None):
        L(f"{len(getattr(cfg, 'orcid', []))} ORCID indicados por el usuario integrados en la lista unificada "
          "(no se procesan como perfiles sueltos)", "info")
        if any(v.get("usuario") for v in inv_lista.values()):
            via = (via + " + " if via else "") + "ORCID (lista del usuario)"
    if not inv_lista and not p_inst:
        return None, [], "error", ("la búsqueda no aportó investigadores por ninguna vía "
                                   "(Google Académico bloqueado, OpenAlex y ORCID sin resultados); "
                                   "indique --openalex-institucion I… o pegue el texto del perfil")
    for r in inv_lista.values():
        if not r.get("usuario") and _es_universidad_medica_ajena(r.get("afiliacion") or "", consulta):
            r.update(verificado=False, user_excluido=r.get("user", ""), user="", id_oa="", orcid="",
                     verificacion="su afiliación corresponde a otra universidad de la misma ciudad")
    # perfiles unificados por investigador (la LISTA es completa; los perfiles profundos, hasta tope_inv)
    objetivo = len(inv_lista) if tope_inv <= 0 else min(len(inv_lista), tope_inv)
    # [v1.5.0] sondeo ORCID: para los candidatos SIN obras conocidas (1) se CUENTA sus obras públicas
    # y (2) se VERIFICA que su registro ORCID declara la universidad (employments/educations, variantes
    # ES/EN). Los verificados y los de la lista del usuario / GS / OpenAlex son los únicos que reciben
    # perfil profundo en modo estricto; los demás quedan SOLO LISTADOS (T50) con el motivo — así no
    # entra nadie que no pertenezca a la universidad (p. ej. perfiles que solo citaron la institución
    # una vez en una obra antigua).
    verif = str(getattr(cfg, "verificar_afiliacion", "estricta") or "estricta").lower()
    variantes_org = _variantes_org(consulta)
    tope_sondeo = max(0, int(getattr(cfg, "sondeo_orcid", 250) or 0))
    if tope_sondeo:
        sin_contar = [r for r in inv_lista.values()
                      if not r.get("user") and not r.get("id_oa") and not (r.get("obras") or 0)
                      and r.get("orcid") and not r.get("verificado")]
        sin_contar.sort(key=lambda r: 0 if r.get("via_orcid") == "afiliación" else 1)
        sondeados = sin_contar[:tope_sondeo]
        if sondeados:
            n_ver = 0
            for reg in sondeados:
                reg["obras"] = _orcid_conta_obras(reg.get("orcid") or "")
                time.sleep(0.8)           # cortesía ORCID: quedarse lejos del límite de peticiones
                if verif != "ninguna":
                    orgs = _orcid_orgs_persona(reg.get("orcid") or "", solo_actuales=(verif == "estricta"))
                    afin = any(_org_afin(o, variantes_org) for o in orgs)
                    reg["verificado"] = afin
                    reg["verificacion"] = ("; ".join(orgs[:3]) if afin else
                                           "su ORCID no declara empleo ACTUAL en «" + consulta + "»")
                    n_ver += 1 if afin else 0
                    time.sleep(0.6)
                else:
                    reg["verificado"] = True
            L(f"Sondeo ORCID de {len(sondeados)} candidatos: obras contadas y afiliación verificada en "
              f"{n_ver}; {len(sondeados) - n_ver} NO declaran la universidad en su registro ORCID y quedan "
              "solo listados en T50 (--verificar-afiliacion relajada/ninguna para aceptarlos)", "info")
    # [v1.5.0] filtro de verificación de los perfiles profundos (modo estricto por defecto)
    if verif == "estricta":
        excluidos_ver = [r for r in inv_lista.values()
                         if not (r.get("verificado") or r.get("user") or r.get("id_oa") or r.get("usuario"))]
        for r in excluidos_ver:
            r["estado"] = "sin verificar"
            r["motivo_exclusion"] = r.get("verificacion") or "afiliación no verificada en ORCID"
        if excluidos_ver:
            L(f"{len(excluidos_ver)} investigadores de la lista quedan SIN PERFIL PROFUNDO: su registro no "
              "declara la universidad (employments/educations de ORCID) y no viene de Google Académico/"
              "OpenAlex ni de la lista del usuario; están en T50 con el motivo", "aviso")
    # orden determinista y útil: primero la lista del usuario, luego verificados con más obras y citas
    # conocidas (los top del límite --tope-investigadores son así los más productivos y confirmados)
    lista_final = [inv_lista[k] for k in sorted(
        inv_lista,
        key=lambda k: (0 if inv_lista[k].get("usuario") else 1,
                       0 if inv_lista[k].get("verificado") else 1,
                       -(inv_lista[k].get("obras") or 0), -(inv_lista[k].get("citas") or 0),
                       0 if inv_lista[k].get("user") else 1,
                       str(inv_lista[k].get("nombre") or "").casefold(), k))]
    elegibles = ([r for r in lista_final if r.get("estado") != "sin verificar"] if verif == "estricta"
                 else lista_final)
    perfiles_inv = []
    n_rg_bloqueo = 0
    for i, reg in enumerate(elegibles[:objetivo], 1):
        L(f"Unificando investigador {i}/{min(objetivo, len(elegibles))}: {reg['nombre']}", "info")
        p_inv, meta = _perfil_investigador_unificado(reg["nombre"], reg.get("afiliacion") or consulta,
                                                    reg.get("intereses") or [], user_scholar=reg.get("user") or "",
                                                    id_openalex=reg.get("id_oa") or "",
                                                    orcid_conocido=reg.get("orcid") or "", log=L)
        if p_inv:
            perfiles_inv.append(p_inv)
        for k in ("fuentes", "orcid", "citas", "estado"):
            if meta.get(k) is not None:
                reg[k] = meta.get(k)
        # «obras» conocidas: el máximo entre el sondeo de ORCID y las obras realmente recuperadas
        try:
            reg["obras"] = max(int(reg.get("obras") or 0), int(meta.get("obras") or 0))
        except Exception:  # noqa: BLE001
            reg["obras"] = meta.get("obras") or reg.get("obras") or 0
        reg_estado = "ok" if (meta.get("estado") == "ok" or p_inv) else "lista"
        reg["estado"] = reg_estado
        if p_inv and "[ResearchGate] bloqueado" in p_inv.texto:
            n_rg_bloqueo += 1
    if n_rg_bloqueo:
        L(f"ResearchGate bloqueado (anti-bot) para {n_rg_bloqueo} de {len(perfiles_inv)} perfiles unificados", "aviso")
    if len(lista_final) > objetivo:
        L(f"Lista completa de {len(lista_final)} investigadores en T50; perfiles unificados limitados a "
          f"{objetivo} (--tope-investigadores; 0 = todos)", "aviso")
    # perfil institucional: el de OpenAlex SI APORTA autores u obras; si solo trajo la ficha vacía
    # (bloqueos parciales), se reconstruye con la LISTA unificada (y los conceptos de OpenAlex si los hay)
    usar_oa = bool(p_inst and (getattr(p_inst, "autores_oa", None) or p_inst.obras))
    if p_inst is None or not usar_oa:
        nombres = [r["nombre"] for r in lista_final if r.get("nombre")]
        partes = [f"Institución: {consulta} (lista completa de investigadores vía {via or 'fuentes abiertas'})"]
        if p_inst and p_inst.conceptos:
            partes.append("Conceptos (OpenAlex): " + "; ".join(f"{n} ({s})" for n, s in p_inst.conceptos[:15] if n))
        if nombres:
            partes.append("Autores (" + str(len(nombres)) + "): " + "; ".join(nombres[:100])
                          + (" …" if len(nombres) > 100 else ""))
        # [v1.5.3] sin intereses declarados, las líneas de cada profesor salen de los TÍTULOS de sus obras
        obras_de = {p.nombre_detectado: [str(o[0]).rstrip(" .") for o in (p.obras or [])[:40]] for p in perfiles_inv}
        for r in lista_final[:100]:
            if not r.get("nombre"):
                continue
            temas = (r.get("intereses") or [])[:6] or obras_de.get(r["nombre"], [])
            linea = f"Líneas de {r['nombre']}: " + "; ".join(temas)
            partes.append(linea)
        p_inst = Perfil(fuente="orcid_institucion", etiqueta=consulta,
                        texto="\n".join(partes), tipo="institucion",
                        entidad_hint=_normalizar_clave(consulta), afiliaciones=[consulta],
                        nombre_detectado=consulta, autores_institucion=nombres[:100],
                        conceptos=list(p_inst.conceptos) if p_inst else [],
                        estado="ok" if nombres else "aviso",
                        error="" if nombres else "sin investigadores en la lista")
    p_inst.investigadores = lista_final          # LISTA COMPLETA → T50
    p_inst.unif_via = via or "sin fuentes accesibles"
    estado = "ok" if (lista_final or p_inst.estado == "ok") else "aviso"
    detalle = f"{via}; {len(perfiles_inv)} perfiles unificados de {len(lista_final)} investigadores"
    L(f"Universidad «{consulta}»: {detalle}", "info")
    return p_inst, perfiles_inv, estado, detalle


def _perfil_scopus(au_id, clave, log=None):
    """Autor Scopus por AU-ID con clave Elsevier: afiliación preferente y títulos de sus obras."""
    clave = (clave or "").strip()
    if not clave:
        return None, "error", "sin clave Elsevier (--scopus-key)"
    au_id = (au_id or "").strip().replace("AU", "")
    cab = {"Accept": "application/json", "X-ELS-APIKey": clave}
    partes, obras, nombre, afil = [], [], "", []
    txt, est, err = _http_get(f"https://api.elsevier.com/content/author/author_id/{au_id}", cabeceras=cab, pausa=1.0)
    if est != "ok":
        return None, "error", f"{err or 'sin respuesta'} ({'HTTP ' + err if est == 'bloqueo' else 'author-retrieval'})"
    try:
        d = json.loads(txt)
        pr = (((d.get("author-retrieval-response") or [{}])[0]).get("author-profile") or {})
        nm = pr.get("preferred-name") or {}
        nombre = nm.get("given-name", "") + " " + nm.get("surname", "")
        nombre = _limpiar_espacios(nombre)
        for af in (pr.get("affiliation-current") or {}).get("affiliation", []):
            org = af.get("affiliation-name") or ""
            if org:
                afil.append(org)
        ccitas = ((d.get("author-retrieval-response") or [{}])[0]).get("coredata", {}).get("cited-by-count", "")
        if ccitas:
            partes.append(f"Citas acumuladas (Scopus): {ccitas}")
    except Exception as e:  # noqa: BLE001
        return None, "error", f"JSON de author-retrieval inválido: {e}"
    if nombre:
        partes.append(f"Nombre: {nombre}")
    if afil:
        partes.append("Afiliaciones: " + "; ".join(dict.fromkeys(afil)))
    txt, est, err = _http_get(
        f"https://api.elsevier.com/content/search/scopus?query=AU-ID({au_id})&field=title,coverDate,authkeywords&count=100",
        cabeceras=cab, pausa=1.0)
    if est == "ok" and txt:
        try:
            for e2 in (json.loads(txt).get("search-results", {}).get("entry") or []):
                tit = e2.get("dc:title") or ""
                if tit:
                    obras.append((tit, str(e2.get("prism:coverDate") or "")[:4], "", 0))
        except Exception:  # noqa: BLE001
            pass
    if obras:
        partes.append("Obras (" + str(len(obras)) + "): " + " | ".join(t for t, _, _, _ in obras))
    texto = "\n".join(partes)
    if not texto.strip():
        return None, "error", "sin datos legibles en Scopus"
    p = Perfil(fuente="scopus", etiqueta=nombre or au_id, texto=texto, tipo="autor",
               entidad_hint=_normalizar_clave(nombre or au_id), afiliaciones=afil,
               nombre_detectado=nombre or au_id, obras=obras, estado="ok")
    return p, "ok", f"{len(obras)} obras"


# ------------------------------------------------------------------ parsing de texto pegado / ficheros
_PAT_URL_SOLITA = re.compile(r"^https?://\S+$", re.I)


def _separar_urls_pegadas(texto):
    """[V1-G] Separa del texto pegado las líneas que son SOLO una URL (https?://…) y las devuelve
    para la adquisición; el resto del texto (prosa, bloques) no se toca. Devuelve (texto, [urls])."""
    urls, lineas = [], []
    for ln in str(texto or "").splitlines():
        s = ln.strip()
        if s and _PAT_URL_SOLITA.match(s):
            urls.append(s)
        else:
            lineas.append(ln)
    return "\n".join(lineas).strip(), urls


def parse_bloques_pegado(texto):
    """[V1-E] Divide el texto pegado en bloques de perfil: separadores «----» o cabeceras
    «PERFIL:/PROFILE:/Perfil N:». Devuelve la lista de bloques no vacíos (mínimo uno)."""
    t = _limpiar_espacios(str(texto or ""))
    if not t:
        return []
    if re.search(r"(?m)^\s*[-=_*]{4,}\s*$", t):
        chunks = [c.strip() for c in re.split(r"(?m)^\s*[-=_*]{4,}\s*$", t)]
        chunks = [c for c in chunks if _limpiar_espacios(c)]
        if chunks:
            return chunks
    parts = re.split(r"(?mi)^\s*(?:PERFIL\s*:|PROFILE\s*:|PERFIL\s+[0-9]+\s*:?)\s*", t)
    chunks = [p.strip() for p in parts if _limpiar_espacios(p)]
    return chunks or [t]


def _nombre_de_bloque(bloque, etiqueta_defecto):
    """Nombre declarado dentro del bloque («Nombre:/Nombre: ...», «Institución:», «Institution:»)."""
    m = re.search(r"(?mi)^\s*(nombre|author|autor|institución|institucion|institution|universidad|university)\s*[:\-]\s*(.+)$", bloque)
    if m:
        return _limpiar_espacios(m.group(2))[:80]
    primera = _limpiar_espacios(bloque.split("\n")[0] if "\n" in bloque else bloque)[:60]
    if primera and len(primera.split()) <= 6 and ":" not in primera:
        return primera
    return etiqueta_defecto


_PAT_DECLARA_INST = re.compile(r"(?mi)^\s*(instituci[oó]n|institution|perfil institucional|university profile)\s*[:\-]\s*\S")


def perfiles_desde_pegado(texto, etiqueta_base="Pegado", log=None):
    """Texto pegado → lista de Perfil (uno por bloque detectado).
    El tipo «institucion» SOLO se asigna si el bloque lo DECLARA («Institución: …»), nunca por
    menciones de «universidad» en las afiliaciones (un autor puede estar en una universidad)."""
    bloques = parse_bloques_pegado(texto)
    salida = []
    for i, b in enumerate(bloques, 1):
        nombre = _nombre_de_bloque(b, f"{etiqueta_base} {i}")
        tipo = "institucion" if _PAT_DECLARA_INST.search(b) else "autor"
        orcid = _PAT_ORCID.search(b)
        p = Perfil(fuente="pegado", etiqueta=nombre, texto=b, tipo=tipo,
                   entidad_hint=_normalizar_clave(nombre), nombre_detectado=nombre,
                   orcid=orcid.group(1) if orcid else "", estado="ok")
        salida.append(p)
        if log:
            log(f"Perfil pegado {i} aceptado ({len(b)} caracteres)", "info")
    return salida


def perfiles_desde_ficheros(rutas, log=None):
    """Ficheros .txt/.md → perfiles de texto; .bib/.ris/.csv/.tsv → bibliografía
    estructurada [v1.6.3] (detección por extensión, mismo parser que --bibliografia)."""
    salida = []
    for ruta in rutas:
        if _es_fichero_bibliografia(ruta):
            salida.extend(perfiles_desde_bibliografia([ruta], log=log))
            continue
        try:
            t = Path(ruta).read_text(encoding="utf-8", errors="replace")
        except Exception as e:  # noqa: BLE001
            if log:
                log(f"Fichero {ruta} NO válido: {e}", "error")
            continue
        bloques = parse_bloques_pegado(t)
        for j, b in enumerate(bloques, 1):
            nombre = _nombre_de_bloque(b, f"{Path(ruta).stem}" + (f" {j}" if len(bloques) > 1 else ""))
            tipo = "institucion" if _PAT_DECLARA_INST.search(b) else "autor"
            orcid = _PAT_ORCID.search(b)
            salida.append(Perfil(fuente="fichero", etiqueta=nombre, texto=b, tipo=tipo,
                                 entidad_hint=_normalizar_clave(nombre), nombre_detectado=nombre,
                                 orcid=orcid.group(1) if orcid else "", estado="ok"))
        if log:
            log(f"Fichero {ruta} leído ({len(bloques)} bloque(s))", "info")
    return salida


# ------------------------------------------------------------------ bibliografía exportada [v1.6.3]
# BibTeX / RIS / CSV (p. ej. exportados de Google Académico o de un gestor bibliográfico)
# como fuente ESTRUCTURADA: obras (título, año, revista, citas) + detalle (autores,
# resumen, palabras clave, DOI). Parsers puros, sin dependencias nuevas, sin eval.
_EXT_BIBLIO = (".bib", ".ris", ".csv", ".tsv")
_MAX_BIBLIO_BYTES = 20 * 1024 * 1024     # límite declarado por fichero bibliográfico
_MAX_BIBLIO_OBRAS = 20000                # límite declarado de registros por fichero


def _es_fichero_bibliografia(ruta):
    return Path(str(ruta)).suffix.lower() in _EXT_BIBLIO


def _leer_texto_biblio(ruta):
    """Bytes → texto: utf-8-sig primero, latin-1 de respaldo. ValueError si excede el límite."""
    datos = Path(ruta).read_bytes()
    if len(datos) > _MAX_BIBLIO_BYTES:
        raise ValueError(f"fichero demasiado grande ({len(datos)} bytes; máximo {_MAX_BIBLIO_BYTES})")
    try:
        return datos.decode("utf-8-sig")
    except UnicodeDecodeError:
        return datos.decode("latin-1", errors="replace")


def _detectar_formato_biblio(ruta, texto):
    """Formato por extensión y contenido: 'bibtex' | 'ris' | 'csv' | '' (no reconocido)."""
    ext = Path(str(ruta)).suffix.lower()
    t = str(texto or "").lstrip("\ufeff \t\r\n")
    if re.search(r"(?m)^\s*@[A-Za-z]+\s*[\{(]", t):
        return "bibtex"
    if re.search(r"(?m)^TY\s{1,2}-\s", t):
        return "ris"
    if ext == ".bib":
        return "bibtex"
    if ext == ".ris":
        return "ris"
    if ext in (".csv", ".tsv"):
        return "csv"
    # contenido CSV sin extensión clara: primera línea con delimitador y cabecera conocida
    primera = t.splitlines()[0] if t.splitlines() else ""
    if any(d in primera for d in (",", ";", "\t")) and _cabecera_csv(primera):
        return "csv"
    return ""


def _limpiar_latex(valor):
    """Acentos LaTeX básicos y llaves de protección → texto plano. Pura."""
    v = str(valor or "")
    acentos = {"'": "́", "`": "̀", '"': "̈", "^": "̂", "~": "̃", "c": "̧"}
    def _ac(m):
        return unicodedata.normalize("NFC", m.group(2) + acentos.get(m.group(1), ""))
    v = re.sub(r"\\(['`\"^~c])\{?([A-Za-z])\}?", _ac, v)
    v = v.replace(r"\&", "&").replace(r"\%", "%").replace(r"\_", "_").replace(r"\#", "#")
    v = re.sub(r"\\[A-Za-z]+", " ", v)          # comandos restantes fuera
    v = v.replace("{", "").replace("}", "").replace("~", " ")
    return _limpiar_espacios(v)


def _bibtex_valor(texto, i):
    """Valor BibTeX en la posición i: {llaves anidadas} | "comillas" | número/macro.
    Devuelve (valor, posición tras el valor)."""
    n = len(texto)
    while i < n and texto[i] in " \t\r\n":
        i += 1
    if i >= n:
        return "", i
    if texto[i] == "{":
        prof, j = 0, i
        while j < n:
            if texto[j] == "{":
                prof += 1
            elif texto[j] == "}":
                prof -= 1
                if prof == 0:
                    return texto[i + 1:j], j + 1
            j += 1
        return texto[i + 1:], n
    if texto[i] == '"':
        j, prof = i + 1, 0
        while j < n:
            if texto[j] == "{":
                prof += 1
            elif texto[j] == "}":
                prof = max(0, prof - 1)
            elif texto[j] == '"' and prof == 0:
                return texto[i + 1:j], j + 1
            j += 1
        return texto[i + 1:], n
    m = re.match(r"[^,}\s]+", texto[i:])
    return (m.group(0), i + m.end()) if m else ("", i + 1)


def _parse_bibtex(texto):
    """BibTeX → (registros [dict], omitidos). @string/@preamble/@comment se omiten con motivo."""
    registros, omitidos = [], 0
    for m in re.finditer(r"@([A-Za-z]+)\s*[\{(]", texto or ""):
        tipo = m.group(1).lower()
        if tipo in ("string", "preamble", "comment"):
            omitidos += 1
            continue
        i = m.end()
        # clave de cita hasta la primera coma
        coma = texto.find(",", i)
        if coma < 0:
            omitidos += 1
            continue
        i = coma + 1
        campos = {}
        while i < len(texto):
            while i < len(texto) and texto[i] in " \t\r\n,":
                i += 1
            if i >= len(texto) or texto[i] in "})":
                break
            mm = re.match(r"([A-Za-z][A-Za-z0-9_-]*)\s*=", texto[i:])
            if not mm:
                break
            campo = mm.group(1).lower()
            i += mm.end()
            valor, i = _bibtex_valor(texto, i)
            # concatenación con # : se unen las partes
            while True:
                j = i
                while j < len(texto) and texto[j] in " \t\r\n":
                    j += 1
                if j < len(texto) and texto[j] == "#":
                    extra, i = _bibtex_valor(texto, j + 1)
                    valor += extra
                else:
                    break
            campos[campo] = _limpiar_latex(valor)
        if campos.get("title"):
            campos["_tipo"] = tipo
            registros.append(campos)
        else:
            omitidos += 1
    return registros, omitidos


def _parse_ris(texto):
    """RIS → (registros [dict etiqueta→[valores]], omitidos)."""
    registros, omitidos, actual = [], 0, None
    for linea in str(texto or "").splitlines():
        m = re.match(r"^([A-Z][A-Z0-9])\s{1,2}-\s?(.*)$", linea.rstrip())
        if not m:
            continue
        tag, valor = m.group(1), m.group(2).strip()
        if tag == "TY":
            if actual is not None:
                omitidos += 1
            actual = {"TY": [valor]}
        elif tag == "ER":
            if actual is not None:
                if actual.get("TI") or actual.get("T1"):
                    registros.append(actual)
                else:
                    omitidos += 1
                actual = None
        elif actual is not None:
            actual.setdefault(tag, []).append(valor)
    if actual is not None:      # último registro sin ER: se acepta si trae título
        if actual.get("TI") or actual.get("T1"):
            registros.append(actual)
        else:
            omitidos += 1
    return registros, omitidos


_ALIAS_CSV = {
    "titulo": ("titulo", "título", "title", "ti", "nombre", "document title"),
    "autores": ("autores", "autor", "authors", "author", "au", "autoria", "autoría"),
    "anio": ("ano", "año", "anio", "year", "py", "fecha", "date", "publication year", "ano de publicacion"),
    "revista": ("revista", "journal", "source", "fuente", "jo", "publication", "source title",
                "titulo de la fuente", "booktitle", "conferencia"),
    "resumen": ("resumen", "abstract", "ab", "descripcion", "description"),
    "keywords": ("palabras clave", "keywords", "kw", "palabras claves", "author keywords", "descriptores"),
    "doi": ("doi", "do"),
    "url": ("url", "ur", "link", "enlace"),
    "citas": ("citas", "citaciones", "citations", "cited by", "citedby", "times cited",
              "veces citado", "numero de citas", "n citas"),
}


def _cabecera_csv(linea):
    """¿La línea parece cabecera bibliográfica? Devuelve {campo: índice} o {}."""
    for delim in (";", "\t", ","):
        if delim not in linea:
            continue
        partes = [c.strip().strip('"').lower() for c in linea.split(delim)]
        mapa = {}
        for campo, alias in _ALIAS_CSV.items():
            for i, c in enumerate(partes):
                if _normalizar_clave(c) in {_normalizar_clave(a) for a in alias}:
                    mapa[campo] = i
                    break
        if "titulo" in mapa:
            return mapa
    return {}


def _parse_csv_biblio(texto):
    """CSV/TSV bibliográfico → (registros [dict campo→valor], omitidos, delimitador)."""
    lineas = [ln for ln in str(texto or "").splitlines() if ln.strip()]
    if not lineas:
        return [], 0, ""
    delim = max((";", "\t", ","), key=lambda d: lineas[0].count(d))
    if lineas[0].count(delim) == 0:
        return [], len(lineas), ""
    lector = csv.reader(io.StringIO("\n".join(lineas)), delimiter=delim)
    filas = list(lector)
    cab = [c.strip().lower() for c in filas[0]]
    mapa = {}
    for campo, alias in _ALIAS_CSV.items():
        claves = {_normalizar_clave(a) for a in alias}
        for i, c in enumerate(cab):
            if _normalizar_clave(c) in claves:
                mapa[campo] = i
                break
    if "titulo" not in mapa:
        return [], max(0, len(filas) - 1), delim
    registros, omitidos = [], 0
    for fila in filas[1:]:
        reg = {campo: (fila[i].strip() if i < len(fila) else "") for campo, i in mapa.items()}
        if reg.get("titulo"):
            registros.append(reg)
        elif any(c.strip() for c in fila):
            omitidos += 1
    return registros, omitidos, delim


def _anio_de(valor):
    m = re.search(r"\b(1[5-9]\d\d|20\d\d)\b", str(valor or ""))
    return m.group(1) if m else ""


def _citas_de(valor):
    m = re.search(r"\d+", str(valor or "").replace(".", "").replace(",", ""))
    return int(m.group(0)) if m else 0


def _autores_de(valor):
    """Autores de un campo bibliográfico → lista de nombres (Apellido, Nombre → Nombre Apellido)."""
    partes = re.split(r"\s+and\s+|;|\|", str(valor or ""))
    salida = []
    for parte in partes:
        nombre = _limpiar_espacios(parte.strip(" ,"))
        if not nombre:
            continue
        if "," in nombre:
            ap, _, resto = nombre.partition(",")
            if resto.strip() and len(ap.split()) <= 3:
                nombre = _limpiar_espacios(f"{resto.strip()} {ap.strip()}")
        salida.append(nombre)
    return salida


def _registro_a_obra(reg, formato):
    """Registro BibTeX/RIS/CSV → dict de obra normalizado (o None sin título)."""
    if formato == "bibtex":
        titulo = reg.get("title", "")
        autores = _autores_de(reg.get("author", ""))
        anio = _anio_de(reg.get("year") or reg.get("date"))
        revista = reg.get("journal") or reg.get("booktitle") or reg.get("publisher") or ""
        resumen = reg.get("abstract", "")
        kw = reg.get("keywords") or reg.get("keyword") or ""
        doi = reg.get("doi", "")
        url = reg.get("url", "")
        citas = _citas_de(reg.get("citations") or reg.get("citedby") or reg.get("timescited"))
    elif formato == "ris":
        def uno(*tags):
            for t in tags:
                if reg.get(t):
                    return reg[t][0]
            return ""
        titulo = uno("TI", "T1")
        autores = []
        for t in ("AU", "A1"):
            for v in reg.get(t, []):
                autores.extend(_autores_de(v))
        anio = _anio_de(uno("PY", "Y1", "DA"))
        revista = uno("JO", "JF", "T2", "PB")
        resumen = uno("AB", "N2")
        kw = "; ".join(reg.get("KW", []))
        doi = uno("DO")
        url = uno("UR")
        citas = _citas_de(uno("TC", "Z9"))
    else:  # csv
        titulo = reg.get("titulo", "")
        autores = _autores_de(reg.get("autores", ""))
        anio = _anio_de(reg.get("anio"))
        revista = reg.get("revista", "")
        resumen = reg.get("resumen", "")
        kw = reg.get("keywords", "")
        doi = reg.get("doi", "")
        url = reg.get("url", "")
        citas = _citas_de(reg.get("citas"))
    titulo = _limpiar_espacios(str(titulo or ""))
    if not titulo:
        return None
    return dict(titulo=titulo, autores=autores, anio=anio, revista=_limpiar_espacios(str(revista or "")),
                resumen=_limpiar_espacios(str(resumen or "")),
                keywords=_limpiar_espacios(str(kw or "")), doi=_limpiar_espacios(str(doi or "")),
                url=_limpiar_espacios(str(url or "")), citas=citas)


def perfiles_desde_bibliografia(rutas, log=None):
    """[v1.6.3] Ficheros BibTeX/RIS/CSV → un Perfil autor por fichero, con obras
    estructuradas. Etiqueta: autor más frecuente del fichero o, si no hay autores,
    el nombre del fichero (declarado en el registro). Nunca lanza por un fichero."""
    salida = []
    def L(msg, nivel="info"):
        if log:
            log(msg, nivel)
    for ruta in rutas or []:
        nombre_f = Path(str(ruta)).name
        try:
            texto = _leer_texto_biblio(ruta)
        except Exception as e:  # noqa: BLE001
            L(f"Bibliografía {nombre_f} NO válida: {e}", "error")
            continue
        if not texto.strip():
            L(f"Bibliografía {nombre_f} NO válida: fichero vacío", "error")
            continue
        formato = _detectar_formato_biblio(ruta, texto)
        if not formato:
            L(f"Bibliografía {nombre_f} NO válida: formato no reconocido (se admite BibTeX, RIS o CSV)", "error")
            continue
        if formato == "bibtex":
            registros, omitidos = _parse_bibtex(texto)
        elif formato == "ris":
            registros, omitidos = _parse_ris(texto)
        else:
            registros, omitidos, _delim = _parse_csv_biblio(texto)
        obras_det = []
        for reg in registros[:_MAX_BIBLIO_OBRAS]:
            obra = _registro_a_obra(reg, formato)
            if obra:
                obras_det.append(obra)
            else:
                omitidos += 1
        if len(registros) > _MAX_BIBLIO_OBRAS:
            omitidos += len(registros) - _MAX_BIBLIO_OBRAS
            L(f"Bibliografía {nombre_f} ({formato}): límite de {_MAX_BIBLIO_OBRAS} registros aplicado", "aviso")
        if not obras_det:
            L(f"Bibliografía {nombre_f} NO válida: 0 obras legibles ({omitidos} registros omitidos)", "error")
            continue
        frec = Counter(a for o in obras_det for a in o["autores"])
        if frec:
            etiqueta = sorted(frec.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
            origen_etiqueta = "autor más frecuente del fichero"
        else:
            etiqueta = Path(str(ruta)).stem.replace("_", " ").replace("-", " ").strip() or nombre_f
            origen_etiqueta = "nombre del fichero (sin autores en los registros)"
        obras = [(o["titulo"], o["anio"], o["revista"], o["citas"]) for o in obras_det]
        kws = sorted({k.strip() for o in obras_det for k in re.split(r"[;,]", o["keywords"]) if k.strip()})
        coautores = sorted({a for o in obras_det for a in o["autores"]
                            if _normalizar_clave(a) != _normalizar_clave(etiqueta)})
        partes = [f"Nombre: {etiqueta}",
                  f"Fuente bibliográfica: {nombre_f} ({formato}, {len(obras_det)} obras)"]
        if kws:
            partes.append("Palabras clave: " + "; ".join(kws))
        if coautores:
            partes.append("Coautores: " + "; ".join(coautores))
        partes.append(f"Obras ({len(obras_det)}): " + " | ".join(o["titulo"] for o in obras_det))
        resumenes = [o["resumen"] for o in obras_det if o["resumen"]]
        if resumenes:
            partes.append("Resúmenes: " + " ".join(resumenes))
        texto_perfil = "\n".join(partes)
        p = Perfil(fuente="bibliografia", etiqueta=etiqueta, texto=texto_perfil, tipo="autor",
                   entidad_hint=_normalizar_clave(etiqueta), nombre_detectado=etiqueta,
                   obras=obras, obras_detalle=obras_det, estado="ok")
        salida.append(p)
        con_citas = sum(1 for o in obras_det if o["citas"])
        L(f"Bibliografía {nombre_f} ({formato}): {len(obras_det)} obras leídas, "
          f"{omitidos} registros omitidos (etiqueta «{etiqueta}»: {origen_etiqueta}; "
          f"{con_citas} obras con citas en el fichero)", "info")
    return salida


# ------------------------------------------------------------------ adquisición en vivo [V1-E]
def adquirir_perfiles(cfg, log=None):
    """Ejecuta TODAS las fuentes activas de la configuración y devuelve la lista de Perfil.
    Cada fuente fallida deja un aviso legible; NUNCA detiene la corrida."""
    salida = []

    def L(msg, nivel="info"):
        if log:
            log(msg, nivel)

    # 1) texto pegado directo; las líneas que son SOLO URLs van a la adquisición [V1-G]
    urls_pegadas = []
    if (cfg.pegado_texto or "").strip():
        pegado, urls_pegadas = _separar_urls_pegadas(cfg.pegado_texto)
        if pegado:
            salida.extend(perfiles_desde_pegado(pegado, log=log))
        for u in urls_pegadas:
            L(f"URL pegada detectada y enviada a adquisición: {u}", "info")
    # 2) ficheros
    if cfg.ficheros:
        salida.extend(perfiles_desde_ficheros(cfg.ficheros, log=log))
    # 2b) [v1.6.3] bibliografía exportada BibTeX/RIS/CSV
    if getattr(cfg, "bibliografia", None):
        salida.extend(perfiles_desde_bibliografia(cfg.bibliografia, log=log))
    # 2c) [v1.6.3] HTML de Scholar sin URL institucional: avisar, no ignorar en silencio
    if getattr(cfg, "scholar_html", None):
        _urls_cfg = _partir_urls(list(cfg.urls or []) + list(urls_pegadas))
        if not any(_es_url_scholar_busqueda(u) for u in _urls_cfg):
            L("HTML de Google Académico sin URL institucional asociada: las páginas guardadas "
              "son de la búsqueda de autores de una universidad y necesitan también la URL de "
              "esa búsqueda (citations?view_op=search_authors&mauthors=…) para saber de qué "
              "universidad son; añádala en URLs y vuelva a ejecutar. Sin ella no se usan.", "aviso")
    # 3) ORCID — si la corrida es UNIVERSITARIA (URL de búsqueda institucional) los ORCID indicados
    # se INTEGRAN en la lista unificada dentro de unificar_institucion y NO se procesan como perfiles
    # sueltos (evita duplicar a la misma persona como dos entidades)
    cfg = normalizar_entradas(cfg)
    hay_busqueda_inst = any(_es_url_scholar_busqueda(u) for u in _partir_urls(cfg.urls))
    if hay_busqueda_inst and not getattr(cfg, "sin_unificar", False) and (cfg.orcid or []):
        L(f"{len(cfg.orcid)} ORCID indicados se integran en la lista universitaria unificada "
          "(no se adquieren como perfiles independientes)", "info")
    else:
        for oid in [x.strip() for x in (cfg.orcid or []) if x.strip()]:
            p, est, err = _orcid_client(oid, log=L)
            if est == "ok" and p:
                salida.append(p)
                L(f"ORCID {oid} adquirido: {p.etiqueta} ({len(p.texto)} caracteres)", "info")
            else:
                L(f"ORCID {oid} no disponible: {err}", "error")
    # 4) OpenAlex autores
    for aid in [x.strip() for x in (cfg.openalex_autor or []) if x.strip()]:
        p, est, err = _oa_autor(aid, log=L)
        if est == "ok" and p:
            salida.append(p)
            L(f"OpenAlex autor {aid} adquirido: {p.etiqueta} ({len(p.obras)} obras)", "info")
        else:
            L(f"OpenAlex autor {aid} no disponible: {err}", "error")
    # 5) OpenAlex instituciones
    for iid in [x.strip() for x in (cfg.openalex_institucion or []) if x.strip()]:
        p, est, err = _oa_institucion(iid, log=L)
        if est == "ok" and p:
            salida.append(p)
            L(f"OpenAlex institución {iid} adquirida: {p.etiqueta} ({err})", "info")
        else:
            L(f"OpenAlex institución {iid} no disponible: {err}", "error")
    # 6) URLs: Google Académico, ORCID, ResearchGate y webs arbitrarias (dispatcher) [V1-G]
    todas_urls = _partir_urls(list(cfg.urls or []) + list(urls_pegadas))
    n_perf = sum(1 for u in todas_urls if _es_url_scholar(u))
    pista = getattr(cfg, "nombre_hint", "") or ""
    if pista and n_perf > 1 and len(pista.split(";")) != n_perf:
        L(f"La pista de nombre no se usa: hay {n_perf} perfiles; escriba un nombre por perfil, "
          "en el mismo orden y separados por «;»", "aviso")
    for u in todas_urls:
        try:
            uid_s = _es_url_scholar(u)
            if uid_s:
                p, est, err = _perfil_scholar(u, _pista_para(u, todas_urls, pista), log=L)
                if est in ("ok", "aviso") and p:
                    salida.append(p)
                    if p.orcid and HAVE_REQ:
                        p_o, est_o, err_o = _orcid_client(p.orcid, log=L)
                        if est_o == "ok" and p_o:
                            salida.append(p_o)
                            L(f"ORCID de Wikidata consultado: {p.orcid} ({p_o.etiqueta})", "info")
                elif est == "bloqueo":
                    L(f"URL {u} bloqueada: {err}", "error")
                else:
                    L(f"URL {u} no disponible: {err}", "error")
                continue
            consulta_s = _es_url_scholar_busqueda(u)   # [v1.3.1] búsqueda de autores institucional
            if consulta_s:
                # [v1.4.0] flujo UNIVERSIDADES: todas las páginas + unificación GS/RG/ORCID por investigador
                p_inst, p_inv, est, err = unificar_institucion(u, cfg, log=L)
                if est in ("ok", "aviso") and p_inst:
                    salida.append(p_inst)
                    salida.extend(p_inv)
                elif est == "bloqueo":
                    L(f"URL {u} bloqueada: {err}", "error")
                else:
                    L(f"URL {u} no disponible: {err}", "error")
                continue
            oid_m = _PAT_ORCID.search(u)
            if "orcid.org" in u.lower() and oid_m:
                p, est, err = _orcid_client(oid_m.group(1), log=L)
                if est == "ok" and p:
                    salida.append(p)
                    L(f"ORCID {oid_m.group(1)} adquirido desde URL ({len(p.texto)} caracteres)", "info")
                else:
                    L(f"URL de ORCID {u} no disponible: {err}", "error")
                continue
            if "researchgate" in u.lower():
                p, est, err = _perfil_url(u, fuente="researchgate", log=L)
                if est == "ok" and p:
                    salida.append(p)
                    L(f"ResearchGate {u} descargado ({len(p.texto)} caracteres)", "info")
                elif est == "bloqueo":
                    L(f"ResearchGate {u} bloqueado (anti-bot {err}): pegue el texto manualmente", "aviso")
                else:
                    L(f"ResearchGate {u} no disponible: {err}", "error")
                continue
            p, est, err = _perfil_url(u, fuente="url", log=L)
            if est == "ok" and p:
                salida.append(p)
                L(f"URL {u} descargada ({len(p.texto)} caracteres)", "info")
            else:
                L(f"URL {u} NO descargada: {err}", "error")
        except Exception as e:  # noqa: BLE001 — una URL fallida no aborta la adquisición
            L(f"URL {u}: error interno ({type(e).__name__}: {e})", "error")
    # 7) ResearchGate (intento; anti-bot esperado)
    for u in [x.strip() for x in (cfg.researchgate or []) if x.strip()]:
        if "researchgate" not in u.lower():
            u = "https://www.researchgate.net/profile/" + u.lstrip("/")
        p, est, err = _perfil_url(u, fuente="researchgate", log=L)
        if est == "ok" and p:
            salida.append(p)
            L(f"ResearchGate {u} descargado ({len(p.texto)} caracteres)", "info")
        elif est == "bloqueo":
            L(f"ResearchGate {u} bloqueado (anti-bot {err}): pegue el texto manualmente", "aviso")
        else:
            L(f"ResearchGate {u} no disponible: {err}", "error")
    # 8) Scopus con clave
    if cfg.scopus_autor:
        if not (cfg.scopus_key or "").strip():
            L(f"Clave Elsevier ausente: perfiles de Scopus omitidos ({', '.join(cfg.scopus_autor)})", "aviso")
        else:
            for aid in [x.strip() for x in cfg.scopus_autor if x.strip()]:
                p, est, err = _perfil_scopus(aid, cfg.scopus_key, log=L)
                if est == "ok" and p:
                    salida.append(p)
                    L(f"Scopus autor {aid} adquirido: {p.etiqueta} ({err})", "info")
                else:
                    L(f"Scopus autor {aid} no disponible: {err}", "error")
    # [v1.5.3] quien ya está en la lista de la universidad no se cuenta otra vez por su URL personal
    unificados = {_normalizar_clave(p.nombre_detectado) for p in salida if p.fuente == "institucional_unificada"}
    repetidos = [p for p in salida if p.fuente == "google_scholar"
                 and _normalizar_clave(p.nombre_detectado) in unificados]
    for p in repetidos:
        salida.remove(p)
        L(f"{p.nombre_detectado} ya figura en la universidad: su URL personal no se cuenta dos veces", "info")
    # 8b) [v1.6.4] BÚSQUEDA SOLO POR NOMBRE COMPLETO: basta el nombre; el script captura los
    # artículos en OpenAlex/ORCID/Semantic Scholar/Crossref/Europe PMC/Google Académico (directo)
    for nombre in [x.strip() for x in (getattr(cfg, "nombres", None) or []) if str(x).strip()]:
        try:
            p = buscar_autor_por_nombre(nombre, preguntar=getattr(cfg, "preguntar_candidato", None), log=L)
            salida.append(p)
            L(f"Búsqueda por nombre «{nombre}»: {len(p.obras)} obras deduplicadas "
              f"({p.busqueda.get('por_fuente', {})})", "info" if p.obras else "aviso")
        except Exception as e:  # noqa: BLE001
            L(f"Búsqueda por nombre «{nombre}»: error interno ({type(e).__name__}: {e})", "error")
    # 8c) [v1.6.4] ENRIQUECIMIENTO AUTOMÁTICO: perfil pegado/fichero con nombre y sin obras
    # fechadas se busca por nombre (defecto; --sin-buscar-autores / casilla GUI lo desactiva)
    if getattr(cfg, "buscar_autores", True):
        for p in list(salida):
            if p.fuente in ("pegado", "fichero", "bibliografia", "url", "researchgate") \
                    and p.tipo == "autor":
                try:
                    _enriquecer_perfil_por_nombre(
                        p, cfg, log=L, preguntar=getattr(cfg, "preguntar_candidato", None))
                except Exception as e:  # noqa: BLE001
                    L(f"Enriquecimiento de «{p.etiqueta}»: error interno ({type(e).__name__}: {e})", "aviso")
    else:
        L("Búsqueda/enriquecimiento por nombre DESACTIVADO por el usuario (--sin-buscar-autores): "
          "los perfiles pegados se analizan tal cual", "aviso")
    # 8d) [v1.6.4] foto aportada por el usuario: se adjunta al perfil autor correspondiente
    fotos = [str(f) for f in (getattr(cfg, "fotos", None) or []) if str(f).strip()]
    if fotos:
        autores = [p for p in salida if p.tipo == "autor"]
        for i, ruta_foto in enumerate(fotos):
            destino = autores[i] if i < len(autores) else (autores[0] if autores else None)
            if destino is not None:
                destino.foto_ruta = ruta_foto
                destino.foto_fuente = "foto aportada por el usuario"
                L(f"Foto aportada por el usuario adjunta a «{destino.etiqueta}»: {ruta_foto}", "info")
    # 9) LinkedIn: descartado por diseño (condiciones de uso)
    if getattr(cfg, "linkedin", None):
        for _ in [x.strip() for x in cfg.linkedin if x.strip()]:
            L("LinkedIn NO se consulta: sus condiciones de uso no permiten el raspado automatizado.", "aviso")
            L("LinkedIn solicitado; se descarta por sus condiciones de uso. Pegue el texto del perfil.", "info")
            break
    L(f"{len(salida)} perfiles cargados desde fuentes externas" if salida
      else "No se adquirió ningún perfil de las fuentes indicadas: revise los avisos anteriores "
           "(Google Académico y ResearchGate bloquean robots: use la pista de nombre --nombre-hint, "
           "reejecute desde su red doméstica o pegue el texto del perfil)", "info" if salida else "error")
    return salida


# ------------------------------------------------------------------ desambiguación / entidades [V1-M]
def _jaccard(a, b):
    A, B = set(a.split()), set(b.split())
    if not A or not B:
        return 0.0
    return len(A & B) / len(A | B)


def agrupar_entidades(perfiles, modo, log=None):
    """[V1-M] Agrupa perfiles en entidades según el modo:
    · «unico»: TODOS los perfiles forman UNA entidad (autor único).
    · «varios»: ORCID exacto como ancla; sin ORCID, nombre normalizado + afiliación (Jaccard >= 0.6);
      perfiles sin nombre quedan como entidades independientes.
    · «instituciones»: agrupa por nombre normalizado de institución (o por ID de OpenAlex).
    · «auto»: el tipo de cada perfil decide (autor → «varios», institución → por nombre).
    Devuelve (lista de entidades, tabla de asignación perfil→entidad)."""
    def L(msg, nivel="info"):
        if log:
            log(msg, nivel)
    entidades = []   # cada una: dict(nombre, tipo, perfiles=[uid], confianza)
    asignacion = {}
    def _nueva(nombre, tipo, p, confianza):
        e = dict(nombre=nombre or f"{_ETIQUETA_FUENTE.get(p.fuente, p.fuente)} {p.uid}",
                 tipo=tipo, perfiles=[p.uid], confianza=confianza,
                 orcid=p.orcid or "")
        entidades.append(e)
        return e
    if modo == "unico":
        nombres = sorted({p.nombre_detectado for p in perfiles if p.nombre_detectado})
        e = dict(nombre=nombres[0] if len(nombres) == 1 else "Entidad única",
                 tipo="autor", perfiles=[p.uid for p in perfiles], confianza=1.0,
                 orcid=next((p.orcid for p in perfiles if p.orcid), ""))
        entidades.append(e)
        if len(nombres) > 1:
            L(f"Aviso: los perfiles muestran nombres distintos ({'; '.join(nombres[:3])}); se fusionan por el modo «Un autor»", "aviso")
        for p in perfiles:
            asignacion[p.uid] = 0
        return entidades, asignacion
    grupos_orcid = {}
    sin_orcid = []
    for p in perfiles:
        if modo == "instituciones" or p.tipo == "institucion":
            sin_orcid.append(p)
            continue
        if p.orcid:
            grupos_orcid.setdefault(p.orcid, []).append(p)
        else:
            sin_orcid.append(p)
    if grupos_orcid:
        L(f"Desambiguación: ORCID como ancla ({len(grupos_orcid)} grupos)", "info")
    # grupos por ORCID
    for oid, ps in sorted(grupos_orcid.items()):
        nombre = next((p.nombre_detectado for p in ps if p.nombre_detectado), ps[0].etiqueta)
        e = _nueva(nombre, "autor", ps[0], 1.0)
        e["orcid"] = oid
        for p in ps:
            asignacion[p.uid] = entidades.index(e)
    # sin ORCID: nombre normalizado + afiliación
    for p in sin_orcid:
        # [v1.4.0] los perfiles unificados de investigadores (universidad) siguen siendo AUTORES
        # aunque el modo sea «instituciones»: la institución ya tiene su propia entidad con el
        # perfil institucional. Los demás perfiles conservan la regla original.
        if p.tipo == "institucion":
            tipo = "institucion"
        elif modo == "instituciones" and p.fuente not in ("institucional_unificada",):
            tipo = "institucion"
        else:
            tipo = "autor"
        objetivo = p.entidad_hint or _normalizar_clave(p.etiqueta)
        idx = -1
        mejor = 0.0
        for i, e in enumerate(entidades):
            if e["tipo"] != tipo:
                continue
            j = _jaccard(objetivo, _normalizar_clave(e["nombre"]))
            if j > mejor:
                mejor, idx = j, i
        if tipo == "institucion" and mejor >= 0.6:
            entidades[idx]["perfiles"].append(p.uid)
            entidades[idx]["confianza"] = max(entidades[idx]["confianza"], mejor)
            asignacion[p.uid] = idx
        elif tipo == "autor" and mejor >= _UMBRAL_JACCARD and objetivo:
            entidades[idx]["perfiles"].append(p.uid)
            entidades[idx]["confianza"] = max(entidades[idx]["confianza"], mejor)
            asignacion[p.uid] = idx
        elif not objetivo:
            e = _nueva(_ETIQUETA_FUENTE.get(p.fuente, p.fuente) + " " + p.uid, tipo, p, 0.5)
            asignacion[p.uid] = entidades.index(e)
            L("Disambiguación insuficiente: perfiles sin nombre se dejan como entidades independientes", "aviso")
        else:
            e = _nueva(p.nombre_detectado or p.etiqueta, tipo, p, 0.8 if objetivo else 0.5)
            asignacion[p.uid] = entidades.index(e)
    if log and not entidades:
        L("No se indicó ningún perfil de entrada.", "error")
    return entidades, asignacion


def tipo_autor_modo(valor):
    """Valida el modo de autor: unico|varios|instituciones|auto (alias en inglés incluidos)."""
    v = _normalizar_clave(valor or "auto").replace(" ", "")
    alias = {"unico": "unico", "single": "unico", "unautor": "unico", "oneauthor": "unico",
             "varios": "varios", "multiple": "varios", "variosautores": "varios", "authors": "varios",
             "instituciones": "instituciones", "institutions": "instituciones", "inst": "instituciones",
             "auto": "auto", "automatic": "auto", "aut": "auto"}
    return alias.get(v, "auto")




# ================================================================== [V1-A] MOTOR DE ANÁLISIS
_PAT_TOKEN = re.compile(r"[\w][\w\-']*", re.U)
_VOCAL = "aeiouáéíóúü"


_EXCEPCIONES_ES = {"meses": "mes", "países": "país", "ingles": "inglés", "análisis": "análisis",
                  "tesis": "tesis", "crisis": "crisis"}


def _lema_simple(palabra):
    """Lematización ligera: plurales EN/ES y sufijos frecuentes. NO es un lematizador completo:
    busca agrupar variantes evidentes (conocimientos→conocimiento, models→model).
    ES «-les»: quita la s si la anterior es consonante (variables→variable, árboles→árbol) y
    dos letras si es vocal (neuronales→neuronal, minerales→mineral); «-tes/-ses/-ges/-ches»
    quitan la s (puentes→puente, bases→base, viajes→viaje); resto «-es» quita dos (redes→red)."""
    p = palabra.lower()
    if len(p) <= 4:
        return p
    if p in _EXCEPCIONES_ES:
        return _EXCEPCIONES_ES[p]
    reglas_en = (("ies", "y"), ("sses", "ss"), ("shes", "sh"), ("ches", "ch"), ("xes", "x"),
                 ("ses", "s"), ("zes", "z"), ("s", ""))
    if p.endswith("ing") and len(p) > 6:
        return p[:-3]
    if p.endswith("ed") and len(p) > 5 and p[-3] in _VOCAL:
        return p[:-2]
    # ES: sufijos largos (universidades→universidad, computación→computación)
    reglas_es_largas = (("ciones", "ción"), ("siones", "sión"), ("idades", "idad"), ("ismos", "ismo"),
                        ("istas", "ista"), ("anzas", "anza"))
    for sufijo, reemplazo in reglas_es_largas:
        if p.endswith(sufijo) and len(p) - len(sufijo) >= 5:
            return p[:-len(sufijo)] + reemplazo
    # ES: «es» final
    if p.endswith("es") and len(p) >= 5:
        terc = p[-3]
        if terc == "l":
            if len(p) >= 7 and p[-4] not in _VOCAL:
                return p[:-1]      # variables→variable, árboles→árbol
            return p[:-2]          # neuronales→neuronal, minerales→mineral
        if terc == "s" and len(p) >= 7 and p[-4] == "s":
            return p[:-3] + "s"    # processes→process
        if terc in "tsghcvj":
            return p[:-1]          # puentes→puente, bases→base, viajes→viaje, coches→coche, claves→clave
        if terc not in _VOCAL:
            return p[:-2]          # redes→red, mujeres→mujer, exámenes→examen
    for sufijo, reemplazo in reglas_en:
        if p.endswith(sufijo) and len(p) - len(sufijo) >= 4:
            return p[:-len(sufijo)] + reemplazo
    return p


def tokenizar(texto, lematizar=True, quitar_stop=True):
    """[V1-A] Tokeniza con acentos, aplica lematización ligera y elimina stopwords de longitud >2.
    Devuelve la lista de tokens (duplicados incluidos, conserva el orden)."""
    texto = _limpiar_espacios(_quitar_html(str(texto or ""))).lower()
    toks = []
    for t in _PAT_TOKEN.findall(texto):
        if len(t) < 3 or t.isdigit():
            continue
        if quitar_stop and (t in STOP_TOTAL):
            continue
        toks.append(_lema_simple(t) if lematizar else t)
    return toks


def ngramas_de_segmentos(texto, n, lematizar=True):
    """[V1-A] N-gramas POR SEGMENTOS de puntuación: «aprendizaje automático; minería de datos» nunca
    produce el cruce falso «automático minería» (la puntuación delimita los n-gramas)."""
    sal = []
    for seg in segmentos_texto(texto):
        sal.extend(ngramas(tokenizar(seg, lematizar), n))
    return sal


def segmentos_texto(texto):
    """Divide el texto en segmentos por puntuación (coma, punto y coma, dos puntos, barras…)."""
    t = _limpiar_espacios(_quitar_html(str(texto or ""))).lower()
    partes = re.split(r"[,;:\(\)\[\]¡!?¿\.·«»\"“”'\-–—/|]+", t)
    return [p for p in partes if p.strip()]


def ngramas(tokens, n):
    """N-gramas contiguos (n>=2) sin tokens vacíos."""
    if n < 2 or len(tokens) < n:
        return []
    return [" ".join(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]


def detectar_idioma(texto):
    """Detección simple ES/EN por ratio de stopwords propias. Devuelve es|en|mixto."""
    toks = re.findall(r"[\w']+", _limpiar_espacios(_quitar_html(str(texto or ""))).lower())
    if not toks:
        return "desconocido"
    es = sum(1 for t in toks if t in STOP_ES) / max(1, len(toks))
    en = sum(1 for t in toks if t in STOP_EN) / max(1, len(toks))
    if es > en * 1.5 and es > 0.15:
        return "es"
    if en > es * 1.5 and en > 0.15:
        return "en"
    if es > 0.12 and en > 0.12:
        return "mixto"
    return "es" if es >= en else "en"


def _pura_python_tfidf(docs_tokens):
    """[V1-A] TF-IDF puro en Python (SIEMPRE disponible): tf * ln(N/df) por documento-term.
    docs_tokens: lista de listas de términos (un+bi+trigramas). Devuelve (vocab: {term: idx},
    matriz como listas de (idx, peso) por doc, df: {term: n_docs})."""
    vocab = {}
    df = Counter()
    bolsas = []
    for toks in docs_tokens:
        bolsa = Counter(toks)
        for termino in bolsa:
            if termino not in vocab:
                vocab[termino] = len(vocab)
            df[termino] += 1
        bolsas.append(bolsa)
    n = max(1, len(bolsas))
    mat = []
    for bolsa in bolsas:
        fila = {}
        for termino, f in bolsa.items():
            idf = math.log((1 + n) / (1 + df[termino])) + 1.0
            fila[vocab[termino]] = (1.0 + math.log(f)) * idf
        norma = math.sqrt(sum(v * v for v in fila.values())) or 1.0
        mat.append({k: v / norma for k, v in fila.items()})
    return vocab, mat, dict(df)


def _sklearn_tfidf(docs_tokens):
    """TF-IDF con scikit-learn sobre los mismos documentos pre-tokenizados.
    Los documentos llegan como LISTAS de términos (unigramas, bigramas y trigramas de segmentos):
    un analizador de identidad conserva los n-gramas multi-palabra INTACTOS (un token_pattern
    normal los volvería a partir por los espacios y los n-gramas perderían su TF-IDF).
    Devuelve vocab = {término: índice} (misma convención que la vía pura)."""
    vec = TfidfVectorizer(analyzer=lambda x: x, lowercase=False, sublinear_tf=True)
    m = vec.fit_transform(docs_tokens)
    vocab = {t: i for t, i in sorted(vec.vocabulary_.items(), key=lambda kv: kv[1])}
    return vocab, m, None


def peso_tfidf(docs_tokens):
    """[V1-A] Devuelve (vocab, matriz, df) con la mejor vía disponible (sklearn → puro)."""
    if HAVE_SKLEARN:
        try:
            return _sklearn_tfidf(docs_tokens)
        except Exception:  # noqa: BLE001
            pass
    return _pura_python_tfidf(docs_tokens)


# ------------------------------------------------------------------ score de nicho [V1-N]
PESOS_SCORE = dict(tfidf=0.40, consistencia=0.35, especificidad=0.15, longitud=0.10)
PENALIZACION_GENERICO = 0.55
PENALIZACION_ACOMPANADO = 0.85   # unigramas cuya señal está mejor descrita por un bigrama frecuente


def _z(lista):
    """Estandarización robusta (media/desvío); lista vacía → []."""
    vals = [x for x in lista if x is not None]
    if not vals:
        return [0.0 for _ in lista]
    media = sum(vals) / len(vals)
    var = sum((x - media) ** 2 for x in vals) / len(vals)
    sd = math.sqrt(var) or 1.0
    return [(x - media) / sd for x in lista]


def score_nicho(frecuencia_term, tfidf_rel, n_docs_term, n_perfiles_entidad, n_total_perfiles, termino):
    """[V1-N] Score de nicho de un término DENTRO de una entidad:
    · tfidf: peso TF-IDF RELATIVO al máximo de la entidad [0-1] (relevancia en el texto).
    · consistencia: fracción de perfiles de la entidad que contienen el término (n_docs_term/
      n_perfiles_entidad) — el corazón del nicho: los temas reales se repiten en los perfiles.
    · especificidad (multi-entidad): 1 - df_global/n_perfiles_totales; en autor único vale 0.5 fija.
    · longitud: los n-gramas (>=2 palabras) puntúan más (informatividad).
    Términos académicos genéricos se penalizan con PENALIZACION_GENERICO.
    Devuelve score en [0, 1]."""
    c_tfidf = min(1.0, max(0.0, float(tfidf_rel or 0.0)))
    c_cons = (n_docs_term or 0) / max(1, n_perfiles_entidad)
    c_esp = 0.5 if n_total_perfiles <= 1 else max(0.0, 1.0 - (n_docs_term / max(1, n_total_perfiles)))
    palabras = len(termino.split())
    c_len = min(1.0, 0.5 + 0.25 * (palabras - 1))
    score = (PESOS_SCORE["tfidf"] * c_tfidf + PESOS_SCORE["consistencia"] * c_cons +
             PESOS_SCORE["especificidad"] * c_esp + PESOS_SCORE["longitud"] * c_len)
    if _normalizar_clave(termino) in {_normalizar_clave(g) for g in GENERICOS_ACADEMICOS if " " not in g}:
        score *= (1.0 - PENALIZACION_GENERICO)
    # [v1.6.4] un genérico SOLO («superior», «virtual», «desarrollo»…) no es nicho principal sin
    # contexto: penalización fuerte; el n-grama que lo contiene («educación superior») no se toca
    if palabras == 1 and _normalizar_clave(termino) in _GENERICO_NICHO_V164_NORM:
        score *= 0.25
    return round(min(1.0, max(0.0, score)), 4)


_MAY = "A-ZÁÉÍÓÚÜÑ"
_PALABRA_AP = rf"[{_MAY}][\w'\-]+"
_PAT_AUTOR_CORTO = re.compile(rf"^[{_MAY}]{{1,4}}\s+{_PALABRA_AP}(?:\s+(?:de|del|la|las|los|y|{_PALABRA_AP}))*$")
_PAT_AUTOR_APA = re.compile(rf"({_PALABRA_AP}(?:\s+(?:de|del|la|las|los|{_PALABRA_AP}))*),\s+(?:[{_MAY}]\.\s?){{1,3}}")
_PARTICULAS = {"de", "del", "la", "las", "los", "y", "san", "santa"}
_NO_NOMBRE = re.compile(r"universi|correo|email|profesor|facultad|centro|instituto|citado|cited|director|doctor|\d|@", re.I)


def _es_linea_autores(linea):
    """[v1.5.2] ¿Línea de autores de una publicación («L Finalé de la Cruz, L Tarifa Lozano»)?"""
    partes = [x.strip(" .…") for x in str(linea or "").split(",")]
    partes = [x for x in partes if x]
    return len(partes) >= 2 and all(_PAT_AUTOR_CORTO.match(x) for x in partes)


def _detectar_coautores(texto):
    """[v1.5.2] Nombres de personas que acompañan las obras (pura): líneas «Coautores …», bloque
    «Coautores» copiado del navegador, líneas de autores y referencias tipo APA."""
    nombres, en_bloque = [], False
    for linea in str(texto or "").split("\n"):
        t = linea.strip()
        if re.match(r"(?i)^(coautores|co-?authors)\b", t):
            resto = t.partition(":")[2]
            if resto.strip():
                nombres.extend(x.strip() for x in resto.split(";"))
            else:
                en_bloque = True
            continue
        if en_bloque:
            if not t or _NO_NOMBRE.search(t):
                continue
            if _nombre_plausible(t) and all(w[:1].isupper() or w in _PARTICULAS for w in t.split()):
                nombres.append(t)
                continue
            en_bloque = False
        if _es_linea_autores(t):
            nombres.extend(x.strip(" .…") for x in t.split(","))
        else:
            apa = _PAT_AUTOR_APA.findall(t)
            if len(apa) >= 2:
                nombres.extend(apa)
    return [n for n in dict.fromkeys(nombres) if n and len(n) >= 5]


def _apellidos(nombres):
    """Palabras normalizadas de los nombres (sin partículas ni iniciales)."""
    return {w for n in (nombres or []) for w in _normalizar_clave(n).split()
            if len(w) >= 3 and w not in _PARTICULAS}


def _coautores_sin_propio(nombres, propio):
    """Quita a la propia persona y une variantes («L Tarifa Lozano» / «Lourdes Tarifa Lozano»)."""
    yo = _apellidos([propio])
    sal = {}
    for n in sorted(nombres, key=lambda x: (-len(x), x)):
        ap = _apellidos([n])
        if not ap or (yo and len(ap & yo) >= min(2, len(ap))):
            continue
        if not any(ap <= k for k in sal):
            sal[frozenset(ap)] = n
    return sorted(sal.values(), key=str.casefold)


_PAT_LINEA_META = re.compile(
    r"^\s*(?:\[[^\]]*\]\s*)?(?:Nombre|Name|Afiliaci[oó]n(?:es)?|Affiliation|Correo|Coautores|Co-?authors|Citas|"
    r"Fuente|ORCID|Instituci[oó]n|Pa[ií]s|Autores \(|Obras \(\d+\):\s*$)", re.I)
_PAT_ETIQUETA_TEMA = re.compile(
    r"^\s*(?:\[[^\]]*\]\s*)?(?:Intereses(?: declarados en Google Acad[eé]mico)?|Palabras clave|"
    r"L[ií]neas de [^:]*|Obras \(\d+\)|Conceptos(?: \(OpenAlex\))?|Temas|Res[uú]menes|Biograf[ií]a)\s*:", re.I)


def _texto_tematico(texto, apellidos=None):
    """[v1.5.1] Solo el texto que describe TEMAS (pura): descarta nombres, coautores, correo,
    afiliación y cifras, y quita las etiquetas de las líneas temáticas."""
    sal, en_bloque = [], False
    apellidos = set(apellidos or ()) | _apellidos(_detectar_coautores(texto))
    for linea in str(texto or "").split("\n"):
        t = linea.strip()
        if re.match(r"(?i)^(coautores|co-?authors)\s*:?$", t):
            en_bloque = True
            continue
        if en_bloque and (_NO_NOMBRE.search(t) or _nombre_plausible(t)) and not re.search(r"\(\d{4}\)", t):
            continue
        en_bloque = False
        if (_PAT_LINEA_META.match(linea) or _es_linea_autores(t)
                or re.match(r"(?i)^(revista|journal)\b.{0,80}\b(19|20)\d\d\W*$", t)):   # solo la revista
            continue
        linea = _PAT_ETIQUETA_TEMA.sub("", linea)
        if apellidos:      # un apellido (con mayúscula) corta el segmento: nunca es un tema
            linea = re.sub(r"[\w'\-]+", lambda m: " . " if m.group(0)[:1].isupper()
                           and _normalizar_clave(m.group(0)) in apellidos else m.group(0), linea)
        sal.append(linea)
    return "\n".join(sal)


def _tema(p):
    """Texto temático de un perfil (el preparado en la normalización, o calculado al vuelo)."""
    t = getattr(p, "texto_tema", None)
    return t if t is not None else _texto_tematico(p.texto)


def construir_vocabulario_entidad(perfiles_entidad, tope_vocab=400):
    """Une los documentos de los perfiles de una entidad y devuelve:
    (frecuencia global de apariciones, tfidf acumulado por término, docs por término)."""
    docs_tokens = []
    for p in perfiles_entidad:
        tx = _tema(p)
        docs_tokens.append(tokenizar(tx) + ngramas_de_segmentos(tx, 2) + ngramas_de_segmentos(tx, 3))
    vocab, mat, df = peso_tfidf(docs_tokens)
    inv = {v: k for k, v in vocab.items()}
    tfid = Counter()
    for fila in mat:
        if isinstance(fila, dict):
            pares = fila.items()
        else:
            pares = zip(fila.indices, fila.data)
        for idx, w in pares:
            term = inv.get(int(idx)) if not isinstance(idx, int) else inv.get(idx)
            if term:
                tfid[term] += float(w)
    frec = Counter()
    docs = Counter()
    for toks in docs_tokens:
        frec.update(toks)
        for t in set(toks):
            docs[t] += 1
    return frec, tfid, docs, df


def nichos_de_entidad(perfiles_entidad, n_total_perfiles, tope=25):
    """[V1-N] Términos del nicho de UNA entidad ordenados por score con sus componentes.
    Devuelve lista de dicts: termino, score, tfidf, docs, consistencia.
    El TF-IDF se normaliza por el máximo de la entidad, los unigramas cuya señal está mejor
    descrita por un bigrama frecuente que los contiene se penalizan (PENALIZACION_ACOMPANADO)
    y los NOMBRES de la propia entidad/persona se excluyen del nicho."""
    if not perfiles_entidad:
        return []
    frec, tfid, docs, _ = construir_vocabulario_entidad(perfiles_entidad)
    n_pe = len(perfiles_entidad)
    excluidas = _palabras_identidad(perfiles_entidad)
    candidatos = [t for t, f in _mc_det(frec) if f >= 2][:tope * 6]
    max_t = max([float(tfid.get(t, 0.0)) for t in candidatos] or [0.0]) or 1.0
    # señales de acompañamiento: unigramas que casi siempre aparecen dentro del mismo bigrama
    acompana = {}
    for t in candidatos:
        if len(t.split()) == 2:
            for w in t.split():
                if frec.get(t, 0) >= 0.5 * frec.get(w, 0):
                    acompana[w] = max(acompana.get(w, 0.0), frec.get(t, 0))
    filas = []
    for t in candidatos:
        palabras = len(t.split())
        if palabras == 1 and len(t) < 5:
            continue
        if {_normalizar_clave(w) for w in t.split()} <= excluidas:   # nombre propio: no es nicho
            continue
        penal = 1.0
        if palabras == 1 and acompana.get(t, 0) >= 0.5 * frec.get(t, 0):
            penal = PENALIZACION_ACOMPANADO
        sc = score_nicho(frec[t], float(tfid.get(t, 0.0)) / max_t, docs[t], n_pe, n_total_perfiles, t) * penal
        filas.append(dict(termino=t, score=round(min(1.0, sc), 4), tfidf=round(float(tfid.get(t, 0.0)), 4),
                          docs=docs[t], frec=frec[t], consistencia=docs[t] / n_pe))
    filas.sort(key=lambda d: (-d["score"], d["termino"].casefold()))
    return filas[:tope]


def _palabras_identidad(perfiles_entidad):
    """Palabras normalizadas que pertenecen a NOMBRES propios (etiquetas, autores, institución)
    y no describen un nicho de conocimiento."""
    palabras = set()
    textos_nombres = []
    for p in perfiles_entidad:
        textos_nombres.extend([p.nombre_detectado, p.etiqueta, p.entidad_hint.replace(" ", " ") if p.entidad_hint else ""])
        for linea in p.texto.split("\n"):
            if linea.startswith("Autores ("):
                textos_nombres.append(linea)
            elif linea.startswith("Líneas de "):
                textos_nombres.append(linea[len("Líneas de "):].partition(":")[0])
    for t in textos_nombres:
        for w in _normalizar_clave(t).split():
            if w and len(w) >= 3:
                palabras.add(w)
    return palabras


def agrupar_nichos(filas, perfiles_entidad, tope_grupos=8):
    """[V1-N] Nichos SECUNDARIOS: agrupa los términos con mayor score por afinidad (Jaccard de
    documentos donde aparecen) → nicho principal + temas afines. Devuelve [(nicho, términos, score)]."""
    if not filas:
        return []
    doc_sets = []
    for p in perfiles_entidad:
        doc_sets.append(set(tokenizar(_tema(p))))
    def _vec(term):
        palabras = set(term.split())
        v = [0.0] * len(doc_sets)
        for i, ds in enumerate(doc_sets):
            inter = len(palabras & ds)
            v[i] = 1.0 if inter else 0.0
        return v
    def _cos(a, b):
        na = math.sqrt(sum(x * x for x in a)) or 1.0
        nb = math.sqrt(sum(x * x for x in b)) or 1.0
        return sum(x * y for x, y in zip(a, b)) / (na * nb)
    usados, grupos = set(), []
    for f in filas:
        if f["termino"] in usados or len(grupos) >= tope_grupos:
            continue
        v0 = _vec(f["termino"])
        palabras_cabeza = set(f["termino"].split())
        miembros = [f["termino"]]
        for g in filas:
            if g["termino"] == f["termino"] or g["termino"] in usados:
                continue
            comparte = bool(palabras_cabeza & set(g["termino"].split()))
            if comparte and _cos(v0, _vec(g["termino"])) >= 0.6:
                miembros.append(g["termino"])
                usados.add(g["termino"])
        usados.add(f["termino"])
        grupos.append((miembros[0], miembros[:6], f["score"]))
        if len(grupos) >= tope_grupos:
            break
    return grupos


# ------------------------------------------------------------------ temas (NMF o co-ocurrencia)
def temas_documentos(docs_tokens, k=4, palabras_por_tema=8):
    """[V1-A] Temas del corpus: NMF sobre TF-IDF (sklearn) o clústeres por co-ocurrencia (puro).
    Devuelve (nombre_via, [(términos con pesos, peso_tema)])."""
    if not docs_tokens:
        return "ninguna", []
    if HAVE_SKLEARN:
        try:
            vocab, mat, _ = _sklearn_tfidf(docs_tokens)
            inv = {v: k for k, v in vocab.items()}
            k_ef = max(2, min(int(k), max(2, min(10, mat.shape[0] - 1 if mat.shape[0] > 10 else 2))))
            nmf = NMF(n_components=k_ef, random_state=0, max_iter=400, init="nndsvda")
            W = nmf.fit_transform(mat)
            H = nmf.components_
            sal = []
            for ti in range(k_ef):
                pesos = sorted(zip(H[ti].tolist(), [inv[j] for j in range(len(inv))]), key=lambda x: -x[0])[:palabras_por_tema]
                sal.append(([t for _, t in pesos], float(W[:, ti].sum())))
            sal.sort(key=lambda x: -x[1])
            return "NMF", sal
        except Exception:  # noqa: BLE001
            pass
    # vía puro: unión por co-ocurrencia de los top términos
    frec = Counter()
    for toks in docs_tokens:
        frec.update(toks)
    top = [t for t, _ in _mc_det(frec, 40)]
    conj = [set(toks) for toks in docs_tokens]
    pares = []
    for a, b in itertools.combinations(top, 2):
        ca = sum(1 for s in conj if a in s)
        cb = sum(1 for s in conj if b in s)
        cab = sum(1 for s in conj if a in s and b in s)
        if cab and ca and cb:
            pares.append((cab / math.sqrt(ca * cb), a, b))
    pares.sort(key=lambda x: (-x[0], x[1], x[2]))
    padre = {t: t for t in top}
    def find(x):
        while padre[x] != x:
            padre[x] = padre[padre[x]]
            x = padre[x]
        return x
    usados = 0
    for sim, a, b in pares:
        if sim < 0.15 or usados >= k - 1:
            break
        ra, rb = find(a), find(b)
        if ra != rb:
            padre[rb] = ra
            usados += 1
    grupos = OrderedDict()
    for t in top:
        grupos.setdefault(find(t), []).append(t)
    sal = [(miembros[:palabras_por_tema], float(sum(frec[m] for m in miembros))) for miembros in grupos.values()]
    sal.sort(key=lambda x: -x[1])
    return "co-ocurrencia", sal[:k]


# ------------------------------------------------------------------ co-ocurrencia y similitud
def _contiene_termino(conjunto, termino):
    """¿El documento (conjunto de lemas) contiene el término? Los n-gramas exigen todas sus palabras."""
    if " " in termino:
        return all(w in conjunto for w in termino.split())
    return termino in conjunto


def matriz_coocurrencia(docs_tokens, top_terminos, n=14):
    """Matriz de co-ocurrencia (número de documentos que contienen cada par) de los top términos."""
    conj = [set(toks) for toks in docs_tokens]
    terms = list(top_terminos)[:n]
    m = [[0] * len(terms) for _ in terms]
    for i, a in enumerate(terms):
        for j, b in enumerate(terms):
            if i < j:
                co = sum(1 for s in conj if _contiene_termino(s, a) and _contiene_termino(s, b))
                m[i][j] = m[j][i] = co
    return terms, m


def similitud_coseno(vecs):
    """Matriz de similitud coseno entre vectores densos o dispersos (dicts)."""
    n = len(vecs)
    m = [[1.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            s = _cos_entre(vecs[i], vecs[j])
            m[i][j] = m[j][i] = s
    return m


def _cos_entre(a, b):
    if isinstance(a, dict):
        comun = set(a) & set(b)
        num = sum(a[k] * b[k] for k in comun)
        den = math.sqrt(sum(x * x for x in a.values())) * math.sqrt(sum(x * x for x in b.values()))
        return round(num / den, 4) if den else 0.0
    try:
        import numpy as _np
        aa, bb = _np.asarray(a, float).ravel(), _np.asarray(b, float).ravel()
        d = (_np.linalg.norm(aa) * _np.linalg.norm(bb))
        return round(float(aa @ bb / d), 4) if d else 0.0
    except Exception:  # noqa: BLE001
        return 0.0


def jaccard_matriz(conjuntos):
    """Matriz de Jaccard entre conjuntos de términos."""
    n = len(conjuntos)
    m = [[1.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            a, b = set(conjuntos[i]), set(conjuntos[j])
            jv = len(a & b) / len(a | b) if (a or b) else 1.0
            m[i][j] = m[j][i] = round(jv, 4)
    return m


def pca_2d(matriz_dispersa_vocab=None, vectores=None):
    """Proyección 2D para el diagrama de dispersión: PCA de sklearn o potencia pura con numpy."""
    if vectores is not None and HAVE_NUMPY:
        X = np.asarray(vectores, float)
        X = X - X.mean(axis=0, keepdims=True)
        n, d = X.shape
        if d < 2 or n < 2:
            return None
        cov = X.T @ X / max(1, n - 1)
        vals, vecs = np.linalg.eigh(cov)
        orden = np.argsort(vals)[::-1][:2]
        return X @ vecs[:, orden]
    return None


# ------------------------------------------------------------------ diversidad [V1-A]
def shannon(frecuencias):
    total = sum(frecuencias) or 1
    return round(-sum((f / total) * math.log(f / total) for f in frecuencias if f > 0), 4)


def simpson(frecuencias):
    total = sum(frecuencias) or 1
    return round(sum((f / total) ** 2 for f in frecuencias if f > 0), 4)


def gini_simpson(frecuencias):
    return round(1.0 - simpson(frecuencias), 4)


def riqueza_lexica(tokens):
    """TTR y métricas de riqueza de un texto tokenizado."""
    n = len(tokens)
    v = len(set(tokens))
    return dict(tokens=n, tipos=v, ttr=round(v / n, 4) if n else 0.0)


# ------------------------------------------------------------------ taxonomías [V1-N]
def _indice_taxonomia():
    """Índice de las dos taxonomías: clave normalizada → (código, nombre ES, nombre EN)."""
    idx = {"unesco": {}, "fr": {}}
    for cod, es, en, kws in TAX_UNESCO:
        for kw in kws + [es, en]:
            idx["unesco"][_normalizar_clave(kw)] = (cod, es, en)
    for cod, en, es, kws in TAX_FR:
        for kw in kws + [es, en]:
            idx["fr"][_normalizar_clave(kw)] = (cod, en, es)
    return idx


IDX_TAX = _indice_taxonomia()


_PAT_CTX_EDU = re.compile(r"educa|pedagog|ensenan|docen|estudian|carrera|formacion|investigativ|actividad cientifica|"
                          r"posgrado|profesorado|universitari|teaching|student|higher education")
_PAT_CTX_NEG = re.compile(r"empres|negocio|marketing|contab|mercado|client|turis|comerci|business|enterprise|"
                          r"tourism|accounting|company")
_GENERICOS_GESTION = ("gestion", "gerencia", "administracion", "management")


def _contexto_educativo(texto):
    """[v1.5.2] ¿El corpus trata de educación/ciencia universitaria más que de empresa (pura)?"""
    t = _normalizar_clave(str(texto or ""))
    edu, neg = len(_PAT_CTX_EDU.findall(t)), len(_PAT_CTX_NEG.findall(t))
    return edu >= 3 and edu > neg


_PAT_DOCENCIA = re.compile(r"ensenan|aprendizaje|didactic|pedagog|docen|estudiant|educa|curricul|carrera|"
                           r"formacion (de|del|en|profesional)|teaching|student|curriculum|pedagog|didactic")


def _es_investigacion_educativa(texto):
    """[v1.5.3] ¿La mayoría de las obras trata de enseñar o formar (pura)? Se exige que al menos la
    mitad de las líneas lo digan (mínimo 3). «Aprendizaje automático/profundo» no cuenta."""
    lineas = [_normalizar_clave(x) for x in str(texto or "").split("\n") if len(x.strip()) >= 20]
    lineas = [re.sub(r"aprendizaje (automatico|profundo)|(machine|deep) learning", " ", x) for x in lineas]
    n = sum(1 for x in lineas if _PAT_DOCENCIA.search(x))
    return n >= 3 and n >= 0.5 * len(lineas)


def _contexto_de(perfiles):
    """[v1.5.3] Un título por línea; los perfiles sin obras aportan su texto temático."""
    return "\n".join("\n".join(str(o[0]) for o in p.obras) if p.obras else _tema(p) for p in (perfiles or []))


def mapear_taxonomia(terminos_puntuados, tax="unesco", tope=6, contexto=""):
    """[V1-N] Mapea términos puntuados del nicho a categorías de la taxonomía.
    terminos_puntuados: [(termino, score)] · Devuelve [(código, nombre, score, términos evidencia)]."""
    if tax not in IDX_TAX:
        return []
    acumulado = {}
    evidencia = {}
    nombres = {}
    educativo = _contexto_educativo(contexto or " ".join(t for t, _ in terminos_puntuados))
    for term, sc in terminos_puntuados:
        nkey = _normalizar_clave(term)
        hit = IDX_TAX[tax].get(nkey)
        if educativo and any(g in nkey.split() for g in _GENERICOS_GESTION) and not _PAT_CTX_NEG.search(nkey):
            hit = IDX_TAX[tax].get("educacion" if tax == "unesco" else "education")
        # «economía circular» es sostenibilidad, no ciencias económicas
        if nkey == "economia" and "economia circular" in _normalizar_clave(contexto):
            hit = IDX_TAX[tax].get("sostenibilidad" if tax == "unesco" else "sustainability")
        if not hit and " " in term:
            # prueba el n-grama completo contra claves que contengan sus palabras
            palabras = [_normalizar_clave(x) for x in term.split()]
            for k, v in IDX_TAX[tax].items():
                if " " in k and all(w in k for w in palabras):
                    hit = v
                    break
        if not hit:
            continue
        cod, nombre_a, nombre_b = hit
        nombres.setdefault(cod, (nombre_a, nombre_b))
        acumulado[cod] = acumulado.get(cod, 0.0) + float(sc)
        evidencia.setdefault(cod, []).append(term)
    # [v1.5.3] «enseñanza de la informática» es investigación en EDUCACIÓN sobre una disciplina
    if _es_investigacion_educativa(contexto):
        cod, nombre_a, nombre_b = IDX_TAX[tax]["educacion" if tax == "unesco" else "education"]
        nombres.setdefault(cod, (nombre_a, nombre_b))
        acumulado[cod] = max([v for k, v in acumulado.items() if k != cod] + [acumulado.get(cod, 0.0), 0.5]) * 1.25
        evidencia.setdefault(cod, []).insert(0, "enseñanza y formación (mayoría de las obras)")
    if not acumulado:
        return []
    total = sum(acumulado.values()) or 1.0
    sal = []
    for cod, val in sorted(acumulado.items(), key=lambda kv: (-kv[1], kv[0]))[:tope]:
        nombre_a, nombre_b = nombres.get(cod, ("", ""))
        sal.append((cod, nombre_a, nombre_b, round(val / total, 4), evidencia[cod][:5]))
    return sal


# ------------------------------------------------------------------ embeddings opcionales [V1-A]
CACHE_EMB_DIR = Path(tempfile.gettempdir()) / "nicho_cache"
PESO_BLOQUE = 8000
MAX_BLOQUES = 6


def _bloques_texto(texto, tamaño=PESO_BLOQUE, max_bloques=MAX_BLOQUES):
    """Divide el texto en bloques para embeddings (mismo criterio del bibliometric_pipeline v3.40)."""
    t = _limpiar_espacios(texto)
    bl = [t[i:i + tamaño] for i in range(0, len(t), tamaño)][:max_bloques]
    return bl or ([t[:tamaño]] if t else [])


def _emb_ollama(textos, modelo, url, log=None):
    import urllib.request
    vecs = []
    for t in textos:
        datos = json.dumps(dict(model=modelo, input=[t])).encode("utf-8")
        req = urllib.request.Request(url.rstrip("/") + "/api/embed", data=datos,
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            d = json.loads(r.read().decode("utf-8"))
        e = d.get("embeddings") or d.get("embedding")
        if not e:
            raise RuntimeError("respuesta sin embeddings")
        vecs.append(e[0] if isinstance(e[0], list) else e)
    return vecs


def _emb_api(textos, modelo, url_base, clave, tipo="openai", log=None):
    import urllib.request
    vecs = []
    url = url_base.rstrip("/")
    for t in textos:
        if tipo == "gemini":
            datos = json.dumps(dict(requests=[dict(model=f"models/{modelo}",
                                                   content=dict(parts=[dict(text=t)]))])).encode("utf-8")
            req = urllib.request.Request(url + f"/models/{modelo}:embedContents?key={clave}",
                                         data=datos, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=120) as r:
                d = json.loads(r.read().decode("utf-8"))
            e = d["embeddings"][0]["values"]
            vecs.append(e)
            continue
        if tipo == "hf":
            req = urllib.request.Request(url, data=json.dumps(dict(inputs=[t])).encode("utf-8"),
                                         headers={"Content-Type": "application/json", "Authorization": f"Bearer {clave}"})
            with urllib.request.urlopen(req, timeout=120) as r:
                d = json.loads(r.read().decode("utf-8"))
            e = d[0] if isinstance(d, list) and isinstance(d[0], list) else d
            vecs.append(e)
            continue
        datos = json.dumps(dict(model=modelo, input=[t])).encode("utf-8")
        req = urllib.request.Request(url + "/embeddings", data=datos,
                                     headers={"Content-Type": "application/json", "Authorization": f"Bearer {clave}"})
        with urllib.request.urlopen(req, timeout=120) as r:
            d = json.loads(r.read().decode("utf-8"))
        vecs.append(d["data"][0]["embedding"])
    return vecs


def embeddings_disponibles(proveedor="auto", api_key="", api_url="", modelo="", log=None):
    """Resuelve la VÍA de embeddings como el bibliometric_pipeline: auto → Ollama → API si hay clave →
    sentence-transformers → degradación TF-IDF. Devuelve (via, config) o (None, motivo)."""
    def L(msg, nivel="aviso"):
        if log:
            log(msg, nivel)
    prov = (proveedor or "auto").strip().lower()
    if prov in ("ninguno", "no", "off", "false", ""):
        return None, "desactivado (--embeddings ninguno)"
    candidatos = []
    if prov == "auto":
        candidatos = ["ollama", "api_si_clave", "st"]
    elif prov == "ollama":
        candidatos = ["ollama"]
    elif prov == "api":
        candidatos = ["api_si_clave"]
    elif prov == "st":
        candidatos = ["st"]
    else:
        candidatos = ["api_si_clave"]
    for c in candidatos:
        if c == "ollama":
            try:
                import urllib.request
                req = urllib.request.Request((api_url or PROVEEDORES_EMB["ollama"]["url"]).rstrip("/") + "/api/tags")
                with urllib.request.urlopen(req, timeout=4) as r:
                    r.read()
                return "ollama", dict(url=api_url or PROVEEDORES_EMB["ollama"]["url"],
                                      modelo=modelo or PROVEEDORES_EMB["ollama"]["modelo"])
            except Exception as e:  # noqa: BLE001
                if prov == "ollama":
                    L(f"La vía ollama de embeddings falló ({e}); se prueba la siguiente", "aviso")
        elif c == "api_si_clave":
            pk = api_key or os.environ.get("NICHOS_EMB_API_KEY", "") or os.environ.get("OPENAI_API_KEY", "") or os.environ.get("EMBEDDINGS_API_KEY", "")
            if pk:
                p = PROVEEDORES_EMB.get(prov, PROVEEDORES_EMB["personalizado"]) if prov not in ("auto", "api") else PROVEEDORES_EMB.get("openai")
                via_url = api_url or p["url"]
                via_modelo = modelo or p["modelo"]
                if via_url and via_modelo:
                    return "api", dict(url=via_url, modelo=via_modelo, clave=pk, tipo=p["tipo"])
            if prov == "api":
                L("La vía API de embeddings falló (sin clave); se prueba la siguiente", "aviso")
        elif c == "st":
            try:
                from sentence_transformers import SentenceTransformer  # noqa: F401
                return "st", dict(modelo=modelo or "all-MiniLM-L6-v2")
            except Exception:  # noqa: BLE001
                pass
    return None, "sin vías disponibles (instale Ollama, indique clave de API o sentence-transformers)"


def calcular_embeddings(textos, via, config, log=None):
    """Embebe los textos por bloques con promedio de vectores normalizados + caché en disco.
    Devuelve (lista de vectores o None por documento, info dict)."""
    def L(msg, nivel="info"):
        if log:
            log(msg, nivel)
    CACHE_EMB_DIR.mkdir(parents=True, exist_ok=True)
    ruta_cache = CACHE_EMB_DIR / "embeddings.json"
    cache = {}
    try:
        if ruta_cache.exists():
            cache = json.loads(ruta_cache.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        cache = {}
    vecs = []
    n_ok = 0
    for t in textos:
        bloques = _bloques_texto(t)
        h = _hash_texto(str(via) + str(config.get("modelo")) + "‖".join(bloques), 16)
        if h in cache:
            vecs.append(cache[h])
            n_ok += 1
            continue
        try:
            if via == "ollama":
                vb = _emb_ollama(bloques, config["modelo"], config["url"])
            elif via == "api":
                vb = _emb_api(bloques, config["modelo"], config["url"], config.get("clave", ""), config.get("tipo", "openai"))
            elif via == "st":
                from sentence_transformers import SentenceTransformer
                st = SentenceTransformer(config["modelo"])
                vb = st.encode(bloques).tolist()
            else:
                raise RuntimeError("vía desconocida")
            norm = []
            for v in vb:
                d = math.sqrt(sum(x * x for x in v)) or 1.0
                norm.append([x / d for x in v])
            if HAVE_NUMPY:
                promedio = np.mean(np.asarray(norm), axis=0).tolist()
            else:
                dim = len(norm[0])
                promedio = [sum(x[i] for x in norm) / len(norm) for i in range(dim)]
            cache[h] = promedio
            vecs.append(promedio)
            n_ok += 1
        except Exception as e:  # noqa: BLE001
            L(f"La vía {via} de embeddings falló ({type(e).__name__}); se prueba la siguiente", "aviso")
            vecs.append(None)
    try:
        ruta_cache.write_text(json.dumps(cache), encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    info = dict(via=via, modelo=config.get("modelo", ""), bloques=n_ok, cobertura=n_ok / max(1, len(textos)))
    return vecs, info




# ================================================================== [V1-S] CONTEXTO Y TABLAS
class Contexto:
    """[V1-S] Todo lo que la corrida calcula: perfiles, entidades, nichos, matrices y entregables."""

    def __init__(self, cfg):
        self.cfg = cfg
        self.modo = cfg.autor
        # [v1.6.2] comparación entre personas: solo si el usuario la elige (defecto: no)
        self.opciones_origen = {}
        for _clave in _OPCIONES_ENTRE_PROFESORES:
            _elec = normalizar_comparar_autores(getattr(cfg, _clave, "preguntar"))
            setattr(self, _clave, _elec == "si")
            self.opciones_origen[_clave] = {"si": "elegida_si", "no": "elegida_no"}.get(_elec, "sin_resolver")
        self.comparacion_origen = self.opciones_origen["comparar_autores"]
        self.perfiles = []
        self.entidades = []
        self.asignacion = {}
        self.por_entidad = {}
        self.nichos_ent = {}
        self.grupos_nicho = {}
        self.docs_tokens = []
        self.vocab_global = Counter()
        self.docs_global = Counter()
        self.tfid_global = Counter()
        self.cooc_terms, self.cooc_mat = [], []
        self.sim_mat = []
        self.jac_mat = []
        self.temas_via, self.temas = "ninguna", []
        self.unesco, self.fr = {}, {}
        self.div_perfil = {}
        self.div_ent = {}
        self.emb_vecs = None
        self.emb_info = None
        self.vecinos = []
        self.anios = Counter()
        self.crono = {}            # [V1-C] eid → cronología estadística (obras, matriz, fases)
        self.llm_crono = {}        # [V1-L] eid → síntesis LLM de la evolución (fases, hitos)
        self.llm_defs = {}         # [V1-L] eid → definiciones de los conceptos clave
        self.llm_aportes = {}      # [V1-L] eid → aportes por obra
        self.llm_info = None       # [V1-L] backend/modelo usados (sin la clave, nunca)
        self.veredictos = {}       # [V1-J] eid → veredicto del nicho (T47, sección 7 del Word)
        self.veredicto_datos = {}  # [V1-J] eid → indicadores intermedios (SI, baseline, Callon, MK…)
        self.llm_veredicto = {}    # [V1-L] eid → párrafo interpretativo del veredicto
        self.investigadores = []   # [v1.4.0] lista COMPLETA de investigadores de la(s) universidad(es) (T50)
        self.ranking_areas = ([], [])  # [v1.4.0] (top 1 por área T51, ranking completo T52)
        self.unif_via = ""         # [v1.4.0] vía de unificación institucional usada
        self.errores = []
        self.tablas = []
        self.graficas = []
        self.ficheros = []
        self.carpeta = None
        self.via_tfidf = "pura"


def _nombres_perfil(ctx):
    """Etiquetas cortas y únicas de cada perfil para matrices y gráficas."""
    usados = Counter()
    sal = []
    for p in ctx.perfiles:
        n = _safe_name(p.etiqueta or f"{_ETIQUETA_FUENTE.get(p.fuente, p.fuente)}-{p.uid}", 22)
        usados[n] += 1
        sal.append(n if usados[n] == 1 else f"{n}.{usados[n]}")
    return sal


_MODO_LLANO = {"unico": "un investigador analizado (sus obras pueden tener coautores)",
               "varios": "varios investigadores", "instituciones": "instituciones",
               "auto": "automático (según cada perfil)"}
_MODO_LLANO_EN = {"un investigador analizado (sus obras pueden tener coautores)":
                  "one researcher analysed (their works may have co-authors)",
                  "varios investigadores": "several researchers", "instituciones": "institutions",
                  "automático (según cada perfil)": "automatic (from each profile)"}
_SIN_NICHO = "ningún nicho demostrado todavía"


def _nicho_demostrado(ctx):
    """[v1.5.2] (eid, nicho, score) del mejor nicho CON veredicto favorable; None si no hay ninguno."""
    nivel = {"fuerte": 3, "moderado": 2, "emergente": 1}
    cands = []
    for eid, g in ctx.grupos_nicho.items():
        n = nivel.get((ctx.veredictos.get(eid) or {}).get("veredicto"), 0)
        if n and g and g[0][0]:
            cands.append((-n, -float(g[0][2]), eid, g[0][0], g[0][2]))
    if not cands:
        return None
    _a, _b, eid, term, sc = sorted(cands)[0]
    return eid, term, sc


def _celda_en(valor):
    if isinstance(valor, str) and valor in _MODO_LLANO_EN:
        return _MODO_LLANO_EN[valor]
    if isinstance(valor, str) and valor.startswith(_SIN_NICHO):
        return valor.replace(_SIN_NICHO, "no niche demonstrated yet").replace("término frecuente", "frequent term")
    """Traducción del vocabulario del programa en las celdas (modo inglés)."""
    mapa = {
        "Pegado": "Pasted", "Fichero": "File", "ORCID": "ORCID", "URL": "URL",
        "OpenAlex (autor)": "OpenAlex (author)", "OpenAlex (institución)": "OpenAlex (institution)",
        "ResearchGate": "ResearchGate", "Scopus": "Scopus", "LinkedIn": "LinkedIn",
        "Google Académico": "Google Scholar", "Bibliografía (BibTeX/RIS/CSV)": "Bibliography (BibTeX/RIS/CSV)",
        "ok": "ok", "aviso": "warning", "error": "error", "excluido": "excluded", "pendiente": "pending",
        "autor": "author", "institucion": "institution", "desconocido": "unknown",
        "mixto": "mixed", "es": "es", "en": "en", "unico": "single author", "varios": "multiple authors",
        "instituciones": "institutions", "auto": "automatic", "ninguna": "none",
        "ascendente": "rising", "estable": "stable", "declinante": "declining",
        "teórico": "theoretical", "metodológico": "methodological", "aplicado": "applied", "revisión": "review",
        # [v1.3.0] veredicto del nicho [V1-J]
        "sí": "yes", "fuerte": "strong", "moderado": "moderate", "emergente": "emerging", "débil": "weak",
        "sin_evidencia": "no evidence", "sin_nicho": "no niche", "nicho": "niche", "básico": "basic",
        "emergente/declinante": "emerging/declining", "nicho fuerte": "strong niche",
        "multi-nicho": "multi-niche", "mainstream": "mainstream", "fragmentado": "fragmented",
        "exploración": "exploration", "explotación": "exploitation",
        "lote": "batch", "campo": "field", "propio": "own",
    }
    return mapa.get(str(valor), valor)


def _tab(cab_es, cab_en, filas):
    """Tabla interna: cabeceras bilingües + filas (listas) — sin dependencia de pandas."""
    return dict(cab_es=list(cab_es), cab_en=list(cab_en),
                filas=[[("" if v is None else v) for v in fila] for fila in filas])


def _cab_idioma(tab, modo=None):
    """Cabeceras según el modo: bilingue → «español ‖ inglés» (español primero) [v1.6.4]."""
    m = modo or modo_idioma()
    if m == "es":
        return tab["cab_es"]
    if m == "en":
        return tab["cab_en"]
    return [f"{s}{_SEP_IDIOMA}{e}" if e != s else e for s, e in zip(tab["cab_es"], tab["cab_en"])]


def _filas_idioma(tab, modo=None):
    """Filas con el vocabulario del programa traducido solo en modo inglés (los DATOS no se tocan)."""
    m = modo or modo_idioma()
    if m == "es":
        return [[getattr(v, "es", v) for v in fila] for fila in tab["filas"]]
    if m != "en":
        return tab["filas"]
    return [[getattr(v, "en") if isinstance(v, _Bi) else _celda_en(v) for v in fila] for fila in tab["filas"]]


TITULOS_TAB = {}   # (rellenado en generar_tablas)


def generar_tablas(ctx):
    """[V1-S] Construye las 42 tablas del análisis. Cada tabla con motivo de omisión si no procede."""
    T = []
    def add(tid, nombre, t_es, t_en, d_es, d_en, tab, motivo=""):
        T.append(dict(id=tid, nombre=nombre, titulo_es=t_es, titulo_en=t_en,
                      desc_es=d_es, desc_en=d_en, tab=tab, motivo=motivo))
        TITULOS_TAB[nombre] = (t_es, t_en, d_es, d_en)
    nombres = _nombres_perfil(ctx)
    n_per = len(ctx.perfiles)
    n_ent = len(ctx.entidades)

    # 01 Entidades detectadas
    filas = []
    for i, e in enumerate(ctx.entidades):
        pss = ctx.por_entidad.get(i, [])
        fuentes = "; ".join(sorted({p.fuente for p in pss}))
        nicho1 = ctx.grupos_nicho.get(i, [("", [], 0.0)])
        filas.append([i + 1, e["nombre"], _celda_en(e["tipo"]), len(pss), fuentes,
                      e["orcid"], _fmt_num(e["confianza"], 2),
                      nicho1[0][0] if nicho1 and nicho1[0][0] else "—",
                      _fmt_num(nicho1[0][2], 3) if nicho1 and nicho1[0][0] else "—"])
    add("01", "Entidades_detectadas", "Entidades detectadas", "Detected entities",
        "Cada entidad (autor o institución) tras la desambiguación, con su nicho principal.",
        "Each entity (author or institution) after disambiguation, with its main niche.",
        _tab(["N.º", "Entidad", "Tipo", "Perfiles", "Fuentes", "ORCID", "Confianza", "Nicho principal", "Score nicho"],
             ["No.", "Entity", "Type", "Profiles", "Sources", "ORCID", "Confidence", "Main niche", "Niche score"],
             filas))

    # 02 Perfiles de entrada
    filas = []
    for p, nom in zip(ctx.perfiles, nombres):
        filas.append([p.uid, nom, _ETIQUETA_FUENTE.get(p.fuente, p.fuente), _celda_en(p.tipo),
                      len(p.texto), len(tokenizar(_tema(p))), p.idioma, _celda_en(p.estado),
                      len(p.obras), p.error or ""])
    add("02", "Perfiles_entrada", "Perfiles de entrada", "Input profiles",
        "Cada perfil recibido: fuente, tamaño, idioma y estado de adquisición.",
        "Each received profile: source, size, language and acquisition status.",
        _tab(["ID", "Perfil", "Fuente", "Tipo", "Caracteres", "Palabras", "Idioma", "Estado", "Obras recuperadas", "Detalle"],
             ["ID", "Profile", "Source", "Type", "Characters", "Words", "Language", "Status", "Works retrieved", "Detail"],
             filas))

    # 03 Resumen de fuentes
    cnt = Counter(p.fuente for p in ctx.perfiles)
    sol = Counter((p.fuente, p.estado == "ok") for p in ctx.perfiles)
    filas = []
    for fuente in FUENTES_VALIDAS:
        if fuente == "linkedin":
            filas.append([_ETIQUETA_FUENTE[fuente], "—", "—", "—", "Descartado por diseño (condiciones de uso)"])
            continue
        if cnt.get(fuente):
            ok = sum(1 for p in ctx.perfiles if p.fuente == fuente and p.estado == "ok")
            filas.append([_ETIQUETA_FUENTE[fuente], cnt[fuente], ok, cnt[fuente] - ok,
                          "Adquirido" if ok == cnt[fuente] else "Con avisos"])
    add("03", "Resumen_fuentes", "Resumen por fuente", "Summary by source",
        "Perfiles solicitados y adquiridos por cada fuente de datos.",
        "Profiles requested and acquired per data source.",
        _tab(["Fuente", "Solicitados", "OK", "Con avisos/error", "Observación"],
             ["Source", "Requested", "OK", "With warning/error", "Remark"],
             filas))

    # 04 Vocabulario global
    filas = [[t, f, ctx.docs_global.get(t, 0)] for t, f in _mc_det(ctx.vocab_global, 100)]
    add("04", "Vocabulario_global", "Vocabulario global", "Global vocabulary",
        "Los 100 términos más frecuentes del conjunto de perfiles (un+bi+trigramas).",
        "The 100 most frequent terms across profiles (1-3 grams).",
        _tab(["Término", "Frecuencia", "Perfiles que lo contienen"],
             ["Term", "Frequency", "Profiles containing it"], filas))

    # 05-07 Top términos por n
    def filas_por_n(n, tope=30):
        c = Counter()
        for p in ctx.perfiles:
            if n == 1:
                c.update(tokenizar(_tema(p)))
            else:
                c.update(ngramas_de_segmentos(_tema(p), n))
        return [[t, f, sum(1 for p2 in ctx.perfiles if t in set(tokenizar(p2.texto) + ngramas_de_segmentos(p2.texto, 2) + ngramas_de_segmentos(p2.texto, 3)))]
                for t, f in _mc_det(c, tope) if (n == 1 and len(t) >= 5) or n > 1][:tope]
    add("05", "Top_terminos_unigramas", "Top 30 unigramas", "Top 30 unigrams",
        "Palabras simples más frecuentes del corpus de perfiles.",
        "Most frequent single words of the profile corpus.",
        _tab(["Término", "Frecuencia", "Perfiles"], ["Term", "Frequency", "Profiles"], filas_por_n(1)))
    add("06", "Top_terminos_bigramas", "Top 30 bigramas", "Top 30 bigrams",
        "Pares de palabras contiguas más frecuentes: el corazón de los nichos.",
        "Most frequent adjacent word pairs: the heart of the niches.",
        _tab(["Término", "Frecuencia", "Perfiles"], ["Term", "Frequency", "Profiles"], filas_por_n(2)))
    add("07", "Top_terminos_trigramas", "Top 20 trigramas", "Top 20 trigrams",
        "Tres palabras contiguas: descripciones muy específicas de nicho.",
        "Three adjacent words: very specific niche descriptions.",
        _tab(["Término", "Frecuencia", "Perfiles"], ["Term", "Frequency", "Profiles"], filas_por_n(3, 20)))

    # 08 TF-IDF acumulado
    filas = [[t, _fmt_num(w, 3), ctx.docs_global.get(t, 0)] for t, w in _mc_det(ctx.tfid_global, 40)]
    add("08", "TFIDF_terminos", "TF-IDF acumulado por término", "Cumulative TF-IDF per term",
        f"Peso TF-IDF total por término (vía {ctx.via_tfidf}).",
        f"Total TF-IDF weight per term (via {ctx.via_tfidf}).",
        _tab(["Término", "TF-IDF acumulado", "Perfiles"], ["Term", "Cumulative TF-IDF", "Profiles"], filas))

    # 09 Score de nicho global
    filas = []
    for eid, filas_ent in sorted(ctx.nichos_ent.items()):
        nom = ctx.entidades[eid]["nombre"] if eid < n_ent else f"E{eid}"
        for f in filas_ent[:10]:
            filas.append([nom, f["termino"], _fmt_num(f["score"], 3), f["docs"],
                          _pct(f["consistencia"]), _fmt_num(f["tfidf"], 3)])
    add("09", "Score_nicho_global", "Score de nicho por entidad", "Niche score per entity",
        "Componentes del score por término y entidad: TF-IDF, consistencia y score final.",
        "Score components per term and entity: TF-IDF, consistency and final score.",
        _tab(["Entidad", "Término", "Score", "Perfiles con el término", "Consistencia", "TF-IDF"],
             ["Entity", "Term", "Score", "Profiles with term", "Consistency", "TF-IDF"],
             filas))

    # 10 Nicho por perfil
    filas = []
    for p, nom in zip(ctx.perfiles, nombres):
        uni = tokenizar(_tema(p))
        ngs = ngramas_de_segmentos(_tema(p), 2) + ngramas_de_segmentos(_tema(p), 3)
        set_uni = set(uni)
        frec_p = Counter(uni + ngs)
        cand = [(t, f) for t, f in _mc_det(frec_p, 60) if f >= 2 and ((len(t.split()) > 1) or len(t) >= 5)]
        cand = [x for x in cand if _normalizar_clave(x[0]) not in {_normalizar_clave(g) for g in GENERICOS_ACADEMICOS}][:15]
        for rango, (t, f) in enumerate(cand, 1):
            filas.append([nom, rango, t, f, "sí" if all(w in set_uni for w in t.split()) else "—"])
    add("10", "Nicho_por_perfil", "Nichos por perfil individual", "Niches per individual profile",
        "Top 15 términos propios de cada perfil (sin fusión con los demás).",
        "Top 15 terms of each profile on its own (no merging).",
        _tab(["Perfil", "Rango", "Término", "Frecuencia", "En lemas del perfil"],
             ["Profile", "Rank", "Term", "Frequency", "In profile lemmas"],
             filas))

    # 11 Nicho principal por entidad
    filas = []
    for eid, grupos in sorted(ctx.grupos_nicho.items()):
        nom = ctx.entidades[eid]["nombre"] if eid < n_ent else f"E{eid}"
        if grupos:
            g = grupos[0]
            filas.append([nom, g[0], "; ".join(g[1][:4]), _fmt_num(g[2], 3)])
        else:
            filas.append([nom, "—", "—", "—"])
    add("11", "Nicho_principal_entidad", "Nicho principal por entidad", "Main niche per entity",
        "El nicho de conocimiento principal de cada entidad con sus términos de evidencia.",
        "The main knowledge niche of each entity with its evidence terms.",
        _tab(["Entidad", "Nicho principal", "Términos afines", "Score"],
             ["Entity", "Main niche", "Related terms", "Score"], filas))

    # 12 Nichos secundarios por entidad
    filas = []
    for eid, grupos in sorted(ctx.grupos_nicho.items()):
        nom = ctx.entidades[eid]["nombre"] if eid < n_ent else f"E{eid}"
        for r, g in enumerate(grupos[1:6], 2):
            filas.append([nom, r, g[0], "; ".join(g[1][:4]), _fmt_num(g[2], 3)])
    add("12", "Nichos_secundarios_entidad", "Nichos secundarios por entidad", "Secondary niches per entity",
        "Temas afines al nicho principal, agrupados por co-ocurrencia en los perfiles.",
        "Topics related to the main niche, grouped by co-occurrence in profiles.",
        _tab(["Entidad", "Rango", "Nicho", "Términos afines", "Score"],
             ["Entity", "Rank", "Niche", "Related terms", "Score"], filas))

    # 13 Consistencia de términos
    filas = []
    for t, d in _mc_det(ctx.docs_global, 60):
        if d >= 2 and ((len(t.split()) > 1) or len(t) >= 5):
            ents = []
            for eid, pss in ctx.por_entidad.items():
                cuantos = sum(1 for p in pss if all(w in set(tokenizar(_tema(p))) for w in t.split()))
                if cuantos:
                    ents.append(f"{ctx.entidades[eid]['nombre']}: {cuantos}/{len(pss)}")
            filas.append([t, d, n_per, _pct(d / max(1, n_per)), "; ".join(ents[:4])])
    add("13", "Consistencia_terminos", "Consistencia de términos entre perfiles", "Term consistency across profiles",
        "En cuántos perfiles aparece cada término: la evidencia central del nicho.",
        "How many profiles contain each term: the core evidence of the niche.",
        _tab(["Término", "Perfiles con el término", "Total perfiles", "% perfiles", "Presencia por entidad"],
             ["Term", "Profiles with term", "Total profiles", "% profiles", "Presence per entity"],
             filas))

    # 14 Términos distintivos (multi-entidad) [v1.6.2: entre personas, solo si se eligió comparar]
    filas, omit14 = [], ""
    if n_ent >= 2 and not _comparar_autores_ctx(ctx) and _n_autores_ctx(ctx) >= 2:
        omit14 = ("comparación entre autores no solicitada / author comparison not requested "
                  "(--comparar-autores si / --compare-authors yes)")
    elif n_ent >= 2:
        for eid, filas_ent in sorted(ctx.nichos_ent.items()):
            nom = ctx.entidades[eid]["nombre"]
            otros = [f for j, fs in ctx.nichos_ent.items() if j != eid for f in fs]
            otros_t = {f["termino"] for f in otros}
            propio = [f for f in filas_ent if f["termino"] not in otros_t][:8]
            for f in propio:
                filas.append([nom, f["termino"], _fmt_num(f["score"], 3), "exclusivo", "resto de entidades"])
        if not filas:
            omit14 = "ningún término es exclusivo de una sola entidad"
    else:
        omit14 = "requiere 2 o más entidades"
    add("14", "Terminos_distintivos", "Términos distintivos por entidad", "Distinctive terms per entity",
        "Términos del nicho que SOLO aparecen en una entidad: especialización diferencial.",
        "Niche terms appearing ONLY in one entity: differential specialization.",
        _tab(["Entidad", "Término", "Score", "Exclusividad", "Comparado con"],
             ["Entity", "Term", "Score", "Exclusiveness", "Compared with"],
             filas), motivo=omit14)

    # 15-16 Co-ocurrencia
    if ctx.cooc_terms and len(ctx.cooc_terms) >= 2:
        filas = [[ctx.cooc_terms[i]] + [v for v in ctx.cooc_mat[i]] for i in range(len(ctx.cooc_terms))]
        add("15", "Coocurrencia_matriz", "Matriz de co-ocurrencia", "Co-occurrence matrix",
            "Documentos que comparten cada par de términos top.",
            "Documents sharing each top term pair.",
            _tab(["Término"] + [t[:18] for t in ctx.cooc_terms],
                 ["Term"] + [t[:18] for t in ctx.cooc_terms], filas))
        pares = []
        for i in range(len(ctx.cooc_terms)):
            for j in range(i + 1, len(ctx.cooc_terms)):
                if ctx.cooc_mat[i][j] > 0:
                    pares.append((ctx.cooc_terms[i], ctx.cooc_terms[j], ctx.cooc_mat[i][j]))
        pares.sort(key=lambda x: (-x[2], x[0], x[1]))
        filas = [[a, b, c, _pct(c / max(1, n_per))] for a, b, c in pares[:30]]
        add("16", "Coocurrencia_pares", "Pares de co-ocurrencia", "Co-occurrence pairs",
            "Los pares de términos que más documentos comparten.",
            "Term pairs sharing the most documents.",
            _tab(["Término A", "Término B", "Co-ocurrencias", "% documentos"],
                 ["Term A", "Term B", "Co-occurrences", "% documents"], filas))
    else:
        add("15", "Coocurrencia_matriz", "Matriz de co-ocurrencia", "Co-occurrence matrix", "", "", None,
            motivo="vocabulario insuficiente")
        add("16", "Coocurrencia_pares", "Pares de co-ocurrencia", "Co-occurrence pairs", "", "", None,
            motivo="vocabulario insuficiente")

    # 17-18 Temas
    if ctx.temas:
        filas = []
        for i, (terms, peso) in enumerate(ctx.temas, 1):
            for t in terms:
                filas.append([i, t, _fmt_num(peso, 2)])
            filas.append([i, "— (peso del tema)", _fmt_num(peso, 2)])
        add("17", "Temas", f"Temas del corpus ({ctx.temas_via})", f"Corpus themes ({ctx.temas_via})",
            "Temas detectados y sus términos representativos.",
            "Detected themes and their representative terms.",
            _tab(["Tema", "Término", "Peso"], ["Theme", "Term", "Weight"], filas))
        filas = []
        for i, nom in enumerate(nombres):
            toks = set(ctx.docs_tokens[i]) if i < len(ctx.docs_tokens) else set()
            mejor, peso = "—", 0.0
            for ti, (terms, w) in enumerate(ctx.temas, 1):
                ca = sum(1 for t in terms if t in toks)
                if ca > peso:
                    mejor, peso = f"Tema {ti} ({ca}/{len(terms)})", ca
            filas.append([nom, mejor, _fmt_num(peso, 0)])
        add("18", "Tema_por_perfil", "Tema dominante por perfil", "Dominant theme per profile",
            "Tema mejor representado en cada perfil.",
            "Best represented theme in each profile.",
            _tab(["Perfil", "Tema dominante", "Términos del tema presentes"],
                 ["Profile", "Dominant theme", "Theme terms present"], filas))
    else:
        add("17", "Temas", "Temas del corpus", "Corpus themes", "", "", None, motivo="vocabulario insuficiente")
        add("18", "Tema_por_perfil", "Tema dominante por perfil", "Dominant theme per profile", "", "", None,
            motivo="vocabulario insuficiente")

    # 19-20 Taxonomías
    for clave, tid, nom_es, nom_en in (("unesco", "19", "Mapeo UNESCO", "UNESCO mapping"),
                                       ("fr", "20", "Mapeo Fields of Research", "Fields of Research mapping")):
        mapa = ctx.unesco if clave == "unesco" else ctx.fr
        filas = []
        for eid, cats in sorted(mapa.items()):
            nom = ctx.entidades[eid]["nombre"] if eid < n_ent else f"E{eid}"
            if not cats:
                filas.append([nom, "—", "—", "—", "—"])
            for cod, n1, n2, sc, ev in cats:
                filas.append([nom, cod, f"{n1} / {n2}", _pct(sc), "; ".join(ev[:3])])
        if clave == "unesco":
            add(tid, "Mapeo_UNESCO", nom_es, nom_en,
                "Categorías UNESCO (CCDE 2020) con evidencia en los nichos de cada entidad.",
                "UNESCO categories (CCDE 2020) with evidence in each entity's niches.",
                _tab(["Entidad", "Código", "Categoría", "Peso", "Términos de evidencia"],
                     ["Entity", "Code", "Category", "Weight", "Evidence terms"], filas))
        else:
            add(tid, "Mapeo_FR", nom_es, nom_en,
                "Divisiones ANZSRC Fields of Research con evidencia en los nichos.",
                "ANZSRC Fields of Research divisions with niche evidence.",
                _tab(["Entidad", "Código", "División", "Peso", "Términos de evidencia"],
                     ["Entity", "Code", "Division", "Weight", "Evidence terms"], filas))

    # 21 Diversidad por perfil
    filas = []
    for p, nom in zip(ctx.perfiles, nombres):
        d = ctx.div_perfil.get(p.uid, {})
        filas.append([nom, d.get("tokens", 0), d.get("tipos", 0), _fmt_num(d.get("ttr", 0), 3),
                      _fmt_num(d.get("shannon", 0), 3), _fmt_num(d.get("simpson", 0), 3),
                      _fmt_num(d.get("gini", 0), 3)])
    add("21", "Diversidad_lexica_perfil", "Diversidad léxica por perfil", "Lexical diversity per profile",
        "Riqueza y concentración léxica de cada perfil (TTR, Shannon, Simpson).",
        "Lexical richness and concentration of each profile (TTR, Shannon, Simpson).",
        _tab(["Perfil", "Tokens", "Tipos", "TTR", "Shannon", "Simpson", "Gini-Simpson"],
             ["Profile", "Tokens", "Types", "TTR", "Shannon", "Simpson", "Gini-Simpson"], filas))

    # 22 Diversidad por entidad
    filas = []
    for eid, d in sorted(ctx.div_ent.items()):
        nom = ctx.entidades[eid]["nombre"] if eid < n_ent else f"E{eid}"
        filas.append([nom, d.get("terminos", 0), _fmt_num(d.get("shannon", 0), 3),
                      _fmt_num(d.get("simpson", 0), 3), _fmt_num(d.get("dominancia", 0), 3)])
    add("22", "Diversidad_por_entidad", "Diversidad de nichos por entidad", "Niche diversity per entity",
        "Cuántos nichos distintos y cómo de concentrados tiene cada entidad.",
        "How many distinct niches and how concentrated each entity is.",
        _tab(["Entidad", "Términos del nicho", "Shannon", "Simpson", "Dominancia del nicho 1"],
             ["Entity", "Niche terms", "Shannon", "Simpson", "Dominance of niche 1"], filas))

    # 23 Riqueza de vocabulario
    filas = []
    for p, nom in zip(ctx.perfiles, nombres):
        toks = tokenizar(_tema(p))
        filas.append([nom, len(set(toks)), len(set(ngramas(toks, 2))), len(set(ngramas(toks, 3))),
                      len(toks) + len(ngramas(toks, 2)) + len(ngramas(toks, 3))])
    add("23", "Riqueza_vocabulario", "Riqueza de vocabulario por perfil", "Vocabulary richness per profile",
        "Tamaño del vocabulario propio de cada perfil por nivel de n-grama.",
        "Size of each profile's own vocabulary per n-gram level.",
        _tab(["Perfil", "Unigramas únicos", "Bigramas únicos", "Trigramas únicos", "Términos totales"],
             ["Profile", "Unique unigrams", "Unique bigrams", "Unique trigrams", "Total terms"], filas))

    # 24 Longitudes
    filas = []
    for p, nom in zip(ctx.perfiles, nombres):
        t = p.texto
        filas.append([nom, len(t), len(tokenizar(t, lematizar=False)), t.count("\n") + 1,
                      len(re.findall(r"[.!?;]\s", t)) + 1 if t else 0])
    add("24", "Longitudes_perfiles", "Longitudes de los perfiles", "Profile lengths",
        "Tamaño de cada perfil: caracteres, palabras, líneas y frases.",
        "Size of each profile: characters, words, lines and sentences.",
        _tab(["Perfil", "Caracteres", "Palabras", "Líneas", "Frases"],
             ["Profile", "Characters", "Words", "Lines", "Sentences"], filas))

    # 25 Idiomas
    filas = []
    for p, nom in zip(ctx.perfiles, nombres):
        filas.append([nom, p.idioma])
    cnt_id = Counter(p.idioma for p in ctx.perfiles)
    for idi, c in _mc_det(cnt_id):
        filas.append(["— TOTAL " + str(c) + " —", idi])
    add("25", "Idiomas_detectados", "Idiomas detectados", "Detected languages",
        "Idioma de cada perfil (ES/EN/mixto por stopwords).",
        "Language of each profile (ES/EN/mixed by stopwords).",
        _tab(["Perfil", "Idioma"], ["Profile", "Language"], filas))

    # 26-27 Similitudes
    _sin_comp = (not _comparar_autores_ctx(ctx)) and _n_autores_ctx(ctx) >= 2
    _motivo_sin_comp = ("comparación entre autores no solicitada / author comparison not requested "
                        "(--comparar-autores si / --compare-authors yes)")
    if ctx.jac_mat and n_per >= 2:
        filas = [[nombres[i]] + [round(v, 3) for v in ctx.jac_mat[i]] for i in range(n_per)]
        add("26", "Overlap_Jaccard", "Solapamiento Jaccard entre perfiles", "Jaccard overlap between profiles",
            "Proporción de términos compartidos entre cada par de perfiles.",
            "Proportion of shared terms between profile pairs.",
            _tab(["Perfil"] + nombres, ["Profile"] + nombres, filas))
    else:
        add("26", "Overlap_Jaccard", "Solapamiento Jaccard entre perfiles", "Jaccard overlap between profiles",
            "", "", None, motivo=_motivo_sin_comp if _sin_comp else "requiere 2 o más perfiles")
    if ctx.sim_mat and n_per >= 2:
        filas = [[nombres[i]] + [round(v, 3) for v in ctx.sim_mat[i]] for i in range(n_per)]
        add("27", "Similitud_coseno", "Similitud coseno entre perfiles", "Cosine similarity between profiles",
            f"Similitud de los perfiles como vectores (vía {ctx.emb_info['via'] if ctx.emb_info else ctx.via_tfidf}).",
            f"Similarity of profile vectors (via {ctx.emb_info['via'] if ctx.emb_info else ctx.via_tfidf}).",
            _tab(["Perfil"] + nombres, ["Profile"] + nombres, filas))
    else:
        add("27", "Similitud_coseno", "Similitud coseno entre perfiles", "Cosine similarity between profiles",
            "", "", None, motivo=_motivo_sin_comp if _sin_comp else "requiere 2 o más perfiles")

    # 28 Vecinos semánticos (embeddings)
    if ctx.emb_info and ctx.vecinos:
        filas = [[a, b, round(s, 3)] for a, b, s in ctx.vecinos]
        add("28", "Vecinos_semanticos", "Vecinos semánticos (embeddings)", "Semantic neighbours (embeddings)",
            f"Vecino más cercano de cada documento vía {ctx.emb_info['via']} ({ctx.emb_info['modelo']}).",
            f"Nearest neighbour of each document via {ctx.emb_info['via']} ({ctx.emb_info['modelo']}).",
            _tab(["Documento", "Vecino más cercano", "Similitud"], ["Document", "Nearest neighbour", "Similarity"], filas))
    else:
        add("28", "Vecinos_semanticos", "Vecinos semánticos (embeddings)", "Semantic neighbours (embeddings)",
            "", "", None, motivo="embeddings no disponibles (similitud TF-IDF)")

    # 29 Tendencias anuales
    if ctx.anios and sum(ctx.anios.values()) >= 3:
        anios_ord = sorted(ctx.anios)
        filas = [[a, ctx.anios[a]] for a in anios_ord]
        add("29", "Tendencias_anuales", "Producción por año (obras recuperadas)", "Production by year (retrieved works)",
            "Obras con año recuperadas de las fuentes por año de publicación.",
            "Works with a year retrieved from sources per publication year.",
            _tab(["Año", "Obras"], ["Year", "Works"], filas))
    else:
        add("29", "Tendencias_anuales", "Producción por año", "Production by year", "", "", None,
            motivo="las fuentes no aportaron años suficientes")

    # 30 Producción por fuente
    filas = []
    cnt_obras = Counter()
    for p in ctx.perfiles:
        cnt_obras[p.fuente] += len(p.obras)
    for fuente in FUENTES_VALIDAS:
        if cnt_obras.get(fuente):
            anios_f = sorted({int(o[1]) for p in ctx.perfiles if p.fuente == fuente for o in p.obras
                              if str(o[1] or "").isdigit()})
            filas.append([_ETIQUETA_FUENTE[fuente], cnt_obras[fuente],
                          anios_f[0] if anios_f else "—", anios_f[-1] if anios_f else "—"])
    if filas:
        add("30", "Produccion_por_fuente", "Obras recuperadas por fuente", "Works retrieved per source",
            "Metadatos de obras aportados por cada fuente.",
            "Work metadata provided by each source.",
            _tab(["Fuente", "Obras recuperadas", "Año inicial", "Año final"],
                 ["Source", "Works retrieved", "First year", "Last year"], filas))
    else:
        add("30", "Produccion_por_fuente", "Obras recuperadas por fuente", "Works retrieved per source", "", "", None,
            motivo="ninguna fuente aportó metadatos de obras")

    # 31 Autores de institución
    if any(p.autores_institucion for p in ctx.perfiles):
        filas = []
        for p in ctx.perfiles:
            if p.autores_institucion:
                for a in p.autores_institucion[:25]:
                    filas.append([p.etiqueta, a])
        add("31", "Autores_institucion", "Autores de las instituciones", "Institution authors",
            "Autores recuperados de cada institución (OpenAlex, top por citas).",
            "Authors retrieved per institution (OpenAlex, top by citations).",
            _tab(["Institución", "Autor"], ["Institution", "Author"], filas))
    else:
        add("31", "Autores_institucion", "Autores de las instituciones", "Institution authors", "", "", None,
            motivo="sin fuentes institucionales con autores")

    # 32 Nichos institucionales (masa crítica)
    nichos_inst = _nichos_institucion(ctx)
    if nichos_inst:
        filas = [[t, n, _pct(n / max(1, n_ent)), "; ".join(tr[:4])]
                 for t, n, tr in nichos_inst[:15]]
        add("32", "Nichos_institucion", "Nichos institucionales (masa crítica)", "Institutional niches (critical mass)",
            "Temas donde convergen varios autores de las instituciones.",
            "Topics where several institution authors converge.",
            _tab(["Tema", "Autores implicados", "% entidades", "Términos"],
                 ["Topic", "Authors involved", "% entities", "Terms"], filas))
    else:
        add("32", "Nichos_institucion", "Nichos institucionales (masa crítica)", "Institutional niches (critical mass)", "", "", None,
            motivo="requiere instituciones con autores recuperados")

    # 33 Cobertura taxonómica
    filas = []
    for eid in sorted(ctx.unesco):
        nom = ctx.entidades[eid]["nombre"] if eid < n_ent else f"E{eid}"
        u, f = ctx.unesco.get(eid, []), ctx.fr.get(eid, [])
        filas.append([nom, len(u), _pct(sum(c[3] for c in u)), len(f), _pct(sum(c[3] for c in f))])
    add("33", "Cobertura_taxonomica", "Cobertura taxonómica por entidad", "Taxonomy coverage per entity",
        "Cuánta evidencia de los nichos queda clasificada en cada taxonomía.",
        "How much niche evidence is classified in each taxonomy.",
        _tab(["Entidad", "Categorías UNESCO", "Peso UNESCO", "Divisiones FR", "Peso FR"],
             ["Entity", "UNESCO categories", "UNESCO weight", "FR divisions", "FR weight"], filas))

    # 34 KPIs globales
    top_global = _mc_det(ctx.tfid_global, 1)
    nd = _nicho_demostrado(ctx)
    kpi_filas = [
        ["Perfiles analizados / Profiles analysed", n_per],
        ["Entidades detectadas / Detected entities", n_ent],
        ["Modo / Mode", _MODO_LLANO.get(ctx.modo, ctx.modo)],
        ["Coautores detectados / Detected co-authors",
         len({c for e in ctx.por_entidad for c in _coautores_entidad(ctx, e, tope=200)})],
        ["Términos únicos del corpus / Unique corpus terms", len(ctx.vocab_global)],
        ["Ocurrencias de términos / Term occurrences", sum(ctx.vocab_global.values())],
        ["Nicho más fuerte / Strongest niche",
         (ctx.entidades[nd[0]]["nombre"] + ": " + nd[1]) if nd else
         _SIN_NICHO + (" (término frecuente: " + ctx.grupos_nicho[0][0][0] + ")" if ctx.grupos_nicho.get(0) else "")],
        ["Score del nicho más fuerte / Strongest niche score", _fmt_num(nd[2], 3) if nd else "—"],
        ["Términos de nicho global / Global niche term",
         top_global[0][0] if top_global else "—"],
        ["Diversidad media (Shannon) / Mean diversity (Shannon)",
         _fmt_num(sum(d.get("shannon", 0) for d in ctx.div_perfil.values()) / max(1, len(ctx.div_perfil)), 3)],
        ["Vía TF-IDF / TF-IDF route", ctx.via_tfidf],
        ["Vía embeddings / Embeddings route", ctx.emb_info["via"] if ctx.emb_info else "ninguna"],
        ["Tablas generadas / Generated tables", sum(1 for _ in T) + 1],
        ["Idioma del análisis / Analysis language", "bilingüe ES/EN"],
    ]
    add("34", "KPIs_globales", "Indicadores globales", "Global KPIs",
        "Resumen de los indicadores clave de la corrida.",
        "Key indicators of the run.",
        _tab(["Indicador", "Valor"], ["Indicator", "Value"], kpi_filas))

    # 35 Calidad de datos
    filas = []
    for p, nom in zip(ctx.perfiles, nombres):
        tiene_nom = 1 if p.nombre_detectado else 0
        tiene_afil = 1 if p.afiliaciones else 0
        tiene_obras = 1 if p.obras else 0
        texto_ok = 1 if len(p.texto) >= _MIN_CHARS else 0
        comp = (tiene_nom + tiene_afil + tiene_obras + texto_ok) / 4
        filas.append([nom, tiene_nom, tiene_afil, tiene_obras, texto_ok, _pct(comp),
                      "SUFICIENTE" if texto_ok else "TEXTO INSUFICIENTE"])
    add("35", "Calidad_datos", "Calidad de los datos por perfil", "Data quality per profile",
        "Completitud de cada perfil (nombre, afiliación, obras, texto).",
        "Completeness of each profile (name, affiliation, works, text).",
        _tab(["Perfil", "Nombre", "Afiliación", "Obras", "Texto", "Completitud", "Veredicto"],
             ["Profile", "Name", "Affiliation", "Works", "Text", "Completeness", "Verdict"], filas))

    # 36 Errores y avisos
    filas = [[i + 1, t, f, m[:180], n] for i, (t, f, m, n) in enumerate(ctx.errores)]
    if not filas:
        filas = [[1, "corrida", "—", "(sin avisos en esta corrida / no warnings in this run)", "info"]]
    add("36", "Errores_avisos", "Errores y avisos de la corrida", "Run errors and warnings",
        "Todos los avisos registrados durante la adquisición y el análisis.",
        "All warnings registered during acquisition and analysis.",
        _tab(["N.º", "Ámbito", "Fuente/Entidad", "Mensaje", "Nivel"],
             ["No.", "Scope", "Source/Entity", "Message", "Level"], filas))

    # 37-38 Comparativa entre entidades [v1.6.2: entre personas, solo si se eligió comparar]
    if n_ent >= 2 and not _comparar_autores_ctx(ctx) and _n_autores_ctx(ctx) >= 2:
        _mot = ("comparación entre autores no solicitada / author comparison not requested "
                "(--comparar-autores si / --compare-authors yes)")
        add("37", "Comparativa_entidades", "Comparativa de nichos entre entidades", "Niche comparison across entities", "", "", None, motivo=_mot)
        add("38", "Delta_entre_entidades", "Diferencia de score entre entidades", "Score difference across entities", "", "", None, motivo=_mot)
    elif n_ent >= 2:
        terminos_top = []
        for eid, fs in ctx.nichos_ent.items():
            for f in fs[:8]:
                if f["termino"] not in terminos_top:
                    terminos_top.append(f["termino"])
        cab_extra = [ctx.entidades[e]["nombre"] for e in sorted(ctx.nichos_ent)]
        filas = []
        for t in terminos_top[:25]:
            fila = [t]
            for eid in sorted(ctx.nichos_ent):
                sc = next((f["score"] for f in ctx.nichos_ent[eid] if f["termino"] == t), 0.0)
                fila.append(_fmt_num(sc, 3))
            fila.append(cab_extra[max(range(len(cab_extra)), key=lambda i: float(fila[i + 1] or 0))] if any(float(x or 0) for x in fila[1:]) else "—")
            filas.append(fila)
        add("37", "Comparativa_entidades", "Comparativa de nichos entre entidades", "Niche comparison across entities",
            "Score de cada término de nicho en cada entidad (0 = ausente).",
            "Score of each niche term in each entity (0 = absent).",
            _tab(["Término"] + cab_extra + ["Mejor entidad"], ["Term"] + cab_extra + ["Best entity"], filas))
        filas = []
        for t in terminos_top[:20]:
            scores = {eid: next((f["score"] for f in ctx.nichos_ent[eid] if f["termino"] == t), 0.0)
                      for eid in ctx.nichos_ent}
            mx = max(scores, key=lambda e: (scores[e], -e))
            mn = min(scores, key=lambda e: (scores[e], -e))
            delta = scores[mx] - scores[mn]
            filas.append([t, ctx.entidades[mx]["nombre"], _fmt_num(scores[mx], 3),
                          ctx.entidades[mn]["nombre"], _fmt_num(scores[mn], 3), _fmt_num(delta, 3)])
        add("38", "Delta_entre_entidades", "Diferencia de score entre entidades", "Score difference across entities",
            "Para cada término: entidad con mayor score, con menor y su diferencia.",
            "For each term: highest-score entity, lowest and their difference.",
            _tab(["Término", "Entidad máxima", "Score máx.", "Entidad mínima", "Score mín.", "Δ"],
                 ["Term", "Max entity", "Max score", "Min entity", "Min score", "Δ"], filas))
    else:
        add("37", "Comparativa_entidades", "Comparativa de nichos entre entidades", "Niche comparison across entities", "", "", None,
            motivo="requiere 2 o más entidades")
        add("38", "Delta_entre_entidades", "Diferencia de score entre entidades", "Score difference across entities", "", "", None,
            motivo="requiere 2 o más entidades")

    # 39 Replicabilidad
    filas = [
        ["Script", f"{NOMBRE_APP} v{VERSION}"],
        ["Fecha de ejecución / Run date", f"{ctx.cfg.t_inicio:%Y-%m-%d %H:%M:%S}"],
        ["Modo / Mode", ctx.modo],
        ["Comparar autores / Author comparison",
         _estado_opcion(ctx, "comparar_autores")],
        ["Áreas comunes / Common areas",
         _estado_opcion(ctx, "explorar_areas_comunes")],
        ["Tareas entre varios / Joint tasks",
         _estado_opcion(ctx, "tareas_entre_varios")],
        ["Perfiles / Profiles", n_per],
        ["Entidades / Entities", n_ent],
        ["Hash del corpus / Corpus hash", _hash_texto("‖".join(p.texto for p in ctx.perfiles), 16)],
        ["Top T (parámetro) / Top T (parameter)", ctx.cfg.top],
        ["Temas (parámetro) / Themes (parameter)", ctx.cfg.temas],
        ["Embeddings / Embeddings", ctx.emb_info["via"] if ctx.emb_info else "ninguno"],
        ["Desempate / Tie-breaking", "_mc_det determinista (frecuencia, alfabético)"],
    ]
    add("39", "Replicabilidad_parametros", "Replicabilidad de la corrida", "Run reproducibility",
        "Parámetros y huellas para reproducir la corrida.",
        "Parameters and fingerprints to reproduce the run.",
        _tab(["Parámetro", "Valor"], ["Parameter", "Value"], filas))

    # 40 Info de embeddings
    if ctx.emb_info:
        e = ctx.emb_info
        filas = [["Vía / Route", e["via"]], ["Modelo / Model", e.get("modelo", "")],
                 ["Documentos embebidos / Embedded documents", f"{e.get('documentos_ok', 0)}/{len(ctx.perfiles)}"],
                 ["Bloques procesados / Processed blocks", e.get("bloques", 0)],
                 ["Cobertura / Coverage", _pct(e.get("cobertura", 0))],
                 ["Dimensión / Dimension", e.get("dim", 0)],
                 ["Caché en disco / Disk cache", str(CACHE_EMB_DIR)]]
        add("40", "Info_embeddings", "Información de embeddings", "Embeddings information", "", "",
            _tab(["Campo", "Valor"], ["Field", "Value"], filas))
    else:
        add("40", "Info_embeddings", "Información de embeddings", "Embeddings information", "", "", None,
            motivo="embeddings no disponibles en esta corrida")

    # 41 Radar (datos de la gráfica)
    filas = []
    cats_uni = []
    for eid in sorted(ctx.unesco):
        for cod, n1, n2, sc, ev in ctx.unesco.get(eid, []):
            if cod not in [c[0] for c in cats_uni]:
                cats_uni.append((cod, f"{cod} {n1}"))
    for cod, nom in cats_uni[:12]:
        fila = [nom]
        for eid in sorted(ctx.unesco):
            sc = next((c[3] for c in ctx.unesco[eid] if c[0] == cod), 0.0)
            fila.append(_fmt_num(sc, 3))
        filas.append(fila)
    if filas:
        cabs = ["Categoría"] + [ctx.entidades[e]["nombre"] for e in sorted(ctx.unesco)]
        add("41", "Radar_datos_taxonomia", "Datos del radar taxonómico", "Taxonomy radar data",
            "Peso de cada categoría por entidad (los datos de la gráfica radar).",
            "Weight of each category per entity (the radar chart data).",
            _tab(cabs, cabs, filas))
    else:
        add("41", "Radar_datos_taxonomia", "Datos del radar taxonómico", "Taxonomy radar data", "", "", None,
            motivo="sin evidencia taxonómica")

    # 42 Manifiesto de ficheros
    filas = []
    for fch, tipo in ctx.ficheros:
        try:
            tam = Path(fch).stat().st_size
        except Exception:  # noqa: BLE001
            tam = 0
        filas.append([Path(fch).name, tipo, tam])
    add("42", "Manifiesto_ficheros", "Manifiesto de ficheros generados", "Generated file manifest",
        "Todos los ficheros escritos por la corrida y su tamaño.",
        "All files written by the run and their size.",
        _tab(["Fichero", "Tipo", "Bytes"], ["File", "Type", "Bytes"], filas))

    # 43 Cronología de términos del nicho [V1-C]
    filas = []
    for eid in sorted(ctx.crono):
        info = ctx.crono.get(eid) or {}
        nom = ctx.entidades[eid]["nombre"] if eid < n_ent else f"E{eid}"
        for term, serie in info.get("matriz", {}).items():
            anios_t = sorted(serie)
            pico = max(serie, key=lambda a: (serie[a], -a))
            filas.append([nom, term, anios_t[0], pico, serie[pico], anios_t[-1],
                          sum(serie.values()), _tendencia_serie(serie)])
    if filas:
        add("43", "Cronologia_terminos", "Cronología de los conceptos del nicho", "Chronology of niche concepts",
            "Primer año, año pico, último año y tendencia de cada término del nicho en los títulos fechados.",
            "First year, peak year, last year and trend of each niche term in dated titles.",
            _tab(["Entidad", "Término", "Primer año", "Año pico", "Obras en el pico", "Último año", "Menciones", "Tendencia"],
                 ["Entity", "Term", "First year", "Peak year", "Works at peak", "Last year", "Mentions", "Trend"],
                 filas))
    else:
        add("43", "Cronologia_terminos", "Cronología de los conceptos del nicho", "Chronology of niche concepts", "", "", None,
            motivo="las fuentes no aportaron obras con año (la cronología necesita metadatos fechados)")

    # 44 Fases cronológicas [V1-C]
    filas = []
    for eid in sorted(ctx.crono):
        info = ctx.crono.get(eid) or {}
        nom = ctx.entidades[eid]["nombre"] if eid < n_ent else f"E{eid}"
        for i, f in enumerate(info.get("fases", [])):
            dominantes = ", ".join(t for t, _ in _mc_det(f["terminos"], 5))
            div = (_fmt_num(info["divergencias"][i - 1], 2) if 0 < i and i - 1 < len(info["divergencias"]) else "—")
            filas.append([nom, i + 1, f"{f['inicio']}–{f['fin']}", f["n"], dominantes, div])
    if filas:
        add("44", "Fases_cronologicas", "Fases cronológicas del nicho", "Chronological phases of the niche",
            "Producción agrupada en fases por terciles cronológicos, con términos dominantes y divergencia "
            "(1 − Jaccard) entre fases consecutivas: valores altos indican un giro temático.",
            "Production grouped into phases by chronological tertiles, with dominant terms and divergence "
            "(1 − Jaccard) between consecutive phases: high values indicate a thematic shift.",
            _tab(["Entidad", "Fase", "Período", "Obras", "Términos dominantes", "Divergencia con la anterior"],
                 ["Entity", "Phase", "Period", "Works", "Dominant terms", "Divergence vs previous"],
                 filas))
    else:
        add("44", "Fases_cronologicas", "Fases cronológicas del nicho", "Chronological phases of the niche", "", "", None,
            motivo="requiere al menos 6 obras con año")

    # 45 Definiciones de los conceptos clave [V1-L]
    filas = []
    for eid in sorted(ctx.llm_defs):
        dato = ctx.llm_defs.get(eid) or {}
        nom = ctx.entidades[eid]["nombre"] if eid < n_ent else f"E{eid}"
        for d in (dato.get("definiciones") or [])[:8]:
            if isinstance(d, dict) and d.get("concepto"):
                filas.append([nom, d.get("concepto"), d.get("definicion_es", ""), d.get("definicion_en", ""),
                              d.get("rol_en_nicho_es", ""), d.get("rol_en_nicho_en", "")])
    if filas:
        add("45", "Definiciones_nicho", "Definiciones de los conceptos clave (LLM)", "Key concept definitions (LLM)",
            "Definición breve de cada concepto central del nicho y su papel en la obra del autor, "
            "generada por el motor LLM configurado y sujeta a verificación humana.",
            "Short definition of each core niche concept and its role in the author's work, generated by "
            "the configured LLM engine and subject to human verification.",
            _tab(["Entidad", "Concepto", "Definición (ES)", "Definition (EN)", "Rol en el nicho (ES)", "Role in the niche (EN)"],
                 ["Entity", "Concept", "Definition (ES)", "Definition (EN)", "Role in the niche (ES)", "Role in the niche (EN)"],
                 filas))
    else:
        add("45", "Definiciones_nicho", "Definiciones de los conceptos clave (LLM)", "Key concept definitions (LLM)", "", "", None,
            motivo="requiere motor LLM con API Key (--llm … o el campo «Motor LLM» del GUI)")

    # 46 Aportes del autor [V1-L]
    filas = []
    for eid in sorted(ctx.llm_aportes):
        dato = ctx.llm_aportes.get(eid) or {}
        for a in (dato.get("aportes") or [])[:14]:
            if isinstance(a, dict) and (a.get("obra") or a.get("aporte_es")):
                filas.append([a.get("anio", ""), a.get("obra", ""), a.get("aporte_es", ""),
                              a.get("aporte_en", ""), a.get("tipo", "")])
    if filas:
        add("46", "Aportes_autor", "Aportes del autor por obra (LLM)", "Author contributions per work (LLM)",
            "Contribución inferida de cada obra representativa por el motor LLM configurado, "
            "con su tipo (teórico, metodológico, aplicado, revisión); sujeta a verificación humana.",
            "Contribution inferred per representative work by the configured LLM engine, with its type "
            "(theoretical, methodological, applied, review); subject to human verification.",
            _tab(["Año", "Obra", "Aporte (ES)", "Contribution (EN)", "Tipo"],
                 ["Year", "Work", "Contribution (ES)", "Contribution (EN)", "Type"],
                 filas))
    else:
        add("46", "Aportes_autor", "Aportes del autor por obra (LLM)", "Author contributions per work (LLM)", "", "", None,
            motivo="requiere motor LLM con API Key (--llm … o el campo «Motor LLM» del GUI)")

    # 47 Veredicto del nicho [V1-J] — una fila por entidad evaluada (los cuatro regímenes)
    filas = []
    for eid in sorted(ctx.veredictos):
        v = ctx.veredictos.get(eid) or {}
        datos = ctx.veredicto_datos.get(eid) or {}
        sel = datos.get("selectividad") if isinstance(datos.get("selectividad"), dict) else {}
        tray = datos.get("trayectoria") if isinstance(datos.get("trayectoria"), dict) else {}
        nom = ctx.entidades[eid]["nombre"] if eid < n_ent else f"E{eid}"
        filas.append([nom, v.get("regimen", ctx.modo), v.get("veredicto", ""),
                      _si_no(v.get("condicion_continuidad")), _si_no(v.get("condicion_distincion")),
                      _si_no(v.get("condicion_impacto")), _si_no(v.get("consistencia_perfiles")),
                      _si_no(v.get("masa_critica")) if v.get("masa_critica") is not None else "—",
                      _fmt_num(v.get("si_max")), _fmt_num(sel.get("selectividad")),
                      _fmt_num(sel.get("amplitud")), _fmt_num(v.get("persistencia")),
                      _si_no(tray.get("transicion")) if tray else "—",
                      " | ".join(v.get("razones") or [])])
    if filas:
        add("47", "Veredicto_niche", "Veredicto: ¿posee realmente un nicho académico?", "Verdict: does the entity really have an academic niche?",
            "Veredicto por entidad (fuerte/moderado/emergente/débil/sin_evidencia) a partir de tres "
            "condiciones —continuidad (Callon + persistencia + Mann-Kendall), distinción (SI > 1 en "
            ">= 2 términos core y divergencia significativa) e impacto (citas del nicho > fuera) más "
            "la consistencia entre perfiles; los datos ausentes NO cuentan como evidencia y se "
            "declaran en «razones».",
            "Verdict per entity (strong/moderate/emerging/weak/no_evidence) from three conditions — "
            "continuity (Callon + persistence + Mann-Kendall), distinction (SI > 1 in >= 2 core terms "
            "and significant divergence) and impact (in-niche citations > outside) plus the "
            "consistency across profiles; missing data NEVER counts as evidence and is declared in "
            "«razones».",
            _tab(["Entidad", "Régimen", "Veredicto", "Continuidad", "Distinción", "Impacto",
                  "Consistencia perfiles", "Masa crítica (instit.)", "SI máx", "Selectividad S",
                  "Amplitud A", "Persistencia", "Transición expl.→explt.", "Razones"],
                 ["Entity", "Regime", "Verdict", "Continuity", "Distinction", "Impact",
                  "Profile consistency", "Critical mass (inst.)", "Max SI", "Selectivity S",
                  "Amplitude A", "Persistence", "Expl.→explt. transition", "Reasons"],
                 filas))
    else:
        add("47", "Veredicto_niche", "Veredicto: ¿posee realmente un nicho académico?", "Verdict: does the entity really have an academic niche?", "", "", None,
            motivo="no hubo entidades con nicho evaluable (paso 19 sin veredictos)")

    # 48 Nichos institucionales [V1-J] — SOLO si la corrida tiene entidades institucionales
    filas = []
    hay_inst = any(str(e.get("tipo", "autor")) == "institucion" for e in ctx.entidades)
    for eid in sorted(ctx.veredicto_datos):
        datos = ctx.veredicto_datos.get(eid) or {}
        conv = datos.get("convergencia")
        if not isinstance(conv, dict) or conv.get("datos_insuficientes") or not conv.get("temas"):
            continue
        nom = ctx.entidades[eid]["nombre"] if eid < n_ent else f"E{eid}"
        for f in conv["temas"]:
            filas.append([nom, f["tema"], f["autores_distintos"], _fmt_num(f["convergencia"]),
                          _si_no(f["masa_critica"]), f.get("cuadrante_callon") or "—",
                          _fmt_num(f.get("persistencia")), _si_no(f["nicho_institucional"])])
    if filas:
        add("48", "Nichos_institucionales", "Nichos institucionales (convergencia por masa crítica)", "Institutional niches (critical-mass convergence)",
            "Temas donde CONVERGEN varios autores distintos de la institución: convergencia = "
            "autores con el tema / total de autores; masa crítica si >= 3 autores y >= 20 % de la "
            "plantilla; nicho institucional requiere masa crítica + cuadrante Callon «nicho» + "
            "persistencia >= 0,6.",
            "Topics where SEVERAL DIFFERENT authors of the institution converge: convergence = "
            "authors with the topic / total authors; critical mass if >= 3 authors and >= 20 % of "
            "the staff; institutional niche requires critical mass + Callon «niche» quadrant + "
            "persistence >= 0.6.",
            _tab(["Institución", "Tema", "Autores distintos", "Convergencia", "Masa crítica",
                  "Cuadrante Callon", "Persistencia", "Veredicto"],
                 ["Institution", "Topic", "Different authors", "Convergence", "Critical mass",
                  "Callon quadrant", "Persistence", "Verdict"],
                 filas))
    else:
        add("48", "Nichos_institucionales", "Nichos institucionales (convergencia por masa crítica)", "Institutional niches (critical-mass convergence)", "", "", None,
            motivo=("no hay entidades de tipo institución en esta corrida" if not hay_inst else
                    "hay instituciones pero sin autores desglosados por tema (fuente distinta de OpenAlex)"))

    # 49 Consistencia entre perfiles [V1-J] — SOLO autores con más de un perfil
    filas = []
    for eid in sorted(ctx.veredicto_datos):
        datos = ctx.veredicto_datos.get(eid) or {}
        cons = datos.get("consistencia")
        if not isinstance(cons, dict) or not cons.get("terminos"):
            continue
        if eid < n_ent and str(ctx.entidades[eid].get("tipo", "autor")) == "institucion":
            continue
        nom = ctx.entidades[eid]["nombre"] if eid < n_ent else f"E{eid}"
        for t, frac in cons["terminos"].items():
            filas.append([nom, t, cons.get("n_perfiles"), _fmt_num(frac),
                          _fmt_num(cons.get("consistencia_global"))])
    if filas:
        add("49", "Consistencia_perfiles", "Consistencia entre perfiles del mismo autor", "Consistency across profiles of the same author",
            "Fracción de los perfiles del MISMO autor donde aparece cada término core del nicho; "
            "consistencia >= 0,6 en el conjunto es evidencia fuerte de que el nicho no es un "
            "artefacto de un solo perfil.",
            "Fraction of the SAME author's profiles where each core niche term appears; global "
            "consistency >= 0.6 is strong evidence that the niche is not a single-profile artifact.",
            _tab(["Autor", "Término core", "N.º perfiles", "Fracción de perfiles", "Consistencia global"],
                 ["Author", "Core term", "No. profiles", "Profile fraction", "Global consistency"],
                 filas))
    else:
        add("49", "Consistencia_perfiles", "Consistencia entre perfiles del mismo autor", "Consistency across profiles of the same author", "", "", None,
            motivo="no hay autores con más de un perfil en esta corrida")

    # 50 Lista completa de investigadores [v1.4.0/v1.5.0] — SOLO en corridas universitarias unificadas
    filas = []
    for i, inv in enumerate(getattr(ctx, "investigadores", []) or [], 1):
        try:
            filas.append([i, inv.get("nombre") or "", inv.get("afiliacion") or "",
                          inv.get("fuentes") or "—", inv.get("orcid") or "",
                          int(inv.get("citas") or 0), int(inv.get("obras") or 0),
                          inv.get("estado") or "lista",
                          inv.get("verificacion") or inv.get("motivo_exclusion") or "—"])
        except Exception:  # noqa: BLE001
            continue
    if filas:
        add("50", "Lista_investigadores", "Lista completa de investigadores de la universidad", "Complete university researcher list",
            "TODOS los investigadores hallados al recorrer TODAS LAS PÁGINAS de la búsqueda "
            "institucional (Google Académico y/o OpenAlex y/o ORCID por afiliación), con las fuentes "
            "unificadas de cada persona (Google Académico, ResearchGate, ORCID, OpenAlex), su ORCID, "
            "citas, obras y si su perfil se descargó completo («ok») o solo quedó listado («lista»). "
            "«Obras» recoge las obras CONOCIDAS de las fuentes consultadas; 0 puede significar que el "
            "registro no tiene obras públicas o que sus obras no se contaron. El PDF muestra las primeras "
            "110 filas; la lista íntegra está en el CSV y en el Excel.",
            "EVERY researcher found while traversing EVERY page of the institutional search (Google "
            "Scholar and/or OpenAlex and/or ORCID by affiliation), with each person's unified sources "
            "(Google Scholar, ResearchGate, ORCID, OpenAlex), ORCID, citations, works and whether the "
            "full profile was downloaded («ok») or only listed («lista»). «Works» holds the works KNOWN "
            "from the consulted sources; 0 may mean the record has no public works or that its works "
            "were not counted. The PDF shows the first 110 rows; the complete list is in the CSV and "
            "the Excel workbook.",
            _tab(["N.º", "Investigador", "Afiliación", "Fuentes unificadas", "ORCID", "Citas", "Obras", "Estado", "Verificación"],
                 ["No.", "Researcher", "Affiliation", "Unified sources", "ORCID", "Citations", "Works", "Status", "Verification"],
                 filas))
    else:
        add("50", "Lista_investigadores", "Lista completa de investigadores de la universidad", "Complete university researcher list", "", "", None,
            motivo="requiere una URL de búsqueda institucional (universidad) con unificación en esta corrida")

    # 51 Ranking top 1 por área universitaria, ordenado por ÍNDICE h [v1.5.0]
    top1, completo = getattr(ctx, "ranking_areas", None) or ([], [])
    anio_curso = ctx.cfg.t_inicio.year
    if top1:
        filas = []
        for r in top1:
            filas.append([r["area_es"],
                          (r["h_historico"] if r.get("h_historico") else "n/d"),
                          r["autor_historico"], r["citas_historico"], r["obras_historico"],
                          r["criterio"], r["autor_anio"], r["obras_anio"],
                          (r["h_anio"] if r.get("h_anio") else "n/d"),
                          r["veredicto_historico"] or "—"])
        add("51", "Ranking_top1_areas", f"Top 1 por macroárea universitaria por índice h (año en curso {anio_curso} e histórico)",
            "Top 1 per university macro-area by h-index (current year and historical)",
            "El PRIMER investigador de cada MACROÁREA universitaria (11 grandes áreas; las áreas finas "
            "se aglutinan: toda la rama de gestión/comercial/contable queda en «Administración de "
            "empresas») en DOS períodos. HISTÓRICO: mayor ÍNDICE h (h = tiene h obras con al menos h "
            "citas cada una; se toma del perfil de Google Académico o se calcula con las citas por "
            "obra); si nadie del área tiene h, se ordena por citas totales y el criterio se declara. "
            "AÑO EN CURSO: más obras publicadas en el año de la corrida; desempate índice h. Desempates "
            "finales alfabéticos (reproducible). Cada investigador está en UNA sola macroárea (T53 "
            "muestra la asignación y su evidencia). Detalle completo en T52.",
            "The FIRST researcher of each university MACRO-AREA (11 broad areas; fine areas are "
            "grouped: the whole management/commerce/accounting branch lands in «Business administration») "
            "in TWO periods. HISTORICAL: highest H-INDEX (h = the author has h works with at least h "
            "citations each; taken from the Google Scholar profile or computed from per-work citations); "
            "if nobody in the area has an h, order falls back to total citations and the criterion is "
            "declared. CURRENT YEAR: most works published in the run's year; h-index tiebreak. Final "
            "ties alphabetical (reproducible). Each researcher belongs to ONE macro-area only (T53 "
            "shows the assignment and its evidence). Full detail in T52.",
            _tab(["Macroárea", "Índice h", "Top 1 histórico", "Citas", "Obras", "Criterio histórico",
                  "Top 1 año en curso", "Obras año", "Índice h", "Veredicto T47"],
                 ["Macro-area", "h-index", "Historical top 1", "Citations", "Works", "Historical criterion",
                  "Top 1 current year", "Works in year", "h-index", "T47 verdict"],
                 filas))
    else:
        add("51", "Ranking_top1_areas", "Top 1 por macroárea universitaria por índice h (año en curso e histórico)",
            "Top 1 per university macro-area by h-index (current year and historical)", "", "", None,
            motivo="requiere investigadores unificados con obras fechadas y macroárea asignada")

    # 52 Ranking completo por macroárea universitaria [v1.5.0]
    if completo:
        filas = []
        for f in completo:
            filas.append([f["area_es"], f["posicion"], f["autor"],
                          (f["h_index"] if f.get("h_index") else "n/d"),
                          f["obras_historico"], f["citas_historico"], f["obras_anio_curso"],
                          f["veredicto"] or "—", f["criterio_historico"]])
        add("52", "Ranking_areas_detallado", "Ranking completo por macroárea universitaria", "Full university macro-area ranking",
            "POSICIÓN de cada investigador dentro de su MACROÁREA ordenada por índice h (el mismo "
            "orden del top 1, T51) con sus métricas: índice h («n/d» cuando ninguna fuente lo aporta), "
            "obras históricas fechadas, citas acumuladas, obras del año en curso y veredicto T47. "
            "Sirve para auditar el top 1 y ver la profundidad de cada gran área de la universidad.",
            "Each researcher's POSITION within their MACRO-AREA ordered by h-index (same order as "
            "the top-1 ranking, T51) with their metrics: h-index («n/d» when no source provides it), "
            "historical dated works, accumulated citations, works in the current year and T47 verdict. "
            "Useful to audit the top 1 and to see how deep each broad university area is.",
            _tab(["Macroárea", "Posición", "Investigador", "Índice h", "Obras histórico", "Citas",
                  "Obras año en curso", "Veredicto", "Criterio histórico"],
                 ["Macro-area", "Position", "Researcher", "h-index", "Historical works", "Citations",
                  "Works in current year", "Verdict", "Historical criterion"],
                 filas))
    else:
        add("52", "Ranking_areas_detallado", "Ranking completo por macroárea universitaria", "Full university macro-area ranking", "", "", None,
            motivo="requiere investigadores unificados con obras fechadas y macroárea asignada")

    # 53 Asignación de macroáreas por investigador [v1.5.0]
    filas = []
    for eid in sorted(ctx.por_entidad):
        ent = ctx.entidades[eid] if eid < len(ctx.entidades) else {}
        if str(ent.get("tipo", "autor")) != "autor":
            continue
        (cod, nom_es, nom_en), _votos, evidencia = _macroarea_entidad(ctx, eid)
        if not cod:
            continue
        h, h_fuente, _ct = _h_entidad(ctx, eid)
        filas.append([str(ent.get("nombre") or f"E{eid}"), nom_es,
                      evidencia or "—", (h if h else "n/d"), h_fuente or "—"])
    if filas:
        add("53", "Asignacion_macroareas", "Asignación de macroáreas por investigador", "Macro-area assignment per researcher",
            "A qué MACROÁREA universitaria se asignó cada investigador y POR QUÉ: los votos de las "
            "palabras clave de su nicho, de sus palabras clave e intereses declarados y del mapeo "
            "UNESCO (evidencia = los 4 recuentos más altos). Cada persona está en UNA gran área para "
            "que el ranking no repita nombres; el índice h y su fuente completan la ficha.",
            "Which university MACRO-AREA each researcher was assigned to and WHY: votes from the "
            "niche terms, from the declared keywords and interests and from the UNESCO mapping "
            "(evidence = the 4 highest counts). Each person belongs to ONE broad area so the ranking "
            "never repeats names; the h-index and its source complete the card.",
            _tab(["Investigador", "Macroárea", "Evidencia (votos)", "Índice h", "Fuente del índice h"],
                 ["Researcher", "Macro-area", "Evidence (votes)", "h-index", "h-index source"],
                 filas))
    else:
        add("53", "Asignacion_macroareas", "Asignación de macroáreas por investigador", "Macro-area assignment per researcher", "", "", None,
            motivo="requiere autores con nichos o palabras clave en esta corrida")

    # 54 Tareas recomendadas [v1.6.0]
    filas = [[_Bi(r["tipo"][0], r["tipo"][1]), r["quien"], _Bi(*r["tarea"]), _Bi(*r["motivo"])]
             for r in recomendar_tareas(ctx)]
    t54 = ("Tareas_recomendadas", "Tareas recomendadas a los profesores", "Suggested tasks for researchers",
           "Propuestas generadas por reglas a partir de las obras recuperadas. Son sugerencias para conversar "
           "con cada profesor, no evaluaciones de su desempeño. " + _declaracion_opciones(ctx)[0],
           "Rule-based proposals from the retrieved works. They are suggestions to discuss with each "
           "researcher, not performance assessments. " + _declaracion_opciones(ctx)[1])
    add("54", *t54, _tab(["Tipo de análisis", "Profesor(es)", "Tarea sugerida", "Por qué"],
                         ["Type of analysis", "Researcher(s)", "Suggested task", "Why"], filas) if filas else None,
        "" if filas else "no hay profesores analizados a quienes proponer tareas")

    # 55 Áreas comunes / puntos de contacto [v1.6.2] (opción independiente de comparar)
    if _n_autores_ctx(ctx) >= 2 and _opcion_ctx(ctx, "explorar_areas_comunes"):
        filas55 = [[f["tema"], "; ".join(f["profesores"]), f["n_profesores"], f["total_obras"],
                    _evidencia_areas_texto(f, "es")] for f in areas_comunes(ctx)]
        add("55", "Areas_comunes", "Áreas comunes y puntos de contacto entre profesores",
            "Common areas and contact points among researchers",
            "Temas compartidos por varios profesores con su evidencia (obras y años). Puentes "
            "temáticos para conversar y colaborar; NO compara ni rankea personas. "
            + _declaracion_opciones(ctx)[0],
            "Topics shared by several researchers with their evidence (works and years). Thematic "
            "bridges to talk and collaborate; it does NOT compare or rank people. "
            + _declaracion_opciones(ctx)[1],
            _tab(["Tema común", "Profesores que lo comparten", "N.º profesores", "Obras (evidencia)",
                  "Evidencia por profesor"],
                 ["Common topic", "Researchers sharing it", "No. researchers", "Works (evidence)",
                  "Evidence per researcher"], filas55) if filas55 else None,
            "" if filas55 else "sin temas compartidos con evidencia suficiente")
    else:
        add("55", "Areas_comunes", "Áreas comunes y puntos de contacto entre profesores",
            "Common areas and contact points among researchers", "", "", None,
            motivo=("áreas comunes no solicitadas / common areas not requested "
                    "(--areas-comunes si / --common-areas yes)" if _n_autores_ctx(ctx) >= 2
                    else "requiere 2 o más autores individuales"))
    # 56 Índices cienciométricos por entidad [v1.6.4]
    filas56 = []
    for eid in sorted(ctx.por_entidad):
        nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
        for f in indices_entidad(ctx, eid):
            filas56.append([nom, _Bi(f["indice_es"], f["indice_en"]), f["valor"],
                            _Bi(f["fuente_es"], f["fuente_en"])])
    add("56", "Indices_cienciometricos", "Índices cienciométricos por entidad",
        "Scientometric indices per entity",
        "Obras, citas, h, i10, g, cociente m, citas/obra, mediana, % citadas, años, coautores, "
        "revistas, % OA y % DOI; cada índice con su fuente y n/d honesto si falta el dato.",
        "Works, citations, h, i10, g, m quotient, citations/work, median, % cited, years, "
        "co-authors, journals, % OA and % DOI; each index with its source and honest n/d if missing.",
        _tab(["Entidad", "Índice", "Valor", "Fuente / denominador"],
             ["Entity", "Index", "Value", "Source / denominator"], filas56) if filas56 else None,
        "" if filas56 else "sin entidades analizadas")

    # 57 Artículos más citados (top 20) y áreas desde ellos vs corpus [v1.6.4]
    filas57 = []
    for eid in sorted(ctx.por_entidad):
        nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
        obras_e = _obras_detalle_entidad(ctx, eid)
        for pos, o in enumerate(_mas_citadas(obras_e, 20), 1):
            filas57.append([nom, pos, o["titulo"], o["anio"] or "n/d", o["revista"] or "n/d",
                            o["citas"], o.get("citas_fuente") or o.get("fuente") or "",
                            o.get("doi") or "n/d",
                            _fmt_num(o["percentil"], 1) if o.get("percentil") is not None else "n/d"])
        areas_top = areas_de_obras(_mas_citadas(obras_e, 20), 3)
        areas_tot = areas_de_obras(obras_e, 3)
        if obras_e:
            filas57.append([nom, "—",
                            _Bi("Áreas desde los 20 más citados: " +
                                "; ".join(f"{a['es']} ({a['obras']})" for a in areas_top) +
                                " · Áreas del corpus completo: " +
                                "; ".join(f"{a['es']} ({a['obras']})" for a in areas_tot),
                                "Areas from the top-20 cited: " +
                                "; ".join(f"{a['en']} ({a['obras']})" for a in areas_top) +
                                " · Areas of the full corpus: " +
                                "; ".join(f"{a['en']} ({a['obras']})" for a in areas_tot)),
                            "", "", "", "", "", ""])
    add("57", "Articulos_mas_citados", "Artículos más citados (top 20 por entidad)",
        "Most-cited articles (top 20 per entity)",
        "Ranking determinista por citas (desempate año y título) con la fuente de las citas, DOI y "
        "percentil por campo/año si OpenAlex lo da; al final, áreas de investigación desde los más "
        "citados frente a las del corpus completo.",
        "Deterministic citation ranking (tie-break year and title) with the citation source, DOI and "
        "field/year percentile when OpenAlex provides it; finally, research areas from the most-cited "
        "works versus the full corpus.",
        _tab(["Entidad", "Posición", "Título", "Año", "Revista/fuente", "Citas", "Fuente de citas",
              "DOI", "Percentil campo/año"],
             ["Entity", "Rank", "Title", "Year", "Journal/source", "Citations", "Citation source",
              "DOI", "Field/year percentile"], filas57) if filas57 else None,
        "" if filas57 else "sin obras recuperadas en ninguna fuente")

    # 58 Cronología año × área temática fundamental [v1.6.4]
    filas58 = []
    for eid in sorted(ctx.por_entidad):
        nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
        obras_e = _obras_detalle_entidad(ctx, eid)
        filas_c, resumen_c = cronologia_areas(obras_e)
        for d in filas_c:
            filas58.append([nom, d["anio"], _Bi(d["es"], d["en"]), d["obras"], d["citas"],
                            "", "", "", ""])
        for r in resumen_c:
            filas58.append([nom, "—", _Bi(r["es"] + " (resumen del área)", r["en"] + " (area summary)"),
                            r["obras"], r["citas"], r["emergencia"], r["pico"], r["ultimo"],
                            _Bi(r["tendencia"], _celda_en(r["tendencia"]))])
    add("58", "Cronologia_anio_area", "Cronología año × área temática fundamental",
        "Year × fundamental thematic area chronology",
        "Obras y citas por año y macroárea, con emergencia, año pico, último año y tendencia de "
        "cada área. La redacción por fases está en la sección de cronología del informe.",
        "Works and citations by year and macro-area, with emergence, peak year, last year and trend "
        "per area. The written phase narrative is in the report chronology section.",
        _tab(["Entidad", "Año", "Área temática", "Obras", "Citas", "Emergencia", "Pico",
              "Último año", "Tendencia"],
             ["Entity", "Year", "Thematic area", "Works", "Citations", "Emergence", "Peak",
              "Last year", "Trend"], filas58) if filas58 else None,
        "" if filas58 else "sin obras fechadas: la cronología año × área no es calculable")

    # 59 Fuentes de información [v1.6.4]
    filas59 = []
    for eid in sorted(ctx.por_entidad):
        nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
        for p in ctx.por_entidad.get(eid) or []:
            for info in getattr(p, "fuentes_info", []) or []:
                filas59.append([nom, info.get("fuente", ""), info.get("url", ""),
                                info.get("consulta", ""), info.get("fecha", ""),
                                info.get("estado", ""),
                                "; ".join(info.get("candidatos") or [])[:600],
                                "; ".join(info.get("elegidos") or []),
                                f"{info.get('obras', 0)}"
                                + (f" de {info['total']}" if info.get("total") else ""),
                                info.get("aporto", "")])
            if not (getattr(p, "fuentes_info", None) or []):
                filas59.append([nom, _ETIQUETA_FUENTE.get(p.fuente, p.fuente), "", p.etiqueta,
                                "", p.estado, "", "", len(p.obras or []),
                                _Bi("fuente de entrada aportada por el usuario",
                                    "input source provided by the user")])
    for eid in sorted(ctx.por_entidad):
        nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
        _perf3 = perfil_especializacion3(_obras_detalle_entidad(ctx, eid))
        _res3 = taxonomia3_resumen()
        filas59.append([nom, _Bi("Taxonomía 3 niveles (clasificación)", "3-level taxonomy (classification)"),
                        "", _res3["origen"], "", "ok",
                        f"{_res3['nivel1']} áreas > {_res3['nivel2']} subáreas > {_res3['nivel3']} especialidades",
                        "", f"{_perf3['clasificadas']} de {_perf3['total']}",
                        _Bi("clasificación por obra: taxonomía curada ES/EN sobre título/resumen/keywords; "
                            "topics OpenAlex (domain/field/subfield/topic) cuando la obra los trae; "
                            f"{_perf3['sin_clasificar']} sin clasificar en nivel 3, declarado",
                            "per-work classification: curated ES/EN taxonomy over title/abstract/keywords; "
                            "OpenAlex topics (domain/field/subfield/topic) when the work carries them; "
                            f"{_perf3['sin_clasificar']} unclassified at level 3, declared")])
    add("59", "Fuentes_informacion", "Fuentes de información",
        "Information sources",
        "Todos los sitios consultados por autor: nombre, URL/API, consulta, fecha, candidatos y "
        "descartados con motivo, obras recuperadas/total, bloqueos/429 y qué aportó cada uno, "
        "incluidos los que no dieron nada.",
        "Every site consulted per author: name, URL/API, query, date, candidates and discarded ones "
        "with reasons, works retrieved/total, blocks/429 and what each contributed, including those "
        "that yielded nothing.",
        _tab(["Entidad", "Sitio/fuente", "URL/API", "Consulta", "Fecha", "Estado",
              "Candidatos (elegidos y descartados con motivo)", "Elegido", "Obras recuperadas/total",
              "Qué aportó"],
             ["Entity", "Site/source", "URL/API", "Query", "Date", "Status",
              "Candidates (chosen and discarded with reasons)", "Chosen", "Works retrieved/total",
              "What it contributed"], filas59) if filas59 else None,
        "" if filas59 else "sin fuentes registradas")

    # 60 Impacto normalizado y distribución de citas [v1.6.4]
    filas60 = []
    for eid in sorted(ctx.por_entidad):
        nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
        obras_e = _obras_detalle_entidad(ctx, eid)
        imp = impacto_normalizado(obras_e)
        dist = distribucion_citas(obras_e)
        datos = [
            ("Percentil medio campo/año (OpenAlex)", "Mean field/year percentile (OpenAlex)",
             _fmt_num(imp["media"], 1) if imp["media"] is not None else "n/d",
             f"{imp['n']} obras con percentil" if imp["n"] else "OpenAlex no aportó percentiles"),
            ("% obras en top 10 % campo/año", "% works in top 10% field/year",
             _pct(imp["top10"] / 100.0) if imp["top10"] is not None else "n/d",
             f"denominador: {imp['n']} obras con percentil"),
            ("% obras en top 1 % campo/año", "% works in top 1% field/year",
             _pct(imp["top1"] / 100.0) if imp["top1"] is not None else "n/d",
             f"denominador: {imp['n']} obras con percentil"),
            ("Núcleo h (obras / citas / exceso)", "h-core (works / citations / excess)",
             f"{dist['nucleo_obras']} / {dist['nucleo_citas']} / {dist['nucleo_exceso']}",
             "citas por obra recuperadas"),
            ("Concentración top-5 (% de citas)", "Top-5 concentration (% of citations)",
             _pct(dist["top5_pct"] / 100.0) if dist["top5_pct"] is not None else "n/d",
             f"{dist['total']} citas totales"),
            ("Gini de citas", "Citation Gini",
             _fmt_num(dist["gini"], 3) if dist["gini"] is not None else "n/d",
             f"{dist['n']} obras"),
            ("Citas recientes (últimos 5 años, counts_by_year)",
             "Recent citations (last 5 years, counts_by_year)",
             (f"{dist['recientes']} ({_pct(dist['recientes_pct'] / 100.0)})"
              if dist["recientes"] is not None and dist["recientes_pct"] is not None else "n/d"),
             "OpenAlex counts_by_year" if dist["recientes"] is not None
             else "ninguna fuente aportó citas por año"),
        ]
        for es_i, en_i, valor, den in datos:
            filas60.append([nom, _Bi(es_i, en_i), valor, den])
    add("60", "Impacto_normalizado_distribucion",
        "Impacto normalizado por campo/año y distribución de citas",
        "Field/year-normalised impact and citation distribution",
        "Percentiles OpenAlex (distintos del conteo bruto), núcleo h, concentración top-5, Gini y "
        "velocidad de citas recientes frente al histórico, con denominadores.",
        "OpenAlex percentiles (distinct from raw counts), h-core, top-5 concentration, Gini and "
        "recent citation velocity versus the historical total, with denominators.",
        _tab(["Entidad", "Indicador", "Valor", "Denominador/fuente"],
             ["Entity", "Indicator", "Value", "Denominator/source"], filas60) if filas60 else None,
        "" if filas60 else "sin entidades analizadas")

    # 61 Coautoría y colaboración [v1.6.4]
    filas61 = []
    for eid in sorted(ctx.por_entidad):
        nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
        obras_e = _obras_detalle_entidad(ctx, eid)
        coa = coautoria_entidad(obras_e, nom)
        pos = coa["posiciones"]
        con_pos = sum(pos.values())
        datos = [
            ("Coautores distintos", "Distinct co-authors", coa["coautores"],
             f"{coa['con_autores']} obras con lista de autores"),
            ("Colaboradores más frecuentes", "Most frequent collaborators",
             "; ".join(f"{a} ({n})" for a, n in coa["mas_frecuente"]) or "n/d",
             "obras capturadas"),
            ("Instituciones colaboradoras", "Collaborating institutions",
             "; ".join(f"{a} ({n})" for a, n in coa["instituciones"]) or "n/d",
             "afiliaciones OpenAlex de las obras"),
            ("Países colaboradores", "Collaborating countries",
             "; ".join(f"{a} ({n})" for a, n in coa["paises"]) or "n/d",
             "países de afiliación OpenAlex"),
            ("% colaboración internacional (>1 país)", "% international collaboration (>1 country)",
             _pct(coa["internacional_pct"] / 100.0) if coa["internacional_pct"] is not None else "n/d",
             f"{coa['obras_con_paises']} obras con país de afiliación"),
            ("Obras como autor único", "Single-author works",
             f"{coa['autor_unico']} de {coa['con_autores']}" if coa["con_autores"] else "n/d",
             "listas de autores"),
            ("Posición de autoría (primera/última/intermedia)",
             "Authorship position (first/last/middle)",
             (f"{pos.get('first', 0)} / {pos.get('last', 0)} / {pos.get('middle', 0)}"
              if con_pos else "n/d"),
             f"{con_pos} obras con posición conocida" if con_pos
             else "ninguna fuente aportó la posición"),
            ("Intermediación en la red de coautoría (Brandes)",
             "Co-authorship network betweenness (Brandes)",
             _fmt_num(coa["intermediacion"], 3) if coa["intermediacion"] is not None else "n/d",
             f"grafo de {coa['nodos_grafo']} nodos" if coa["intermediacion"] is not None
             else f"grafo de {coa['nodos_grafo']} nodos (fuera de 3-60: no se calcula)"),
        ]
        for es_i, en_i, valor, den in datos:
            filas61.append([nom, _Bi(es_i, en_i), valor, den])
    add("61", "Coautoria_colaboracion", "Coautoría y colaboración",
        "Co-authorship and collaboration",
        "Red de coautoría desde las listas de autores capturadas: colaboradores, instituciones y "
        "países, colaboración internacional, posición de autoría e intermediación si el grafo lo permite.",
        "Co-authorship network from captured author lists: collaborators, institutions and countries, "
        "international collaboration, authorship position and betweenness when the graph allows it.",
        _tab(["Entidad", "Indicador", "Valor", "Denominador/fuente"],
             ["Entity", "Indicator", "Value", "Denominator/source"], filas61) if filas61 else None,
        "" if filas61 else "sin entidades analizadas")

    # 62 Revistas núcleo, OA y DOI [v1.6.4]
    filas62 = []
    for eid in sorted(ctx.por_entidad):
        nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
        obras_e = _obras_detalle_entidad(ctx, eid)
        rev = revistas_oa_doi(obras_e)
        datos = [
            ("Revistas/fuentes distintas", "Distinct journals/sources", rev["revistas"],
             f"{rev['con_revista']} obras con revista"),
            ("Revistas núcleo (Bradford, primer tercio)", "Core journals (Bradford, first third)",
             "; ".join(f"{r} ({n})" for r, n in rev["nucleo"]) or "n/d",
             f"concentran {_pct(rev['nucleo_pct'] / 100.0)} de las obras con revista"
             if rev["nucleo_pct"] is not None else "sin revistas"),
            ("Diversidad de fuentes (Shannon)", "Source diversity (Shannon)",
             _fmt_num(rev["diversidad_shannon"], 3) if rev["diversidad_shannon"] is not None else "n/d",
             "distribución de obras por revista"),
            ("% acceso abierto (OA)", "% open access (OA)",
             _pct(rev["oa_pct"] / 100.0) if rev["oa_pct"] is not None else "n/d",
             f"{rev['oa_n']} obras con dato OA (OpenAlex/Europe PMC; Semantic Scholar solo aporta evidencia positiva de PDF abierto, sesgo al alza declarado)"),
            ("Tipos de OA", "OA types",
             "; ".join(f"{t} ({n})" for t, n in rev["tipos_oa"]) or "n/d",
             "oa_status de OpenAlex"),
            ("% obras con DOI", "% works with DOI",
             _pct(rev["doi_pct"] / 100.0) if rev["doi_pct"] is not None else "n/d",
             f"{len(obras_e)} obras deduplicadas"),
        ]
        for es_i, en_i, valor, den in datos:
            filas62.append([nom, _Bi(es_i, en_i), valor, den])
    add("62", "Revistas_nucleo_oa_doi", "Revistas núcleo, acceso abierto y DOI",
        "Core journals, open access and DOI",
        "Concentración tipo Bradford, diversidad de fuentes, % y tipos de acceso abierto y "
        "disponibilidad de DOI, con denominadores.",
        "Bradford-type concentration, source diversity, OA share and types, and DOI availability, "
        "with denominators.",
        _tab(["Entidad", "Indicador", "Valor", "Denominador/fuente"],
             ["Entity", "Indicator", "Value", "Denominator/source"], filas62) if filas62 else None,
        "" if filas62 else "sin entidades analizadas")

    # 63 Trayectoria quinquenal y emergencia temática [v1.6.4]
    filas63 = []
    for eid in sorted(ctx.por_entidad):
        nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
        obras_e = _obras_detalle_entidad(ctx, eid)
        for q in trayectoria_quinquenal(obras_e):
            filas63.append([nom, _Bi("Quinquenio " + q["periodo"], "Five-year period " + q["periodo"]),
                            q["obras"], q["citas"], _Bi(q["area_es"], q["area_en"]), ""])
        for em in emergencia_tematica(obras_e):
            filas63.append([nom, _Bi("Emergencia: " + em["es"], "Emergence: " + em["en"]),
                            em["obras"], em["citas"],
                            _Bi(em["tendencia"], _celda_en(em["tendencia"])),
                            ("ráfagas/bursts: " + ", ".join(str(a) for a in em["rafagas"]))
                            if em["rafagas"] else ""])
    add("63", "Trayectoria_emergencia", "Trayectoria por quinquenios y emergencia temática",
        "Five-year trajectory and thematic emergence",
        "Producción y citas por quinquenio de carrera con su área dominante, y áreas que "
        "crecen/decrecen con ráfagas por año (enlaza con la cronología T58).",
        "Output and citations per five-year career period with its dominant area, and growing/"
        "declining areas with yearly bursts (links to chronology T58).",
        _tab(["Entidad", "Periodo/área", "Obras", "Citas", "Área dominante/tendencia", "Ráfagas"],
             ["Entity", "Period/area", "Works", "Citations", "Dominant area/trend", "Bursts"],
             filas63) if filas63 else None,
        "" if filas63 else "sin obras fechadas")

    # 64 Perfil institucional cienciométrico [v1.6.4]
    filas64 = []
    for eid in sorted(ctx.por_entidad):
        ent = ctx.entidades[eid] if eid < len(ctx.entidades) else {}
        if str(ent.get("tipo", "autor")) != "institucion" and not ctx.investigadores:
            continue
        nom = ent.get("nombre") or f"E{eid}"
        perfil = perfil_institucional(ctx, eid)
        for es_a, en_a, si_a, n_a in perfil["si_areas"]:
            filas64.append([nom, _Bi(f"Especialización SI: {es_a}", f"Specialisation SI: {en_a}"),
                            _fmt_num(si_a, 3),
                            f"{n_a} obras; línea base declarada: uniforme entre macroáreas "
                            "(sin lote comparable) / declared baseline: uniform across macro-areas"])
        _nn64 = nicho_nivel3(_obras_detalle_entidad(ctx, eid), umbral=_umbral_ctx(ctx))
        for d in _nn64["rutas"][:10]:
            filas64.append([nom, _Bi(f"Especialidad nivel 3: {d['ruta_es']}",
                                     f"Level-3 speciality: {d['ruta_en']}"),
                            _fmt_num(d["si"], 3),
                            f"SI nivel 3; {d['peso']} obras fraccionadas "
                            f"({d['pct_clasificadas']} % de clasificadas), {d['citas']} citas, "
                            f"veredicto {d['veredicto']} / level-3 SI, fractional works"])
        for d in _nn64["perfil"]["nivel2"][:6]:
            filas64.append([nom, _Bi(f"Subárea nivel 2: {d['clave'][0]} > {d['clave'][1]}",
                                     f"Level-2 sub-area: {d['clave'][0]} > {d['clave'][1]}"),
                            _fmt_num(d["peso"], 2),
                            f"obras fraccionadas; {d['citas']} citas / fractional works"])
        datos64 = [
            ("Excelencia (% top 10 % campo/año)", "Excellence (% top 10% field/year)",
             _pct(perfil["excelencia_top10"] / 100.0)
             if perfil["excelencia_top10"] is not None else "n/d",
             f"{perfil['excelencia_n']} obras con percentil OpenAlex"),
            ("% colaboración internacional", "% international collaboration",
             _pct(perfil["internacional_pct"] / 100.0)
             if perfil["internacional_pct"] is not None else "n/d",
             "obras con país de afiliación"),
            ("% acceso abierto (OA)", "% open access (OA)",
             _pct(perfil["oa_pct"] / 100.0) if perfil["oa_pct"] is not None else "n/d",
             "obras con dato OA"),
            ("Crecimiento de producción (2ª mitad vs 1ª)", "Output growth (2nd vs 1st half)",
             _pct(perfil["crecimiento_pct"] / 100.0, 1)
             if perfil["crecimiento_pct"] is not None else "n/d",
             "obras fechadas por año"),
            ("Concentración: % autores que concentra el 50 % de obras",
             "Concentration: % authors accounting for 50% of works",
             _pct(perfil["concentracion_obras_50"] / 100.0)
             if perfil["concentracion_obras_50"] is not None else "n/d",
             f"{perfil['n_autores']} autores en obras capturadas (riesgo de dependencia)"),
            ("Concentración: % autores que concentra el 50 % de citas",
             "Concentration: % authors accounting for 50% of citations",
             _pct(perfil["concentracion_citas_50"] / 100.0)
             if perfil["concentracion_citas_50"] is not None else "n/d",
             f"{perfil['n_autores']} autores en obras capturadas"),
            ("Diversidad temática institucional (Shannon)", "Institutional thematic diversity (Shannon)",
             _fmt_num(perfil["diversidad_tematica"], 3)
             if perfil["diversidad_tematica"] is not None else "n/d",
             "distribución de obras por macroárea"),
            ("Mapeo ODS (OpenAlex)", "SDG mapping (OpenAlex)",
             "; ".join(f"{g} ({n})" for g, n in perfil["sdg"]) or "n/d",
             "sustainable_development_goals de OpenAlex" if perfil["sdg"]
             else "ninguna obra capturada trae ODS"),
        ]
        for es_i, en_i, valor, den in datos64:
            filas64.append([nom, _Bi(es_i, en_i), valor, den])
        for em in perfil["emergencia"]:
            filas64.append([nom, _Bi("Área emergente/dormida: " + em["es"],
                                     "Emerging/dormant area: " + em["en"]),
                            _Bi(em["tendencia"], _celda_en(em["tendencia"])),
                            f"{em['obras']} obras; emerge {em['emergencia']}, pico {em['pico']}, "
                            f"último {em['ultimo']}"])
    add("64", "Perfil_institucional", "Perfil cienciométrico institucional (universidades)",
        "Institutional scientometric profile (universities)",
        "Especialización SI por macroárea frente a línea base declarada, excelencia top-10 %, "
        "colaboración internacional, % OA, crecimiento, concentración de la producción entre autores "
        "(riesgo de dependencia), diversidad temática, ODS y áreas emergentes/dormidas.",
        "Specialisation SI per macro-area against a declared baseline, top-10% excellence, "
        "international collaboration, % OA, growth, production concentration among authors "
        "(dependency risk), thematic diversity, SDGs and emerging/dormant areas.",
        _tab(["Institución", "Indicador", "Valor", "Denominador/fuente"],
             ["Institution", "Indicator", "Value", "Denominator/source"], filas64) if filas64 else None,
        "" if filas64 else "sin entidades institucionales en esta corrida (tabla de universidades)")

    # 65-68 Clasificación y nicho en 3 niveles [v1.6.5]
    filas65, filas66, filas67, filas68 = [], [], [], []
    for eid in sorted(ctx.por_entidad):
        nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
        obras_e = _obras_detalle_entidad(ctx, eid)
        nn = nicho_nivel3(obras_e)
        perf = nn["perfil"]
        for d in nn["rutas"]:
            filas65.append([nom, _Bi(d["ruta_es"], d["ruta_en"]), d["peso"], d["obras"],
                            f"{d['pct_clasificadas']} %", f"{d['pct_total']} %", d["citas"],
                            (f"{d['emergencia']}–{d['ultimo']}" if d["emergencia"] else "n/d"),
                            _Bi(d["veredicto"], _celda_en(d["veredicto"])),
                            "; ".join(d["evidencia"])])
        filas65.append([nom, _Bi("Sin clasificar en nivel 3 (declarado, no forzado)",
                                 "Unclassified at level 3 (declared, not forced)"),
                        perf["sin_clasificar"], perf["sin_clasificar"], "—",
                        f"{round(100.0 * perf['sin_clasificar'] / perf['total'], 1) if perf['total'] else 0} %",
                        "", "—", "—",
                        _Bi(f"denominador: {perf['clasificadas']} clasificadas de {perf['total']} obras; "
                            f"taxonomía: {taxonomia3_resumen()['origen']}",
                            f"denominator: {perf['clasificadas']} classified of {perf['total']} works; "
                            f"taxonomy: {taxonomia3_resumen()['origen']}")])
        for d in nn["rutas"]:
            filas66.append([nom, _Bi(d["ruta_es"], d["ruta_en"]), _fmt_num(d["si"], 3),
                            d["peso"], d["anios_activos"], d["rango_anios"], d["citas"],
                            _fmt_num(d["citas_por_obra"], 2),
                            _Bi(d["veredicto"], _celda_en(d["veredicto"])),
                            _Bi("nicho principal nivel 3" if nn["principal"] is d and nn["nivel"] == 3
                                else "especialidad secundaria",
                                "main level-3 niche" if nn["principal"] is d and nn["nivel"] == 3
                                else "secondary speciality")])
        if nn["nivel"] in (1, 2) and nn["principal"] is not None:
            filas66.append([nom, _Bi(f"Rollup declarado a nivel {nn['nivel']}: {nn['principal']['clave']}",
                                     f"Declared rollup to level {nn['nivel']}: {nn['principal']['clave']}"),
                            "—", nn["principal"]["peso"], nn["principal"]["anios_activos"],
                            (nn["principal"]["ultimo"] - nn["principal"]["emergencia"] + 1) if nn["principal"].get("emergencia") else 0, nn["principal"]["citas"], "—",
                            _Bi("sin evidencia suficiente en nivel 3", "insufficient level-3 evidence"),
                            _Bi("no se declara nicho fino sin evidencia", "no fine niche declared without evidence")])
        for d in cronologia_nivel3(obras_e):
            filas67.append([nom, d["nivel"], d["anio"], _Bi(d["ruta_es"], d["ruta_en"]),
                            d["peso"], d["obras"], d["citas"]])
        for o in obras_e:
            sel = clasificar_obra3(o)
            if sel:
                for c in sel:
                    filas68.append([nom, o["titulo"], o["anio"] or "n/d",
                                    _Bi(c["ruta_es"], c["ruta_en"]), c["peso"], c["score"],
                                    c["confianza"], "; ".join(c["evidencia"]), c["fuente"]])
            else:
                filas68.append([nom, o["titulo"], o["anio"] or "n/d",
                                _Bi("sin clasificar en nivel 3", "unclassified at level 3"),
                                0, 0, 0, "", _Bi("sin evidencia en la taxonomía activa",
                                                  "no evidence in the active taxonomy")])
    add("65", "Especializacion_3_niveles", "Perfil de especialización en 3 niveles (área > subárea > especialidad)",
        "Three-level specialisation profile (area > sub-area > speciality)",
        "Ruta completa por especialidad con obras fraccionadas (cada obra suma 1 entre sus rutas), "
        "obras enteras tocadas, % de clasificadas y del total, citas fraccionadas, años, veredicto por "
        "especialidad y evidencia; sin clasificar declarado con denominador.",
        "Full route per speciality with fractional works (each work sums to 1 across its routes), whole "
        "works touched, % of classified and of total, fractional citations, years, verdict per speciality "
        "and evidence; unclassified declared with denominator.",
        _tab(["Entidad", "Ruta área > subárea > especialidad", "Obras fraccionadas", "Obras tocadas",
              "% clasificadas", "% total", "Citas fraccionadas", "Años", "Veredicto", "Evidencia"],
             ["Entity", "Route area > sub-area > speciality", "Fractional works", "Works touched",
              "% classified", "% total", "Fractional citations", "Years", "Verdict", "Evidence"],
             filas65) if filas65 else None, "" if filas65 else "sin obras recuperadas")
    add("66", "Nicho_nivel3", "Nicho fino de nivel 3: SI, persistencia, impacto y veredicto por especialidad",
        "Fine level-3 niche: SI, persistence, impact and verdict per speciality",
        "SI frente a distribución uniforme entre rutas L3 observadas (línea base declarada), años activos, "
        "citas por obra fraccionada y veredicto; nicho principal en nivel 3 solo con evidencia, si no rollup "
        "declarado a nivel 2 o 1.",
        "SI against a uniform distribution across observed L3 routes (declared baseline), active years, "
        "citations per fractional work and verdict; main niche at level 3 only with evidence, otherwise "
        "declared rollup to level 2 or 1.",
        _tab(["Entidad", "Especialidad (ruta completa)", "SI nivel 3", "Obras fraccionadas",
              "Años activos", "Rango años", "Citas fraccionadas", "Citas/obra", "Veredicto", "Rol"],
             ["Entity", "Speciality (full route)", "Level-3 SI", "Fractional works", "Active years",
              "Year range", "Fractional citations", "Citations/work", "Verdict", "Role"],
             filas66) if filas66 else None, "" if filas66 else "sin especialidades clasificadas")
    add("67", "Cronologia_nivel3", "Cronología año × especialidad (nivel 3 y nivel 2)",
        "Year × speciality chronology (level 3 and level 2)",
        "Obras fraccionadas, obras tocadas y citas por año y ruta de nivel 3, con rollup de nivel 2.",
        "Fractional works, works touched and citations by year and level-3 route, with level-2 rollup.",
        _tab(["Entidad", "Nivel", "Año", "Ruta", "Obras fraccionadas", "Obras tocadas", "Citas fraccionadas"],
             ["Entity", "Level", "Year", "Route", "Fractional works", "Works touched", "Fractional citations"],
             filas67) if filas67 else None, "" if filas67 else "sin obras fechadas clasificadas")
    add("68", "Clasificacion_obras_3_niveles", "Clasificación 3 niveles por obra con evidencia",
        "Three-level classification per work with evidence",
        "Cada obra con sus rutas (multietiqueta ponderada), peso fraccionado, score, confianza, términos "
        "que dispararon la clasificación y fuente (taxonomía curada y/o topics OpenAlex).",
        "Each work with its routes (weighted multi-label), fractional weight, score, confidence, terms "
        "that triggered the classification and source (curated taxonomy and/or OpenAlex topics).",
        _tab(["Entidad", "Obra", "Año", "Ruta área > subárea > especialidad", "Peso", "Score",
              "Confianza", "Evidencia (términos)", "Fuente de la clasificación"],
             ["Entity", "Work", "Year", "Route area > sub-area > speciality", "Weight", "Score",
              "Confidence", "Evidence (terms)", "Classification source"],
             filas68) if filas68 else None, "" if filas68 else "sin obras recuperadas")
    filas69 = []
    for eid in sorted(ctx.por_entidad):
        nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
        nn = nicho_nivel3(_obras_detalle_entidad(ctx, eid), umbral=_umbral_ctx(ctx))
        for d in nn["rutas"]:
            filas69.append([nom, _Bi(d["ruta_es"], d["ruta_en"]), d["rank_recurrencia"],
                            d["obras"], d["peso"], f"{d['pct_clasificadas']} %",
                            d["anios_activos"], _fmt_num(d["persistencia"], 3),
                            "; ".join(f"{q}: {v}" for q, v in sorted(d["quinquenios"].items())),
                            _Bi(d["tendencia"], _celda_en(d["tendencia"])), d["rank_citas"],
                            d["citas"], f"{d['pct_citas']} %", d["top20"],
                            _fmt_num(d["citas_por_obra"], 2), _fmt_num(d["score_nicho"], 4),
                            _Bi("sí" if d["supera_umbral"] else "no", "yes" if d["supera_umbral"] else "no"),
                            _Bi(d["veredicto"], _celda_en(d["veredicto"]))])
        if nn["mas_recurrente"] is not None:
            filas69.append([nom, _Bi(
                f"Temática más recurrente: {nn['mas_recurrente']['ruta_es']} · más citada: "
                f"{nn['mas_citada']['ruta_es']} · veredicto global: {nn['veredicto_global']} "
                f"(umbral ≥{nn['umbral']['obras']} artículos, ≥{nn['umbral']['pct']} % clasificado, "
                f"≥{nn['umbral']['anios']} años; score = 0,5·recurrencia + 0,3·citas + 0,2·persistencia)",
                f"Most recurrent topic: {nn['mas_recurrente']['ruta_en']} · most cited: "
                f"{nn['mas_citada']['ruta_en']} · overall verdict: {_celda_en(nn['veredicto_global'])} "
                f"(threshold ≥{nn['umbral']['obras']} articles, ≥{nn['umbral']['pct']}% classified, "
                f"≥{nn['umbral']['anios']} years; score = 0.5·recurrence + 0.3·citations + 0.2·persistence)"),
                "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""])
    add("69", "Recurrencia_vs_citas_3_niveles",
        "Recurrencia temática frente a peso por citas por especialidad (nivel 3)",
        "Thematic recurrence versus citation weight per speciality (level 3)",
        "Dos miradas separadas: recurrencia en el corpus completo (obras, %, años, persistencia, "
        "quinquenios, tendencia) y peso por citas (citas, %, obras en top 20, citas/obra), con "
        "rankings de cada mirada, score ponderado declarado y umbral mínimo de nicho.",
        "Two separate views: recurrence in the full corpus (works, %, years, persistence, five-year "
        "periods, trend) and citation weight (citations, %, top-20 works, citations/work), with a "
        "ranking per view, declared weighted score and minimum niche threshold.",
        _tab(["Entidad", "Ruta área > subárea > especialidad", "Rank recurrencia", "Obras",
              "Obras fraccionadas", "% clasificadas", "Años activos", "Persistencia",
              "Frecuencia por quinquenio", "Tendencia", "Rank citas", "Citas fraccionadas",
              "% citas", "Obras en top 20", "Citas/obra", "Score nicho", "Supera umbral", "Veredicto"],
             ["Entity", "Route area > sub-area > speciality", "Recurrence rank", "Works",
              "Fractional works", "% classified", "Active years", "Persistence",
              "Frequency per five-year period", "Trend", "Citation rank", "Fractional citations",
              "% citations", "Works in top 20", "Citations/work", "Niche score", "Meets threshold", "Verdict"],
             filas69) if filas69 else None, "" if filas69 else "sin especialidades clasificadas")
    _u = _umbral_ctx(ctx)
    filas70 = [
        [_Bi("Jerarquía de 3 niveles", "Three-level hierarchy"), "L1 > L2 > L3",
         _Bi("Citation Topics de Clarivate/InCites: macro (10) > meso (326) > micro (~2.444), clasificación por documento análoga a área > subárea > especialidad.",
             "Clarivate/InCites Citation Topics: macro (10) > meso (326) > micro (~2,444), document-level classification analogous to area > sub-area > speciality."),
         "Clarivate (InCites). Citation Topics. https://incites.zendesk.com/hc/en-gb/articles/22514077746961-Citation-Topics"],
        [_Bi("Mínimo de artículos en la especialidad", "Minimum articles in the speciality"),
         f"≥{_u['obras']}",
         _Bi("Mínimo de 5 documentos habitual en bibliometría WoS/Scopus para redes de autores/fuentes; VOSviewer excluye términos con <10 ocurrencias por defecto y estudios longitudinales usan ≥5. Con 2-3 artículos no hay especialidad sostenida.",
             "Minimum of 5 documents common in WoS/Scopus bibliometrics for author/source networks; VOSviewer excludes terms with <10 occurrences by default and longitudinal studies use ≥5. With 2-3 articles there is no sustained speciality."),
         "van Eck, N.J. & Waltman, L. (2010). Software survey: VOSviewer. Scientometrics, 84(2), 523-538. DOI: 10.1007/s11192-009-0146-3"],
        [_Bi("Cuota mínima del corpus clasificado", "Minimum share of classified corpus"),
         f"≥{_u['pct']} %",
         _Bi("Cuota relativa, no conteo absoluto: la especialización se mide frente al corpus propio (índice de especialización/SI), porque los tamaños de corpus difieren entre autores y campos.",
             "Relative share, not an absolute count: specialisation is measured against the own corpus (specialisation index/SI), because corpus sizes differ across authors and fields."),
         "Waltman, L. et al. (2012). The Leiden Ranking 2011/2012. JASIST, 63(12), 2419-2432. DOI: 10.1002/asi.22708"],
        [_Bi("Persistencia temporal", "Temporal persistence"), f"≥{_u['anios']} " + _Bi("años", "years"),
         _Bi("Presencia en años distintos: distingue línea sostenida de episodio o clúster de un solo año.",
             "Presence in distinct years: distinguishes a sustained line from a single-year episode or cluster."),
         _Bi("Práctica de análisis longitudinal bibliométrico (ventanas por periodo); ver VOSviewer longitudinal ≥5 ocurrencias.",
             "Longitudinal bibliometric practice (period windows); see VOSviewer longitudinal ≥5 occurrences.")],
        [_Bi("Citas: condición normalizada, no conteo bruto", "Citations: normalised condition, not raw count"),
         _Bi("percentil campo/año o top 10 % si hay datos; si no, n/d declarado", "field/year percentile or top 10% if data exist; otherwise declared n/a"),
         _Bi("No existe un número absoluto universal de citas: varía por campo, año y tipo documental. Leiden usa MNCS y PP(top 10 %) normalizados por campo/año; SciVal/Scopus Topic Prominence marca frente de investigación >90 y caliente >99. Por eso el nicho no exige un conteo bruto: pondera citas (30 %) y declara n/d sin percentil.",
             "No universal absolute citation count exists: it varies by field, year and document type. Leiden uses field/year-normalised MNCS and PP(top 10%); SciVal/Scopus Topic Prominence marks research front >90 and hot >99. Hence the niche requires no raw count: it weights citations (30%) and declares n/a without percentile."),
         "Waltman, L. et al. (2012). DOI: 10.1002/asi.22708 · Research Fronts of Computer Science (2021). J. Scientometric Res., 10(1), 18-26. DOI: 10.5530/jscires.10.1.3"],
        [_Bi("Honestidad del criterio", "Honesty of the criterion"),
         _Bi("compuesto y configurable", "composite and configurable"),
         _Bi("No hay un umbral universal publicado de «nicho»: el criterio es compuesto, trazable a las prácticas anteriores y configurable GUI/CLI; por debajo hay temática presente/emergente y puede existir autor sin nicho.",
             "There is no published universal 'niche' threshold: the criterion is composite, traceable to the practices above and GUI/CLI-configurable; below it there is a present/emerging topic and an author may have no niche."),
         "—"],
    ]
    add("70", "Estandares_umbral_nicho",
        "Estándares internacionales del umbral de nicho (criterio compuesto)",
        "International standards behind the niche threshold (composite criterion)",
        "Cada condición del umbral con su valor por defecto, la práctica publicada WoS/Scopus que la respalda y la referencia verificada.",
        "Each threshold condition with its default value, the published WoS/Scopus practice behind it and the verified reference.",
        _tab(["Criterio", "Valor por defecto", "Estándar/práctica publicada", "Referencia"],
             ["Criterion", "Default value", "Published standard/practice", "Reference"], filas70))

    return T


def _nichos_institucion(ctx):
    """[V1-M] Masa crítica: términos presentes en las líneas de varios autores de las instituciones."""
    if not any(p.autores_institucion for p in ctx.perfiles):
        return []
    textos_lineas = []
    for p in ctx.perfiles:
        for trozo in p.texto.split("\n"):
            if trozo.startswith("Líneas de ") or trozo.startswith("Autores ("):
                textos_lineas.append(trozo)
    if not textos_lineas:
        return []
    toks_lineas = [set(tokenizar(t)) for t in textos_lineas]
    frec = Counter()
    for s in toks_lineas:
        frec.update(s)
    sal = []
    for t, f in _mc_det(frec, 20):
        if f >= 2 and len(t) >= 6:
            sal.append((t, f, [t]))
    return sal




# ================================================================== [V1-S] GRÁFICAS
def _font_mpl():
    """Fuente de matplotlib con soporte de acentos: DejaVu Sans por defecto."""
    try:
        plt.rcParams["font.sans-serif"] = ["DejaVu Sans"]
        plt.rcParams["axes.unicode_minus"] = False
    except Exception:  # noqa: BLE001
        pass


def _fig_titulo(fig, texto):
    """Título con el texto del idioma activo; los saldos de «‖» ya llegan apilados desde el llamador."""
    fig.suptitle(texto, fontsize=12, fontweight="bold")


def generar_graficas(ctx, carpeta):
    """[V1-S] Construye las ~20 gráficas PNG. Cada una con título bilingüe y texto alternativo.
    Devuelve la lista de dicts (id, nombre, titulo_es, titulo_en, alt, path, motivo)."""
    G = []
    if not HAVE_MPL:
        G.append(dict(id="00", nombre="Graficas_no_disponibles", titulo_es="Gráficas", titulo_en="Figures",
                      alt="matplotlib no disponible", path=None, motivo="matplotlib no está instalado"))
        return G
    _font_mpl()
    nombres = _nombres_perfil(ctx)
    n_per = len(ctx.perfiles)
    n_ent = len(ctx.entidades)
    carpeta.mkdir(parents=True, exist_ok=True)
    _es = modo_idioma() == "es"
    _en = modo_idioma() == "en"

    def titulo2(es, en):
        if _es:
            return es
        if _en:
            return en
        return f"{es}\n{en}"

    def _guardar(fig, gid, nombre, t_es, t_en, alt, motivo=""):
        path = carpeta / f"{gid}_{nombre}.png"
        try:
            fig.savefig(path, dpi=130, bbox_inches="tight", facecolor="white")
            plt.close(fig)
            G.append(dict(id=gid, nombre=nombre, titulo_es=t_es, titulo_en=t_en, alt=alt, path=str(path), motivo=""))
        except Exception as e:  # noqa: BLE001
            plt.close(fig)
            G.append(dict(id=gid, nombre=nombre, titulo_es=t_es, titulo_en=t_en, alt=alt, path=None,
                          motivo=f"{type(e).__name__}: {e}"))
        return G[-1]

    # G01 Top términos por TF-IDF
    top = _mc_det(ctx.tfid_global, 20)
    if top:
        fig, ax = plt.subplots(figsize=(8.2, 6.2), constrained_layout=True)
        terms = [t for t, _ in top][::-1]
        vals = [w for _, w in top][::-1]
        ax.barh(terms, vals, color="#2c7fb8")
        ax.set_xlabel("TF-IDF acumulado" if _es else "Cumulative TF-IDF")
        _fig_titulo(fig, titulo2("G01 · Top 20 términos por TF-IDF", "G01 · Top 20 terms by TF-IDF"))
        _guardar(fig, "G01", "Top_terminos_tfidf", "Top 20 términos por TF-IDF", "Top 20 terms by TF-IDF",
                 "Gráfica de barras horizontales con los términos de mayor peso TF-IDF.")
    else:
        G.append(dict(id="G01", nombre="Top_terminos_tfidf", titulo_es="Top términos", titulo_en="Top terms",
                      alt="", path=None, motivo="vocabulario vacío"))

    # G02 Top bigramas
    c = Counter()
    for p in ctx.perfiles:
        c.update(ngramas_de_segmentos(_tema(p), 2))
    top_bi = _mc_det(c, 18)
    if top_bi:
        fig, ax = plt.subplots(figsize=(8.2, 5.8), constrained_layout=True)
        ax.barh([t for t, _ in top_bi][::-1], [w for _, w in top_bi][::-1], color="#7fcdbb", edgecolor="#2c7fb8")
        ax.set_xlabel("Frecuencia" if _es else "Frequency")
        _fig_titulo(fig, titulo2("G02 · Top bigramas (frecuencia)", "G02 · Top bigrams (frequency)"))
        _guardar(fig, "G02", "Top_bigramas", "Top bigramas por frecuencia", "Top bigrams by frequency",
                 "Barras horizontales de pares de palabras más frecuentes.")

    # G03 Nicho principal por entidad
    if ctx.grupos_nicho:
        fig, ax = plt.subplots(figsize=(8.6, max(2.6, 1.2 * len(ctx.grupos_nicho) + 1.4)), constrained_layout=True)
        ents = [f"{ctx.entidades[e]['nombre'][:26]}" for e in sorted(ctx.grupos_nicho)]
        vals = [ctx.grupos_nicho[e][0][2] if ctx.grupos_nicho[e] else 0 for e in sorted(ctx.grupos_nicho)]
        labels = [ctx.grupos_nicho[e][0][0][:30] if ctx.grupos_nicho[e] else "—" for e in sorted(ctx.grupos_nicho)]
        ax.barh(ents, vals, color="#d95f0e")
        for i, (v, lb) in enumerate(zip(vals, labels)):
            ax.text(v + 0.01, i, f"{v:.2f} · {lb}", va="center", fontsize=8)
        ax.set_xlabel("Score del nicho" if _es else "Niche score")
        ax.set_xlim(0, max(0.1, max(vals or [0.1])) * 1.45)
        _fig_titulo(fig, titulo2("G03 · Nicho principal por entidad", "G03 · Main niche per entity"))
        _guardar(fig, "G03", "Nicho_por_entidad", "Nicho principal por entidad", "Main niche per entity",
                 "Barras horizontales: score del nicho principal de cada entidad y su término.")

    # G04 Consistencia (% de perfiles con cada término)
    cons = [(t, d / max(1, n_per)) for t, d in _mc_det(ctx.docs_global, 15) if d >= 2]
    if cons:
        fig, ax = plt.subplots(figsize=(8.2, 5.2), constrained_layout=True)
        ax.barh([t for t, _ in cons][::-1], [v * 100 for _, v in cons][::-1], color="#8856a7")
        ax.set_xlabel("% de perfiles" if _es else "% of profiles")
        ax.set_xlim(0, 105)
        _fig_titulo(fig, titulo2("G04 · Consistencia de términos entre perfiles", "G04 · Term consistency across profiles"))
        _guardar(fig, "G04", "Consistencia_terminos", "Consistencia de términos", "Term consistency",
                 "Barras horizontales con el porcentaje de perfiles que contienen cada término.")

    # G05 Mapa de calor término × perfil
    top_docs = [t for t, d in _mc_det(ctx.docs_global, 12) if d >= 1]
    if top_docs and n_per >= 2 and HAVE_NUMPY:
        m = np.zeros((len(top_docs), n_per))
        for j, p in enumerate(ctx.perfiles):
            st = set(tokenizar(_tema(p)))
            for i, t in enumerate(top_docs):
                m[i, j] = 1.0 if all(w in st for w in t.split()) else 0.0
        fig, ax = plt.subplots(figsize=(1.6 + 0.55 * n_per, 0.5 * len(top_docs) + 2.2), constrained_layout=True)
        im = ax.imshow(m, aspect="auto", cmap="Blues", vmin=0, vmax=1)
        ax.set_xticks(range(n_per), nombres, rotation=35, ha="right", fontsize=8)
        ax.set_yticks(range(len(top_docs)), [t[:24] for t in top_docs], fontsize=8)
        fig.colorbar(im, ax=ax, shrink=0.7)
        _fig_titulo(fig, titulo2("G05 · Presencia de términos por perfil", "G05 · Term presence per profile"))
        _guardar(fig, "G05", "Calor_terminos_perfil", "Presencia de términos por perfil", "Term presence per profile",
                 "Mapa de calor: azul intenso = el término aparece en ese perfil.")

    # G06 Co-ocurrencia (heatmap)
    if ctx.cooc_terms and len(ctx.cooc_terms) >= 3 and HAVE_NUMPY:
        m = np.asarray(ctx.cooc_mat, float)
        fig, ax = plt.subplots(figsize=(0.75 * len(ctx.cooc_terms) + 3, 0.75 * len(ctx.cooc_terms) + 3), constrained_layout=True)
        im = ax.imshow(m, cmap="YlGnBu")
        ax.set_xticks(range(len(ctx.cooc_terms)), [t[:14] for t in ctx.cooc_terms], rotation=45, ha="right", fontsize=8)
        ax.set_yticks(range(len(ctx.cooc_terms)), [t[:14] for t in ctx.cooc_terms], fontsize=8)
        fig.colorbar(im, ax=ax, shrink=0.7)
        _fig_titulo(fig, titulo2("G06 · Co-ocurrencia de términos", "G06 · Term co-occurrence"))
        _guardar(fig, "G06", "Coocurrencia", "Co-ocurrencia de términos", "Term co-occurrence",
                 "Mapa de calor de cuántos documentos comparten cada par de términos.")

    # G07 Temas
    if ctx.temas:
        fig, ax = plt.subplots(figsize=(8.6, 1.6 * min(len(ctx.temas), 6) + 1.6), constrained_layout=True)
        labels, vals = [], []
        for i, (terms, w) in enumerate(ctx.temas[:6], 1):
            labels.append(f"Tema {i}: {', '.join(terms[:4])}"[:64])
            vals.append(max(w, 0.0))
        ax.barh(labels[::-1], vals[::-1], color="#31a354")
        ax.set_xlabel("Peso" if _es else "Weight")
        _fig_titulo(fig, titulo2(f"G07 · Temas del corpus ({ctx.temas_via})", f"G07 · Corpus themes ({ctx.temas_via})"))
        _guardar(fig, "G07", "Temas", "Temas del corpus", "Corpus themes",
                 "Peso de cada tema y sus términos representativos.")

    # G08 Radar taxonómico
    cats = []
    for eid in sorted(ctx.unesco):
        for cod, n1, n2, sc, ev in ctx.unesco[eid]:
            if cod not in [c[0] for c in cats]:
                cats.append((cod, n1))
    if cats and n_ent >= 1:
        import numpy as _np
        k = min(len(cats), 10)
        cats = cats[:k]
        n_ang = len(cats)
        ang = _np.linspace(0, 2 * _np.pi, n_ang, endpoint=False).tolist()
        ang += ang[:1]
        fig, ax = plt.subplots(figsize=(7.4, 7.0), subplot_kw=dict(polar=True), constrained_layout=True)
        for eid in sorted(ctx.unesco):
            vals = [next((c[3] for c in ctx.unesco[eid] if c[0] == cod), 0.0) for cod, _ in cats]
            vals += vals[:1]
            ax.plot(ang, vals, linewidth=1.6, label=ctx.entidades[eid]["nombre"][:24])
            ax.fill(ang, vals, alpha=0.12)
        ax.set_xticks(ang[:-1], [f"{cod} {n[:16]}" for cod, n in cats], fontsize=8)
        ax.set_ylim(0, 1)
        ax.legend(loc="upper right", bbox_to_anchor=(1.32, 1.10), fontsize=8)
        _fig_titulo(fig, titulo2("G08 · Radar de taxonomía UNESCO", "G08 · UNESCO taxonomy radar"))
        _guardar(fig, "G08", "Radar_UNESCO", "Radar de taxonomía UNESCO", "UNESCO taxonomy radar",
                 "Radar con el peso de cada categoría UNESCO por entidad.")

    # G09 Diversidad por perfil
    if ctx.div_perfil:
        fig, ax = plt.subplots(figsize=(8.4, 4.6), constrained_layout=True)
        nombres_p = [nombres[i] for i, p in enumerate(ctx.perfiles) if p.uid in ctx.div_perfil]
        sh = [ctx.div_perfil[p.uid].get("shannon", 0) for p in ctx.perfiles if p.uid in ctx.div_perfil]
        si = [ctx.div_perfil[p.uid].get("simpson", 0) for p in ctx.perfiles if p.uid in ctx.div_perfil]
        x = range(len(nombres_p))
        ax.bar([i - 0.2 for i in x], sh, width=0.4, label="Shannon", color="#2c7fb8")
        ax.bar([i + 0.2 for i in x], si, width=0.4, label="Simpson", color="#fdae6b")
        ax.set_xticks(list(x), nombres_p, rotation=30, ha="right", fontsize=8)
        ax.legend(fontsize=8)
        _fig_titulo(fig, titulo2("G09 · Diversidad léxica por perfil", "G09 · Lexical diversity per profile"))
        _guardar(fig, "G09", "Diversidad_perfil", "Diversidad léxica por perfil", "Lexical diversity per profile",
                 "Barras agrupadas Shannon y Simpson por perfil.")

    # G10 Riqueza léxica (dispersión)
    if ctx.div_perfil:
        fig, ax = plt.subplots(figsize=(7.0, 5.0), constrained_layout=True)
        xs = [d.get("tokens", 0) for d in ctx.div_perfil.values()]
        ys = [d.get("tipos", 0) for d in ctx.div_perfil.values()]
        ax.scatter(xs, ys, s=64, color="#d95f0e")
        for i, (xv, yv) in enumerate(zip(xs, ys)):
            ax.annotate(nombres[i] if i < len(nombres) else "", (xv, yv), fontsize=7, xytext=(4, 4),
                        textcoords="offset points")
        ax.set_xlabel("Tokens" if _es else "Tokens")
        ax.set_ylabel("Tipos" if _es else "Types")
        _fig_titulo(fig, titulo2("G10 · Riqueza léxica (tokens vs tipos)", "G10 · Lexical richness (tokens vs types)"))
        _guardar(fig, "G10", "Riqueza_lexica", "Riqueza léxica", "Lexical richness",
                 "Dispersión de tokens frente a tipos de cada perfil.")

    # G11 Similitud (heatmap)
    if ctx.sim_mat and n_per >= 2 and HAVE_NUMPY:
        m = np.asarray(ctx.sim_mat, float)
        fig, ax = plt.subplots(figsize=(1.4 + 0.55 * n_per, 1.4 + 0.55 * n_per), constrained_layout=True)
        im = ax.imshow(m, cmap="RdYlGn", vmin=0, vmax=1)
        ax.set_xticks(range(n_per), nombres, rotation=40, ha="right", fontsize=8)
        ax.set_yticks(range(n_per), nombres, fontsize=8)
        fig.colorbar(im, ax=ax, shrink=0.7)
        _fig_titulo(fig, titulo2("G11 · Similitud coseno entre perfiles", "G11 · Cosine similarity between profiles"))
        _guardar(fig, "G11", "Similitud_coseno", "Similitud coseno entre perfiles", "Cosine similarity between profiles",
                 "Mapa de calor de similitud: verde alto, rojo bajo.")

    # G12 Jaccard (heatmap)
    if ctx.jac_mat and n_per >= 2 and HAVE_NUMPY:
        m = np.asarray(ctx.jac_mat, float)
        fig, ax = plt.subplots(figsize=(1.4 + 0.55 * n_per, 1.4 + 0.55 * n_per), constrained_layout=True)
        im = ax.imshow(m, cmap="BuGn", vmin=0, vmax=1)
        ax.set_xticks(range(n_per), nombres, rotation=40, ha="right", fontsize=8)
        ax.set_yticks(range(n_per), nombres, fontsize=8)
        fig.colorbar(im, ax=ax, shrink=0.7)
        _fig_titulo(fig, titulo2("G12 · Solapamiento Jaccard", "G12 · Jaccard overlap"))
        _guardar(fig, "G12", "Overlap_Jaccard", "Solapamiento Jaccard entre perfiles", "Jaccard overlap between profiles",
                 "Mapa de calor del solapamiento de vocabulario entre perfiles.")

    # G13 Dispersión PCA de perfiles
    if n_per >= 3 and HAVE_SKLEARN:
        try:
            vocab, mat, _ = peso_tfidf(ctx.docs_tokens)
            if HAVE_SKLEARN and not isinstance(mat, list):
                proj = PCA(n_components=2, random_state=0).fit_transform(mat.toarray())
                fig, ax = plt.subplots(figsize=(7.2, 5.6), constrained_layout=True)
                colores = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b"]
                for eid in sorted(ctx.por_entidad):
                    idx = [i for i, p in enumerate(ctx.perfiles) if ctx.asignacion.get(p.uid) == eid]
                    if idx:
                        ax.scatter(proj[idx, 0], proj[idx, 1], s=70,
                                   color=colores[eid % len(colores)], label=ctx.entidades[eid]["nombre"][:22])
                for i, nm in enumerate(nombres):
                    ax.annotate(nm[:16], (proj[i, 0], proj[i, 1]), fontsize=7, xytext=(4, 4), textcoords="offset points")
                ax.legend(fontsize=8)
                _fig_titulo(fig, titulo2("G13 · Mapa de perfiles (PCA sobre TF-IDF)", "G13 · Profile map (PCA on TF-IDF)"))
                _guardar(fig, "G13", "PCA_perfiles", "Mapa de perfiles (PCA)", "Profile map (PCA)",
                         "Dispersión 2D de los perfiles; los puntos cercanos son perfiles afines.")
        except Exception as e:  # noqa: BLE001
            G.append(dict(id="G13", nombre="PCA_perfiles", titulo_es="Mapa de perfiles", titulo_en="Profile map",
                          alt="", path=None, motivo=f"{type(e).__name__}: {e}"))
    else:
        G.append(dict(id="G13", nombre="PCA_perfiles", titulo_es="Mapa de perfiles (PCA)", titulo_en="Profile map (PCA)",
                      alt="", path=None, motivo="requiere 3+ perfiles y scikit-learn"))

    # G14 Tendencias anuales
    if ctx.anios and sum(ctx.anios.values()) >= 3:
        fig, ax = plt.subplots(figsize=(8.0, 4.2), constrained_layout=True)
        anios_ord = sorted(ctx.anios)
        ax.plot(anios_ord, [ctx.anios[a] for a in anios_ord], marker="o", color="#2c7fb8")
        ax.set_xlabel("Año" if _es else "Year")
        ax.set_ylabel("Obras" if _es else "Works")
        _fig_titulo(fig, titulo2("G14 · Producción por año", "G14 · Production by year"))
        _guardar(fig, "G14", "Tendencias_anuales", "Producción por año", "Production by year",
                 "Línea de obras recuperadas por año de publicación.")

    # G15 Fuentes
    cnt = Counter(p.fuente for p in ctx.perfiles)
    if cnt:
        fig, ax = plt.subplots(figsize=(7.6, 4.4), constrained_layout=True)
        fts = [f for f, _ in _mc_det(cnt)]
        ax.bar([_ETIQUETA_FUENTE.get(f, f) for f in fts], [cnt[f] for f in fts], color="#31a354")
        ax.set_ylabel("Perfiles" if _es else "Profiles")
        plt.setp(ax.get_xticklabels(), rotation=25, ha="right", fontsize=8)
        _fig_titulo(fig, titulo2("G15 · Perfiles por fuente", "G15 · Profiles per source"))
        _guardar(fig, "G15", "Fuentes", "Perfiles por fuente", "Profiles per source",
                 "Barras de cuántos perfiles aportó cada fuente.")

    # G16 Nichos institucionales
    ni = _nichos_institucion(ctx)
    if ni:
        fig, ax = plt.subplots(figsize=(8.0, 5.0), constrained_layout=True)
        ax.barh([t for t, n, _ in ni[:12]][::-1], [n for _, n, _ in ni[:12]][::-1], color="#756bb1")
        ax.set_xlabel("Autores implicados" if _es else "Authors involved")
        _fig_titulo(fig, titulo2("G16 · Nichos institucionales (masa crítica)", "G16 · Institutional niches (critical mass)"))
        _guardar(fig, "G16", "Nichos_institucion", "Nichos institucionales", "Institutional niches",
                 "Temas donde convergen varios autores de las instituciones.")

    # G17 Términos distintivos (barras divergentes)
    if n_ent >= 2 and len(ctx.nichos_ent) >= 2:
        fig, ax = plt.subplots(figsize=(8.6, 5.6), constrained_layout=True)
        etiquetas, puntos = [], []
        for eid in sorted(ctx.nichos_ent):
            otros_t = {f["termino"] for j, fs in ctx.nichos_ent.items() if j != eid for f in fs}
            for f in [x for x in ctx.nichos_ent[eid] if x["termino"] not in otros_t][:6]:
                etiquetas.append(f"{f['termino'][:20]} [{ctx.entidades[eid]['nombre'][:12]}]")
                puntos.append(f["score"])
        if etiquetas:
            ax.barh(etiquetas[::-1], puntos[::-1], color="#e6550d")
            ax.set_xlabel("Score (términos exclusivos)" if _es else "Score (exclusive terms)")
            _fig_titulo(fig, titulo2("G17 · Términos distintivos por entidad", "G17 · Distinctive terms per entity"))
            _guardar(fig, "G17", "Terminos_distintivos", "Términos distintivos", "Distinctive terms",
                     "Términos exclusivos de cada entidad y su score.")

    # G18 Cobertura taxonómica apilada
    if ctx.unesco and n_ent >= 1:
        fig, ax = plt.subplots(figsize=(8.4, 4.8), constrained_layout=True)
        ents = [ctx.entidades[e]["nombre"][:22] for e in sorted(ctx.unesco)]
        wu = [sum(c[3] for c in ctx.unesco[e]) for e in sorted(ctx.unesco)]
        wf = [sum(c[3] for c in ctx.fr.get(e, [])) for e in sorted(ctx.unesco)]
        ax.bar(ents, wu, label="UNESCO", color="#2b8cbe")
        ax.bar(ents, wf, bottom=wu, label="Fields of Research", color="#fdbb84")
        ax.set_ylabel("Evidencia acumulada" if _es else "Cumulative evidence")
        plt.setp(ax.get_xticklabels(), rotation=25, ha="right", fontsize=8)
        ax.legend(fontsize=8)
        _fig_titulo(fig, titulo2("G18 · Cobertura taxonómica por entidad", "G18 · Taxonomy coverage per entity"))
        _guardar(fig, "G18", "Cobertura_taxonomica", "Cobertura taxonómica", "Taxonomy coverage",
                 "Evidencia clasificada en UNESCO y FoR por entidad.")

    # G19 Crecimiento del vocabulario (Heaps simplificado)
    if n_per >= 2:
        fig, ax = plt.subplots(figsize=(8.0, 4.4), constrained_layout=True)
        acum, xs, ys = set(), [], []
        for i, toks in enumerate(ctx.docs_tokens, 1):
            acum.update(toks)
            xs.append(i)
            ys.append(len(acum))
        ax.plot(xs, ys, marker="s", color="#d95f0e")
        ax.set_xticks(xs, nombres[:len(xs)], rotation=30, ha="right", fontsize=8)
        ax.set_xlabel("Perfiles acumulados" if _es else "Accumulated profiles")
        ax.set_ylabel("Términos únicos" if _es else "Unique terms")
        _fig_titulo(fig, titulo2("G19 · Crecimiento del vocabulario", "G19 · Vocabulary growth"))
        _guardar(fig, "G19", "Crecimiento_vocabulario", "Crecimiento del vocabulario", "Vocabulary growth",
                 "Términos únicos acumulados al añadir cada perfil.")

    # G20 Vecinos de embeddings
    if ctx.emb_info and ctx.vecinos:
        fig, ax = plt.subplots(figsize=(8.4, 4.8), constrained_layout=True)
        pares = [f"{a[:14]} → {b[:14]}" for a, b, _ in ctx.vecinos]
        sims = [s for _, _, s in ctx.vecinos]
        ax.barh(pares[::-1], sims[::-1], color="#31a354")
        ax.set_xlim(0, 1.05)
        ax.set_xlabel("Similitud" if _es else "Similarity")
        _fig_titulo(fig, titulo2("G20 · Vecinos semánticos (embeddings)", "G20 · Semantic neighbours (embeddings)"))
        _guardar(fig, "G20", "Vecinos_embeddings", "Vecinos semánticos", "Semantic neighbours",
                 "Similitud de cada documento con su vecino más cercano (embeddings).")
    else:
        G.append(dict(id="G20", nombre="Vecinos_embeddings", titulo_es="Vecinos semánticos", titulo_en="Semantic neighbours",
                      alt="", path=None, motivo="embeddings no disponibles en esta corrida"))

    # G21 Evolución cronológica de los conceptos del nicho [V1-C]
    hay_serie = False
    for eid in sorted(ctx.crono):
        info = ctx.crono.get(eid) or {}
        matriz = {t: s for t, s in (info.get("matriz") or {}).items() if len(s) >= 2}
        if not matriz:
            continue
        hay_serie = True
        fig, ax = plt.subplots(figsize=(8.6, 4.8), constrained_layout=True)
        todos_anios = sorted({a for s in matriz.values() for a in s})
        colores = ["#1f77b4", "#d62728", "#2ca02c", "#9467bd", "#ff7f0e", "#8c564b"]
        for i, (term, serie) in enumerate(list(matriz.items())[:6]):
            xs = [a for a in todos_anios if a in serie]
            ys = [serie[a] for a in xs]
            ax.plot(xs, ys, marker="o", color=colores[i % len(colores)], label=term[:28])
        ax.set_xlabel("Año" if _es else "Year")
        ax.set_ylabel("Obras con el término" if _es else "Works with the term")
        ax.legend(fontsize=7.5)
        try:
            import matplotlib.ticker as _mtk
            ax.xaxis.set_major_locator(_mtk.MaxNLocator(integer=True, nbins=9))
        except Exception:  # noqa: BLE001
            pass
        nom = ctx.entidades[eid]["nombre"][:20] if eid < len(ctx.entidades) else f"E{eid}"
        _fig_titulo(fig, titulo2(f"G21 · Evolución del nicho ({nom})", f"G21 · Niche evolution ({nom})"))
        _guardar(fig, "G21", "Evolucion_nicho", "Evolución cronológica del nicho", "Chronological niche evolution",
                 "Obras por año que mencionan cada término principal del nicho.")
        break
    if not hay_serie:
        G.append(dict(id="G21", nombre="Evolucion_nicho", titulo_es="Evolución cronológica del nicho",
                      titulo_en="Chronological niche evolution", alt="", path=None,
                      motivo="las fuentes no aportaron obras con año"))

    # G22 Fases cronológicas [V1-C]
    filas_f = []
    for eid in sorted(ctx.crono):
        info = ctx.crono.get(eid) or {}
        nom = ctx.entidades[eid]["nombre"][:20] if eid < len(ctx.entidades) else f"E{eid}"
        for i, f in enumerate(info.get("fases", [])):
            filas_f.append((f"{nom} · F{i + 1} ({f['inicio']}–{f['fin']})", f["n"]))
    if filas_f:
        fig, ax = plt.subplots(figsize=(8.4, 4.6), constrained_layout=True)
        etiquetas = [e for e, _ in filas_f]
        valores = [n for _, n in filas_f]
        ax.bar(etiquetas, valores, color="#2c7fb8")
        ax.set_ylabel("Obras" if _es else "Works")
        plt.setp(ax.get_xticklabels(), rotation=22, ha="right", fontsize=8)
        _fig_titulo(fig, titulo2("G22 · Fases cronológicas de la producción", "G22 · Chronological production phases"))
        _guardar(fig, "G22", "Fases_cronologicas", "Fases cronológicas", "Chronological phases",
                 "Obras por fase cronológica (terciles) con su período.")
    else:
        G.append(dict(id="G22", nombre="Fases_cronologicas", titulo_es="Fases cronológicas", titulo_en="Chronological phases",
                      alt="", path=None, motivo="requiere al menos 6 obras con año"))

    # G23 Mapa estratégico de Callon [V1-J] — panel agregado con colores por entidad
    puntos = []
    for eid in sorted(ctx.veredicto_datos):
        datos = ctx.veredicto_datos.get(eid) or {}
        for c in (datos.get("callon") or []):
            if isinstance(c, dict) and c.get("n_terminos"):
                nom_ent = ctx.entidades[eid]["nombre"][:24] if eid < n_ent else f"E{eid}"
                cabeza = (c.get("terminos") or [""])[0]
                puntos.append((eid, nom_ent, float(c.get("centralidad") or 0),
                               float(c.get("densidad") or 0), str(c.get("etiqueta") or ""),
                               _recorte(str(cabeza), 26)))
    if puntos:
        fig, ax = plt.subplots(figsize=(8.6, 6.4), constrained_layout=True)
        xs = sorted(p[2] for p in puntos)
        ys = sorted(p[3] for p in puntos)
        n_x, n_y = len(xs), len(ys)
        mx = xs[n_x // 2] if n_x % 2 else (xs[n_x // 2 - 1] + xs[n_x // 2]) / 2.0
        my = ys[n_y // 2] if n_y % 2 else (ys[n_y // 2 - 1] + ys[n_y // 2]) / 2.0
        ax.axvline(mx, color="#888888", lw=1.0, ls="--", zorder=1)
        ax.axhline(my, color="#888888", lw=1.0, ls="--", zorder=1)
        colores = ["#1f77b4", "#d62728", "#2ca02c", "#9467bd", "#ff7f0e", "#8c564b", "#17becf", "#7f7f0e"]
        vistos, etiquetadas = [], set()
        for eid, nom_ent, x, y, etiq, cabeza in puntos:
            if nom_ent not in vistos:
                vistos.append(nom_ent)
            col = colores[vistos.index(nom_ent) % len(colores)]
            lbl = None
            if nom_ent not in etiquetadas:
                lbl = nom_ent
                etiquetadas.add(nom_ent)
            ax.scatter(x, y, s=110, color=col, edgecolor="white", lw=1.2, zorder=3, label=lbl)
            ax.annotate(cabeza, (x, y), textcoords="offset points", xytext=(6, 5), fontsize=6.6,
                        color="#333333")
        xlim = (min(0.0, min(p[2] for p in puntos)), max(0.1, max(p[2] for p in puntos)) * 1.15)
        ylim = (min(0.0, min(p[3] for p in puntos)), max(0.1, max(p[3] for p in puntos)) * 1.15)
        ax.set_xlim(xlim)
        ax.set_ylim(ylim)
        quad_kw = dict(fontsize=8.5, color="#666666", fontstyle="italic")
        ax.text(0.02, 0.97, "niche · nicho" if _en else "nicho", transform=ax.transAxes, va="top", **quad_kw)
        ax.text(0.98, 0.97, "motor", transform=ax.transAxes, va="top", ha="right", **quad_kw)
        ax.text(0.02, 0.03, "emergente/declinante" if not _en else "emerging/declining",
                transform=ax.transAxes, va="bottom", **quad_kw)
        ax.text(0.98, 0.03, "básico" if not _en else "basic", transform=ax.transAxes,
                va="bottom", ha="right", **quad_kw)
        ax.set_xlabel("Centralidad (co-ocurrencia externa)" if _es else "Centrality (external co-occurrence)")
        ax.set_ylabel("Densidad (co-ocurrencia interna)" if _es else "Density (internal co-occurrence)")
        if vistos:
            ax.legend(fontsize=7.5, loc="center left", bbox_to_anchor=(1.01, 0.5), title=None)
        _fig_titulo(fig, titulo2("G23 · Mapa estratégico de Callon por clúster", "G23 · Callon strategic map per cluster"))
        _guardar(fig, "G23", "Mapa_callon", "Mapa de Callon (densidad vs centralidad)", "Callon map (density vs centrality)",
                 "Cada punto es un clúster de nicho de una entidad; cuadrantes por la mediana de "
                 "cada eje: nicho (baja C, alta D), motor, básico y emergente/declinante.")
    else:
        G.append(dict(id="G23", nombre="Mapa_callon", titulo_es="Mapa de Callon", titulo_en="Callon map",
                      alt="", path=None, motivo="sin clústeres de nicho evaluables (se requieren grupos de nicho)"))

    # G24 Ranking por macroáreas universitarias [v1.5.0] — índice h del top 1 y obras del año por área
    top1_g24 = (getattr(ctx, "ranking_areas", None) or ([], []))[0]
    if top1_g24:
        anio_g = int(ctx.cfg.t_inicio.year)
        areas_g = [str(r['area_es'] or r['area_cod']) for r in top1_g24][::-1]
        h_vals = [max(0, int(r["h_historico"] or 0)) for r in top1_g24][::-1]
        h_cur = [max(0, int(r["obras_anio"] or 0)) for r in top1_g24][::-1]
        noms_h = [str(r["autor_historico"] or "") for r in top1_g24][::-1]
        fig, ax = plt.subplots(figsize=(9.4, max(4.0, 0.62 * len(areas_g) + 1.8)), constrained_layout=True)
        ypos = list(range(len(areas_g)))
        ax.barh([y + 0.21 for y in ypos], h_vals, height=0.38, color="#1f77b4",
                label="Índice h del top 1 histórico" if _es else "Historical top-1 h-index")
        ax.barh([y - 0.21 for y in ypos], h_cur, height=0.38, color="#ff7f0e",
                label=f"Obras del año en curso ({anio_g})" if _es else f"Works in current year ({anio_g})")
        for y, (v, nom) in enumerate(zip(h_vals, noms_h)):
            if v:
                ax.text(v, y + 0.21, f"  {nom[:24]}", va="center", fontsize=7.2, color="#333333")
        ax.set_yticks(ypos)
        ax.set_yticklabels(areas_g, fontsize=8)
        ax.set_xlabel("Índice h / obras con año" if _es else "h-index / works with year")
        m_ax = max([0] + h_vals + h_cur)
        ax.set_xlim(0, m_ax * 1.28 if m_ax else 1)
        ax.legend(fontsize=7.5, loc="lower right", bbox_to_anchor=(1.0, 1.01))
        ax.grid(axis="x", color="#dddddd", lw=0.6)
        ax.set_axisbelow(True)
        _fig_titulo(fig, titulo2("G24 · Top 1 por macroárea universitaria (índice h)",
                                 "G24 · Top 1 per university macro-area (h-index)"))
        _guardar(fig, "G24", "Ranking_areas", "Ranking por macroáreas (índice h)", "Macro-area ranking (h-index)",
                 "Por cada MACROÁREA universitaria: el índice h del investigador top 1 histórico (T51) "
                 "y sus obras del año en curso; el nombre del top 1 aparece junto a la barra. "
                 "Per each university MACRO-AREA: the historical top-1 h-index (T51) and their works "
                 "in the current year, with the top-1 name next to the bar.")
    else:
        G.append(dict(id="G24", nombre="Ranking_areas", titulo_es="Ranking por macroáreas", titulo_en="Macro-area ranking",
                      alt="", path=None, motivo="requiere el ranking de áreas universitarias (T51)"))
    # G25 Cronología año × área temática fundamental [v1.6.4] (primera entidad con obras fechadas)
    _g25_hecha = False
    for eid in sorted(ctx.por_entidad):
        _obras25 = _obras_detalle_entidad(ctx, eid)
        _filas25, _res25 = cronologia_areas(_obras25)
        if not _filas25:
            continue
        _areas25 = [r for r in _res25 if r["obras"] > 0][:6]
        _anios25 = sorted({d["anio"] for d in _filas25})
        fig, ax = plt.subplots(figsize=(9.2, 5.6), constrained_layout=True)
        for r in _areas25:
            serie = [r["serie"].get(a, 0) for a in _anios25]
            ax.plot(_anios25, serie, marker="o", lw=1.8,
                    label=(r["es"] if _es else r["en"])[:34])
        ax.set_xlabel("Año" if _es else "Year")
        ax.set_ylabel("Obras por año" if _es else "Works per year")
        ax.grid(color="#dddddd", lw=0.6)
        ax.set_axisbelow(True)
        ax.legend(fontsize=7.5, loc="best")
        _nom25 = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
        _fig_titulo(fig, titulo2(f"G25 · Cronología año × área temática — {_nom25[:40]}",
                                 f"G25 · Year × thematic area chronology — {_nom25[:40]}"))
        _guardar(fig, "G25", "Cronologia_anio_area", "Cronología año × área temática",
                 "Year × thematic area chronology",
                 "Líneas de obras por año para cada área temática fundamental (T58). "
                 "Lines of works per year for each fundamental thematic area (T58).")
        _g25_hecha = True
        break
    if not _g25_hecha:
        G.append(dict(id="G25", nombre="Cronologia_anio_area",
                      titulo_es="Cronología año × área temática", titulo_en="Year × thematic area chronology",
                      alt="", path=None, motivo="sin obras fechadas para la cronología año × área (T58)"))
    return G




# ================================================================== [V1-L] MOTOR LLM OPCIONAL
# [v1.2.0] Misma filosofía que el analizador semántico de referencia: el usuario ELIGE el backend,
# PEGA SU API KEY (o la toma del entorno NICHOS_API_KEY o la variable del proveedor) y puede cambiar
# la URL del servicio (hosts locales Ollama/LM Studio o despliegues propios compatibles con OpenAI).
# La clave NUNCA se escribe en los entregables ni en el log. Si no hay motor, el análisis cronológico
# sigue siendo 100 % estadístico y la corrida nunca se rompe.

LLM_BACKENDS = {
    # nombre: tipo de API, URL por defecto (editable), modelo por defecto, variables de entorno y nota
    "ninguno":    dict(tipo="-",        url="",                                          modelo="",                                   env=(),                                nota="sin análisis LLM (cronología solo estadística)"),
    "ollama":     dict(tipo="ollama",   url="http://localhost:11434",                    modelo="llama3.1:8b",                        env=(),                                nota="LOCAL sin clave; URL del servidor configurable"),
    "lmstudio":   dict(tipo="openai",   url="http://localhost:1234/v1",                  modelo="local-model",                        env=(),                                nota="LOCAL sin clave (API compatible OpenAI)"),
    "groq":       dict(tipo="openai",   url="https://api.groq.com/openai/v1",            modelo="llama-3.3-70b-versatile",            env=("GROQ_API_KEY",),                 nota="free tier con límites"),
    "openrouter": dict(tipo="openai",   url="https://openrouter.ai/api/v1",              modelo="meta-llama/llama-3.3-70b-instruct",  env=("OPENROUTER_API_KEY",),           nota="modelos :free disponibles"),
    "gemini":     dict(tipo="gemini",   url="https://generativelanguage.googleapis.com/v1beta", modelo="gemini-2.5-flash",            env=("GEMINI_API_KEY", "GOOGLE_API_KEY"), nota="ventana amplia de contexto"),
    "anthropic":  dict(tipo="anthropic", url="https://api.anthropic.com/v1",             modelo="claude-sonnet-5-5",                  env=("ANTHROPIC_API_KEY",),            nota="de pago"),
    "cerebras":   dict(tipo="openai",   url="https://api.cerebras.ai/v1",                modelo="llama-3.3-70b",                      env=("CEREBRAS_API_KEY",),             nota="free tier con límites"),
    "nvidia":     dict(tipo="openai",   url="https://integrate.api.nvidia.com/v1",       modelo="nvidia/llama-3.3-nemotron-super-49b-v1", env=("NVIDIA_API_KEY", "NIM_API_KEY"), nota="créditos gratuitos"),
    "sambanova":  dict(tipo="openai",   url="https://api.sambanova.ai/v1",               modelo="Meta-Llama-3.3-70B-Instruct",        env=("SAMBANOVA_API_KEY",),            nota="free tier"),
    "mistral":    dict(tipo="openai",   url="https://api.mistral.ai/v1",                 modelo="mistral-medium-latest",              env=("MISTRAL_API_KEY",),              nota="buena calidad en español"),
    "together":   dict(tipo="openai",   url="https://api.together.xyz/v1",               modelo="meta-llama/Llama-3.3-70B-Instruct-Turbo", env=("TOGETHER_API_KEY",),        nota="free tier"),
    "xai":        dict(tipo="openai",   url="https://api.x.ai/v1",                       modelo="grok-2-latest",                      env=("XAI_API_KEY",),                  nota="de pago"),
}
LLM_BACKENDS_ORDEN = ("ninguno", "ollama", "lmstudio", "groq", "openrouter", "gemini", "anthropic",
                      "cerebras", "nvidia", "sambanova", "mistral", "together", "xai")


def llm_resolver(cfg, log=None):
    """[V1-L] Resuelve el motor LLM de la corrida: backend, URL, modelo y CLAVE.
    La clave se busca en cfg.llm_api_key → NICHOS_API_KEY → variable del proveedor (GROQ_API_KEY…).
    Devuelve None si el motor es «ninguno»; nunca lanza y NUNCA devuelve la clave en los avisos."""
    nombre = str(getattr(cfg, "llm", "ninguno") or "ninguno").strip().lower()
    if nombre not in LLM_BACKENDS:
        if log:
            log(f"Motor LLM «{nombre}» desconocido: se omite el análisis LLM", "aviso")
        return None
    if nombre == "ninguno":
        return None
    b = LLM_BACKENDS[nombre]
    url = (getattr(cfg, "llm_api_url", "") or "").strip() or b["url"]
    modelo = (getattr(cfg, "llm_modelo", "") or "").strip() or b["modelo"]
    clave = (getattr(cfg, "llm_api_key", "") or "").strip()
    if not clave:
        clave = os.environ.get("NICHOS_API_KEY", "").strip()
    if not clave:
        for ev in b["env"]:
            clave = os.environ.get(ev, "").strip()
            if clave:
                break
    local = nombre in ("ollama", "lmstudio")
    return dict(backend=nombre, tipo=b["tipo"], url=url.rstrip("/"), modelo=modelo,
                clave=clave, local=local, necesita_clave=(not local),
                nota=b["nota"])


def llm_disponible(cfg, log=None):
    """[V1-L] True si el motor está LISTO: clave presente (cloud) o servidor local que responde.
    Devuelve (ok, motivo). No gasta tokens de chat."""
    conf = llm_resolver(cfg, log=log)
    if not conf:
        return False, "sin motor LLM"
    if not conf["local"] and not conf["clave"]:
        envs = ", ".join(LLM_BACKENDS[conf["backend"]]["env"]) or "NICHOS_API_KEY"
        return False, f"falta la API Key del backend «{conf['backend']}» (defínala en la interfaz, --api-key o {envs})"
    if conf["local"]:
        raiz = conf["url"].split("/api")[0].split("/v1")[0].rstrip("/")
        sonido = (raiz + "/api/tags") if conf["backend"] == "ollama" else (raiz + "/v1/models")
        txt, est, msj = _http_get(sonido, timeout=6, intentos=1)
        if est != "ok":
            return False, f"el servidor local «{raiz}» no responde ({msj})"
    return True, conf["backend"]


def _llm_post(url, cuerpo, cabeceras, timeout):
    """[V1-L] POST JSON con requests si está y urllib como reserva. Devuelve (dict|None, motivo)."""
    datos = json.dumps(cuerpo).encode("utf-8")
    if HAVE_REQ:
        try:
            r = requests.post(url, data=datos, headers=dict(cabeceras, **{"Content-Type": "application/json"}),
                              timeout=timeout)
            if r.status_code >= 400:
                detalle = (r.text or "")[:220].replace("\n", " ")
                return None, f"HTTP {r.status_code}: {detalle}"
            return r.json(), ""
        except Exception as e:  # noqa: BLE001
            return None, f"{type(e).__name__}: {e}"
    try:
        import urllib.request
        req = urllib.request.Request(url, data=datos, headers=dict(cabeceras, **{"Content-Type": "application/json"}),
                                     method="POST")
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", "replace")), ""
    except Exception as e:  # noqa: BLE001
        return None, f"{type(e).__name__}: {e}"


def llm_chat(cfg, sistema, usuario, max_tokens=1600, temperatura=0.2, timeout=120, log=None):
    """[V1-L] Una llamada de chat al motor configurado. Devuelve (texto, motivo).
    Dos intentos ante 429/5xx; nunca lanza; el motivo nunca contiene la clave."""
    conf = llm_resolver(cfg, log=log)
    if not conf:
        return "", "sin motor LLM (--llm)"
    if not conf["local"] and not conf["clave"]:
        return "", "falta la API Key del motor LLM"
    motivo = ""
    for intento in range(2):
        if intento:
            time.sleep(2.5)
        try:
            if conf["tipo"] == "ollama":
                cuerpo = dict(model=conf["modelo"], stream=False,
                              messages=[{"role": "system", "content": sistema}, {"role": "user", "content": usuario}],
                              options=dict(temperature=temperatura, num_predict=max_tokens))
                resp, err = _llm_post(conf["url"] + "/api/chat", cuerpo, {}, timeout)
                if resp:
                    return str((resp.get("message") or {}).get("content") or ""), ""
            elif conf["tipo"] == "anthropic":
                resp, err = _llm_post(conf["url"] + "/messages",
                                      dict(model=conf["modelo"], max_tokens=max_tokens, temperature=temperatura,
                                           system=sistema, messages=[{"role": "user", "content": usuario}]),
                                      {"x-api-key": conf["clave"], "anthropic-version": "2023-06-01"}, timeout)
                if resp:
                    trozos = [b.get("text", "") for b in (resp.get("content") or []) if isinstance(b, dict)]
                    return "".join(trozos), ""
            elif conf["tipo"] == "gemini":
                url = f"{conf['url']}/models/{conf['modelo']}:generateContent"
                cuerpo = dict(contents=[dict(role="user", parts=[dict(text=usuario)])],
                              systemInstruction=dict(parts=[dict(text=sistema)]),
                              generationConfig=dict(temperature=temperatura, maxOutputTokens=max_tokens))
                resp, err = _llm_post(url, cuerpo, {"x-goog-api-key": conf["clave"]}, timeout)
                if resp:
                    cand = (resp.get("candidates") or [{}])[0]
                    partes = [p.get("text", "") for p in ((cand.get("content") or {}).get("parts") or [])
                              if isinstance(p, dict)]
                    return "".join(partes), ""
            else:   # openai-compatible (groq, openrouter, lmstudio, cerebras, nvidia, sambanova, mistral, together, xai)
                resp, err = _llm_post(conf["url"] + "/chat/completions",
                                      dict(model=conf["modelo"], temperature=temperatura, max_tokens=max_tokens,
                                           messages=[{"role": "system", "content": sistema},
                                                     {"role": "user", "content": usuario}]),
                                      {"Authorization": "Bearer " + conf["clave"]}, timeout)
                if resp:
                    return str(((resp.get("choices") or [{}])[0].get("message") or {}).get("content") or ""), ""
            motivo = err or "respuesta vacía del motor"
            if "HTTP 429" in motivo or "HTTP 5" in motivo:
                continue
            return "", motivo
        except Exception as e:  # noqa: BLE001
            motivo = f"{type(e).__name__}: {e}"
    return "", motivo


def _extraer_json_llm(texto):
    """[V1-L] Extrae el primer objeto JSON balanceado de la respuesta (tolera ```json y texto alrededor)."""
    if not texto:
        return None
    limpio = re.sub(r"```(?:json)?", "", str(texto)).strip().strip("`")
    ini = limpio.find("{")
    if ini < 0:
        return None
    prof, en_cadena, escape = 0, False, False
    for i in range(ini, len(limpio)):
        c = limpio[i]
        if en_cadena:
            if escape:
                escape = False
            elif c == "\\":
                escape = True
            elif c == '"':
                en_cadena = False
            continue
        if c == '"':
            en_cadena = True
        elif c == "{":
            prof += 1
        elif c == "}":
            prof -= 1
            if prof == 0:
                try:
                    return json.loads(limpio[ini:i + 1])
                except Exception:  # noqa: BLE001
                    return None
    return None


def _recorte(texto, n=240):
    """Recorte seguro para los bloques de material enviados al LLM."""
    t = _limpiar_espacios(str(texto or ""))
    return t if len(t) <= n else t[:n - 1].rstrip() + "…"


# ================================================================== [V1-C] ANÁLISIS CRONOLÓGICO DEL NICHO
# [v1.2.0] PERTINENCIA (valoración): SÍ es pertinente y viable porque las fuentes con metadatos
# (Semantic Scholar, Crossref, ORCID, OpenAlex, Scopus) aportan el AÑO de cada obra: se puede fechar
# la emergencia, el pico y la trayectoria de cada concepto del nicho. Las DEFINICIONES y los APORTES
# requieren lectura semántica de títulos y contexto → se delegan al motor LLM opcional [V1-L]; sin
# motor, la parte estadística (T43/T44/G21/G22) se genera igualmente.

def obras_fecheadas(perfiles):
    """[V1-C] Obras con año válido y deduplicadas por título normalizado: [(año, título, revista, citas)]."""
    vistas, sal = set(), []
    for p in perfiles:
        for _o in (p.obras or []):
            titulo, anio, revista, citas = (list(_o) + ["", "", "", 0])[:4]
            a = str(anio or "").strip()
            if not a.isdigit() or not (1900 <= int(a) <= 2100):
                continue
            t = re.sub(r"\s+", " ", str(titulo or "")).strip()
            clave = t.lower()
            if not t or clave in vistas:
                continue
            vistas.add(clave)
            try:
                c = int(citas or 0)
            except Exception:  # noqa: BLE001
                c = 0
            sal.append((int(a), t, str(revista or ""), c))
    sal.sort(key=lambda o: o[0])
    return sal


def matriz_termino_anio(obras, terminos):
    """[V1-C] {término: {año: n}} contando los términos del nicho en los TÍTULOS fechados (pura)."""
    por_anio = {}
    for a, t, _, _ in obras:
        toks = tokenizar(t)
        cnt = Counter(toks)
        for k in (2, 3):
            for ng in ngramas(toks, k):
                cnt[ng] += 1
        por_anio.setdefault(a, Counter()).update(cnt)
    sal = {}
    for term in terminos:
        tt = tuple(tokenizar(term))
        if not tt:
            continue
        clave = " ".join(tt)
        serie = {a: c[clave] for a, c in por_anio.items() if c.get(clave)}
        if serie:
            sal[term] = serie
    return sal


def _tendencia_serie(serie):
    """[V1-C] «ascendente» | «estable» | «declinante» comparando la primera y segunda mitad del período."""
    anios = sorted(serie)
    if len(anios) < 4:
        return "estable"
    medio = anios[len(anios) // 2]
    p1 = sum(v for a, v in serie.items() if a < medio)
    p2 = sum(v for a, v in serie.items() if a >= medio)
    if p2 >= p1 * 1.25 + 0.5:
        return "ascendente"
    if p1 >= p2 * 1.25 + 0.5:
        return "declinante"
    return "estable"


def fases_cronologicas(obras, n_fases=3):
    """[V1-C] Segmenta la producción en fases por terciles cronológicos de obras.
    Devuelve [dict(inicio, fin, n, terminos=Counter)] (pura y determinista)."""
    n = len(obras)
    if n < 6 or n_fases < 2:
        return []
    bordes = [round(i * n / n_fases) for i in range(n_fases + 1)]
    sal = []
    for i in range(n_fases):
        trozo = obras[bordes[i]:max(bordes[i + 1], bordes[i] + 1)]
        if not trozo:
            continue
        cnt = Counter()
        for _, t, _, _ in trozo:
            toks = tokenizar(t)
            for w in toks:
                if len(w) >= 5:
                    cnt[w] += 1
            for ng in ngramas(toks, 2):
                cnt[ng] += 1
        sal.append(dict(inicio=trozo[0][0], fin=trozo[-1][0], n=len(trozo), terminos=cnt))
    return sal


def divergencia_fases(f1, f2, k=12):
    """[V1-C] 1 − Jaccard entre los top-k términos de dos fases (0 = mismo foco, 1 = giro completo)."""
    t1 = {t for t, _ in _mc_det(f1["terminos"], k)}
    t2 = {t for t, _ in _mc_det(f2["terminos"], k)}
    if not t1 or not t2:
        return 0.0
    return round(1.0 - len(t1 & t2) / max(1, len(t1 | t2)), 3)


def analisis_cronologico(ctx, eid, log=None):
    """[V1-C] Cronología ESTADÍSTICA del nicho de una entidad (alimenta T43, T44, G21 y G22)."""
    pss = ctx.por_entidad.get(eid, [])
    obras = obras_fecheadas(pss)
    nichos = [f["termino"] for f in (ctx.nichos_ent.get(eid) or [])][:14]
    info = dict(obras=obras, terminos=nichos,
                matriz=matriz_termino_anio(obras, nichos) if obras and nichos else {},
                fases=[], divergencias=[])
    if obras and len(obras) >= 6:
        info["fases"] = fases_cronologicas(obras, 3)
        info["divergencias"] = [divergencia_fases(info["fases"][i], info["fases"][i + 1])
                                for i in range(len(info["fases"]) - 1)]
    ctx.crono[eid] = info
    return info


# ---------------- síntesis LLM del análisis cronológico (definiciones y aportes) ----------------
_SISTEMA_LLM = (
    "Eres un bibliometrista riguroso. Trabajas SOLO con el material proporcionado (títulos, años, "
    "revistas, citas y términos del nicho). Responde SIEMPRE con un único objeto JSON válido, sin "
    "markdown y sin texto fuera del JSON. No inventes títulos, años ni datos que no estén en el "
    "material; si no hay evidencia suficiente para un campo, devuelve la lista vacía."
)


def _material_entidad(ctx, eid, max_obras=50):
    """Bloque compacto y acotado con el material fechado y los términos del nicho de una entidad."""
    info = ctx.crono.get(eid) or {}
    nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
    lineas = [f"ENTIDAD: {nom}"]
    if info.get("terminos"):
        lineas.append("TÉRMINOS DEL NICHO (por score): " + "; ".join(info["terminos"][:12]))
    fases = info.get("fases") or []
    if fases:
        resumen = " | ".join(f"Fase {i + 1} {f['inicio']}-{f['fin']} ({f['n']} obras): "
                             + ", ".join(t for t, _ in _mc_det(f["terminos"], 6))
                             for i, f in enumerate(fases))
        lineas.append("FASES ESTADÍSTICAS: " + resumen)
    obras = info.get("obras") or []
    lineas.append(f"OBRAS FECHADAS ({len(obras)}; título [año, revista, citas]):")
    for a, t, rev, c in obras[:max_obras]:
        lineas.append(f"- {_recorte(t, 150)} [{a}, {_recorte(rev, 60)}, {c}]")
    return "\n".join(lineas)


def _pedir_json_llm(cfg, ctx, eid, tarea, schema, log=None):
    """[V1-L] Llamada genérica con reintentos y validación del JSON; devuelve dict o None."""
    ok, motivo = llm_disponible(cfg, log=log)
    if not ok:
        if log:
            log(f"Análisis LLM no disponible ({motivo})", "aviso")
        return None
    material = _material_entidad(ctx, eid)
    usuario = (f"{tarea}\n\nMATERIAL:\n{material}\n\n"
               f"FORMATO DE RESPUESTA (JSON estricto):\n{schema}")
    texto, err = llm_chat(cfg, _SISTEMA_LLM, usuario, max_tokens=1800, log=log)
    if err:
        if log:
            log(f"Motor LLM ({tarea.splitlines()[0][:60]}…): {err}", "aviso")
        return None
    dato = _extraer_json_llm(texto)
    if not isinstance(dato, dict):
        if log:
            log("El motor LLM no devolvió JSON válido: sección omitida", "aviso")
        return None
    return dato


def analisis_llm_cronologico(cfg, ctx, eid, log=None):
    """[V1-L]+[V1-C] Tres consultas al motor: (1) evolución/fases, (2) definiciones de los conceptos
    clave, (3) aportes de las obras. Guarda resultados en ctx.llm_crono/llm_defs/llm_aportes.
    Cada consulta es independiente: si una falla, las demás se conservan."""
    esquema_fases = ('{"fases": [{"periodo": "2015-2018", "nombre_es": "...", "nombre_en": "...", '
                     '"descripcion_es": "...", "descripcion_en": "..."}], '
                     '"evolucion_es": "3-5 frases", "evolucion_en": "3-5 sentences", '
                     '"hitos": [{"anio": 2019, "hito_es": "...", "hito_en": "..."}]}')
    esquema_defs = ('{"definiciones": [{"concepto": "...", "definicion_es": "...", "definicion_en": "...", '
                    '"rol_en_nicho_es": "...", "rol_en_nicho_en": "..."}]}')
    esquema_aportes = ('{"aportes": [{"anio": 2020, "obra": "título EXACTO del material", '
                       '"aporte_es": "...", "aporte_en": "...", "tipo": "teórico|metodológico|aplicado|revisión"}]}')
    res = dict(crono=None, defs=None, aportes=None)
    res["crono"] = _pedir_json_llm(
        cfg, ctx, eid,
        "TAREA: reconstruye la EVOLUCIÓN CRONOLÓGICA del nicho del autor a partir de las obras fechadas. "
        "Agrupa las obras en 2-4 fases coherentes (usa rangos de años REALES del material), nombra cada "
        "fase, descríbela (qué conceptos dominan y cómo cambian) y señala hasta 5 hitos con su año.",
        esquema_fases, log=log)
    res["defs"] = _pedir_json_llm(
        cfg, ctx, eid,
        "TAREA: para los 4-6 conceptos MÁS IMPORTANTES del nicho (términos de mayor score), da su "
        "DEFINICIÓN breve (1-2 frases, conocimiento de dominio estándar) y su ROL en el nicho del autor "
        "según el material (cómo y desde cuándo lo usa).",
        esquema_defs, log=log)
    res["aportes"] = _pedir_json_llm(
        cfg, ctx, eid,
        "TAREA: identifica los APORTES (contribuciones) del autor a partir de las obras: elige hasta 12 "
        "obras representativas (mezcla las más citadas y las de cada fase) y describe el aporte de cada "
        "una en una frase, inferido del título/revista. Usa el campo «obra» EXACTAMENTE igual que en el "
        "material. Si un aporte no puede inferirse razonablemente, omite esa obra. «tipo» ∈ "
        "teórico|metodológico|aplicado|revisión.",
        esquema_aportes, log=log)
    n_ok = sum(1 for v in res.values() if v)
    if log:
        log(f"Análisis LLM cronológico: {n_ok}/3 consultas con resultado válido (entidad {eid + 1})", "info" if n_ok else "aviso")
    return res if n_ok else None


# ================================================================== [V1-J] EVALUACIÓN DE EXISTENCIA DE NICHO
# [v1.3.0] «¿Posee realmente un nicho académico?» en LOS CUATRO REGÍMENES de agrupar_entidades:
#   · «unico»: nicho de UN autor (uno o varios perfiles fusionados); señal extra = consistencia entre
#     perfiles del mismo autor (>= 60 % de los perfiles = evidencia fuerte).
#   · «varios»: nicho individual de cada autor con comparación entre pares del lote (SI relativo).
#   · «instituciones»: nicho institucional = tema donde CONVERGEN varios autores distintos (masa
#     crítica), no un simple agregado de TF-IDF.
#   · «auto»: la lógica del tipo de cada entidad (autor → «varios»; institución → «instituciones»).
# Funciones PURAS (sin dependencias nuevas; sin scipy: Mann-Kendall implementado en Python puro),
# fórmulas documentadas en cada docstring, excepciones que nunca rompen la corrida y resultados
# reproducibles con _mc_det. Integración: paso «19. Evaluación del nicho» del Pipeline (función
# evaluar_nicho_entidad), tablas T47/T48/T49, gráfica G23 y sección 7 del informe Word / 4 del PDF.

UMBRAL_PERSISTENCIA = 0.6      # niche_estable: persistencia >= 0.6 [V1-J]
UMBRAL_MASA = 3                # convergencia institucional: autores_distintos >= 3 [V1-J]
UMBRAL_CONVERGENCIA = 0.20     # convergencia institucional: >= 20 % de la plantilla [V1-J]
UMBRAL_JS = 0.10               # divergencia significativa (distancia Jensen-Shannon, base 2) [V1-J]
UMBRAL_CONCENTRACION = 0.25    # ventana en «explotación» si el término dominante concentra >= 0.25 [V1-J]
K_VENTANAS = 10                # top-k de la persistencia temporal [V1-J]


def _si_no(v):
    """[V1-J] Render de una condición del veredicto: True→«sí», False→«no», None→«—»."""
    return "sí" if v is True else ("no" if v is False else "—")


def regimen_efectivo(modo, entidad, comparar_autores=True):
    """[V1-J] Régimen efectivo de una entidad: «unico» manda sobre toda la corrida; en los demás
    casos el TIPO de la entidad decide (institución → «instituciones»; autor → «varios»).
    En «auto» esto es exactamente la lógica pedida; en «varios»/«instituciones» coincide con el modo.
    [v1.6.2] Sin comparación entre autores elegida, cada AUTOR va en régimen «unico»
    individual aunque entren varios; las instituciones no cambian."""
    if str((entidad or {}).get("tipo", "autor")) == "institucion":
        return "unico" if modo == "unico" else "instituciones"
    if modo == "unico" or not comparar_autores:
        return "unico"
    return "varios"


# ------------------------------------------------------------------ 1) SI relativo
def calcular_si_relativo(distribucion_entidad, distribucion_baseline):
    """[V1-J] Índice de SELECTIVIDAD RELATIVA (SI) por término:
        SI(t) = (X_s / X_T) / (N_s / N_T)
    donde X_s = peso del término s en la ENTIDAD, X_T = suma de todos los pesos de la entidad,
    N_s = peso del mismo término en la LÍNEA BASE y N_T = suma de pesos de la línea base.
    SI > 1 → el término está SOBRERREPRESENTADO en la entidad frente a la base (evidencia de
    distinción); SI < 1 → infrarrepresentado; SI ≈ 1 → proporción igual a la base.
    Los términos ausentes en la base se suavizan con un seudorecuento de 0,5 (smoothing «add-½»)
    para evitar divisiones por cero: el SI resultante es finito y CONSERVADOR; los SI se recortan
    a 999 para evitar valores degenerados. Pura: devuelve {término: SI} redondeado a 3 decimales
    (solo términos presentes en la entidad con peso > 0)."""
    try:
        ent = {str(k): float(v) for k, v in dict(distribucion_entidad or {}).items() if float(v) > 0}
        base = {str(k): float(v) for k, v in dict(distribucion_baseline or {}).items() if float(v) > 0}
    except Exception:  # noqa: BLE001 — distribuciones malformadas → SI vacío, nunca lanza
        return {}
    x_t = sum(ent.values())
    n_t = sum(base.values())
    if x_t <= 0 or n_t <= 0:
        return {}
    sal = {}
    for t, x_s in ent.items():
        n_s = base.get(t, 0.0)
        n_s = n_s if n_s > 0 else 0.5        # suavizado add-½
        sal[t] = round(min((x_s / x_t) / (n_s / n_t), 999.0), 3)
    return sal


# ------------------------------------------------------------------ 2) línea base por régimen
def construir_baseline(entidades, modo, conceptos_campo=None, eid_objetivo=None, distribuciones=None,
                       comparar_autores=True):
    """[V1-J] LÍNEA BASE para el SI relativo, adaptada al régimen:
      · «varios»: distribución temática AGREGADA del RESTO de entidades del lote (comparación entre pares).
      · «instituciones»: distribución agregada del RESTO DE INSTITUCIONES del lote (no cuenta autores).
      · «unico» con >= 3 entidades en el lote: el lote actúa como pares (resto de entidades).
      · «unico» con < 3 entidades: usa conceptos_campo (x_concepts de OpenAlex del campo) si existe
        (fuente="campo"); si no, disponible=False y fuente="propio" — el SI propio queda INFORMATIVO,
        no comparable.
      · «auto»: el TIPO de la entidad objetivo decide (autor → «varios»; institución → «instituciones»).
    entidades: lista de dicts (se usa «tipo»); distribuciones: {eid: dict término→peso}.
    Devuelve dict(distribucion=Counter, fuente="lote"|"campo"|"propio", disponible=bool)."""
    sal = dict(distribucion=Counter(), fuente="propio", disponible=False)
    distribuciones = distribuciones or {}
    if not isinstance(eid_objetivo, int) or eid_objetivo < 0 or eid_objetivo >= len(entidades or []):
        return sal
    tipo = str((entidades[eid_objetivo] or {}).get("tipo", "autor"))
    modo_ef = regimen_efectivo(modo, {"tipo": tipo}, comparar_autores)
    # [v1.6.2] autor sin comparación elegida: línea base propio/campo, NUNCA el resto del lote
    if modo_ef == "unico" and (len(entidades) < 3 or (tipo == "autor" and not comparar_autores)):
        try:
            campo = {str(k): float(v) for k, v in dict(conceptos_campo or {}).items() if float(v or 0) > 0}
        except Exception:  # noqa: BLE001
            campo = {}
        if campo:
            sal["distribucion"] = Counter(campo)
            sal["fuente"] = "campo"
            sal["disponible"] = True
        return sal
    acum = Counter()
    n_pares = 0
    for eid, dist in distribuciones.items():
        if eid == eid_objetivo or not dist:
            continue
        if modo_ef == "instituciones" and \
                str((entidades[eid] or {}).get("tipo", "autor")) != "institucion":
            continue
        try:
            acum.update({str(k): float(v) for k, v in dict(dist).items() if float(v or 0) > 0})
            n_pares += 1
        except Exception:  # noqa: BLE001
            continue
    if n_pares > 0:
        sal["distribucion"] = acum
        sal["fuente"] = "lote"
        sal["disponible"] = True
    return sal


# ------------------------------------------------------------------ 3) selectividad y amplitud
def calcular_selectividad_amplitud(obras, h_index, tipo_entidad="autor"):
    """[V1-J] SELECTIVIDAD (S) y AMPLITUD (A) temáticas del AUTOR a partir de sus obras fechadas.
    Fórmulas documentadas (puras y deterministas):
      · Cada título se tokeniza (lemas, sin stopwords). Los 3 términos más frecuentes de los títulos
        definen el NÚCLEO temático (core) del autor.
      · S (selectividad) = n_obras_nucleo / n_obras → fracción de la producción que pertenece al
        núcleo [0, 1]: valores altos = producción selectiva alrededor del tema central.
      · Cada obra se asigna a su término dominante (el primer término del núcleo que aparece en el
        título; si ninguno, bucket «otros»). Con H = entropía de Shannon de esa distribución (nats),
        A (amplitud) = exp(H) = NÚMERO EFECTIVO de temas (número de Hill de orden 1): A≈1 cartera
        monográfica; A mayor = cartera más amplia. Un autor con el núcleo muy concentrado y obras
        fuera del núcleo muestra S alto con A moderado; un generalista muestra S bajo con A alto.
      · El h-index NO entra en las fórmulas (S/A miden especialización temática, no impacto); se
        devuelve en el resultado como contexto de la condición de impacto del veredicto.
    obras: [(año, título, revista, citas)]. En instituciones devuelve (None, motivo) — «no aplica a
    nivel institucional»; sin obras fechadas también (None, motivo). Devuelve (dict, motivo)."""
    if str(tipo_entidad) == "institucion":
        return None, "no aplica a nivel institucional"
    try:
        listado = [(str(t or "")) for _a, t, _r, _c in (obras or []) if str(t or "").strip()]
    except Exception:  # noqa: BLE001
        return None, "obras no interpretables"
    if not listado:
        return None, "sin obras fechadas"
    frec = Counter()
    for t in listado:
        frec.update(tokenizar(t))
    nucleo = [t for t, _ in _mc_det(frec, 3) if len(t) >= 5]
    if not nucleo:
        return None, "títulos sin vocabulario suficiente"
    en_nucleo, dominantes = 0, []
    for t in listado:
        toks = set(tokenizar(t))
        toca = next((k for k in nucleo if all(w in toks for w in k.split())), None)
        if toca:
            en_nucleo += 1
            dominantes.append(toca)
        else:
            dominantes.append("otros")
    s = en_nucleo / len(listado)
    h = shannon([sum(1 for d in dominantes if d == k) for k in set(dominantes)])
    a = round(math.exp(h), 3)
    return dict(selectividad=round(s, 3), amplitud=a, n_obras=len(listado), n_nucleo=en_nucleo,
                terminos_nucleo=nucleo, h_index=(h_index if isinstance(h_index, int) else None),
                motivo=""), ""


# ------------------------------------------------------------------ 4) Rao-Stirling y cuadrantes
def calcular_rao_stirling(distribucion_temas, matriz_disimilaridad=None, temas_orden=None):
    """[V1-J] Diversidad de RAO-STIRLING:
        D = Σ_{i≠j} p_i · p_j · d_ij  (= 2·Σ_{i<j} p_i · p_j · d_ij)            (Stirling 2007, «diversity: heterogeneity + balance +
    disparity»): p_i = peso relativo del tema i (los pesos comparten la suma 1) y d_ij = disimilitud
    entre los temas i y j. Con d_ij ∈ [0, 1], D ∈ [0, 1]: D bajo = temas parecidos entre sí (foco
    cohesionado); D alto = temas dispares bien balanceados (interdisciplinariedad real).
    Sin matriz explícita, la disimilitud POR DEFECTO es 1 − Jaccard entre las PALABRAS de cada tema
    (los temas son cadenas «palabra palabra …»): 0 = mismos conceptos, 1 = sin solapamiento.
    matriz_disimilaridad admite dict {(a, b): d} (pares no ordenados), dict de dicts anidado o lista
    de listas alineada con temas_orden; los pares ausentes usan la disimilitud por defecto.
    Devuelve (D redondeado a 4 decimales, motivo); distribución vacía → (None, motivo)."""
    try:
        pesos = {str(k): float(v) for k, v in dict(distribucion_temas or {}).items() if float(v) > 0}
    except Exception:  # noqa: BLE001
        return None, "distribución de temas no interpretable"
    total = sum(pesos.values())
    if not pesos or total <= 0:
        return None, "sin temas con peso"
    p = {t: w / total for t, w in pesos.items()}
    lista = list(p)

    def _d(a, b):
        if isinstance(matriz_disimilaridad, dict):
            v = matriz_disimilaridad.get((a, b), matriz_disimilaridad.get((b, a)))
            if isinstance(v, dict):
                v = v.get(b, v.get(a))
            if v is not None:
                try:
                    return max(0.0, min(1.0, float(v)))
                except Exception:  # noqa: BLE001
                    pass
        elif isinstance(matriz_disimilaridad, (list, tuple)) and temas_orden:
            try:
                i, j = list(temas_orden).index(a), list(temas_orden).index(b)
                return max(0.0, min(1.0, float(matriz_disimilaridad[i][j])))
            except Exception:  # noqa: BLE001
                pass
        return 1.0 - _jaccard(a, b)

    d_total = 0.0
    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            d_total += p[lista[i]] * p[lista[j]] * _d(lista[i], lista[j])
    return round(min(1.0, 2.0 * d_total), 4), ""


def cuadrante_rao_si(D, si_max, umbral_d=0.5, umbral_si=1.0):
    """[V1-J] Cuadrante del espacio (Rao-Stirling D, SI máximo) que combina diversidad y distinción:
      · baja D + alto SI → «nicho fuerte»   · alta D + alto SI → «multi-nicho»
      · baja D + bajo SI → «mainstream»     · alta D + bajo SI → «fragmentado»
    Umbrales: D >= 0.5 se considera alta diversidad; SI > 1 distinción frente a la base.
    D o si_max None → None (sin cuadrante)."""
    if D is None or si_max is None:
        return None
    try:
        alta_d = float(D) >= umbral_d
        alto_si = float(si_max) > umbral_si
    except Exception:  # noqa: BLE001
        return None
    if alto_si and not alta_d:
        return "nicho fuerte"
    if alto_si and alta_d:
        return "multi-nicho"
    if not alto_si and not alta_d:
        return "mainstream"
    return "fragmentado"


# ------------------------------------------------------------------ 5) mapa estratégico de Callon
def mapeo_callon(clusters, matriz_coocurrencia):
    """[V1-J] MAPA ESTRATÉGICO DE CALLON por clúster de términos (aplica a los cuatro regímenes):
      · densidad (eje Y)    = Σ co-ocurrencia INTERNA del clúster / nº términos del clúster — fuerza
        de los lazos dentro del clúster (cohesión temática).
      · centralidad (eje X) = Σ co-ocurrencia EXTERNA del clúster (contra TODOS los términos de los
        demás clústeres) / nº términos del clúster — grado de interacción con el resto del corpus.
    Cuadrantes por la MEDIANA de cada eje entre clústeres (determinista; con UN SOLO clúster la
    referencia es 0: «alta» si el valor es > 0):
      · «nicho» (baja C, alta D) · «motor» (alta C, alta D) · «básico» (alta C, baja D)
      · «emergente/declinante» (baja C, baja D)
    clusters: lista de clústeres (cada uno lista de términos); matriz_coocurrencia: dict
    {(a, b): peso} con pares NO ordenados (los pares ausentes valen 0).
    Devuelve lista de dicts (cluster, terminos, n_terminos, densidad, centralidad, etiqueta)."""
    clus = []
    for c in (clusters or []):
        terms = []
        for t in (c or []):
            t = str(t or "").strip()
            if t and t not in terms:
                terms.append(t)
        if terms:
            clus.append(terms)
    if not clus:
        return []
    matriz = matriz_coocurrencia or {}

    def _peso(a, b):
        if a == b:
            return 0.0
        try:
            v = matriz.get((a, b), matriz.get((b, a)))
            return float(v) if v is not None else 0.0
        except Exception:  # noqa: BLE001
            return 0.0

    filas = []
    for i, terms in enumerate(clus):
        n_t = len(terms)
        dens = sum(_peso(terms[x], terms[y]) for x in range(n_t) for y in range(x + 1, n_t)) / max(1, n_t)
        fuera = sorted({t for j, otros in enumerate(clus) if j != i for t in otros})
        cent = sum(_peso(t, o) for t in terms for o in fuera) / max(1, n_t)
        filas.append(dict(cluster=i, terminos=terms, n_terminos=n_t,
                          densidad=round(dens, 4), centralidad=round(cent, 4)))

    def _mediana(vals):
        v = sorted(vals)
        n = len(v)
        return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2.0

    def _alta(vals, x):
        """Alta/baja de un eje: > mediana; si TODOS los clústeres comparten el mismo valor la mediana
        no discrimina y la referencia pasa a ser 0 (alta solo si x > 0) — determinista."""
        if len(set(vals)) <= 1:
            return x > 0
        return x > _mediana(vals)

    if len(filas) == 1:
        alta_d_0 = filas[0]["densidad"] > 0
        alta_c_0 = filas[0]["centralidad"] > 0
        filas[0]["etiqueta"] = ("motor" if (alta_d_0 and alta_c_0) else
                                "nicho" if alta_d_0 else
                                "básico" if alta_c_0 else "emergente/declinante")
        return filas
    dens_v = [f["densidad"] for f in filas]
    cent_v = [f["centralidad"] for f in filas]
    for f in filas:
        alta_d = _alta(dens_v, f["densidad"])
        alta_c = _alta(cent_v, f["centralidad"])
        f["etiqueta"] = ("motor" if (alta_d and alta_c) else
                         "nicho" if (alta_d and not alta_c) else
                         "básico" if (alta_c and not alta_d) else "emergente/declinante")
    return filas


# ------------------------------------------------------------------ 6) Mann-Kendall puro
def test_mann_kendall(serie_anual, alfa=0.05):
    """[V1-J] Test NO paramétrico de MANN-KENDALL sobre la serie anual (implementación PURA; no se
    usa ni se requiere scipy). Con n = nº de años con datos (valor > 0) ordenados cronológicamente:
      · S = Σ_{i<j} sign(x_j − x_i)
      · Var(S) = [n(n−1)(2n+5) − Σ_p t_p(t_p−1)(2t_p+5)] / 18, con corrección por empates (t_p =
        nº de repeticiones del valor p).
      · Z = (S−1)/√Var(S) si S>0; (S+1)/√Var(S) si S<0; 0 si S=0.
      · p (bilateral) = 2·(1 − Φ(|Z|)), con Φ(z) = 0.5·(1 + erf(z/√2)) vía math.erf.
    Tendencia: «ascendente» si Z>0 y p<alfa; «declinante» si Z<0 y p<alfa; «sin tendencia» en otro
    caso (con n <= 4 el test no puede alcanzar alfa=0.05: se reporta honestamente).
    serie_anual: {año: valor}. Con < 3 años con datos devuelve (None, «datos insuficientes»);
    nunca lanza."""
    try:
        pares = sorted((int(a), float(v)) for a, v in dict(serie_anual or {}).items() if float(v) > 0)
    except Exception:  # noqa: BLE001
        return None, "serie no interpretable"
    xs = [v for _, v in pares]
    if len(xs) < 3:
        return None, "datos insuficientes"
    n = len(xs)
    s = 0
    for i in range(n - 1):
        for j in range(i + 1, n):
            d = xs[j] - xs[i]
            s += 1 if d > 0 else (-1 if d < 0 else 0)
    empates = Counter(xs)
    var_s = (n * (n - 1) * (2 * n + 5)
             - sum(t * (t - 1) * (2 * t + 5) for t in empates.values() if t > 1)) / 18.0
    if var_s <= 0:
        z, p = 0.0, 1.0
    else:
        z = (s - 1) / math.sqrt(var_s) if s > 0 else ((s + 1) / math.sqrt(var_s) if s < 0 else 0.0)
        p = 2.0 * (1.0 - 0.5 * (1.0 + math.erf(abs(z) / math.sqrt(2.0))))
        p = min(1.0, max(0.0, p))
    if p < alfa and z > 0:
        tendencia = "ascendente"
    elif p < alfa and z < 0:
        tendencia = "declinante"
    else:
        tendencia = "sin tendencia"
    res = dict(s=int(s), var_s=round(var_s, 4), z=round(z, 4), p_valor=round(p, 6), alfa=float(alfa),
               tendencia=tendencia, n_anios=n, significativo=bool(p < alfa))
    return res, ""


# ------------------------------------------------------------------ 7) persistencia temporal del nicho
def estabilidad_niche(terminos_top, ventanas_temporales, k=10):
    """[V1-J] PERSISTENCIA temporal de los términos del nicho:
        persistencia(t) = nº de ventanas donde t está en el top-k de la ventana / nº de ventanas
    (top-k por frecuencia con desempate determinista _mc_det). El término es «estable» si
    persistencia >= 0.6 (UMBRAL_PERSISTENCIA); el nicho GLOBAL se considera estable cuando la media
    de persistencia de los términos top alcanza el mismo umbral (nicho_estable/persistencia_media).
    ventanas_temporales: lista de dicts/Counters {término: frecuencia} — p. ej. los «terminos» de las
    fases cronológicas [V1-C]. Con < 2 ventanas devuelve (None, «menos de 2 ventanas temporales»);
    sin términos → (None, motivo). Nunca lanza."""
    try:
        ventanas = []
        for v in (ventanas_temporales or []):
            w = {str(a): float(b) for a, b in dict(v or {}).items() if float(b or 0) > 0}
            if w:
                ventanas.append(w)
    except Exception:  # noqa: BLE001
        return None, "ventanas no interpretables"
    if len(ventanas) < 2:
        return None, "menos de 2 ventanas temporales"
    k_i = max(1, int(k or 10))
    top_terminos = [str(t) for t in (terminos_top or [])]
    if not top_terminos:
        return None, "sin términos del nicho"
    tops = [{t for t, _ in _mc_det(v, k_i)} for v in ventanas]
    sal = {}
    for t in top_terminos:
        n_en = sum(1 for tp in tops if t in tp)
        pers = n_en / len(ventanas)
        sal[t] = dict(persistencia=round(pers, 3), estable=bool(pers >= UMBRAL_PERSISTENCIA))
    media = sum(d["persistencia"] for d in sal.values()) / len(sal)
    resumen = dict(terminos=sal, k=k_i, n_ventanas=len(ventanas), persistencia_media=round(media, 3),
                   nicho_estable=bool(media >= UMBRAL_PERSISTENCIA))
    return resumen, ""


# ------------------------------------------------------------------ 8) trayectoria exploración→explotación
def trayectoria_exploracion_explotacion(obras_por_anio, n_ventanas=3,
                                        umbral_concentracion=UMBRAL_CONCENTRACION):
    """[V1-J] Trayectoria EXPLORACIÓN→EXPLOTACIÓN del nicho a lo largo del tiempo:
      · Las obras fechadas se agrupan en ventanas por terciles cronológicos (la misma mecánica de
        fases_cronologicas [V1-C]; con < 6 obras → (None, «obras insuficientes»)).
      · Por ventana: entropía de Shannon (nats) de la distribución de términos (UNIGRAMAS de los
        títulos) y CONCENTRACIÓN = peso del término dominante / total de unigramas de la ventana.
      · Estado de la ventana: «explotación» si concentración >= umbral_concentracion (0.25 por
        defecto — la producción se concentra en el tema core); «exploración» en otro caso
        (cartera diversa, conceptos nuevos).
      · TRANSICIÓN exploración→explotación sostenida: existe un punto i tal que TODAS las ventanas
        siguientes a la primera de explotación lo son (>= 2 ventanas consecutivas de explotación)
        tras al menos una de exploración; se reporta el año de inicio de la explotación.
    obras_por_anio: {año: [títulos]}. Devuelve (dict, motivo); nunca lanza."""
    try:
        obras = []
        for a, titulos in dict(obras_por_anio or {}).items():
            anio = int(a)
            for t in (titulos or []):
                s = re.sub(r"\s+", " ", str(t or "")).strip()
                if s:
                    obras.append((anio, s, "", 0))
    except Exception:  # noqa: BLE001
        return None, "obras no interpretables"
    obras.sort(key=lambda o: o[0])
    fases = fases_cronologicas(obras, max(2, int(n_ventanas)))
    if len(fases) < 2:
        return None, "obras insuficientes (se requieren al menos 6 obras fechadas)"
    ventanas = []
    for f in fases:
        # distribución SOLO de unigramas: los bigramas de fases_cronologicas diluirían la concentración
        cnt = {t: c for t, c in (f.get("terminos") or {}).items() if " " not in str(t)}
        total = sum(cnt.values())
        if total <= 0:
            continue
        par = _mc_det(cnt, 1)
        dom, peso_dom = par[0] if par else ("—", 0)
        conc = peso_dom / total
        ventanas.append(dict(inicio=f["inicio"], fin=f["fin"], n=f["n"],
                             entropia=round(shannon(list(cnt.values())), 3),
                             concentracion=round(conc, 3), dominante=dom,
                             estado="explotación" if conc >= umbral_concentracion else "exploración"))
    if len(ventanas) < 2:
        return None, "ventanas vacías"
    estados = [v["estado"] for v in ventanas]
    transicion, anio_trans = False, None
    for i in range(len(estados) - 1):
        if estados[i] == "exploración" and all(e == "explotación" for e in estados[i + 1:]) \
                and (len(estados) - 1 - i) >= 2:
            transicion, anio_trans = True, ventanas[i + 1]["inicio"]
            break
    resumen = dict(ventanas=ventanas, transicion=transicion, anio_transicion=anio_trans,
                   umbral_concentracion=float(umbral_concentracion), estado_final=estados[-1])
    return resumen, ""


# ------------------------------------------------------------------ 9) convergencia institucional
def convergencia_institucional(entidad, matriz_autor_tema, cuadrantes=None, persistencias=None,
                               umbral_masa=UMBRAL_MASA, umbral_convergencia=UMBRAL_CONVERGENCIA):
    """[V1-J] Nicho INSTITUCIONAL: tema donde CONVERGEN VARIOS AUTORES DISTINTOS de la institución
    (masa crítica) — no un simple agregado de TF-IDF. Para cada tema:
      · autores_distintos  = nº de autores de la institución con ese tema
      · convergencia       = autores_distintos / total_autores
      · masa_critica       = autores_distintos >= umbral_masa (3) Y convergencia >= umbral_convergencia (0.20)
      · nicho_institucional = masa_critica Y cuadrante Callon «nicho» Y persistencia >= 0.6
    matriz_autor_tema: {autor: {tema: peso>0}} (desglose por líneas temáticas de OpenAlex; en fuentes
    SIN desglose por autor la función devuelve datos_insuficientes=True y NO se emite veredicto
    institucional). cuadrantes: {tema: etiqueta Callon}; persistencias: {tema: fracción} (ambos
    opcionales, de mapeo_callon y estabilidad_niche). Umbrales configurables.
    Devuelve dict(entidad, total_autores, umbral_masa, umbral_convergencia, temas=[…], nichos=[…],
    datos_insuficientes, motivo). Nunca lanza."""
    nombre = str((entidad or {}).get("nombre") or "?")
    sal = dict(entidad=nombre, total_autores=0, umbral_masa=int(umbral_masa),
               umbral_convergencia=float(umbral_convergencia), temas=[], nichos=[],
               datos_insuficientes=True, motivo="")
    try:
        autores = {}
        for a, temas in dict(matriz_autor_tema or {}).items():
            limpio = {str(t): float(w) for t, w in dict(temas or {}).items() if float(w or 0) > 0}
            if limpio:
                autores[str(a)] = limpio
    except Exception:  # noqa: BLE001
        autores = {}
    total = len(autores)
    sal["total_autores"] = total
    if total == 0:
        sal["motivo"] = ("la institución no tiene autores desglosados por tema "
                         "(fuente distinta de OpenAlex); no se emite veredicto institucional")
        return sal
    sal["datos_insuficientes"] = False
    contador = Counter()
    for temas in autores.values():
        contador.update(temas.keys())
    filas = []
    for t, n in _mc_det(contador):
        cuad = (cuadrantes or {}).get(t)
        pers = (persistencias or {}).get(t)
        masa = bool(n >= umbral_masa and (n / total) >= umbral_convergencia)
        es_nicho = bool(masa and cuad == "nicho" and pers is not None
                        and float(pers) >= UMBRAL_PERSISTENCIA)
        filas.append(dict(tema=t, autores_distintos=int(n), convergencia=round(n / total, 3),
                          masa_critica=masa, cuadrante_callon=cuad,
                          persistencia=(round(float(pers), 3) if pers is not None else None),
                          nicho_institucional=es_nicho))
    sal["temas"] = filas
    sal["nichos"] = [f["tema"] for f in filas if f["nicho_institucional"]]
    return sal


# ------------------------------------------------------------------ 10) consistencia entre perfiles
def consistencia_entre_perfiles(perfiles_entidad, terminos_core):
    """[V1-J] CONSISTENCIA ENTRE PERFILES del mismo autor: para cada término core, fracción de los
    perfiles de la ENTIDAD donde aparece (unigramas + n-gramas por segmentos, con _contiene_termino,
    igual que el resto del análisis). consistencia_global = media de las fracciones;
    señal_fuerte = consistencia_global >= 0.6 (el nicho aparece en >= 60 % de los perfiles: evidencia
    fuerte de que no es un artefacto de un solo perfil).
    Con un solo perfil devuelve (None, «un solo perfil»). Devuelve (dict, motivo). Nunca lanza."""
    ps = list(perfiles_entidad or [])
    if len(ps) <= 1:
        return None, "un solo perfil"
    conjuntos = []
    for p in ps:
        try:
            uni = tokenizar(_tema(p))
            conjuntos.append(set(uni) | set(ngramas_de_segmentos(_tema(p), 2))
                             | set(ngramas_de_segmentos(_tema(p), 3)))
        except Exception:  # noqa: BLE001
            conjuntos.append(set())
    fracciones = {}
    for t in (terminos_core or [])[:20]:
        t = str(t or "").strip()
        if not t:
            continue
        n_en = sum(1 for c in conjuntos if _contiene_termino(c, t))
        fracciones[t] = round(n_en / len(ps), 3)
    if not fracciones:
        return None, "sin términos core"
    global_media = sum(fracciones.values()) / len(fracciones)
    return dict(terminos=fracciones, consistencia_global=round(global_media, 3),
                señal_fuerte=bool(global_media >= UMBRAL_PERSISTENCIA), n_perfiles=len(ps)), ""


# ------------------------------------------------------------------ helpers del evaluador [V1-J]
def _coocurrencia_pares(perfiles_entidad, clusters):
    """[V1-J] Co-ocurrencia entre TODOS los términos de los clústeres del nicho, en forma de dict
    {(a, b): nº de perfiles que contienen ambos} (pares no ordenados; misma mecánica de
    matriz_coocurrencia: un perfil = un documento, la presencia exige todas las palabras)."""
    try:
        conj = []
        for p in (perfiles_entidad or []):
            uni = tokenizar(_tema(p))
            conj.append(set(uni) | set(ngramas_de_segmentos(_tema(p), 2)))
        terminos = []
        for c in (clusters or []):
            for t in (c or []):
                t = str(t or "").strip()
                if t and t not in terminos:
                    terminos.append(t)
        sal = {}
        for i, a in enumerate(terminos):
            for b in terminos[i + 1:]:
                co = sum(1 for s in conj if _contiene_termino(s, a) and _contiene_termino(s, b))
                if co:
                    sal[(a, b)] = co
        return sal
    except Exception:  # noqa: BLE001
        return {}


def _matriz_autor_tema(perfiles_entidad):
    """[V1-J] {autor: {término: peso}} desde las líneas «Líneas de X: …» de los perfiles institucionales
    (OpenAlex): unigramas + bigramas + trigramas por segmentos, igual que el resto del análisis (así
    los temas institucionales son términos como «aprendizaje automático» y no palabras sueltas). Los
    autores listados sin líneas temáticas NO aportan temas (el desglose es la evidencia). Si no hay
    desglose, devuelve {} y la convergencia se declara con datos insuficientes."""
    try:
        matriz = {}
        for p in (perfiles_entidad or []):
            for linea in str(p.texto or "").split("\n"):
                if linea.startswith("Líneas de "):
                    cuerpo = linea[len("Líneas de "):]
                    autor, _, resto = cuerpo.partition(":")
                    autor = autor.strip(" «»")
                    if autor and resto.strip():
                        c = matriz.setdefault(autor, Counter())
                        c.update(tokenizar(resto))
                        for n in (2, 3):
                            c.update(ngramas_de_segmentos(resto, n))
        return {a: dict(c) for a, c in matriz.items()}
    except Exception:  # noqa: BLE001
        return {}


def _citas_nicho(obras, terminos_core):
    """[V1-J] Citas normalizadas de la condición de IMPACTO: media de citas de las obras DEL nicho
    (título que contiene algún término core) frente a las obras FUERA del nicho. Sin citas
    registradas → hay_citas=False (la condición queda None, nunca TRUE por defecto)."""
    try:
        filas = [(str(t or ""), int(c or 0)) for _a, t, _r, c in (obras or [])]
    except Exception:  # noqa: BLE001
        filas = []
    if not filas:
        return dict(hay_citas=False, comparable=False, motivo="sin obras fechadas")
    if not any(c > 0 for _t, c in filas):
        return dict(hay_citas=False, comparable=False, motivo="sin citas registradas en las obras")
    core = [_normalizar_clave(t) for t in (terminos_core or []) if _normalizar_clave(t)]
    en_nicho, fuera = [], []
    for t, c in filas:
        tn = _normalizar_clave(t)
        (en_nicho if any(k in tn for k in core) else fuera).append(c)
    media_en = sum(en_nicho) / len(en_nicho) if en_nicho else None
    media_fu = sum(fuera) / len(fuera) if fuera else None
    comparable = media_en is not None and media_fu is not None
    return dict(hay_citas=True, comparable=comparable,
                motivo=("" if comparable else
                        ("todas las obras fechadas caen dentro del núcleo" if en_nicho else
                         "ninguna obra fechada cae dentro del núcleo")),
                media_en=(round(media_en, 2) if media_en is not None else None),
                media_fuera=(round(media_fu, 2) if media_fu is not None else None),
                n_en=len(en_nicho), n_fuera=len(fuera),
                favorable=(bool(media_en > media_fu) if comparable else None))


def _dist_jensen_shannon(p, q):
    """[V1-J] DISTANCIA Jensen-Shannon entre dos distribuciones (dicts término→peso), base 2 y raíz
    cuadrada de la divergencia: resultado en [0, 1]; 0 = idénticas, 1 = soportes disjuntos."""
    claves = set(p) | set(q)
    tp = sum(p.values()) or 1.0
    tq = sum(q.values()) or 1.0
    js = 0.0
    for k in claves:
        pk, qk = p.get(k, 0.0) / tp, q.get(k, 0.0) / tq
        m = (pk + qk) / 2.0
        if pk > 0:
            js += 0.5 * pk * math.log2(pk / m)
        if qk > 0:
            js += 0.5 * qk * math.log2(qk / m)
    return math.sqrt(max(0.0, js))


def divergencia_distribuciones(distribucion_entidad, distribucion_baseline):
    """[V1-J] Divergencia entre la entidad y su línea base, para la condición de DISTINCIÓN:
      · js = distancia Jensen-Shannon (base 2, [0, 1]); SIGNIFICATIVA si js > 0.10 (UMBRAL_JS).
      · coseno = 1 − cos(p, q) entre los vectores de pesos (complementaria).
    Distribuciones vacías o malformadas → None (divergencia no calculable)."""
    try:
        pp = {str(k): float(v) for k, v in dict(distribucion_entidad or {}).items() if float(v) > 0}
        qq = {str(k): float(v) for k, v in dict(distribucion_baseline or {}).items() if float(v) > 0}
    except Exception:  # noqa: BLE001
        return None
    if not pp or not qq:
        return None
    js = _dist_jensen_shannon(pp, qq)
    cos = _cos_entre(pp, qq)
    return dict(js=round(js, 4), coseno=round(1.0 - cos, 4), significativa=bool(js > UMBRAL_JS))


# ------------------------------------------------------------------ 11) veredicto del nicho
def veredicto_niche(entidad, modo, resultados, comparar_autores=True):
    """[V1-J] VEREDICTO sobre la existencia real del nicho académico, para los CUATRO regímenes
    (unico | varios | instituciones | auto; el régimen EFECTIVO lo decide regimen_efectivo:
    en «auto» autor→«varios», institución→«instituciones»; en «unico» manda el modo).
    Condiciones (un None JAMÁS cuenta como TRUE; cada hueco de datos se declara en «razones»):
      · condicion_continuidad: el CLÚSTER PRINCIPAL del nicho cae en el cuadrante «nicho» de Callon
        (baja centralidad, alta densidad) Y persistencia >= 0.6 Y Mann-Kendall NO es significativa-
        mente declinante (MK None por datos insuficientes no bloquea por sí solo). En instituciones
        además: masa_critica=True en algún tema; si la convergencia no es evaluable → None.
        Regla de agregación: algún componente False → False; todos True → True; si no → None.
      · condicion_distincion: SI > 1 en >= 2 términos core Y línea base DISPONIBLE Y divergencia
        significativa (Jensen-Shannon > 0.10; se reporta también la distancia coseno). Línea base
        no disponible → None (SI propio solo informativo).
      · condicion_impacto: citas medias de las obras DEL nicho > citas medias de las obras FUERA
        (comparable y con obras a ambos lados). Sin citas o sin contraste → None.
      · consistencia_perfiles: solo en «unico» con > 1 perfil (señal_fuerte >= 0.6); None en otros
        regímenes (es la señal extra del régimen de autor único).
    Veredicto: 3 TRUE → «fuerte»; 2 TRUE y el tercero None → «moderado» (también 2 TRUE con el
    tercero False: dos condiciones confirmadas y una contradicha); 1 TRUE → «emergente»;
    0 TRUE con al menos dos condiciones evaluadas → «débil»; con dos o más condiciones None (o la
    entidad sin términos de nicho) → «sin_evidencia» por datos insuficientes.
    Devuelve dict(veredicto, condicion_continuidad, condicion_distincion, condicion_impacto,
    consistencia_perfiles, masa_critica, si_max, n_si_alto, persistencia, transicion_…
    , selectividad_S, amplitud_A, cuadrante_rao, razones, regimen, regimen_efectivo)."""
    r = dict(resultados or {})
    nombre = str((entidad or {}).get("nombre") or "?")
    tipo = str((entidad or {}).get("tipo", "autor"))
    n_perfiles_ent = len((entidad or {}).get("perfiles") or [])
    reg_ef = regimen_efectivo(modo, entidad, comparar_autores)
    razones = []
    if tipo == "autor" and not comparar_autores and modo != "unico":
        razones.append("Comparación entre autores no solicitada: régimen individual (unico), "
                       "línea base propio/campo, sin SI contra el resto del lote")
    sin_terminos = not (r.get("terminos_core") or [])

    # ---------- continuidad ----------
    callon = [c for c in (r.get("callon") or []) if isinstance(c, dict)]
    principal = callon[0] if callon else None
    etiq = principal.get("etiqueta") if principal else None
    c_cluster = (etiq == "nicho") if etiq is not None else None
    if etiq is not None:
        razones.append(f"Clúster principal del nicho en cuadrante «{etiq}» de Callon "
                       f"(densidad {_fmt_num(principal.get('densidad'))}, "
                       f"centralidad {_fmt_num(principal.get('centralidad'))})")
    else:
        razones.append("Mapa de Callon no evaluable (sin clústeres de nicho)")
    pers = r.get("persistencia") if isinstance(r.get("persistencia"), dict) else None
    p_val = pers.get("persistencia_media") if pers else None
    c_pers = (float(p_val) >= UMBRAL_PERSISTENCIA) if isinstance(p_val, (int, float)) else None
    if c_pers is None:
        razones.append(f"Persistencia no evaluable ({r.get('motivo_persistencia') or 'sin ventanas temporales'})")
    else:
        razones.append(f"Persistencia media del nicho {_fmt_num(p_val)} (umbral 0,6; "
                       f"{'estable' if c_pers else 'no estable'})")
    mk = r.get("mk")
    mk_d = mk[0] if isinstance(mk, tuple) else mk
    if isinstance(mk_d, dict):
        c_mk = not (mk_d.get("significativo") and mk_d.get("tendencia") == "declinante")
        razones.append(f"Mann-Kendall: {mk_d.get('tendencia')} (p={_fmt_num(mk_d.get('p_valor'))}; "
                       f"{mk_d.get('n_anios')} años)")
    else:
        c_mk = None
        razones.append(f"Mann-Kendall no evaluable ({r.get('motivo_mk') or 'datos insuficientes'})")
    masa_ok = None
    conv = r.get("convergencia")
    if reg_ef == "instituciones":
        if isinstance(conv, dict) and not conv.get("datos_insuficientes"):
            n_masa = sum(1 for f in (conv.get("temas") or []) if f.get("masa_critica"))
            masa_ok = bool(n_masa)
            razones.append(f"Masa crítica institucional: {n_masa} tema(s) con autores convergentes "
                           f"(umbral {conv.get('umbral_masa')} autores y "
                           f"{_pct(conv.get('umbral_convergencia', 0))} de la plantilla)")
        else:
            razones.append(f"Convergencia institucional no evaluable "
                           f"({(conv or {}).get('motivo') or 'sin desglose por autores'})")
    comps = [c_cluster, c_pers, c_mk] + ([masa_ok] if reg_ef == "instituciones" else [])
    if any(c is False for c in comps):
        continuidad = False
    elif comps and all(c is True for c in comps):
        continuidad = True
    else:
        continuidad = None

    # ---------- distinción ----------
    baseline = r.get("baseline") or {}
    si = r.get("si") or {}
    disponible = bool(baseline.get("disponible"))
    core = [str(t) for t in (r.get("terminos_core") or [])]
    si_max = max(si.values()) if si else None
    n_si_alto = sum(1 for t in core if si.get(t, 0) > 1)
    div = r.get("divergencia")
    if not disponible:
        distincion = None
        razones.append(f"Línea base no disponible (fuente «{baseline.get('fuente', 'propio')}»): "
                       "SI propio informativo, no comparable entre entidades")
    elif not si or sin_terminos:
        distincion = None
        razones.append("SI no evaluable (sin términos de nicho con peso)")
    elif div is None:
        distincion = None
        razones.append("Divergencia no calculable (distribuciones vacías)")
    else:
        distincion = bool(n_si_alto >= 2 and div.get("significativa"))
        razones.append(f"SI > 1 en {n_si_alto} de {len(core)} términos core (SI máx {_fmt_num(si_max)})")
        razones.append(f"Divergencia Jensen-Shannon {_fmt_num(div.get('js'))} "
                       f"(umbral 0,10; {'significativa' if div.get('significativa') else 'no significativa'} "
                       f"frente a la línea base «{baseline.get('fuente', 'lote')}»)")

    # ---------- impacto ----------
    citas = r.get("citas_nicho") or {}
    if not citas.get("hay_citas"):
        impacto = None
        razones.append(f"Sin citas utilizables ({citas.get('motivo') or 'sin obras fechadas'}): "
                       "condición de impacto no evaluable")
    elif not citas.get("comparable"):
        impacto = None
        razones.append(f"Sin contraste de citas ({citas.get('motivo')}): "
                       "condición de impacto no evaluable")
    else:
        impacto = bool(citas.get("favorable"))
        razones.append(f"Citas medias en el nicho {_fmt_num(citas.get('media_en'))} "
                       f"{'>' if impacto else '<='} fuera del nicho {_fmt_num(citas.get('media_fuera'))} "
                       f"({citas.get('n_en')} vs {citas.get('n_fuera')} obras)")

    # ---------- consistencia entre perfiles (solo «unico» con > 1 perfil) ----------
    if reg_ef == "unico" and n_perfiles_ent > 1:
        cons = r.get("consistencia")
        if isinstance(cons, dict):
            consistencia = bool(cons.get("señal_fuerte"))
            razones.append(f"Consistencia entre perfiles {_fmt_num(cons.get('consistencia_global'))} "
                           f"(umbral 0,6; {cons.get('n_perfiles')} perfiles; "
                           f"{'señal fuerte' if consistencia else 'señal débil'})")
        else:
            consistencia = None
            razones.append(f"Consistencia entre perfiles no evaluable "
                           f"({r.get('motivo_consistencia') or 'un solo perfil'})")
    else:
        consistencia = None

    # ---------- contexto adicional (no bloquea el veredicto) ----------
    sel = r.get("selectividad") if isinstance(r.get("selectividad"), dict) else None
    if sel:
        razones.append(f"Selectividad S={_fmt_num(sel.get('selectividad'))} · "
                       f"amplitud A={_fmt_num(sel.get('amplitud'))} (número efectivo de temas)")
    elif r.get("motivo_selectividad"):
        razones.append(f"Selectividad/amplitud no evaluables ({r.get('motivo_selectividad')})")
    tray = r.get("trayectoria") if isinstance(r.get("trayectoria"), dict) else None
    if tray:
        if tray.get("transicion"):
            razones.append(f"Transición exploración→explotación sostenida (desde {tray.get('anio_transicion')})")
        else:
            razones.append(f"Sin transición exploración→explotación (estado final: {tray.get('estado_final')})")
    elif r.get("motivo_trayectoria"):
        razones.append(f"Trayectoria no evaluable ({r.get('motivo_trayectoria')})")
    cuad = r.get("cuadrante")
    if cuad:
        razones.append(f"Cuadrante Rao-Stirling/SI: {cuad} (D={_fmt_num(r.get('rao'))}, "
                       f"SI máx {_fmt_num(si_max)})")

    # ---------- veredicto ----------
    conds = [continuidad, distincion, impacto]
    if sin_terminos:
        veredicto = "sin_evidencia"
        razones.insert(0, "Sin términos de nicho: no hay evidencia que evaluar")
    else:
        n_true = sum(1 for c in conds if c is True)
        n_none = sum(1 for c in conds if c is None)
        n_eval = sum(1 for c in conds if c is not None)
        if n_none >= 2 and n_true != 1:
            veredicto = "sin_evidencia"
        elif n_true == 3:
            veredicto = "fuerte"
        elif n_true == 2:
            veredicto = "moderado"
        elif n_true == 1:
            veredicto = "emergente"
        else:
            veredicto = "débil"
    tray_datos = r.get("trayectoria") if isinstance(r.get("trayectoria"), dict) else {}
    return dict(veredicto=veredicto,
                condicion_continuidad=continuidad, condicion_distincion=distincion,
                condicion_impacto=impacto, consistencia_perfiles=consistencia,
                masa_critica=masa_ok, si_max=si_max, n_si_alto=n_si_alto,
                persistencia=p_val, transicion_exploracion_explotacion=tray_datos.get("transicion"),
                selectividad_S=(sel or {}).get("selectividad"), amplitud_A=(sel or {}).get("amplitud"),
                cuadrante_rao=cuad, rao_d=r.get("rao"),
                razones=razones, regimen=modo, regimen_efectivo=reg_ef, tipo=tipo,
                nombre=nombre, n_perfiles=n_perfiles_ent)


# ------------------------------------------------------------------ traducción de las razones [V1-J]
_MOTIVOS_EN = {
    "menos de 2 ventanas temporales": "fewer than 2 time windows",
    "ventanas no interpretables": "uninterpretable time windows",
    "sin términos del nicho": "no niche terms",
    "sin obras fechadas": "no dated works",
    "datos insuficientes": "insufficient data",
    "serie no interpretable": "uninterpretable series",
    "obras insuficientes (se requieren al menos 6 obras fechadas)":
        "insufficient works (at least 6 dated works are required)",
    "obras no interpretables": "uninterpretable works",
    "ventanas vacías": "empty windows",
    "títulos sin vocabulario suficiente": "titles without enough vocabulary",
    "no aplica a nivel institucional": "not applicable at institutional level",
    "un solo perfil": "a single profile",
    "sin términos core": "no core terms",
    "no aplica a entidades institucionales": "not applicable to institutional entities",
    "sin desglose por autores": "no per-author breakdown",
    "la institución no tiene autores desglosados por tema (fuente distinta de OpenAlex); no se emite veredicto institucional":
        "the institution has no per-author topic breakdown (source other than OpenAlex); no institutional verdict is issued",
    "sin citas registradas en las obras": "no citations recorded in the works",
    "todas las obras fechadas caen dentro del núcleo": "all dated works fall inside the core",
    "ninguna obra fechada cae dentro del núcleo": "no dated work falls inside the core",
}


def _motivo_en(motivo):
    """[V1-J] Traducción de los MOTIVOS fijos incrustados en las razones del veredicto (sin patrón,
    se reserva el original — la capa de idioma nunca lanza)."""
    t = str(motivo or "")
    return _MOTIVOS_EN.get(t, t)


_RAZONES_EN = [
    (re.compile(r"^Comparación entre autores no solicitada: régimen individual \(unico\), "
                r"línea base propio/campo, sin SI contra el resto del lote$"),
     lambda m: "Author comparison not requested: individual (single-author) regime, "
               "own/field baseline, no SI against the rest of the batch"),
    (re.compile(r"^Clúster principal del nicho en cuadrante «(.+?)» de Callon \(densidad (.*?), centralidad (.*?)\)$"),
     lambda m: f"Main niche cluster in Callon «{_celda_en(m.group(1))}» quadrant (density {m.group(2)}, centrality {m.group(3)})"),
    (re.compile(r"^Mapa de Callon no evaluable \(sin clústeres de nicho\)$"),
     lambda m: "Callon map not evaluable (no niche clusters)"),
    (re.compile(r"^Persistencia no evaluable \((.+)\)$"),
     lambda m: f"Persistence not evaluable ({_motivo_en(m.group(1))})"),
    (re.compile(r"^Persistencia media del nicho (.*?) \(umbral 0,6; (estable|no estable)\)$"),
     lambda m: f"Mean niche persistence {m.group(1)} (threshold 0.6; "
               f"{'stable' if m.group(2) == 'estable' else 'not stable'})"),
    (re.compile(r"^Mann-Kendall: (.+?) \(p=(.*?); ([0-9]+) años\)$"),
     lambda m: f"Mann-Kendall: {_celda_en(m.group(1))} (p={m.group(2)}; {m.group(3)} years)"),
    (re.compile(r"^Mann-Kendall no evaluable \((.+)\)$"),
     lambda m: f"Mann-Kendall not evaluable ({_motivo_en(m.group(1))})"),
    (re.compile(r"^Masa crítica institucional: ([0-9]+) tema\(s\) con autores convergentes \(umbral ([0-9]+) autores y (.*?) de la plantilla\)$"),
     lambda m: f"Institutional critical mass: {m.group(1)} topic(s) with converging authors "
               f"(threshold {m.group(2)} authors and {m.group(3)} of the staff)"),
    (re.compile(r"^Convergencia institucional no evaluable \((.+)\)$"),
     lambda m: f"Institutional convergence not evaluable ({_motivo_en(m.group(1))})"),
    (re.compile(r"^Línea base no disponible \(fuente «(.+?)»\): SI propio informativo, no comparable entre entidades$"),
     lambda m: f"Baseline not available (source «{_celda_en(m.group(1))}»): own SI is informative, not comparable across entities"),
    (re.compile(r"^SI no evaluable \(sin términos de nicho con peso\)$"),
     lambda m: "SI not evaluable (no weighted niche terms)"),
    (re.compile(r"^Divergencia no calculable \(distribuciones vacías\)$"),
     lambda m: "Divergence not computable (empty distributions)"),
    (re.compile(r"^SI > 1 en ([0-9]+) de ([0-9]+) términos core \(SI máx (.*?)\)$"),
     lambda m: f"SI > 1 in {m.group(1)} of {m.group(2)} core terms (max SI {m.group(3)})"),
    (re.compile(r"^Divergencia Jensen-Shannon (.*?) \(umbral 0,10; (significativa|no significativa) frente a la línea base «(.+?)»\)$"),
     lambda m: f"Jensen-Shannon divergence {m.group(1)} (threshold 0.10; "
               f"{'significant' if m.group(2) == 'significativa' else 'not significant'} against the «{_celda_en(m.group(3))}» baseline)"),
    (re.compile(r"^Sin citas utilizables \((.+?)\): condición de impacto no evaluable$"),
     lambda m: f"No usable citations ({_motivo_en(m.group(1))}): impact condition not evaluable"),
    (re.compile(r"^Sin contraste de citas \((.+?)\): condición de impacto no evaluable$"),
     lambda m: f"No citation contrast ({_motivo_en(m.group(1))}): impact condition not evaluable"),
    (re.compile(r"^Citas medias en el nicho (.*?) ([<>]=?) fuera del nicho (.*?) \(([0-9]+) vs ([0-9]+) obras\)$"),
     lambda m: f"Mean citations inside the niche {m.group(1)} {m.group(2)} outside the niche {m.group(3)} "
               f"({m.group(4)} vs {m.group(5)} works)"),
    (re.compile(r"^Consistencia entre perfiles (.*?) \(umbral 0,6; ([0-9]+) perfiles; (señal fuerte|señal débil)\)$"),
     lambda m: f"Consistency across profiles {m.group(1)} (threshold 0.6; {m.group(2)} profiles; "
               f"{'strong signal' if m.group(3) == 'señal fuerte' else 'weak signal'})"),
    (re.compile(r"^Consistencia entre perfiles no evaluable \((.+)\)$"),
     lambda m: f"Consistency across profiles not evaluable ({_motivo_en(m.group(1))})"),
    (re.compile(r"^Selectividad S=(.*?) · amplitud A=(.*?) \(número efectivo de temas\)$"),
     lambda m: f"Selectivity S={m.group(1)} · amplitude A={m.group(2)} (effective number of themes)"),
    (re.compile(r"^Selectividad/amplitud no evaluables \((.+)\)$"),
     lambda m: f"Selectivity/amplitude not evaluable ({_motivo_en(m.group(1))})"),
    (re.compile(r"^Transición exploración→explotación sostenida \(desde (.*?)\)$"),
     lambda m: f"Sustained exploration→exploitation transition (from {m.group(1)})"),
    (re.compile(r"^Sin transición exploración→explotación \(estado final: (.*?)\)$"),
     lambda m: f"No exploration→exploitation transition (final state: {_celda_en(m.group(1))})"),
    (re.compile(r"^Trayectoria no evaluable \((.+)\)$"),
     lambda m: f"Trajectory not evaluable ({_motivo_en(m.group(1))})"),
    (re.compile(r"^Cuadrante Rao-Stirling/SI: (.*?) \(D=(.*?), SI máx (.*?)\)$"),
     lambda m: f"Rao-Stirling/SI quadrant: {_celda_en(m.group(1))} (D={m.group(2)}, max SI {m.group(3)})"),
    (re.compile(r"^Sin términos de nicho: no hay evidencia que evaluar$"),
     lambda m: "No niche terms: no evidence to assess"),
]


def razon_en(razon):
    """[V1-J] Traducción al inglés de una razón del veredicto: las razones se generan con plantillas
    fijas del script, así que la traducción es exacta (y si no hay patrón, se reserva el original)."""
    try:
        for pat, fn in _RAZONES_EN:
            m = pat.match(str(razon))
            if m:
                return fn(m)
    except Exception:  # noqa: BLE001 — la capa de idioma es puramente presentacional
        pass
    return str(razon)


def _veredicto_compacto(ver, datos):
    """[V1-J] Payload compacto (JSON) del veredicto para el motor LLM: SOLO indicadores, sin texto
    de los perfiles. Los None se conservan: el prompt exige tratarlos como «no evaluable»."""
    callon = (datos.get("callon") or [None])[0] if datos.get("callon") else None
    mk = datos.get("mk")
    mk_d = mk[0] if isinstance(mk, tuple) else mk
    conv = datos.get("convergencia") or {}
    sel = datos.get("selectividad") or {}
    tray = datos.get("trayectoria") or {}
    citas = datos.get("citas_nicho") or {}
    return {
        "veredicto": ver.get("veredicto"),
        "regimen": ver.get("regimen_efectivo"),
        "condiciones": {
            "continuidad": ver.get("condicion_continuidad"),
            "distincion": ver.get("condicion_distincion"),
            "impacto": ver.get("condicion_impacto"),
            "consistencia_perfiles": ver.get("consistencia_perfiles"),
        },
        "indicadores": {
            "si_max": ver.get("si_max"),
            "n_si_alto": ver.get("n_si_alto"),
            "terminos_core": (datos.get("terminos_core") or [])[:6],
            "persistencia_media": ver.get("persistencia"),
            "mann_kendall": (None if not mk_d else
                             {"tendencia": mk_d.get("tendencia"), "p": mk_d.get("p_valor")}),
            "callon_clustering_principal": (None if not callon else
                                            {"etiqueta": callon.get("etiqueta"),
                                             "densidad": callon.get("densidad"),
                                             "centralidad": callon.get("centralidad")}),
            "rao_stirling_D": ver.get("rao_d"),
            "cuadrante_rao_si": ver.get("cuadrante_rao"),
            "selectividad_S": ver.get("selectividad_S"),
            "amplitud_A": ver.get("amplitud_A"),
            "transicion_exploracion_explotacion": ver.get("transicion_exploracion_explotacion"),
            "masa_critica": ver.get("masa_critica"),
            "convergencia_top": (None if conv.get("datos_insuficientes") else
                                 [{"tema": f.get("tema"), "autores": f.get("autores_distintos"),
                                   "masa_critica": f.get("masa_critica")}
                                  for f in (conv.get("temas") or [])[:5]]),
            "citas": (None if not citas else
                      {"media_en_nicho": citas.get("media_en"), "media_fuera": citas.get("media_fuera")}),
        },
        "razones": ver.get("razones") or [],
    }


def analisis_llm_veredicto(cfg, ctx, eid, log=None):
    """[V1-L]+[V1-J] PÁRRAFO INTERPRETATIVO del veredicto con el motor LLM configurado (opcional):
    recibe SOLO los indicadores del veredicto (_veredicto_compacto) y redacta un párrafo ES/EN.
    El prompt PROHÍBE inventar indicadores ausentes: si una condición es null debe decirse como
    «no evaluable con los datos disponibles». El resultado se marca «requiere verificación humana»
    al insertarlo en los informes. Devuelve dict(parrafo_es, parrafo_en) o None. Nunca lanza."""
    ver = ctx.veredictos.get(eid)
    if not ver:
        return None
    esquema = '{"parrafo_es": "3-6 frases", "parrafo_en": "3-6 sentences"}'
    tarea = ("TAREA: redacta un PÁRRAFO interpretativo (3-6 frases) que explique si la entidad posee "
             "un nicho académico real, a partir del veredicto y SUS INDICADORES en el JSON. Usa "
             "EXCLUSIVAMENTE los indicadores proporcionados; NO inventes datos, citas, años ni "
             "métricas que no estén; si una condición o indicador es null, decláralo como «no "
             "evaluable con los datos disponibles»; no propongas recomendaciones fuera del material.")
    usuario = (f"{tarea}\n\nINDICADORES DEL VEREDICTO (JSON):\n"
               f"{json.dumps(_veredicto_compacto(ver, ctx.veredicto_datos.get(eid) or {}), ensure_ascii=False)}\n\n"
               f"FORMATO DE RESPUESTA (JSON estricto):\n{esquema}")
    texto, err = llm_chat(cfg, _SISTEMA_LLM, usuario, max_tokens=800, log=log)
    if err:
        if log:
            log(f"Motor LLM (veredicto): {err}", "aviso")
        return None
    dato = _extraer_json_llm(texto)
    if not isinstance(dato, dict) or not (str(dato.get("parrafo_es") or "").strip()
                                         or str(dato.get("parrafo_en") or "").strip()):
        if log:
            log("El motor LLM no devolvió un párrafo utilizable para el veredicto", "aviso")
        return None
    return dict(parrafo_es=str(dato.get("parrafo_es") or "").strip(),
                parrafo_en=str(dato.get("parrafo_en") or "").strip())


# ------------------------------------------------------------------ evaluador por entidad [V1-J]
def evaluar_nicho_entidad(ctx, eid, log=None):
    """[V1-J] Orquestador por entidad del paso «Evaluación del nicho»: calcula la línea base y el SI
    (funciones 1-2), el mapa de Callon sobre los GRUPOS DE NICHO de la entidad (5), la persistencia
    con las fases cronológicas (7), Mann-Kendall sobre la serie anual de obras (6), la trayectoria
    exploración→explotación (8), Rao-Stirling y su cuadrante (4), la selectividad/amplitud (3), la
    convergencia institucional (9, solo instituciones) y la consistencia entre perfiles (10), y
    ensambla el veredicto con veredicto_niche (11). Guarda ctx.veredicto_datos[eid] y
    ctx.veredictos[eid]; cualquier fallo se registra y la entidad simplemente no recibe veredicto
    (la corrida NUNCA se rompe)."""
    try:
        ent = ctx.entidades[eid] if eid < len(ctx.entidades) else dict(nombre=f"E{eid}", tipo="autor", perfiles=[])
        pss = ctx.por_entidad.get(eid, [])
        modo = getattr(ctx, "modo", "varios")
        filas = ctx.nichos_ent.get(eid) or []
        terminos_core = [f["termino"] for f in filas][:K_VENTANAS]
        distribucion_ent = Counter({f["termino"]: float(f["score"]) for f in filas})
        distribuciones = {e: Counter({f["termino"]: float(f["score"])
                                      for f in (ctx.nichos_ent.get(e) or [])})
                          for e in ctx.por_entidad}
        comparar = _comparar_autores_ctx(ctx)
        reg_ef = regimen_efectivo(modo, ent, comparar)

        # 2) línea base por régimen + 1) SI relativo
        conceptos_campo = Counter()
        for p in pss:
            for nom, sc in (p.conceptos or [])[:15]:
                try:
                    conceptos_campo[str(nom)] += float(sc or 0)
                except Exception:  # noqa: BLE001
                    continue
        baseline = construir_baseline(ctx.entidades, modo, conceptos_campo=dict(conceptos_campo),
                                      eid_objetivo=eid, distribuciones=distribuciones,
                                      comparar_autores=comparar)
        si = calcular_si_relativo(distribucion_ent, baseline["distribucion"]) if baseline["disponible"] else {}

        # 5) Callon sobre los grupos de nicho de la entidad (co-ocurrencia en sus propios perfiles)
        grupos = ctx.grupos_nicho.get(eid) or []
        clusters = [list(g[1]) for g in grupos if g[1]]
        callon = mapeo_callon(clusters, _coocurrencia_pares(pss, clusters))

        # 7) persistencia con las fases cronológicas [V1-C] · 6) Mann-Kendall anual
        info_crono = ctx.crono.get(eid) or {}
        ventanas = [f.get("terminos") or {} for f in (info_crono.get("fases") or [])]
        persistencia, mot_pers = estabilidad_niche(terminos_top=terminos_core,
                                                   ventanas_temporales=ventanas, k=K_VENTANAS)
        por_anio = Counter()
        obras_por_anio = {}
        for a, t, _rev, _c in (info_crono.get("obras") or []):
            por_anio[a] += 1
            obras_por_anio.setdefault(a, []).append(t)
        mk, mot_mk = test_mann_kendall(dict(por_anio)) if por_anio else (None, "sin obras fechadas")

        # 8) trayectoria exploración→explotación · 4) Rao-Stirling y cuadrante
        trayectoria, mot_tr = trayectoria_exploracion_explotacion(obras_por_anio)
        dist_temas = {g[0]: float(g[2]) for g in grupos if g[2]}
        rao, mot_rao = calcular_rao_stirling(dist_temas)
        cuadrante = cuadrante_rao_si(rao, max(si.values()) if si else None)

        # 3) selectividad/amplitud (solo autores) · 10) consistencia entre perfiles del mismo autor
        tipo = str(ent.get("tipo", "autor"))
        selectividad, mot_sel = calcular_selectividad_amplitud(info_crono.get("obras") or [], None,
                                                               tipo_entidad=tipo)
        if tipo == "institucion":
            consistencia, mot_cons = None, "no aplica a entidades institucionales"
        elif len(pss) > 1:
            consistencia, mot_cons = consistencia_entre_perfiles(pss, terminos_core)
        else:
            consistencia, mot_cons = None, "un solo perfil"

        # 9) convergencia institucional (solo instituciones)
        convergencia = None
        if tipo == "institucion":
            cuadrantes_t = {c["terminos"][0]: c["etiqueta"] for c in callon if c.get("terminos")}
            pers_t = {}
            if isinstance(persistencia, dict):
                pers_t = {t: d["persistencia"] for t, d in persistencia.get("terminos", {}).items()}
            convergencia = convergencia_institucional(ent, _matriz_autor_tema(pss),
                                                      cuadrantes=cuadrantes_t, persistencias=pers_t)

        citas = _citas_nicho(info_crono.get("obras") or [], terminos_core[:3])
        divergencia = divergencia_distribuciones(distribucion_ent, baseline["distribucion"]) \
            if baseline["disponible"] else None
        resultados = dict(terminos_core=terminos_core, distribucion=distribucion_ent,
                          baseline=baseline, si=si, callon=callon,
                          persistencia=persistencia, motivo_persistencia=mot_pers,
                          mk=mk, motivo_mk=mot_mk, rao=rao, motivo_rao=mot_rao, cuadrante=cuadrante,
                          selectividad=selectividad, motivo_selectividad=mot_sel,
                          trayectoria=trayectoria, motivo_trayectoria=mot_tr,
                          convergencia=convergencia, consistencia=consistencia,
                          motivo_consistencia=mot_cons, citas_nicho=citas, divergencia=divergencia)
        veredicto = veredicto_niche(ent, modo, resultados, comparar_autores=comparar)
        ctx.veredicto_datos[eid] = resultados
        ctx.veredictos[eid] = veredicto
        return veredicto
    except Exception as e:  # noqa: BLE001 — la evaluación nunca rompe la corrida
        if log:
            log(f"Evaluación del nicho (entidad {eid + 1}): {type(e).__name__}: {e}", "aviso")
        return None


# ================================================================== [V1-S] ENTREGABLES (Word · PDF · Excel · CSV)
RESUMEN_METODO_ES = (
    "El nicho de conocimiento de cada autor o institución se calcula a partir de TODOS sus perfiles de entrada. "
    "Cada perfil se tokeniza (español/inglés, con lematización ligera), se extraen unigramas, bigramas y trigramas "
    "por segmentos de puntuación, y se pondera cada término con TF-IDF sobre el conjunto de documentos del perfil. "
    "El SCORE DE NICHO combina cuatro componentes: relevancia TF-IDF relativa al máximo de la entidad (0,40), "
    "CONSISTENCIA entre los perfiles de la entidad (0,35) —el tema debe aparecer en varios perfiles para ser nicho "
    "y no un tema puntual—, ESPECIFICIDAD frente al resto de entidades (0,15) e informatividad del n-grama (0,10). "
    "Los términos académicos genéricos se penalizan, los nombres propios de la entidad se excluyen y los unigramas "
    "cuya señal está mejor descrita por un bigrama frecuente se descuentan. El nicho principal es el término con "
    "mayor score; los nichos secundarios se agrupan por afinidad (co-ocurrencia en los mismos perfiles). Además se "
    "mapean los términos a las taxonomías UNESCO (CCDE 2020) y ANZSRC Fields of Research, se miden diversidad "
    "(Shannon, Simpson, TTR), co-ocurrencia, similitud coseno y Jaccard entre perfiles, temas (NMF o co-ocurrencia) "
    "y, si están disponibles, embeddings densos con vecinos semánticos. En modo instituciones se calcula la masa "
    "crítica: temas donde convergen varios autores. La EVALUACIÓN DE EXISTENCIA DE NICHO [v1.3.0] responde «¿posee "
    "realmente un nicho académico?» en los cuatro regímenes (unico, varios, instituciones, auto) con el índice de "
    "selectividad relativa SI = (X_s/X_T)/(N_s/N_T) frente a una línea base POR RÉGIMEN (resto del lote o conceptos "
    "de campo OpenAlex), el mapa estratégico de Callon (densidad/centralidad por clúster, cuadrantes nicho/motor/"
    "básico/emergente), la persistencia temporal del nicho (>= 0,6), el test de Mann-Kendall puro sobre la serie "
    "anual, la diversidad de Rao-Stirling con cuadrantes, la selectividad/amplitud del autor (S y A), la trayectoria "
    "exploración→explotación, la convergencia institucional por masa crítica (>= 3 autores y >= 20 %) y la "
    "consistencia entre perfiles del mismo autor (>= 60 %). Las tres condiciones —continuidad, distinción e "
    "impacto— se combinan en el veredicto (T47: fuerte/moderado/emergente/débil/sin_evidencia) con las tablas T48 "
    "(nichos institucionales), T49 (consistencia entre perfiles) y la gráfica G23 (mapa de Callon); un dato "
    "ausente NUNCA cuenta como evidencia y se declara en las razones. Comparar autores, explorar "
    "áreas comunes/puntos de contacto (T55) y proponer tareas entre varios (T54) son tres opciones "
    "INDEPENDIENTES del usuario: ninguna se activa por el mero hecho de entrar varios autores."
)
RESUMEN_METODO_EN = (
    "The knowledge niche of each author or institution is computed from ALL its input profiles. Each profile is "
    "tokenized (Spanish/English, light lemmatization), unigrams, bigrams and trigrams are extracted per punctuation "
    "segment, and each term is weighted with TF-IDF over the profile documents. The NICHE SCORE combines four "
    "components: TF-IDF relevance relative to the entity maximum (0.40), CONSISTENCY across the entity profiles "
    "(0.35) — the topic must appear in several profiles to be a niche, not a one-off — SPECIFICITY against the "
    "other entities (0.15) and n-gram informativeness (0.10). Generic academic terms are penalized, the entity's "
    "own names are excluded and unigrams better described by a frequent bigram are discounted. The main niche is "
    "the highest-score term; secondary niches are grouped by affinity (co-occurrence in the same profiles). Terms "
    "are also mapped to the UNESCO (CCDE 2020) and ANZSRC Fields of Research taxonomies; diversity (Shannon, "
    "Simpson, TTR), co-occurrence, cosine and Jaccard similarity, themes (NMF or co-occurrence) and, when available, "
    "dense embeddings with semantic neighbours are measured. In institutions mode the critical mass is computed: "
    "topics where several authors converge. The NICHE EXISTENCE ASSESSMENT [v1.3.0] answers «does the entity "
    "really have an academic niche?» across the FOUR regimes (single, multiple, institutions, auto) with the "
    "relative selectivity index SI = (X_s/X_T)/(N_s/N_T) against a PER-REGIME baseline (rest of the batch or "
    "OpenAlex field concepts), the Callon strategic map (density/centrality per cluster, quadrants niche/motor/"
    "basic/emerging), niche temporal persistence (>= 0.6), a pure Mann-Kendall test on the annual series, "
    "Rao-Stirling diversity with quadrants, author selectivity/amplitude (S and A), the exploration→exploitation "
    "trajectory, institutional convergence by critical mass (>= 3 authors and >= 20 %) and consistency across the "
    "author's profiles (>= 60 %). The three conditions —continuity, distinction and impact— combine into the "
    "verdict (T47: strong/moderate/emerging/weak/no_evidence) with tables T48 (institutional niches), T49 "
    "(consistency across profiles) and figure G23 (Callon map); missing data NEVER counts as evidence and is "
    "declared in the reasons. Comparing authors, exploring common areas/contact points (T55) and "
    "proposing joint tasks (T54) are three INDEPENDENT user options: none is switched on merely "
    "because several authors were entered."
)


def _fila_idioma_how(nombre, m=None):
    """Lectura automática «¿Cómo leer esta tabla?» bilingüe."""
    t = TITULOS_TAB.get(nombre)
    if not t:
        return ""
    t_es, t_en, d_es, d_en = t
    m = m or modo_idioma()
    if m == "es":
        return f"¿Cómo leerla? {d_es}"
    if m == "en":
        return f"How to read it? {d_en}"
    return f"¿Cómo leerla? {d_es}\nHow to read it? {d_en}"


class _Docx:
    """Generador de Word lineal (misma mecánica del FIX-V393-01 del bibliometric_pipeline:
    celdas por tr.tc_lst para coste lineal en tablas grandes)."""

    def __init__(self):
        if not HAVE_DOCX:
            raise RuntimeError("python-docx no está instalado")
        self.d = docx.Document()

    def h(self, texto, nivel=1):
        p = self.d.add_heading(texto, level=nivel)
        return p

    def p(self, texto, negrita=False, cursiva=False, centro=False):
        par = self.d.add_paragraph()
        if centro:
            par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = par.add_run(texto)
        r.bold = negrita
        r.italic = cursiva
        return par

    def tabla(self, cabeceras, filas, titulo="", tope=120, anchos=None):
        if titulo:
            self.d.add_paragraph(titulo)
        ncol = max(1, len(cabeceras))
        t = self.d.add_table(rows=1, cols=ncol)
        t.style = "Table Grid"
        hdr = t.rows[0]
        for i, c in enumerate(hdr.cells):
            if i < ncol:
                c.text = str(cabeceras[i])
                for par in c.paragraphs:
                    for r in par.runs:
                        r.bold = True
        for fila in filas[:tope]:
            tr = t.add_row()
            celdas = tr._tr.tc_lst
            for i, c in enumerate(celdas):
                texto = str(fila[i]) if i < len(fila) else ""
                par = _celda_par(t, c)
                par.text = texto
        if anchos:
            # [v1.3.0] anchos explícitos por columna (cm): imprescindible en tablas anchas (T47).
            # Hay que fijar los TRES sitios que Word/LibreOffice consultan en layout fijo:
            # tblLayout fixed, las celdas (tcW) y la rejilla tblGrid/gridCol.
            try:
                from docx.oxml.ns import qn as _qn
                from docx.oxml import OxmlElement as _Oxml
                t.autofit = False
                tbl = t._tbl
                tblPr = tbl.tblPr
                layout = tblPr.find(_qn("w:tblLayout"))
                if layout is None:
                    layout = _Oxml("w:tblLayout")
                    tblPr.append(layout)
                layout.set(_qn("w:type"), "fixed")
                tblW = tblPr.find(_qn("w:tblW"))
                if tblW is None:
                    tblW = _Oxml("w:tblW")
                    tblPr.append(tblW)
                tblW.set(_qn("w:type"), "dxa")
                tblW.set(_qn("w:w"), str(int(sum(float(a) for a in anchos) * 567)))
                grid = tbl.find(_qn("w:tblGrid"))
                if grid is not None:
                    for i, col in enumerate(grid.findall(_qn("w:gridCol"))):
                        if i < len(anchos):
                            col.set(_qn("w:w"), str(int(float(anchos[i]) * 567)))
                for tr in t.rows:
                    for i, celda in enumerate(tr.cells):
                        if i < len(anchos):
                            celda.width = _Cm(float(anchos[i]))
            except Exception:  # noqa: BLE001 — el ancho es puramente presentacional
                pass
        self.d.add_paragraph("")
        return t

    def imagen(self, ruta, titulo="", ancho_cm=15.5):
        try:
            self.d.add_picture(ruta, width=_Cm(ancho_cm))
            if titulo:
                par = self.d.add_paragraph(titulo)
                par.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in par.runs:
                    r.italic = True
        except Exception as e:  # noqa: BLE001
            self.p(f"[gráfica no incrustada: {e}]")
        return None

    def salto(self):
        self.d.add_page_break()

    def guardar(self, ruta):
        self.d.save(str(ruta))


def _celda_par(tabla, celda_tr):
    """Celda python-docx desde el elemento XML (coste lineal, sin reescanear la rejilla)."""
    return docx.table._Cell(celda_tr, tabla).paragraphs[0]


# ------------------------------------------------------------------ [v1.5.0] lenguaje llano y fichas por autor
_VEREDICTO_PLANO = {
    "fuerte": ("nicho CONSOLIDADO: la persona publica sobre este tema durante varios años seguidos, el tema la "
               "distingue del resto de autores y sus obras del tema reciben citas",
               "CONSOLIDATED niche: the author publishes on this topic across several consecutive years, the "
               "topic distinguishes them from other authors and the topic works receive citations"),
    "moderado": ("nicho PRESENTE: el tema se repite en su producción y lo distingue, pero con menos años o "
                 "menos citas que un nicho fuerte",
                 "PRESENT niche: the topic repeats across their production and distinguishes them, but with "
                 "fewer years or citations than a strong niche"),
    "emergente": ("nicho EMERGENTE: el tema es reciente en su producción (gana peso en los últimos años); aún "
                  "no acumula la trayectoria de un nicho consolidado",
                  "EMERGING niche: the topic is recent in their production (it is gaining weight in the last "
                  "years); it has not yet accumulated the track record of a consolidated niche"),
    "débil": ("nicho DÉBIL: el tema aparece, pero es puntual o compartido con muchos otros autores; no se "
              "sostiene como línea propia",
              "WEAK niche: the topic appears but is sporadic or shared with many other authors; it does not "
              "hold as their own line"),
    "sin_evidencia": ("SIN EVIDENCIA de nicho con los datos disponibles: no se inventa ningún resultado; las "
                      "razones (T47) dicen exactamente qué datos faltaron",
                      "NO EVIDENCE of a niche with the available data: no result is invented; the reasons (T47) "
                      "state exactly which data were missing"),
}


def _veredicto_plano(ver, m):
    """[v1.5.0] Explicación EN LENGUAJE LLANO del veredicto (sin tecnicismos)."""
    es, en = _VEREDICTO_PLANO.get(str(ver or "sin_evidencia"), _VEREDICTO_PLANO["sin_evidencia"])
    return en if m == "en" else es


RESUMEN_METODO_LLANO_ES = (
    "Para cada persona se reunieron sus perfiles académicos (Google Académico, ORCID, ResearchGate y "
    "OpenAlex cuando fue accesible; cada fuente bloqueada se declara y no se inventa nada). De esos "
    "perfiles se extraen las PALABRAS que se repiten en la propia producción de la persona y que la "
    "distinguen del resto: eso es su NICHO. Con las fechas de las obras se ve cuándo el tema empieza, "
    "cuándo alcanza su punto más alto y si se mantiene. El VEREDICTO responde en lenguaje llano si ese "
    "tema es una línea de trabajo real (fuerte/moderado/emergente/débil/sin evidencia). La UNIVERSIDAD "
    "se analiza igual: sus temas convergentes y, en cada GRAN ÁREA (Administración de empresas, "
    "Educación, Ingeniería…), sus profesores con mayor ÍNDICE h en el año en curso y en el histórico. "
    "El índice h resume productividad e impacto: h significa que la persona tiene h obras citadas al "
    "menos h veces cada una. Los detalles técnicos (fórmulas, umbrales, pruebas) están en las tablas "
    "y en el resumen técnico del anexo. Además, cada obra se clasifica en TRES NIVELES (área > "
    "subárea > especialidad, p. ej. Educación > Aprendizaje > Aprendizaje desarrollador) con una "
    "taxonomía curada bilingüe y los topics de OpenAlex cuando vienen; el nicho se declara en la "
    "especialidad de nivel 3 cuando la evidencia basta (T65-T70), y lo no clasificado se declara, no se fuerza."
)
RESUMEN_METODO_LLANO_EN = (
    "For every person the script gathered their academic profiles (Google Scholar, ORCID, ResearchGate "
    "and OpenAlex when reachable; each blocked source is declared and nothing is invented). From those "
    "profiles it extracts the WORDS that repeat across the person's own production and distinguish them "
    "from everybody else: that is their NICHE. Work dates show when the topic starts, peaks and whether "
    "it keeps going. The VERDICT answers, in plain words, whether that topic is a real research line "
    "(strong/moderate/emerging/weak/no evidence). The UNIVERSITY is analysed the same way: its "
    "converging topics and, within each BROAD AREA (Business administration, Education, Engineering…), "
    "its professors with the highest H-INDEX in the current year and historically. The h-index "
    "summarizes productivity and impact: h means the person has h works cited at least h times each. "
    "Technical details (formulas, thresholds, tests) live in the tables and the technical annex. "
    "Each work is also classified at THREE LEVELS (area > sub-area > speciality, e.g. Education > "
    "Learning > Developmental learning) with a curated bilingual taxonomy and OpenAlex topics when "
    "present; the niche is declared at the level-3 speciality when evidence suffices (T65-T70), and "
    "unclassified works are declared, never forced."
)


def _como_leer_parrafos(ctx, m):
    """[v1.5.0] Párrafos «Cómo leer este informe» (pura sobre el contexto): lenguaje llano, sin
    tecnicismos, con el MAPA COMPLETO DE TABLAS (T01-T70) y la regla de los datos ausentes."""
    es = m != "en"
    pars = []
    if es:
        pars += [
            "Este informe tiene DOS PARTES: primero el texto COMPLETO EN ESPAÑOL (PARTE I) y después "
            "el texto COMPLETO EN INGLÉS (PARTE II), con las mismas secciones y tablas. Al inicio, por "
            "persona, va su foto pública de perfil si se obtuvo lícitamente (o el recuadro de foto no "
            "disponible) y su tabla de índices cienciométricos; tras el método, el apartado «Fuentes de "
            "información» declara todos los sitios consultados. Tras los índices va el perfil de "
            "especialización en tres niveles (área > subárea > especialidad, T65) y el nicho fino de "
            "nivel 3 (T66): Educación sola es demasiado amplia para declarar un nicho.",
            "NICHO: es el tema (o los temas) que una persona repite en su propia producción y que la "
            "distingue de los demás autores del análisis. No es una etiqueta impuesta: sale de las "
            "palabras de sus obras, de sus palabras clave declaradas y de sus intereses.",
            "VEREDICTO (T47): dice si el nicho es real. Se lee así — fuerte: línea consolidada de varios "
            "años con citas; moderado: línea presente pero con menos recorrido; emergente: tema reciente "
            "que gana peso; débil: tema puntual o compartido; sin evidencia: los datos no alcanzan para "
            "afirmar nada (y se declara qué faltó). Nada se inventa.",
            "ÍNDICE h: la persona tiene h obras citadas al menos h veces cada una. Resume en un número "
            "productividad y citación. Cuando una fuente no lo declara se escribe «n/d» y el ranking usa "
            "el criterio alterno que se declara en la propia tabla.",
            "PALABRAS CLAVE Y COAUTORES: van SEPARADOS. Las palabras clave describen TEMAS (salen de los "
            "títulos de las obras, de las palabras clave declaradas en ORCID y de los intereses de Google "
            "Académico); los coautores son NOMBRES de personas con quienes firma. Nunca se mezclan en la "
            "misma lista.",
            "ANÁLISIS CRONOLÓGICO: para cada autor se listan sus obras por año (emergencia → pico → "
            "trayectoria) y se agrupan en fases. Si un autor no aparece con cronología es porque sus "
            "obras recuperadas NO tienen año en las fuentes (se explica en su ficha; por ejemplo, ORCID "
            "solo guarda el año si el propio registro lo declara).",
            "GRANDES ÁREAS: cada investigador se asigna a UNA macroárea universitaria (Administración de "
            "empresas, Educación, Ingeniería y tecnología, Informática, Salud, Ciencias naturales, "
            "Ciencias sociales y jurídicas, Humanidades, Agricultura, Economía y finanzas, Otras). La "
            "asignación y su evidencia están en T53; así el ranking no repite a la misma persona en "
            "áreas pequeñas.",
            "DATOS AUSENTES: una tabla omitida SIEMPRE declara su motivo («omitida: …»). Un dato ausente "
            "jamás cuenta como evidencia a favor ni en contra.",
            "MAPA DE TABLAS (T01-T70):",
        ]
        for t in ctx.tablas:
            if t["tab"] and t["tab"].get("filas"):
                pars.append(f"T{t['id']} — {t['titulo_es']}.")
            else:
                pars.append(f"T{t['id']} — {t['titulo_es']} (omitida: {t['motivo'] or 'sin datos'}).")
    else:
        pars += [
            "This report has TWO PARTS: the COMPLETE TEXT IN SPANISH first (PART I) and then the "
            "COMPLETE TEXT IN ENGLISH (PART II), with the same sections and tables. Each person opens "
            "with their public profile photo when lawfully obtained (or the photo-not-available box) "
            "and their scientometric indices table; after the method, the «Information sources» "
            "section declares every site consulted. After the indices comes the three-level specialisation "
            "profile (area > sub-area > speciality, T65) and the fine level-3 niche (T66): Education "
            "alone is too broad to declare a niche.",
            "NICHE: the topic (or topics) a person repeats in their own production that distinguishes "
            "them from the other authors in the analysis. It is not an imposed label: it comes from the "
            "words of their works, their declared keywords and their interests.",
            "VERDICT (T47): says whether the niche is real. Reading guide — strong: a consolidated line "
            "across years with citations; moderate: a present line with a shorter record; emerging: a "
            "recent topic gaining weight; weak: a sporadic or widely shared topic; no evidence: the data "
            "do not support any claim (and the missing data are declared). Nothing is invented.",
            "H-INDEX: the person has h works cited at least h times each. It summarizes productivity and "
            "citation in one number. When no source declares it, the table shows «n/d» and the ranking "
            "uses the alternative criterion declared in the table itself.",
            "KEYWORDS AND CO-AUTHORS: kept SEPARATE. Keywords describe TOPICS (from work titles, declared "
            "ORCID keywords and Google Scholar interests); co-authors are the NAMES of people signed "
            "with. They are never mixed into one list.",
            "CHRONOLOGICAL ANALYSIS: each author's works are listed by year (emergence → peak → "
            "trajectory) and grouped into phases. If an author lacks chronology it is because their "
            "retrieved works have NO year in the sources (their card explains it; for example, ORCID "
            "only stores the year when the record itself declares it).",
            "BROAD AREAS: each researcher is assigned to ONE university macro-area (Business "
            "administration, Education, Engineering, Computer science, Health, Natural sciences, Social "
            "sciences and law, Humanities, Agriculture, Economics and finance, Other). The assignment "
            "and its evidence are in T53, so the ranking never repeats a person across small areas.",
            "MISSING DATA: a skipped table ALWAYS states its reason («skipped: …»). Missing data never "
            "count as evidence either way.",
            "TABLE MAP (T01-T70):",
        ]
        for t in ctx.tablas:
            if t["tab"] and t["tab"].get("filas"):
                pars.append(f"T{t['id']} — {t['titulo_en']}.")
            else:
                pars.append(f"T{t['id']} — {t['titulo_en']} (skipped: {t['motivo'] or 'no data'}).")
    return pars


def _nombres_conocidos(ctx):
    """[v1.5.0] Nombres de PERSONA conocidos en la corrida (pura sobre el contexto): entidades y los
    listados en las líneas «Autores (…):» de las instituciones. Sirve para que las PALABRAS CLAVE no
    se confundan con nombres de autores ni de coautores."""
    nombres = []
    for e in ctx.entidades:
        nombres.append(e.get("nombre") or "")
    for p in ctx.perfiles:
        for linea in (p.texto or "").split("\n"):
            if linea.startswith("Autores ("):
                nombres.append(linea.split(":", 1)[-1])
    return nombres


def _palabras_clave_entidad(ctx, eid, tope=15):
    """[v1.5.0] PALABRAS CLAVE de una entidad AUTOR (pura sobre el contexto): palabras clave
    declaradas (ORCID), intereses declarados (Google Académico) y términos del nicho. Se EXCLUYEN
    los nombres de personas (autores/coautores) para que nunca se confundan con temas."""
    brutas = []
    for p in (ctx.por_entidad.get(eid) or []):
        for linea in (p.texto or "").split("\n"):
            if linea.startswith(("Palabras clave:", "Intereses declarados en Google Académico:", "Intereses:")):
                brutas.extend(x.strip() for x in linea.split(":", 1)[-1].replace(";", ",").split(","))
    for f in (ctx.nichos_ent.get(eid) or [])[:12]:
        if f.get("termino"):
            brutas.append(str(f["termino"]))
    # limpieza: sin nombres de persona, sin duplicados, longitud razonable
    nombres = _nombres_conocidos(ctx)
    nombres_cl = [_normalizar_clave(n) for n in nombres if n]
    sal, vistos = [], set()
    for k in brutas:
        k = _limpiar_espacios(k)
        if not k or 2 > len(k) > 60 or k.lower() in ("et al", "et al."):
            continue
        kc = _normalizar_clave(k)
        if not kc or kc in vistos:
            continue
        if any(kc in nc or nc in kc for nc in nombres_cl if len(nc) >= 6):
            continue          # es (o contiene) un nombre de persona: no es una palabra clave
        vistos.add(kc)
        sal.append(k)
        if len(sal) >= tope:
            break
    return sal


def _coautores_entidad(ctx, eid, tope=15):
    """[v1.5.0] COAUTORES de una entidad AUTOR (pura sobre el contexto): nombres capturados de los
    perfiles (línea «Coautores …» de Google Académico/OpenAlex), sin la propia persona y sin otros
    autores de la universidad. Lista vacía si ninguna fuente los aportó (se declara en la ficha)."""
    propio = ""
    if eid < len(ctx.entidades):
        propio = _normalizar_clave(ctx.entidades[eid].get("nombre") or "")
    brutas = []
    for p in (ctx.por_entidad.get(eid) or []):
        for linea in (p.texto or "").split("\n"):
            if linea.startswith("Coautores"):
                brutas.extend(x.strip() for x in linea.split(":", 1)[-1].replace(";", ",").split(","))
    nombres = _nombres_conocidos(ctx)
    nombres_cl = [_normalizar_clave(n) for n in nombres if n]
    sal, vistos = [], set()
    for c in _coautores_sin_propio([_limpiar_espacios(x) for x in brutas], propio):
        if not c or len(c) < 5 or not _nombre_plausible(c):
            continue
        cc = _normalizar_clave(c)
        if not cc or cc == propio or cc in vistos:
            continue
        vistos.add(cc)
        sal.append(c)
        if len(sal) >= tope:
            break
    return sal


def _disp_entidad(ctx, eid):
    """[v1.5.0] Disponibilidad de DATOS de una entidad (pura sobre el contexto): cuántas obras se
    recuperaron, cuántas tienen año, si hay palabras clave, coautores e índice h — la ficha explica
    POR QUÉ falta cada análisis (p. ej. Leyda Finalé: obras sin año en ORCID → sin cronología)."""
    pss = ctx.por_entidad.get(eid) or []
    obras = [o for p in pss for o in (p.obras or [])]
    fechadas = [o for o in obras if str(o[1] or "").isdigit()]
    kws = _palabras_clave_entidad(ctx, eid)
    coautores = _coautores_entidad(ctx, eid)
    h, h_fuente, _ct = _h_entidad(ctx, eid)
    fuentes = sorted({p.fuente for p in pss})
    return dict(perfiles=len(pss), fuentes=fuentes, obras=len(obras), fechadas=len(fechadas),
                sin_anio=len(obras) - len(fechadas), kws=kws, coautores=coautores, h=h,
                h_fuente=h_fuente)


def _crono_anios_linea(ctx, eid, tope=16):
    """[v1.5.0] Línea «año: n obras» de una entidad (pura): conteo de obras fechadas por año, los
    últimos `tope` años con producción. «» si no hay obras fechadas."""
    cont = Counter()
    for a, _t, _r, _c in ((ctx.crono.get(eid) or {}).get("obras") or []):
        if str(a).isdigit():
            cont[int(a)] += 1
    if not cont:
        return ""
    anios = sorted(cont)[-tope:]
    return " · ".join(f"{a}: {cont[a]}" for a in anios)


def _ficha_autor_texto(ctx, eid, m):
    """[v1.5.0] Ficha COMPLETA de un autor en texto llano (pura sobre el contexto): disponibilidad,
    índice h, cronología por año, palabras clave, coautores y veredicto. Devuelve lista de líneas
    (string, es_titulo_bool)."""
    es = m != "en"
    nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
    disp = _disp_entidad(ctx, eid)
    (cod, nom_es, nom_en), _votos, _ev = _macroarea_entidad(ctx, eid)
    ver = str((ctx.veredictos.get(eid) or {}).get("veredicto") or "sin_evidencia")
    li = []
    # disponibilidad
    if es:
        li.append((f"Fuentes unificadas: {', '.join(disp['fuentes']) if disp['fuentes'] else 'ninguna accesible'}; "
                   f"obras recuperadas: {disp['obras']} ({disp['fechadas']} con año, {disp['sin_anio']} sin año).", False))
        if not disp["fechadas"] and disp["obras"]:
            li.append(("Sin cronología: las fuentes no guardan el AÑO de sus obras (ORCID solo lo tiene si el "
                       "registro lo declara). No se inventan fechas.", False))
        elif disp["obras"] == 0:
            li.append(("Sin obras recuperadas: sus registros no aportan títulos públicos utilizables.", False))
        if disp["h"]:
            li.append((f"Índice h: {disp['h']} (fuente: {disp['h_fuente']}).", False))
        else:
            li.append(("Índice h: n/d — ninguna fuente accesible lo declara ni hay citas por obra suficientes "
                       "para calcularlo.", False))
        macro = nom_es
        if disp["kws"]:
            li.append(("Palabras clave (TEMAS, no coautores): " + "; ".join(disp["kws"]) + ".", False))
        else:
            li.append(("Palabras clave: n/d — ni ORCID ni Google Académico declaran palabras clave y las obras "
                       "recuperadas no bastan para extraer temas.", False))
        if disp["coautores"]:
            li.append(("Coautores (personas, no temas): " + "; ".join(disp["coautores"]) + ".", False))
        else:
            li.append(("Coautores: n/d — ninguna fuente accesible entregó la lista de coautores.", False))
        li.append((f"Macroárea asignada: {macro} (T53).", False))
        li.append((f"Veredicto del nicho: {ver} — {_veredicto_plano(ver, m)}", False))
        linea = _crono_anios_linea(ctx, eid)
        if linea:
            li.append((f"Producción por año (obras): {linea}.", False))
    else:
        li.append((f"Unified sources: {', '.join(disp['fuentes']) if disp['fuentes'] else 'none reachable'}; "
                   f"retrieved works: {disp['obras']} ({disp['fechadas']} with year, {disp['sin_anio']} without).", False))
        if not disp["fechadas"] and disp["obras"]:
            li.append(("No chronology: the sources do not store the YEAR of their works (ORCID only has it "
                       "when the record declares it). No dates are invented.", False))
        elif disp["obras"] == 0:
            li.append(("No retrieved works: their records provide no usable public titles.", False))
        if disp["h"]:
            li.append((f"h-index: {disp['h']} (source: {disp['h_fuente']}).", False))
        else:
            li.append(("h-index: n/d — no reachable source declares it and there are not enough per-work "
                       "citations to compute it.", False))
        macro = nom_en
        if disp["kws"]:
            li.append(("Keywords (TOPICS, not co-authors): " + "; ".join(disp["kws"]) + ".", False))
        else:
            li.append(("Keywords: n/d — neither ORCID nor Google Scholar declares keywords and the retrieved "
                       "works are not enough to extract topics.", False))
        if disp["coautores"]:
            li.append(("Co-authors (people, not topics): " + "; ".join(disp["coautores"]) + ".", False))
        else:
            li.append(("Co-authors: n/d — no reachable source provided a co-author list.", False))
        li.append((f"Assigned macro-area: {macro} (T53).", False))
        li.append((f"Niche verdict: {ver} — {_veredicto_plano(ver, m)}", False))
        linea = _crono_anios_linea(ctx, eid)
        if linea:
            li.append((f"Production by year (works): {linea}.", False))
    return li


def _word_fichas_autores(d, ctx, m):
    """[v1.5.0] Sección «Palabras clave y coautores por autor» del Word: ficha completa por autor en
    lenguaje llano (disponibilidad, h, cronología por año, palabras clave SEPARADAS de coautores)."""
    d.h(("9. Author cards: keywords, co-authors and chronology") if m == "en" else
        ("9. Fichas por autor: palabras clave, coautores y cronología"), 1)
    d.p("Cada ficha reúne TODOS los datos del autor: qué fuentes se unificaron, cuántas obras se "
        "recuperaron y cuántas tienen año (por qué hay o no cronología), su índice h y su fuente, sus "
        "PALABRAS CLAVE (temas, nunca nombres) y sus COAUTORES (nombres de personas, nunca temas)."
        if m != "en" else
        "Each card gathers ALL the author's data: which sources were unified, how many works were "
        "retrieved and how many have a year (why there is or is not a chronology), their h-index and "
        "source, their KEYWORDS (topics, never names) and their CO-AUTHORS (people's names, never topics).")
    for eid in sorted(ctx.por_entidad):
        ent = ctx.entidades[eid] if eid < len(ctx.entidades) else {}
        if str(ent.get("tipo", "autor")) != "autor":
            continue
        nom = ent.get("nombre") or f"E{eid}"
        d.h(f"9.{eid + 1} {nom}", 2)
        for txt, _t in _ficha_autor_texto(ctx, eid, m):
            d.p(txt)
        nicho1 = ctx.grupos_nicho.get(eid, [("", [], 0.0)])
        if nicho1 and nicho1[0][0]:
            d.p((f"Nichos detectados (T11/T12): «{nicho1[0][0]}»" +
                 ("".join(f", «{g[0]}»" for g in nicho1[1:3] if g and g[0])) + ".") if m != "en" else
                (f"Detected niches (T11/T12): «{nicho1[0][0]}»" +
                 ("".join(f", «{g[0]}»" for g in nicho1[1:3] if g and g[0])) + "."))
    d.salto()


def _word_cronologia(d, ctx, bilingue, m):
    """[V1-C]+[V1-L] Sección «Análisis cronológico» del informe Word: evolución estadística (T43/T44),
    síntesis del motor LLM (fases, evolución, hitos), definiciones (T45) y aportes (T46)."""
    d.h("8. Análisis cronológico del nicho\nChronological analysis" if bilingue else
        ("8. Chronological analysis" if m == "en" else "8. Análisis cronológico del nicho"), 1)
    intro_en = ("The works WITH YEAR let us see when each topic starts, when it peaks and whether it keeps "
                "going: T43 lists the works by year and T44 groups them into phases and shows how different "
                "the themes of one phase are from the next. Works without a year (very common in ORCID when "
                "the record itself does not declare the date) cannot be dated: nothing is invented, and the "
                "author's card explains exactly what was available.")
    intro_es = ("Las obras CON AÑO permiten ver cuándo empieza cada tema, cuándo alcanza su punto más alto "
                "y si se mantiene: T43 lista las obras por año y T44 las agrupa en fases y muestra qué tanto "
                "cambian los temas de una fase a la siguiente. Las obras sin año (muy comunes en ORCID cuando "
                "el propio registro no declara la fecha) no se pueden fechar: no se inventa nada y la ficha "
                "del autor explica exactamente qué datos había.")
    if bilingue:
        d.p(intro_es)
        d.p(intro_en)
    elif m == "en":
        d.p(intro_en)
    else:
        d.p(intro_es)
    if not ctx.crono or not any((ctx.crono.get(eid) or {}).get("obras") for eid in ctx.crono):
        aviso = ("No dated works were retrieved from the sources: the statistical chronology is skipped "
                 "(paste profiles with dated works or use ORCID/OpenAlex/Google Scholar with the name hint)."
                 if m == "en" else
                 "Las fuentes no aportaron obras con año: la cronología estadística se omite "
                 "(pegue perfiles con obras fechadas o use ORCID/OpenAlex/Google Académico con la pista de nombre).")
        if bilingue:
            d.p("No dated works retrieved: statistical chronology skipped.\n"
                "Sin obras fechadas recuperadas: cronología estadística omitida.", cursiva=True)
        else:
            d.p(aviso, cursiva=True)
        return
    def t_por(tid):
        return next((x for x in ctx.tablas if x["id"] == tid), None)
    k_aut = 0
    for eid in sorted(ctx.crono):
        info = ctx.crono.get(eid) or {}
        nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
        k_aut += 1
        d.h(f"8.{k_aut} {nom}", 2)
        # [v1.5.0] ficha de disponibilidad: POR QUÉ hay o no cronología (obras con/sin año)
        disp = _disp_entidad(ctx, eid)
        if m != "en":
            d.p(f"Obras recuperadas: {disp['obras']} ({disp['fechadas']} con año, {disp['sin_anio']} sin año).")
            if not disp["fechadas"]:
                d.p("No hay cronología para este autor: las fuentes no guardan el año de sus obras "
                    "(ORCID solo lo tiene si el propio registro lo declara). No se inventan fechas.", cursiva=True)
            else:
                linea = _crono_anios_linea(ctx, eid)
                if linea:
                    d.p(f"Producción por año (obras): {linea}.")
        else:
            d.p(f"Retrieved works: {disp['obras']} ({disp['fechadas']} with year, {disp['sin_anio']} without).")
            if not disp["fechadas"]:
                d.p("No chronology for this author: the sources do not store the year of their works "
                    "(ORCID only has it when the record itself declares it). No dates are invented.", cursiva=True)
            else:
                linea = _crono_anios_linea(ctx, eid)
                if linea:
                    d.p(f"Production by year (works): {linea}.")
        if not info.get("obras"):
            continue
        # [v1.6.4] cronología temática detallada y REDACTADA (determinista, sin exigir LLM)
        for par in narrativa_cronologia(nom, _obras_detalle_entidad(ctx, eid), m):
            d.p(par)
        for tid in ("58", "43", "44"):
            t = t_por(tid)
            if t:
                _word_tabla(d, t["id"], t["nombre"], t["titulo_es"], t["titulo_en"],
                            t["desc_es"], t["desc_en"], t["tab"], t["motivo"], bilingue, m)
        llm = ctx.llm_crono.get(eid)
        if llm:
            for f in (llm.get("fases") or [])[:4]:
                if not isinstance(f, dict):
                    continue
                periodo = str(f.get("periodo") or f"{f.get('inicio', '')}–{f.get('fin', '')}")
                linea_en = f"{f.get('nombre_en') or f.get('nombre_es') or ''} ({periodo}): {f.get('descripcion_en') or ''}"
                linea_es = f"{f.get('nombre_es') or f.get('nombre_en') or ''} ({periodo}): {f.get('descripcion_es') or ''}"
                if bilingue:
                    d.p(linea_en.strip(" :"), negrita=True)
                    d.p(linea_es.strip(" :"))
                else:
                    d.p(linea_en.strip(" :") if m == "en" else linea_es.strip(" :"), negrita=(m != "en"))
            for clave in ("evolucion_en", "evolucion_es"):
                txt = str(llm.get(clave) or "").strip()
                if txt:
                    d.p(txt)
            hitos = [h for h in (llm.get("hitos") or []) if isinstance(h, dict)]
            if hitos:
                for h in hitos[:6]:
                    if bilingue:
                        d.p(f"{h.get('anio', '')}: {h.get('hito_en', '')}\n{h.get('hito_es', '')}")
                    else:
                        d.p(f"{h.get('anio', '')}: {h.get('hito_en') if m == 'en' else h.get('hito_es', '')}")
            d.p("[v1.2.0] Síntesis generada por el motor LLM «" +
                ((ctx.llm_info or {}).get("modelo") or (ctx.llm_info or {}).get("backend") or "?") +
                "»; verificar antes de usarla. / LLM-generated synthesis; verify before use.", cursiva=True)
        else:
            nota = ("LLM synthesis not available for this run (no engine configured or no valid answer): "
                    "definitions T45 and contributions T46 are skipped." if m == "en" else
                    "Síntesis LLM no disponible en esta corrida (sin motor configurado o sin respuesta válida): "
                    "las definiciones T45 y los aportes T46 se omiten.")
            if bilingue:
                d.p("LLM synthesis not available for this run: T45/T46 skipped.\n"
                    "Síntesis LLM no disponible en esta corrida: T45/T46 omitidas.", cursiva=True)
            else:
                d.p(nota, cursiva=True)
        if ctx.llm_defs.get(eid):
            t = t_por("45")
            if t and t["tab"] and t["tab"]["filas"]:
                _word_tabla(d, t["id"], t["nombre"], t["titulo_es"], t["titulo_en"],
                            t["desc_es"], t["desc_en"], t["tab"], t["motivo"], bilingue, m)
        if ctx.llm_aportes.get(eid):
            t = t_por("46")
            if t and t["tab"] and t["tab"]["filas"]:
                _word_tabla(d, t["id"], t["nombre"], t["titulo_es"], t["titulo_en"],
                            t["desc_es"], t["desc_en"], t["tab"], t["motivo"], bilingue, m)
        d.salto()


_VEREDICTO_EN = {"fuerte": "strong", "moderado": "moderate", "emergente": "emerging",
                 "débil": "weak", "sin_evidencia": "no evidence"}


def _regimen_titulo(clave):
    """[V1-J] Título bilingüe del párrafo por régimen presente en la corrida."""
    return {"unico": ("Single author", "Autor único"),
            "varios": ("Multiple authors", "Varios autores"),
            "instituciones": ("Institutions", "Instituciones")}.get(clave, ("Multiple authors", "Varios autores"))


class _Bi(str):
    """[v1.6.0] Celda de texto libre con versión en español y en inglés."""
    def __new__(cls, es, en):
        o = super().__new__(cls, texto_idioma(es, en))
        o.es, o.en = es, en
        return o


_GENERICOS_TAREA = set("actual actuales analisis estudio estudios caso cientifica cientifico contribucion "
                       "contexto enfoque proceso procesos desarrollo aplicacion mejora universidad matanzas matanza "
                       "valencia carrera teorico estado logro aproximacion retos herramientas enfocadas "
                       "instituciones profesional implementacion creacion definicion tendencias investigaciones investigacion produccion "
                       "evaluacion creativo practica teorica gestion study analysis case approach based using implementation".split())


def _temas_de_obras(perfiles):
    """Expresiones de 1-2 palabras de los TÍTULOS y en cuántas obras aparece cada una."""
    cuenta, vistos = Counter(), set()
    for p in perfiles or []:
        for o in (p.obras or []):
            t = _normalizar_clave(str(o[0]))
            if t in vistos:
                continue
            vistos.add(t)
            cuenta.update({g for g in tokenizar(str(o[0])) + ngramas_de_segmentos(str(o[0]), 2)
                           if not set(_normalizar_clave(g).split()) & _GENERICOS_TAREA})
    return cuenta


def _principales(cuenta, n=2):
    """Los temas más repetidos, prefiriendo expresiones de dos palabras y sin solaparse."""
    sal = []
    for g, c in sorted(cuenta.items(), key=lambda x: (-x[1] * (1.6 if " " in x[0] else 1.0), x[0])):
        if c >= 2 and not any(set(g.split()) & set(s.split()) for s in sal):
            sal.append(g)
        if len(sal) == n:
            break
    return sal


def recomendar_tareas(ctx, tope_temas=8):
    """[v1.6.0] Tareas propuestas por REGLAS (determinista, sin modelo de lenguaje), en tres tipos de
    análisis: individual, entre varios profesores y universidad. Cada una lleva su motivo, tomado solo
    de datos recuperados. Nunca puntúa personas."""
    sal = []

    def add(tipo, quien, tes, ten, mes, men):
        sal.append(dict(tipo=tipo, quien=quien, tarea=(tes, ten), motivo=(mes, men)))

    ind, var, uni = ("Individual", "Individual"), ("Entre varios", "Between researchers"), ("Universidad", "University")
    anio = ctx.cfg.t_inicio.year
    gente, nombres = {}, {}
    for eid in sorted(ctx.por_entidad):
        ent = ctx.entidades[eid] if eid < len(ctx.entidades) else {}
        if str(ent.get("tipo", "autor")) != "autor":
            continue
        nom, pss = str(ent.get("nombre") or f"E{eid}"), ctx.por_entidad.get(eid) or []
        obras = [o for p in pss for o in (p.obras or [])]
        temas = _temas_de_obras(pss)
        principales = _principales(temas)
        gente[eid] = temas
        nombres[eid] = nom
        anios = [int(str(o[1])[:4]) for o in obras if str(o[1])[:4].isdigit()]
        ver = str((ctx.veredictos.get(eid) or {}).get("veredicto") or "sin_evidencia")
        if len(obras) < 3 or not principales:
            if len(obras) < 3:
                mes = f"Solo se recuperaron {len(obras)} obras: no bastan para proponer una línea."
                men = f"Only {len(obras)} works were retrieved: not enough to propose a research line."
            else:
                mes = (f"Se recuperaron {len(obras)} obras, pero ningún tema se repite en al menos "
                       "dos títulos: no se propone una línea sin esa evidencia.")
                men = (f"{len(obras)} works were retrieved, but no topic repeats in at least "
                       "two titles: no line is proposed without that evidence.")
            add(ind, nom, "Completar su perfil (ORCID y Google Académico): obras con año, palabras clave y empleo actual.",
                "Complete their ORCID and Google Scholar profiles: dated works, keywords and current job.",
                mes, men)
            continue
        t1 = principales[0]
        _nn54 = nicho_nivel3(_obras_detalle_entidad(ctx, eid), umbral=_umbral_ctx(ctx))
        if _nn54["nivel"] == 3 and _nn54["principal"] is not None:
            t1 = _nn54["principal"]["ruta_es"]
        veces = temas[principales[0]]
        base = (f"«{t1}» aparece en {veces} de sus obras recuperadas.",
                f"“{t1}” appears in {veces} of the retrieved works.")
        if ver in ("fuerte", "moderado"):
            add(ind, nom, f"Liderar la línea «{t1}»: preparar un proyecto o artículo de revisión y dirigir tesis en ella.",
                f"Lead the line “{t1}”: prepare a project or review article and supervise theses on it.", *base)
        elif ver == "emergente":
            add(ind, nom, f"Consolidar «{t1}»: planificar dos trabajos sobre este tema en los próximos dos años.",
                f"Consolidate “{t1}”: plan two works on this topic over the next two years.", *base)
        else:
            add(ind, nom, f"Decidir si «{t1}» será su línea principal y concentrar en ella los próximos trabajos.",
                f"Decide whether “{t1}” will be their main line and focus upcoming work on it.", *base)
        if len(principales) > 1:
            t2 = principales[1]
            add(ind, nom, f"Escribir un trabajo de síntesis que relacione «{t1}» con «{t2}».",
                f"Write a synthesis paper linking “{t1}” and “{t2}”.",
                "Son sus dos temas más repetidos.", "These are their two most frequent topics.")
        if anios and max(anios) < anio - 1:
            add(ind, nom, "Actualizar el perfil o preparar una publicación este año.",
                "Update the profile or prepare a publication this year.",
                f"La obra más reciente recuperada es de {max(anios)}.", f"The latest retrieved work is from {max(anios)}.")

    # entre varios: SOLO si el usuario pidió tareas conjuntas [v1.6.2] (independiente de comparar)
    def firmes(a, b):
        """Temas comunes con apoyo suficiente: expresión de dos palabras, o dos obras de cada uno."""
        return {t: min(gente[a][t], gente[b][t]) for t in set(gente[a]) & set(gente[b])
                if " " in t or min(gente[a][t], gente[b][t]) >= 2}

    hechas = set()
    for a in (sorted(gente) if _opcion_ctx(ctx, "tareas_entre_varios") else []):
        comunes = [(sum(firmes(a, b).values()), b) for b in gente if b != a]
        comunes = sorted((x for x in comunes if x[0] > 0), key=lambda x: (-x[0], nombres[x[1]], x[1]))
        if not comunes:
            continue
        b = comunes[0][1]
        if frozenset((a, b)) in hechas:
            continue
        hechas.add(frozenset((a, b)))
        ambos = firmes(a, b)
        t = sorted(ambos, key=lambda x: (-ambos[x], -(" " in x), x))[0]
        add(var, f"{nombres[a]}; {nombres[b]}", f"Explorar un trabajo conjunto (artículo, curso o proyecto) sobre «{t}».",
            f"Explore joint work (paper, course or project) on “{t}”.",
            "Los dos tienen obras que tratan ese tema.", "Both have works on that topic.")

    # universidad: grupos de trabajo alrededor de temas compartidos
    hay_uni = any(e.get("tipo") == "institucion" for e in ctx.entidades)
    if hay_uni and tope_temas > 0:
        por_tema = {}
        for eid2, temas in gente.items():
            for t in temas:
                if " " in t or temas[t] >= 2:
                    por_tema.setdefault(t, []).append(eid2)
        usados = []
        for t, quienes in sorted(por_tema.items(), key=lambda x: (-len(x[1]), -(" " in x[0]), x[0])):
            if len(quienes) < 2 or any(set(quienes) == set(q) for q in usados):
                continue
            usados.append(quienes)
            quienes = sorted(quienes, key=lambda n: (-gente[n][t], nombres[n], n))
            grupo = len(quienes) >= 3
            add(uni, "; ".join(nombres[q] for q in quienes[:6]),
                (f"Formar un grupo de trabajo sobre «{t}»; propuesta para coordinarlo: {nombres[quienes[0]]}." if grupo else
                 f"Invitar a un tercer profesor a trabajar «{t}» con ellos; propuesta para coordinar: {nombres[quienes[0]]}."),
                (f"Form a working group on “{t}”; suggested coordinator: {nombres[quienes[0]]}." if grupo else
                 f"Invite a third researcher to work on “{t}”; suggested coordinator: {nombres[quienes[0]]}."),
                f"{len(quienes)} profesores tienen obras sobre el tema; quien se propone es quien más tiene.",
                f"{len(quienes)} researchers have works on the topic; the suggested one has the most.")
            if len(usados) >= tope_temas:
                break
    return sal


def areas_comunes(ctx, tope=25):
    """[v1.6.2] Áreas comunes / puntos de contacto entre profesores (T55): temas que
    comparten >= 2 autores individuales, con evidencia (obras y años por profesor).
    NO compara ni rankea personas: ordena TEMAS por amplitud (n.º de profesores que lo
    comparten) y evidencia total. Un tema cuenta para un profesor si es expresión de dos
    palabras presente en sus obras o aparece en >= 2 de sus obras. Determinista."""
    por_autor = {}
    for eid in sorted(ctx.por_entidad):
        ent = ctx.entidades[eid] if eid < len(ctx.entidades) else {}
        if str(ent.get("tipo", "autor")) != "autor":
            continue
        pss = ctx.por_entidad.get(eid) or []
        temas = _temas_de_obras(pss)
        obras = [o for p in pss for o in (p.obras or [])]
        por_autor[eid] = (str(ent.get("nombre") or f"E{eid}"), temas, obras)
    candidatos = {}
    for eid, (nom, temas, obras) in por_autor.items():
        for tema, n in temas.items():
            if " " in tema or n >= 2:
                candidatos.setdefault(tema, []).append(eid)
    sal = []
    for tema, eids in candidatos.items():
        if len(eids) < 2:
            continue
        evidencia = []
        for eid in sorted(eids, key=lambda e: por_autor[e][0]):
            nom, temas, obras = por_autor[eid]
            _pal = set(_normalizar_clave(tema).split())
            anios = sorted({str(o[1])[:4] for o in obras
                            if _pal <= set(_normalizar_clave(str(o[0])).split())
                            and str(o[1])[:4].isdigit()})
            evidencia.append((nom, int(temas[tema]), anios))
        sal.append(dict(tema=tema, profesores=[e[0] for e in evidencia], evidencia=evidencia,
                        n_profesores=len(evidencia),
                        total_obras=sum(e[1] for e in evidencia)))
    sal.sort(key=lambda d: (-d["n_profesores"], -d["total_obras"], d["tema"]))
    # [v1.6.5] puntos de contacto en nivel 3 primero (especialidad compartida, no área amplia)
    rutas_por_autor = {}
    for eid in por_autor:
        nn = nicho_nivel3(_obras_detalle_entidad(ctx, eid), umbral=_umbral_ctx(ctx))
        rutas_por_autor[eid] = {d["ruta_es"]: d for d in nn["rutas"] if d["peso"] >= 1}
    comunes3 = {}
    for eid, rutas in rutas_por_autor.items():
        for ruta in rutas:
            comunes3.setdefault(ruta, []).append(eid)
    sal3 = []
    for ruta, eids in comunes3.items():
        if len(eids) < 2:
            continue
        evidencia = [(por_autor[e][0], int(round(rutas_por_autor[e][ruta]["peso"])),
                      [str(rutas_por_autor[e][ruta]["emergencia"])] if rutas_por_autor[e][ruta]["emergencia"] else [])
                     for e in sorted(eids, key=lambda e: por_autor[e][0])]
        sal3.append(dict(tema=ruta, profesores=[e[0] for e in evidencia], evidencia=evidencia,
                         n_profesores=len(evidencia), total_obras=sum(e[1] for e in evidencia)))
    sal3.sort(key=lambda d: (-d["n_profesores"], -d["total_obras"], d["tema"]))
    return (sal3 + sal)[:tope]


def _evidencia_areas_texto(fila, m):
    partes = []
    for nom, n, anios in fila["evidencia"]:
        rango = f" ({anios[0]}–{anios[-1]})" if len(anios) > 1 else (f" ({anios[0]})" if anios else "")
        partes.append(f"{nom}: {n} {'obras' if m != 'en' else 'works'}{rango}")
    return "; ".join(partes)


def _word_areas_comunes(d, ctx, m):
    if _n_autores_ctx(ctx) < 2:
        return
    k = 0 if m != "en" else 1
    d.h(("Áreas comunes y puntos de contacto", "Common areas and contact points")[k], 1)
    d.p(_declaracion_opciones(ctx)[k], cursiva=True)
    if not _opcion_ctx(ctx, "explorar_areas_comunes"):
        return
    filas = areas_comunes(ctx)
    if not filas:
        d.p(("No se encontraron temas compartidos con evidencia suficiente entre los profesores.",
             "No shared topics with sufficient evidence were found among the researchers.")[k])
        return
    d.p(("Temas que comparten varios profesores: puentes para conversar y colaborar. "
         "No es una comparación ni un ranking de personas.",
         "Topics shared by several researchers: bridges to talk and collaborate. "
         "This is not a comparison or a ranking of people.")[k], cursiva=True)
    for f in filas:
        d.p(f"«{f['tema']}» — {'; '.join(f['profesores'])} ({_evidencia_areas_texto(f, m)})")


def _pdf_areas_comunes(ctx, H, m, st):
    if _n_autores_ctx(ctx) < 2:
        return
    k = 0 if m != "en" else 1
    H.append(Paragraph(("Áreas comunes y puntos de contacto",
                        "Common areas and contact points")[k], st["h1"]))
    H.append(Paragraph(_x(_declaracion_opciones(ctx)[k]), st["it"]))
    if not _opcion_ctx(ctx, "explorar_areas_comunes"):
        return
    filas = areas_comunes(ctx)
    if not filas:
        H.append(Paragraph(_x(("No se encontraron temas compartidos con evidencia suficiente "
                                "entre los profesores.",
                                "No shared topics with sufficient evidence were found among "
                                "the researchers.")[k]), st["p"]))
        return
    for f in filas:
        H.append(Paragraph(_x(f"«{f['tema']}» — {'; '.join(f['profesores'])} "
                              f"({_evidencia_areas_texto(f, m)})"), st["p"]))


def _word_recomendaciones(d, ctx, m):
    recs = recomendar_tareas(ctx)
    k = 0 if m != "en" else 1
    if not recs and _n_autores_ctx(ctx) < 2:
        return
    d.h(("Tareas recomendadas", "Suggested tasks")[k], 1)
    if _n_autores_ctx(ctx) >= 2:
        d.p(_declaracion_opciones(ctx)[k], cursiva=True)
    d.p(("Son sugerencias para conversar con cada profesor, hechas a partir de las obras recuperadas. "
         "No evalúan su desempeño.",
         "These are suggestions to discuss with each researcher, based on the retrieved works. "
         "They do not assess performance.")[k], cursiva=True)
    for tipo in dict.fromkeys(r["tipo"] for r in recs):
        d.h(tipo[k], 2)
        for r in (x for x in recs if x["tipo"] == tipo):
            d.p(f"{r['quien']}: {r['tarea'][k]} ({('Por qué', 'Why')[k]}: {r['motivo'][k]})")


def _pdf_recomendaciones(ctx, H, m, st):
    recs = recomendar_tareas(ctx)
    k = 0 if m != "en" else 1
    if not recs and _n_autores_ctx(ctx) < 2:
        return
    H.append(Paragraph(("Tareas recomendadas", "Suggested tasks")[k], st["h1"]))
    if _n_autores_ctx(ctx) >= 2:
        H.append(Paragraph(_x(_declaracion_opciones(ctx)[k]), st["it"]))
    H.append(Paragraph(("Sugerencias para conversar con cada profesor; no evalúan su desempeño.",
                        "Suggestions to discuss with each researcher; not a performance assessment.")[k], st["it"]))
    for tipo in dict.fromkeys(r["tipo"] for r in recs):
        H.append(Paragraph(tipo[k], st["h2"]))
        for r in (x for x in recs if x["tipo"] == tipo):
            H.append(Paragraph(f"<b>{_x(r['quien'])}</b>: {_x(r['tarea'][k])} "
                               f"<i>({_x(r['motivo'][k])})</i>", st["p"]))


def _word_veredicto(d, ctx, bilingue, m):
    """[V1-J]+[V1-L] Sección «Evaluación de existencia de nicho» del informe Word: lectura automática
    bilingüe del veredicto (continuidad, distinción, impacto + consistencia) con párrafos separados
    POR RÉGIMEN solo si ese régimen está presente en la corrida, tablas T47/T48/T49 y el párrafo
    interpretativo opcional del motor LLM marcado para verificación humana."""
    d.h("7. Evaluación de existencia de nicho\nNiche assessment" if bilingue else
        ("7. Niche assessment" if m == "en" else "7. Evaluación de existencia de nicho"), 1)
    intro_en = ("The verdict answers, in plain words, whether the entity really has a research niche of its own. "
                "Three things are checked: does the topic repeat across years (continuity), does it distinguish "
                "this author from the others (distinction) and do the topic works receive citations (impact)? "
                "A missing datum NEVER counts as evidence: every gap is declared in the reasons (T47). Scale: "
                "strong / moderate / emerging / weak / no evidence.")
    intro_es = ("El veredicto responde, en lenguaje llano, si la entidad tiene de verdad una línea de trabajo "
                "propia. Se comprueban tres cosas: si el tema se repite a lo largo de los años (continuidad), si "
                "distingue a este autor de los demás (distinción) y si las obras del tema reciben citas (impacto). "
                "Un dato ausente NUNCA cuenta como evidencia: cada hueco se declara en las razones (T47). Escala: "
                "fuerte / moderado / emergente / débil / sin evidencia.")
    if bilingue:
        d.p(intro_en)
        d.p(intro_es)
    elif m == "en":
        d.p(intro_en)
    else:
        d.p(intro_es)
    if not ctx.veredictos:
        if bilingue:
            d.p("No entity could be assessed in this run (no verdicts computed).\n"
                "Ninguna entidad pudo evaluarse en esta corrida (sin veredictos).", cursiva=True)
        else:
            d.p("Ninguna entidad pudo evaluarse en esta corrida (sin veredictos)." if m != "en"
                else "No entity could be assessed in this run (no verdicts computed).", cursiva=True)
        return

    def t_por(tid):
        return next((x for x in ctx.tablas if x["id"] == tid), None)

    # párrafos por régimen PRESENTE en la corrida (el modo decide, «auto» por tipo de entidad)
    modo = ctx.modo
    if modo == "unico":
        claves = ("unico",)
    elif modo == "varios":
        claves = ("varios",)
    elif modo == "instituciones":
        claves = ("instituciones",)
    else:  # auto: ambos regímenes según el tipo de cada entidad
        claves = tuple(dict.fromkeys(
            regimen_efectivo(modo, ctx.entidades[eid], _comparar_autores_ctx(ctx)) for eid in sorted(ctx.veredictos)
            if eid < len(ctx.entidades)))
    for clave in claves:
        eids = [eid for eid in sorted(ctx.veredictos)
                if regimen_efectivo(modo, ctx.entidades[eid] if eid < len(ctx.entidades) else {}, _comparar_autores_ctx(ctx)) == clave]
        if not eids:
            continue
        t_en, t_es = _regimen_titulo(clave)
        d.h(f"{t_en}\n{t_es}" if bilingue else (t_en if m == "en" else t_es), 2)
        for eid in eids:
            v = ctx.veredictos.get(eid) or {}
            nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
            ver = str(v.get("veredicto") or "sin_evidencia")
            if bilingue:
                d.p(f"{nom}: verdict {_VEREDICTO_EN.get(ver, ver)} / veredicto {ver}.", negrita=True)
            else:
                d.p(f"{nom}: {(_VEREDICTO_EN.get(ver, ver) if m == 'en' else ver)}.", negrita=True)
            # [v1.5.0] explicación EN LENGUAJE LLANO del veredicto
            d.p(_veredicto_plano(ver, m))
            for r in (v.get("razones") or []):
                if bilingue:
                    d.p(f"- {razon_en(r)}\n- {r}")
                else:
                    d.p(f"- {razon_en(r) if m == 'en' else r}")
            llm_v = ctx.llm_veredicto.get(eid)
            if llm_v:
                if bilingue:
                    d.p(str(llm_v.get("parrafo_en") or "").strip())
                    d.p(str(llm_v.get("parrafo_es") or "").strip())
                else:
                    d.p(str(llm_v.get("parrafo_en") if m == "en" else llm_v.get("parrafo_es") or "").strip())
                d.p("[v1.3.0] Requiere verificación humana / Requires human verification.", cursiva=True)
        d.salto()
    # tablas del veredicto (T47 siempre; T48/T49 solo si su régimen está presente).
    # [v1.3.0] T47 en Word: vista compacta + anchos explícitos (la columna «razones» manda en el
    # ancho de página); la lista completa está en las viñetas de los párrafos por régimen y el CSV.
    t47 = t_por("47")
    if t47 and t47["tab"] and t47["tab"]["filas"]:
        n_col = len(t47["tab"]["cab_es"])
        w_raz = 5.2
        anchos47 = [(16.6 - w_raz) / max(1, n_col - 1)] * (n_col - 1) + [w_raz]
        _word_tabla(d, t47["id"], t47["nombre"], t47["titulo_es"], t47["titulo_en"],
                    t47["desc_es"], t47["desc_en"], _compactar_razones_t47(t47["tab"]),
                    t47["motivo"], bilingue, m, anchos=anchos47)
    for tid in ("48", "49"):
        t = t_por(tid)
        if t:
            _word_tabla(d, t["id"], t["nombre"], t["titulo_es"], t["titulo_en"],
                        t["desc_es"], t["desc_en"], t["tab"], t["motivo"], bilingue, m)
    d.salto()


def _word_ranking(d, ctx, bilingue, m):
    """[v1.4.0] Sección del Word: UNIFICACIÓN institucional (todas las páginas de la búsqueda de
    autores y perfiles GS/RG/ORCID por investigador) y RANKING top 1 por área universitaria en el
    año en curso e histórico (T51, detalle en T52, lista completa en T50 y gráfica G24)."""
    if not getattr(ctx, "investigadores", None):
        return
    n_inv = len(ctx.investigadores)
    n_ok = sum(1 for i in ctx.investigadores if i.get("estado") == "ok")
    anio = int(ctx.cfg.t_inicio.year)
    top1, completo = getattr(ctx, "ranking_areas", None) or ([], [])
    if bilingue:
        d.p(f"Unified route / Vía de unificación: {ctx.unif_via or '—'}.", negrita=True)
        d.p(f"Each researcher was assigned to ONE broad area (macro-area, T53) and each area's ranking is ordered "
            f"by H-INDEX (h = h works cited at least h times each; taken from the Google Scholar profile or "
            f"computed from per-work citations; «n/d» when no source provides it). Top 1 per macro-area for the "
            f"works of {anio} (current year) and for the historical record (T51, below); full ranking in T52 and "
            f"figure G24.")
        d.p(f"Cada investigador quedó asignado a UNA gran área (macroárea, T53) y el ranking de cada área se "
            f"ordena POR ÍNDICE h (h = tiene h obras citadas al menos h veces cada una; se toma del perfil de "
            f"Google Académico o se calcula con las citas por obra; «n/d» si ninguna fuente lo aporta). El top 1 "
            f"de cada macroárea se calcula para las obras de {anio} (año en curso) y para el histórico (T51, "
            f"abajo); el ranking completo está en T52 y la gráfica G24.")
    else:
        d.p(f"Unified route / Vía de unificación: {ctx.unif_via or '—'}.", negrita=True)
        d.p(f"Each researcher was assigned to ONE broad area (macro-area, T53) and each area's ranking is ordered "
            f"by H-INDEX (h = h works cited at least h times each; taken from the Google Scholar profile or "
            f"computed from per-work citations; «n/d» when no source provides it). Top 1 per macro-area for the "
            f"works of {anio} (current year) and for the historical record (T51, below); full ranking in T52 and "
            f"figure G24." if m == "en" else
            f"Cada investigador quedó asignado a UNA gran área (macroárea, T53) y el ranking de cada área se "
            f"ordena POR ÍNDICE h (h = tiene h obras citadas al menos h veces cada una; se toma del perfil de "
            f"Google Académico o se calcula con las citas por obra; «n/d» si ninguna fuente lo aporta). El top 1 "
            f"de cada macroárea se calcula para las obras de {anio} (año en curso) y para el histórico (T51, "
            f"abajo); el ranking completo está en T52 y la gráfica G24.")
    if not top1:
        if bilingue:
            d.p("No researcher could be mapped to a macro-area with dated works: the area ranking (T51/T52) is "
                "skipped in this run.\nNingún investigador pudo asignarse a una macroárea con obras fechadas: el "
                "ranking (T51/T52) se omite en esta corrida.", cursiva=True)
        else:
            d.p("No researcher could be mapped to a macro-area with dated works: the area ranking (T51/T52) is "
                "skipped in this run." if m == "en" else
                "Ningún investigador pudo asignarse a una macroárea con obras fechadas: el ranking (T51/T52) se "
                "omite en esta corrida.", cursiva=True)
    for tid in ("51", "52"):
        t = next((x for x in ctx.tablas if x["id"] == tid), None)
        if t:
            _word_tabla(d, t["id"], t["nombre"], t["titulo_es"], t["titulo_en"],
                        t["desc_es"], t["desc_en"], t["tab"], t["motivo"], bilingue, m)
    d.salto()



def _word_foto_indices(d, ctx, m):
    """[v1.6.4] Inicio del informe por persona: foto pública del perfil (o recuadro declarado
    «foto no disponible en las fuentes accesibles») y tabla de índices cienciométricos (T56)."""
    es = m != "en"
    d.h("3. Foto, índices y especialización en 3 niveles por persona" if es else
        "3. Photo, indices and three-level specialisation per person", 1)
    d.p("Cada persona abre con su foto pública de perfil si se obtuvo lícitamente de una fuente "
        "accesible (con su fuente declarada) o con el recuadro de foto no disponible; después, su "
        "tabla de índices cienciométricos más usados con fuente y denominador (detalle en T56)."
        if es else
        "Each person opens with their public profile photo when lawfully obtained from an accessible "
        "source (source declared) or with the photo-not-available box; then their table of the most "
        "used scientometric indices with source and denominator (detail in T56).")
    for eid in sorted(ctx.por_entidad):
        ent = ctx.entidades[eid] if eid < len(ctx.entidades) else {}
        nom = ent.get("nombre") or f"E{eid}"
        d.h(f"3.{eid + 1} {nom}", 2)
        ruta_o_url, fuente_foto, es_local = _foto_entidad(ctx, eid)
        ruta_local = ruta_o_url if es_local else ""
        if ruta_o_url and not es_local and ctx.carpeta:
            ruta_local = _descargar_foto(ruta_o_url, Path(ctx.carpeta) / "Fotos")
        if ruta_local and Path(ruta_local).exists():
            try:
                d.imagen(ruta_local, (f"Foto de {nom} — fuente: {fuente_foto}" if es else
                                      f"Photo of {nom} — source: {fuente_foto}"), ancho_cm=4.5)
            except Exception:  # noqa: BLE001
                d.p(f"[Foto / Photo: {ruta_o_url} — {fuente_foto}]", cursiva=True)
        elif ruta_o_url:
            d.p((f"Foto pública localizada pero no incrustable en esta corrida: {ruta_o_url} "
                 f"(fuente: {fuente_foto}).") if es else
                (f"Public photo located but not embeddable in this run: {ruta_o_url} "
                 f"(source: {fuente_foto})."), cursiva=True)
        else:
            d.tabla(["Foto" if es else "Photo"],
                    [[("Foto no disponible en las fuentes accesibles. Puede aportar una con "
                       "--foto FICHERO o el selector del GUI; no se busca ninguna foto de terceros "
                       "fuera del perfil declarado.") if es else
                      ("Photo not available in the accessible sources. You can provide one with "
                       "--photo FILE or the GUI selector; no third-party photo outside the declared "
                       "profile is sought.")]])
        filas = [[f["indice_es"] if es else f["indice_en"], f["valor"],
                  f["fuente_es"] if es else f["fuente_en"]] for f in indices_entidad(ctx, eid)]
        d.tabla(["Índice", "Valor", "Fuente / denominador"] if es else
                ["Index", "Value", "Source / denominator"], filas)
        _nn = nicho_nivel3(_obras_detalle_entidad(ctx, eid), umbral=_umbral_ctx(ctx))
        d.h(("Especialización en 3 niveles y nicho fino (T65/T66)" if es else
             "Three-level specialisation and fine niche (T65/T66)"), 3)
        if _nn["principal"] is not None and _nn["nivel"] == 3:
            d.p((f"Nicho principal de nivel 3: {_nn['principal']['ruta_es']} "
                 f"({_nn['principal']['peso']} obras fraccionadas, "
                 f"{_nn['principal']['pct_clasificadas']} % de las clasificadas, veredicto "
                 f"{_nn['principal']['veredicto']}). Clasificadas "
                 f"{_nn['perfil']['clasificadas']} de {_nn['perfil']['total']} obras; "
                 f"{_nn['perfil']['sin_clasificar']} sin clasificar en nivel 3.") if es else
                (f"Main level-3 niche: {_nn['principal']['ruta_en']} "
                 f"({_nn['principal']['peso']} fractional works, "
                 f"{_nn['principal']['pct_clasificadas']}% of classified, verdict "
                 f"{_celda_en(_nn['principal']['veredicto'])}). Classified "
                 f"{_nn['perfil']['clasificadas']} of {_nn['perfil']['total']} works; "
                 f"{_nn['perfil']['sin_clasificar']} unclassified at level 3."))
        if _nn["mas_recurrente"] is not None:
            d.p((f"Temática más recurrente: {_nn['mas_recurrente']['ruta_es']} "
                 f"({_nn['mas_recurrente']['obras']} artículos, {_nn['mas_recurrente']['pct_clasificadas']} % "
                 f"del corpus clasificado) · temática más citada: {_nn['mas_citada']['ruta_es']} "
                 f"({_nn['mas_citada']['citas']} citas, {_nn['mas_citada']['pct_citas']} %). "
                 + ("Coinciden ambas miradas." if _nn["mas_recurrente"] is _nn["mas_citada"] else
                    "Divergen: recurrencia y citas señalan especialidades distintas (T69).")
                 + (f" Veredicto global: SIN NICHO en nivel 3 (ninguna especialidad supera el umbral "
                    f"≥{_nn['umbral']['obras']} artículos, ≥{_nn['umbral']['pct']} %, "
                    f"≥{_nn['umbral']['anios']} años); puede existir autor sin nicho."
                    if _nn["veredicto_global"] == "sin_nicho" else "")) if es else
                (f"Most recurrent topic: {_nn['mas_recurrente']['ruta_en']} "
                 f"({_nn['mas_recurrente']['obras']} articles, {_nn['mas_recurrente']['pct_clasificadas']}% "
                 f"of the classified corpus) · most cited topic: {_nn['mas_citada']['ruta_en']} "
                 f"({_nn['mas_citada']['citas']} citations, {_nn['mas_citada']['pct_citas']}%). "
                 + ("Both views agree." if _nn["mas_recurrente"] is _nn["mas_citada"] else
                    "They diverge: recurrence and citations point to different specialities (T69).")
                 + (f" Overall verdict: NO NICHE at level 3 (no speciality meets the threshold "
                    f"≥{_nn['umbral']['obras']} articles, ≥{_nn['umbral']['pct']}%, "
                    f"≥{_nn['umbral']['anios']} years); an author may have no niche."
                    if _nn["veredicto_global"] == "sin_nicho" else "")))
        elif _nn["principal"] is not None:
            d.p((f"Sin evidencia suficiente en nivel 3: rollup declarado a nivel {_nn['nivel']} "
                 f"({_nn['principal']['clave']}).") if es else
                (f"Insufficient level-3 evidence: declared rollup to level {_nn['nivel']} "
                 f"({_nn['principal']['clave']})."))
        d.tabla(["Ruta área > subárea > especialidad", "Obras fraccionadas", "% clasificadas",
                 "Citas", "Años", "Veredicto"] if es else
                ["Route area > sub-area > speciality", "Fractional works", "% classified",
                 "Citations", "Years", "Verdict"],
                [[d_["ruta_es"] if es else d_["ruta_en"], d_["peso"], f"{d_['pct_clasificadas']} %",
                  d_["citas"], (f"{d_['emergencia']}–{d_['ultimo']}" if d_["emergencia"] else "n/d"),
                  d_["veredicto"] if es else _celda_en(d_["veredicto"])]
                 for d_ in _nn["rutas"][:12]] or
                [[("sin clasificar en nivel 3" if es else "unclassified at level 3"),
                  _nn["perfil"]["sin_clasificar"], "—", "—", "—", "—"]])
    d.salto()


def _word_fuentes_informacion(d, ctx, m):
    """[v1.6.4] Apartado literal tras el método: «Fuentes de información / Information sources»."""
    es = m != "en"
    d.h("5. Fuentes de información" if es else "5. Information sources", 1)
    d.p("Todos los sitios consultados por autor para capturar sus artículos: nombre, URL/API, "
        "consulta, fecha, candidatos elegidos y descartados con motivo, obras recuperadas/total, "
        "bloqueos/429 y qué aportó cada uno, incluidos los que no dieron nada (tabla completa T59)."
        if es else
        "Every site consulted per author to capture their articles: name, URL/API, query, date, "
        "chosen and discarded candidates with reasons, works retrieved/total, blocks/429 and what "
        "each contributed, including those that yielded nothing (full table T59).")
    t59 = next((x for x in ctx.tablas if x["id"] == "59"), None)
    if t59:
        _word_tabla(d, t59["id"], t59["nombre"], t59["titulo_es"], t59["titulo_en"],
                    t59["desc_es"], t59["desc_en"], t59["tab"], t59["motivo"], False, m)
    d.salto()


def _pdf_foto_indices(ctx, H, m, st):
    """[v1.6.4] PDF: foto/recuadro + índices por persona al inicio (sección 3)."""
    es = m != "en"
    H.append(Paragraph("3. Foto, índices y especialización en 3 niveles por persona" if es else
                       "3. Photo, indices and three-level specialisation per person", st["h1"]))
    for eid in sorted(ctx.por_entidad):
        ent = ctx.entidades[eid] if eid < len(ctx.entidades) else {}
        nom = ent.get("nombre") or f"E{eid}"
        H.append(Paragraph(_x(f"3.{eid + 1} {nom}"), st["h2"]))
        ruta_o_url, fuente_foto, es_local = _foto_entidad(ctx, eid)
        ruta_local = ruta_o_url if es_local else ""
        if ruta_o_url and not es_local and ctx.carpeta:
            ruta_local = _descargar_foto(ruta_o_url, Path(ctx.carpeta) / "Fotos")
        if ruta_local and Path(ruta_local).exists():
            try:
                H.append(RLImage(ruta_local, width=4.5 * _cm, height=4.5 * _cm))
                H.append(Paragraph(_x(f"Foto de {nom} — fuente: {fuente_foto}" if es else
                                      f"Photo of {nom} — source: {fuente_foto}"), st["cap"]))
            except Exception:  # noqa: BLE001
                H.append(Paragraph(_x(f"[Foto / Photo: {ruta_o_url} — {fuente_foto}]"), st["it"]))
        elif ruta_o_url:
            H.append(Paragraph(_x(f"Foto pública localizada pero no incrustable: {ruta_o_url} "
                                  f"(fuente: {fuente_foto})." if es else
                                  f"Public photo located but not embeddable: {ruta_o_url} "
                                  f"(source: {fuente_foto})."), st["it"]))
        else:
            caja = Table([[Paragraph(_x(
                "Foto no disponible en las fuentes accesibles. Puede aportar una con --foto FICHERO "
                "o el selector del GUI; no se busca ninguna foto de terceros fuera del perfil declarado."
                if es else
                "Photo not available in the accessible sources. You can provide one with --photo FILE "
                "or the GUI selector; no third-party photo outside the declared profile is sought."),
                st["p"])]], colWidths=[16.6 * _cm])
            caja.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.7, "#99aabb"),
                                      ("BACKGROUND", (0, 0), (-1, -1), "#f4f8fb"),
                                      ("TOPPADDING", (0, 0), (-1, -1), 8),
                                      ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
            H.append(caja)
        tab_ind = _tab(["Índice", "Valor", "Fuente / denominador"],
                       ["Index", "Value", "Source / denominator"],
                       [[f["indice_es"], f["valor"], f["fuente_es"]]
                        for f in indices_entidad(ctx, eid)])
        # en la parte inglesa se muestran las cabeceras/valores en inglés
        if not es:
            tab_ind = _tab(["Índice", "Valor", "Fuente / denominador"],
                           ["Index", "Value", "Source / denominator"],
                           [[f["indice_en"], f["valor"], f["fuente_en"]]
                            for f in indices_entidad(ctx, eid)])
        _pdf_tabla(ctx, H, dict(id="56", nombre="Indices_cienciometricos",
                                titulo_es=f"Índices cienciométricos — {nom}",
                                titulo_en=f"Scientometric indices — {nom}",
                                tab=tab_ind, motivo=""), m, st)
        _nn = nicho_nivel3(_obras_detalle_entidad(ctx, eid), umbral=_umbral_ctx(ctx))
        H.append(Paragraph("Especialización en 3 niveles y nicho fino (T65/T66)" if es else
                           "Three-level specialisation and fine niche (T65/T66)", st["h2"]))
        if _nn["principal"] is not None and _nn["nivel"] == 3:
            H.append(Paragraph(_x(
                f"Nicho principal de nivel 3: {_nn['principal']['ruta_es']} "
                f"({_nn['principal']['peso']} obras fraccionadas, veredicto "
                f"{_nn['principal']['veredicto']}). Clasificadas {_nn['perfil']['clasificadas']} "
                f"de {_nn['perfil']['total']}; {_nn['perfil']['sin_clasificar']} sin clasificar."
                if es else
                f"Main level-3 niche: {_nn['principal']['ruta_en']} "
                f"({_nn['principal']['peso']} fractional works, verdict "
                f"{_celda_en(_nn['principal']['veredicto'])}). Classified "
                f"{_nn['perfil']['clasificadas']} of {_nn['perfil']['total']}; "
                f"{_nn['perfil']['sin_clasificar']} unclassified."), st["p"]))
        tab65 = _tab(["Ruta", "Obras fraccionadas", "% clasificadas", "Citas", "Veredicto"],
                     ["Route", "Fractional works", "% classified", "Citations", "Verdict"],
                     [[d_["ruta_es"] if es else d_["ruta_en"], d_["peso"],
                       f"{d_['pct_clasificadas']} %", d_["citas"],
                       d_["veredicto"] if es else _celda_en(d_["veredicto"])]
                      for d_ in _nn["rutas"][:12]])
        _pdf_tabla(ctx, H, dict(id="65", nombre="Especializacion_3_niveles",
                                titulo_es=f"Especialización 3 niveles — {nom}",
                                titulo_en=f"Three-level specialisation — {nom}",
                                tab=tab65, motivo="" if _nn["rutas"] else
                                "sin clasificar en nivel 3"), m, st)
    H.append(PageBreak())


def _pdf_fuentes_informacion(ctx, H, m, st):
    """[v1.6.4] PDF: «Fuentes de información / Information sources» tras el método (sección 5)."""
    es = m != "en"
    H.append(Paragraph("5. Fuentes de información" if es else "5. Information sources", st["h1"]))
    H.append(Paragraph(_x(
        "Todos los sitios consultados por autor: nombre, URL/API, consulta, fecha, candidatos "
        "elegidos y descartados con motivo, obras recuperadas/total, bloqueos/429 y qué aportó "
        "cada uno, incluidos los que no dieron nada (tabla completa T59)." if es else
        "Every site consulted per author: name, URL/API, query, date, chosen and discarded "
        "candidates with reasons, works retrieved/total, blocks/429 and what each contributed, "
        "including those that yielded nothing (full table T59)."), st["p"]))
    t59 = next((x for x in ctx.tablas if x["id"] == "59"), None)
    if t59:
        _pdf_tabla(ctx, H, t59, m, st)
    H.append(PageBreak())


def generar_word(ctx, ruta):
    """[V1-S/v1.6.4] Informe Word COMPLETO en DOS PARTES: PARTE I en ESPAÑOL y después PARTE II en
    inglés (mismo contenido), con portada, «Cómo leer este informe», foto e índices por persona al
    inicio, método, «Fuentes de información», fichas por autor, ranking por macroáreas por índice h,
    TODAS las tablas T01-T70 y gráficas."""
    d = _Docx()
    m = modo_idioma()
    bilingue = (m == "bilingue")
    fecha = f"{ctx.cfg.t_inicio:%d/%m/%Y %H:%M}"
    d.p("Detector de nichos de conocimiento · nicho_pipeline v" + VERSION, negrita=True, centro=True)
    if bilingue:
        d.p("Knowledge niche detector · nicho_pipeline v" + VERSION, centro=True)
    d.p(fecha, centro=True)
    if bilingue:
        d.p("PARTE I — INFORME COMPLETO EN ESPAÑOL · PART II — COMPLETE REPORT IN ENGLISH", centro=True, cursiva=True)
    idiomas = ["es", "en"] if bilingue else (["en"] if m == "en" else ["es"])  # [v1.6.4] español primero
    hay_rank = bool(getattr(ctx, "investigadores", None))
    for idx, idi in enumerate(idiomas):
        if bilingue:
            d.salto()
            d.h("PART II — COMPLETE REPORT IN ENGLISH" if idi == "en"
                else "PARTE I — INFORME COMPLETO EN ESPAÑOL", 1)
            d.p("The complete report follows in this language only. Sections and tables are the same in both parts."
                if idi == "en" else
                "El informe completo sigue a continuación solo en este idioma. Las secciones y las tablas son las "
                "mismas en ambas partes.", cursiva=True)
        _word_parte(d, ctx, idi, hay_rank, fecha)
    d.guardar(ruta)
    return ruta


def _word_parte(d, ctx, m, hay_rank, fecha):
    """[v1.5.0] UNA PARTE del informe Word en UN SOLO idioma (m = en|es): secciones numeradas,
    fichas por autor, todas las tablas y gráficas. Llamada dos veces en modo bilingüe."""
    es = m != "en"
    # 1 Resumen
    d.h("1. Summary" if not es else "1. Resumen", 1)
    ent_1 = ctx.entidades[0] if ctx.entidades else None
    nicho1 = ctx.grupos_nicho.get(0, [("", [], 0.0)])
    if es:
        resumen = (f"Se analizaron {len(ctx.perfiles)} perfiles y se detectaron {len(ctx.entidades)} entidades "
                   f"(modo: {_MODO_LLANO.get(ctx.modo, ctx.modo)}).")
        if not _nicho_demostrado(ctx):
            resumen += " Con los datos disponibles todavía no se demuestra ningún nicho."
        elif ent_1 and nicho1 and nicho1[0][0]:
            resumen += (f" El nicho principal de «{ent_1['nombre']}» es «{nicho1[0][0]}» "
                        f"(score {_fmt_num(nicho1[0][2], 3)}).")
        if hay_rank:
            n_inv = len(ctx.investigadores)
            n_ok = sum(1 for i in ctx.investigadores if i.get("estado") == "ok")
            top1 = (getattr(ctx, "ranking_areas", None) or ([], []))[0]
            resumen += (f" La lista completa de la universidad tiene {n_inv} investigadores "
                        f"({n_ok} con perfil unificado) y hay top 1 por índice h en {len(top1)} macroáreas.")
    else:
        resumen = (f"{len(ctx.perfiles)} profiles were analysed and {len(ctx.entidades)} entities were detected "
                   f"(mode: {_celda_en(_MODO_LLANO.get(ctx.modo, ctx.modo))}).")
        if not _nicho_demostrado(ctx):
            resumen += " The available data do not yet demonstrate any niche."
        elif ent_1 and nicho1 and nicho1[0][0]:
            resumen += f" The main niche of «{ent_1['nombre']}» is «{nicho1[0][0]}» (score {_fmt_num(nicho1[0][2], 3)})."
        if hay_rank:
            n_inv = len(ctx.investigadores)
            n_ok = sum(1 for i in ctx.investigadores if i.get("estado") == "ok")
            top1 = (getattr(ctx, "ranking_areas", None) or ([], []))[0]
            resumen += (f" The complete university list has {n_inv} researchers ({n_ok} with a unified profile) "
                        f"and there is a top-1 by h-index in {len(top1)} macro-areas.")
    d.p(resumen)
    # 2 Cómo leer este informe (lenguaje llano + mapa de tablas)
    d.h("2. How to read this report" if not es else "2. Cómo leer este informe", 1)
    for par in _como_leer_parrafos(ctx, m):
        d.p(par)
    d.salto()
    # 3 Foto e índices por persona [v1.6.4]
    _word_foto_indices(d, ctx, m)
    # 4 Método (llano) + perfiles procesados
    d.h("4. Method" if not es else "4. Método", 1)
    d.p(RESUMEN_METODO_LLANO_EN if not es else RESUMEN_METODO_LLANO_ES)
    d.h("4.1 Processed profiles" if not es else "4.1 Perfiles procesados", 2)
    cab = _cab_idioma({"cab_es": ["ID", "Perfil", "Fuente", "Caracteres", "Estado"],
                       "cab_en": ["ID", "Profile", "Source", "Characters", "Status"]}, m)
    filas = [[p.uid, p.etiqueta[:40], _ETIQUETA_FUENTE.get(p.fuente, p.fuente), len(p.texto), p.estado] for p in ctx.perfiles]
    d.tabla(cab, filas)
    # 5 Fuentes de información [v1.6.4] (tras el método)
    _word_fuentes_informacion(d, ctx, m)
    # 6 Universidad: lista completa y verificación
    if hay_rank:
        d.h("6. The university: complete researcher list" if not es
            else "6. La universidad: lista completa de investigadores", 1)
        n_inv = len(ctx.investigadores)
        n_ok = sum(1 for i in ctx.investigadores if i.get("estado") == "ok")
        n_sv = sum(1 for i in ctx.investigadores if i.get("estado") == "sin verificar")
        d.p((f"EVERY page of the institutional author search was traversed and each researcher's Google Scholar, "
             f"ResearchGate and ORCID profiles were unified into ONE profile per person: {n_inv} researchers on "
             f"the complete list (T50), {n_ok} with a unified full profile, {n_sv} ONLY LISTED because their "
             f"records do not declare the university (verification column in T50). Route: {ctx.unif_via or '—'}. "
             f"Nobody outside the university enters the deep analysis, and nothing is invented.")
            if not es else
            f"Se recorrieron TODAS LAS PÁGINAS de la búsqueda de autores de la universidad y se UNIFICARON los "
            f"perfiles de Google Académico, ResearchGate y ORCID de cada investigador en UN SOLO perfil por "
            f"persona: {n_inv} investigadores en la lista completa (T50), {n_ok} con perfil unificado completo, "
            f"{n_sv} SOLO LISTADOS porque sus registros no declaran la universidad (columna «Verificación» en "
            f"T50). Vía: {ctx.unif_via or '—'}. Nadie ajeno a la universidad entra en el análisis profundo y no "
            f"se inventa nada.", negrita=False)
        t50 = next((x for x in ctx.tablas if x["id"] == "50"), None)
        if t50:
            _word_tabla(d, t50["id"], t50["nombre"], t50["titulo_es"], t50["titulo_en"],
                        t50["desc_es"], t50["desc_en"], t50["tab"], t50["motivo"], False, m)
    # 5 Ranking por macroáreas por índice h
    if hay_rank:
        _word_ranking(d, ctx, False, m)
    # 6 Evaluación del nicho (veredictos llanos)
    _word_veredicto(d, ctx, False, m)
    _word_areas_comunes(d, ctx, m)
    _word_recomendaciones(d, ctx, m)
    # 7 Cronología por autor (ficha de disponibilidad + T43/T44)
    _word_cronologia(d, ctx, False, m)
    # 9 Fichas por autor: palabras clave / coautores / h / macroárea
    _word_fichas_autores(d, ctx, m)
    # 9 Taxonomía
    d.h("10. Taxonomy" if not es else "10. Taxonomía", 1)
    for tid in ("19", "20"):
        t = next((x for x in ctx.tablas if x["id"] == tid), None)
        if t:
            _word_tabla(d, t["id"], t["nombre"], t["titulo_es"], t["titulo_en"], t["desc_es"], t["desc_en"], t["tab"], t["motivo"], False, m)
    d.salto()
    # 11 Todas las tablas (inventario completo T01-T70; las ya mostradas se omiten aquí)
    d.h("11. All tables" if not es else "11. Todas las tablas", 1)
    mostradas = {"50", "51", "52", "19", "20", "59"} | ({""} if hay_rank else set())
    for t in ctx.tablas:
        if t["id"] in mostradas:
            continue
        _word_tabla(d, t["id"], t["nombre"], t["titulo_es"], t["titulo_en"], t["desc_es"], t["desc_en"], t["tab"], t["motivo"], False, m)
    d.salto()
    # 11 Gráficas
    d.h("12. Figures" if not es else "12. Gráficas", 1)
    for g in ctx.graficas:
        if g["path"] and Path(g["path"]).exists():
            d.imagen(g["path"], g["titulo_en"] if not es else g["titulo_es"])
        else:
            d.p(f"[{g['nombre']}: skipped — {g['motivo']}]" if not es else f"[{g['nombre']}: omitida — {g['motivo']}]", cursiva=True)
    d.salto()
    d.h("13. Reading results" if not es else "13. Lectura de resultados", 1)
    if es:
        d.p("Las tablas numeradas 01-70 están en la carpeta Tablas/ (CSV), consolidadas en Excel_Nichos.xlsx; "
            "las gráficas en Graficas/ y en la sección 12 de este informe. El desempate es determinista: "
            "los scores iguales se ordenan alfabéticamente (resultados reproducibles).")
    else:
        d.p("Tables numbered 01-70 live in the Tablas/ folder (CSV), consolidated in Excel_Nichos.xlsx; "
            "figures in Graficas/ and in section 12 of this report. Deterministic tie-breaking: equal scores "
            "order alphabetically (reproducible results).")
    d.salto()


def _compactar_razones_t47(tab, max_razones=3):
    """[V1-J] Vista COMPACTA de T47 para Word/PDF: la columna «razones» se recorta a las primeras
    max_razones razones (cada razón ya está completa en las viñetas de la sección 7 del Word / 4 del
    PDF y en el CSV T47_Veredicto_niche.csv; en la tabla extensa solo ocuparía páginas)."""
    try:
        tab_c = dict(tab)
        idx = len(tab["cab_es"]) - 1
        filas_c = []
        for fila in tab["filas"]:
            f2 = list(fila)
            rs = str(f2[idx]).split(" | ")
            if len(rs) > max_razones:
                f2[idx] = " | ".join(rs[:max_razones]) + \
                    f" … (+{len(rs) - max_razones}; lista completa en las viñetas y el CSV)"
            filas_c.append(f2)
        tab_c["filas"] = filas_c
        return tab_c
    except Exception:  # noqa: BLE001 — la vista compacta es puramente presentacional
        return tab


def _word_tabla(d, tid, nombre, titulo_es, titulo_en, desc_es, desc_en, tab, motivo, bilingue, m, anchos=None):
    """Una tabla dentro del Word con su lectura automática bilingüe."""
    if not tab or not tab.get("filas"):
        txt = f"T{tid} {titulo_es} — omitida: {motivo}" if modo_idioma() != "en" else f"T{tid} {titulo_en} — skipped: {motivo}"
        if bilingue:
            txt = f"T{tid} {titulo_es} — omitida: {motivo}\nT{tid} {titulo_en} — skipped: {motivo}"
        d.p(txt, cursiva=True)
        return
    titulo = (f"T{tid}. {titulo_es} / {titulo_en}" if bilingue else
              (f"T{tid}. {titulo_en}" if m == "en" else f"T{tid}. {titulo_es}"))
    d.h(titulo, 2)
    mt = None if bilingue else m          # [v1.5.1] cada parte del informe en SU idioma
    cab = _cab_idioma(tab, mt)
    filas = _filas_idioma(tab, mt)
    d.tabla(cab, filas, titulo="", tope=120, anchos=anchos)
    how = _fila_idioma_how(nombre, mt)
    if how:
        d.p(how, cursiva=True)


def _pdf_fuentes():
    """Registra DejaVu Sans (de matplotlib si está) para acentos correctos en PDF."""
    try:
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        candidatos = []
        if HAVE_MPL:
            base = Path(matplotlib.__file__).parent / "mpl-data" / "fonts" / "ttf"
            candidatos += [base / "DejaVuSans.ttf", base / "DejaVuSans-Bold.ttf", base / "DejaVuSans-Oblique.ttf"]
        base2 = Path("/usr/share/fonts/truetype/dejavu")
        candidatos += [base2 / "DejaVuSans.ttf", base2 / "DejaVuSans-Bold.ttf", base2 / "DejaVuSans-Oblique.ttf"]
        reg = {"normal": "Helvetica", "bold": "Helvetica-Bold", "italic": "Helvetica-Oblique"}
        rutas = {"normal": candidatos[0] if candidatos and candidatos[0].exists() else None,
                 "bold": candidatos[1] if len(candidatos) > 1 and candidatos[1].exists() else None,
                 "italic": candidatos[2] if len(candidatos) > 2 and candidatos[2].exists() else None}
        if rutas["normal"] and rutas["bold"] and rutas["italic"]:
            pdfmetrics.registerFont(TTFont("NichoSans", str(rutas["normal"])))
            pdfmetrics.registerFont(TTFont("NichoSans-Bold", str(rutas["bold"])))
            pdfmetrics.registerFont(TTFont("NichoSans-Italic", str(rutas["italic"])))
            return dict(normal="NichoSans", bold="NichoSans-Bold", italic="NichoSans-Italic")
        return reg
    except Exception:  # noqa: BLE001
        return dict(normal="Helvetica", bold="Helvetica-Bold", italic="Helvetica-Oblique")


def _x(texto):
    """[v1.2.0] Escape XML mínimo para los Paragraph de reportlab (la narrativa LLM puede tener «<», «&»)."""
    return (str(texto or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace("\n", " "))


def generar_pdf(ctx, ruta):
    """[V1-S/v1.6.4] Informe PDF COMPLETO en DOS PARTES: PARTE I en ESPAÑOL y después PARTE II en
    español (mismo contenido), con portada, «Cómo leer este informe», fichas por autor (palabras
    clave SEPARADAS de coautores), ranking por macroáreas por índice h, TODAS las tablas y gráficas."""
    if not HAVE_RL:
        raise RuntimeError("reportlab no está instalado")
    fuentes = _pdf_fuentes()
    m = modo_idioma()
    bilingue = (m == "bilingue")
    st_h1 = ParagraphStyle("h1", fontName=fuentes["bold"], fontSize=15, spaceAfter=8, spaceBefore=6)
    st_h2 = ParagraphStyle("h2", fontName=fuentes["bold"], fontSize=11.5, spaceAfter=5, spaceBefore=8)
    st_p = ParagraphStyle("p", fontName=fuentes["normal"], fontSize=9.2, leading=12.5, alignment=TA_LEFT, spaceAfter=5)
    st_it = ParagraphStyle("it", parent=st_p, fontName=fuentes["italic"], textColor="#555555", fontSize=8.4)
    st_cap = ParagraphStyle("cap", parent=st_p, fontName=fuentes["italic"], fontSize=8.2, alignment=TA_CENTER)
    st_celda = ParagraphStyle("cell", fontName=fuentes["normal"], fontSize=7.0, leading=8.6)
    st_celda_b = ParagraphStyle("cellb", parent=st_celda, fontName=fuentes["bold"])
    doc = SimpleDocTemplate(str(ruta), pagesize=_A4, leftMargin=1.7 * _cm, rightMargin=1.7 * _cm,
                            topMargin=1.7 * _cm, bottomMargin=1.8 * _cm,
                            title="Informe de nichos de conocimiento", author=f"{NOMBRE_APP} v{VERSION}")
    H = []
    H.append(Paragraph("Detector de nichos de conocimiento", ParagraphStyle("t", fontName=fuentes["bold"], fontSize=17, alignment=TA_CENTER, spaceAfter=4)))
    if bilingue:
        H.append(Paragraph("Knowledge niche detector", ParagraphStyle("t2", fontName=fuentes["bold"], fontSize=14, alignment=TA_CENTER, spaceAfter=4)))
    H.append(Paragraph(f"nicho_pipeline v{VERSION} · {ctx.cfg.t_inicio:%d/%m/%Y %H:%M} · modo «{ctx.modo}»", st_cap))
    if bilingue:
        H.append(Paragraph("PARTE I — INFORME COMPLETO EN ESPAÑOL · PART II — COMPLETE REPORT IN ENGLISH", st_cap))
    H.append(Spacer(1, 10))
    hay_rank = bool(getattr(ctx, "investigadores", None))
    idiomas = ["es", "en"] if bilingue else (["en"] if m == "en" else ["es"])  # [v1.6.4] español primero
    for idi in idiomas:
        if bilingue:
            H.append(PageBreak())
            H.append(Paragraph("PART II — COMPLETE REPORT IN ENGLISH" if idi == "en"
                               else "PARTE I — INFORME COMPLETO EN ESPAÑOL", st_h1))
            H.append(Paragraph("The complete report follows in this language only; sections and tables are the "
                               "same in both parts." if idi == "en" else
                               "El informe completo sigue a continuación solo en este idioma; las secciones y las "
                               "tablas son las mismas en ambas partes.", st_it))
        _pdf_parte(ctx, H, idi, fuentes, dict(h1=st_h1, h2=st_h2, p=st_p, it=st_it, cap=st_cap,
                                              cell=st_celda, cellb=st_celda_b), hay_rank)
    doc.build(H)
    return ruta


def _pdf_tabla(ctx, H, t, m, st, compactar_razones=False, tope=110):
    """[v1.5.0] Tabla del PDF en UN SOLO idioma con su «cómo leerla»."""
    if not t["tab"] or not t["tab"].get("filas"):
        txt = (f"T{t['id']} {t['titulo_en']} — skipped: {t['motivo']}" if m == "en"
               else f"T{t['id']} {t['titulo_es']} — omitida: {t['motivo']}")
        H.append(Paragraph(_x(txt), st["it"]))
        return
    tab_pdf = _compactar_razones_t47(t["tab"]) if (compactar_razones and t["id"] == "47") else t["tab"]
    titulo = (f"T{t['id']}. {t['titulo_en']}" if m == "en" else f"T{t['id']}. {t['titulo_es']}")
    H.append(Paragraph(_x(titulo), st["h2"]))
    cab = _cab_idioma(tab_pdf, m)
    filas = _filas_idioma(tab_pdf, m)
    anchos = [w for w in _anchos_pdf(len(cab))]
    if t["id"] == "47":
        w_raz = 16.6 * 0.30 * _cm
        anchos = [(16.6 * _cm - w_raz) / max(1, len(cab) - 1)] * (len(cab) - 1) + [w_raz]
    # [Parche ejecutables v1.6.5] Tablas muy anchas (T69: 18 columnas):
    # con la fuente normal cada celda envuelve a una altura mayor que
    # la página y reportlab aborta con LayoutError (selftest 86/87 con
    # reportlab instalado). Fuente menor y texto acotado solo en
    # tablas de más de 10 columnas; el CSV/Excel conserva todo.
    # [v1.6.5 executables patch] Very wide tables (T69: 18 columns)
    # wrap taller than the page at normal font size and reportlab
    # aborts with LayoutError; smaller font and capped text only for
    # tables over 10 columns; CSV/Excel keep everything.
    if len(cab) > 10:
        from reportlab.lib.styles import ParagraphStyle as _PS
        _celda = _PS("cell_ancha", parent=st["cell"], fontSize=5.4,
                     leading=6.6)
        _celda_b = _PS("cellb_ancha", parent=st["cellb"], fontSize=5.4,
                       leading=6.6)
        _tope_txt = 140
    else:
        _celda, _celda_b, _tope_txt = st["cell"], st["cellb"], 300
    data = [[Paragraph(str(c)[:80], _celda_b) for c in cab]]
    for fila in filas[:tope]:
        data.append([Paragraph(str(v)[:_tope_txt], _celda)
                     for v in fila])
    tt = Table(data, colWidths=anchos, repeatRows=1)
    tt.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), "#dbe9f4"),
        ("GRID", (0, 0), (-1, -1), 0.4, "#99aabb"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), ["white", "#f4f8fb"]),
    ]))
    H.append(tt)
    # lectura automática en el idioma de la parte
    info = TITULOS_TAB.get(t["nombre"])
    if info:
        d_es, d_en = info[2], info[3]
        H.append(Paragraph(_x(f"How to read it? {d_en}" if m == "en" else f"¿Cómo leerla? {d_es}"), st["it"]))
    H.append(Spacer(1, 10))


def _pdf_parte(ctx, H, m, fuentes, st, hay_rank):
    """[v1.5.0] UNA PARTE del informe PDF en UN SOLO idioma (m = en|es): secciones numeradas,
    fichas por autor, todas las tablas y gráficas. Llamada dos veces en modo bilingüe."""
    es = m != "en"
    nicho1 = ctx.grupos_nicho.get(0, [("", [], 0.0)])
    # 1 Resumen
    H.append(Paragraph("1. Summary" if not es else "1. Resumen", st["h1"]))
    linea = (f"Profiles analysed: {len(ctx.perfiles)} · Entities: {len(ctx.entidades)} · "
             f"Unique terms: {len(ctx.vocab_global)} · TF-IDF route: {ctx.via_tfidf}") if not es else (
            f"Perfiles analizados: {len(ctx.perfiles)} · Entidades: {len(ctx.entidades)} · "
            f"Términos únicos: {len(ctx.vocab_global)} · Vía TF-IDF: {ctx.via_tfidf}")
    if nicho1 and nicho1[0][0]:
        linea += (f" · Main niche of «{ctx.entidades[0]['nombre']}»: «{nicho1[0][0]}»" if not es else
                  f" · Nicho principal de «{ctx.entidades[0]['nombre']}»: «{nicho1[0][0]}»")
    if hay_rank:
        top1 = (getattr(ctx, "ranking_areas", None) or ([], []))[0]
        linea += (f" · University list: {len(ctx.investigadores)} researchers; top-1 by h-index in "
                  f"{len(top1)} macro-areas" if not es else
                  f" · Lista de la universidad: {len(ctx.investigadores)} investigadores; top 1 por índice h "
                  f"en {len(top1)} macroáreas")
    H.append(Paragraph(_x(linea), st["p"]))
    # 2 Cómo leer este informe (lenguaje llano + mapa de tablas)
    H.append(Paragraph("2. How to read this report" if not es else "2. Cómo leer este informe", st["h1"]))
    for par in _como_leer_parrafos(ctx, m):
        H.append(Paragraph(_x(par), st["p"]))
    H.append(PageBreak())
    # 3 Foto e índices por persona [v1.6.4]
    _pdf_foto_indices(ctx, H, m, st)
    # 4 Método (llano) + perfiles
    H.append(Paragraph("4. Method" if not es else "4. Método", st["h1"]))
    H.append(Paragraph(RESUMEN_METODO_LLANO_EN if not es else RESUMEN_METODO_LLANO_ES, st["p"]))
    H.append(Paragraph("4.1 Processed profiles" if not es else "4.1 Perfiles procesados", st["h2"]))
    tab_perfil = _tab(["ID", "Perfil", "Fuente", "Caracteres", "Estado"],
                      ["ID", "Profile", "Source", "Characters", "Status"],
                      [[p.uid, p.etiqueta[:40], _ETIQUETA_FUENTE.get(p.fuente, p.fuente), len(p.texto), p.estado]
                       for p in ctx.perfiles])
    _pdf_tabla(ctx, H, dict(id="", nombre="_perfiles", titulo_es="Perfiles procesados",
                            titulo_en="Processed profiles", tab=tab_perfil, motivo=""), m, st)
    H.append(PageBreak())
    # 5 Fuentes de información [v1.6.4] (tras el método)
    _pdf_fuentes_informacion(ctx, H, m, st)
    # 6 Universidad: lista completa y verificación
    if hay_rank:
        H.append(Paragraph("6. The university: complete researcher list" if not es
                           else "6. La universidad: lista completa de investigadores", st["h1"]))
        n_inv = len(ctx.investigadores)
        n_ok = sum(1 for i in ctx.investigadores if i.get("estado") == "ok")
        n_sv = sum(1 for i in ctx.investigadores if i.get("estado") == "sin verificar")
        txt = (f"EVERY page of the institutional author search was traversed and each researcher's Google "
               f"Scholar, ResearchGate and ORCID profiles were unified into ONE profile per person: {n_inv} "
               f"researchers on the complete list (T50), {n_ok} with a unified full profile, {n_sv} ONLY LISTED "
               f"because their records do not declare the university (verification column in T50). Route: "
               f"{ctx.unif_via or '—'}. Nobody outside the university enters the deep analysis."
               if not es else
               f"Se recorrieron TODAS LAS PÁGINAS de la búsqueda de autores de la universidad y se UNIFICARON "
               f"los perfiles de Google Académico, ResearchGate y ORCID de cada investigador en UN SOLO perfil "
               f"por persona: {n_inv} investigadores en la lista completa (T50), {n_ok} con perfil unificado "
               f"completo, {n_sv} SOLO LISTADOS porque sus registros no declaran la universidad (columna "
               f"«Verificación» en T50). Vía: {ctx.unif_via or '—'}. Nadie ajeno a la universidad entra en el "
               f"análisis profundo.")
        H.append(Paragraph(_x(txt), st["p"]))
        t50 = next((x for x in ctx.tablas if x["id"] == "50"), None)
        if t50:
            _pdf_tabla(ctx, H, t50, m, st)
        H.append(PageBreak())
        # 5 Ranking por macroáreas por índice h
        H.append(Paragraph("6.1 University-area ranking by h-index" if not es
                           else "6.1 Ranking por macroáreas universitarias (índice h)", st["h1"]))
        anio = int(ctx.cfg.t_inicio.year)
        txt = (f"Each researcher was assigned to ONE broad area (macro-area, T53) and each area's ranking is "
               f"ordered by H-INDEX (h = h works cited at least h times each; taken from the Google Scholar "
               f"profile or computed from per-work citations; «n/d» when no source provides it). Top 1 per "
               f"macro-area for the works of {anio} (current year) and for the historical record (T51); full "
               f"ranking in T52 and figure G24."
               if not es else
               f"Cada investigador quedó asignado a UNA gran área (macroárea, T53) y el ranking de cada área "
               f"se ordena POR ÍNDICE h (h = tiene h obras citadas al menos h veces cada una; se toma del perfil "
               f"de Google Académico o se calcula con las citas por obra; «n/d» si ninguna fuente lo aporta). "
               f"El top 1 de cada macroárea se calcula para las obras de {anio} (año en curso) y para el "
               f"histórico (T51); el ranking completo está en T52 y la gráfica G24.")
        H.append(Paragraph(_x(txt), st["p"]))
        for tid in ("51", "52"):
            t = next((x for x in ctx.tablas if x["id"] == tid), None)
            if t:
                _pdf_tabla(ctx, H, t, m, st)
        H.append(PageBreak())
    # 6 Evaluación del nicho (veredictos llanos)
    H.append(Paragraph("7. Niche assessment" if not es else "7. Evaluación de existencia de nicho", st["h1"]))
    if ctx.veredictos:
        txt = ("The verdict answers, in plain words, whether the entity really has a research niche of its own. "
               "Three things are checked: does the topic repeat across years (continuity), does it distinguish "
               "this author from the others (distinction) and do the topic works receive citations (impact)? "
               "A missing datum NEVER counts as evidence: every gap is declared in the reasons (T47)."
               if not es else
               "El veredicto responde, en lenguaje llano, si la entidad tiene de verdad una línea de trabajo "
               "propia. Se comprueban tres cosas: si el tema se repite a lo largo de los años (continuidad), si "
               "distingue a este autor de los demás (distinción) y si las obras del tema reciben citas (impacto). "
               "Un dato ausente NUNCA cuenta como evidencia: cada hueco se declara en las razones (T47).")
        H.append(Paragraph(_x(txt), st["p"]))
        modo = ctx.modo
        if modo == "unico":
            claves = ("unico",)
        elif modo == "varios":
            claves = ("varios",)
        elif modo == "instituciones":
            claves = ("instituciones",)
        else:
            claves = tuple(dict.fromkeys(
                regimen_efectivo(modo, ctx.entidades[eid], _comparar_autores_ctx(ctx)) for eid in sorted(ctx.veredictos)
                if eid < len(ctx.entidades)))
        for clave in claves:
            eids = [eid for eid in sorted(ctx.veredictos)
                    if regimen_efectivo(modo, ctx.entidades[eid] if eid < len(ctx.entidades) else {}, _comparar_autores_ctx(ctx)) == clave]
            if not eids:
                continue
            t_en, t_es = _regimen_titulo(clave)
            H.append(Paragraph(f"{t_en if not es else t_es}", st["h2"]))
            for eid in eids:
                v = ctx.veredictos.get(eid) or {}
                nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
                ver = str(v.get("veredicto") or "sin_evidencia")
                nom_ver = _VEREDICTO_EN.get(ver, ver) if not es else ver
                H.append(Paragraph(f"<b>{_x(nom)}</b>: {nom_ver}.", st["p"]))
                H.append(Paragraph(_x(_veredicto_plano(ver, m)), st["p"]))
                for r in (v.get("razones") or []):
                    H.append(Paragraph(f"- {_x(razon_en(r) if not es else r)}", st["p"]))
                llm_v = ctx.llm_veredicto.get(eid)
                if llm_v:
                    txt_llm = str(llm_v.get("parrafo_en") if not es else llm_v.get("parrafo_es") or "").strip()
                    if txt_llm:
                        H.append(Paragraph(_x(txt_llm), st["p"]))
                    H.append(Paragraph("Requires human verification." if not es else
                                       "Requiere verificación humana.", st["it"]))
    else:
        H.append(Paragraph("No entity could be assessed in this run: the verdict (T47) is skipped."
                           if not es else
                           "Ninguna entidad pudo evaluarse en esta corrida: el veredicto (T47) se omite.", st["it"]))
    t47 = next((x for x in ctx.tablas if x["id"] == "47"), None)
    if t47:
        _pdf_tabla(ctx, H, t47, m, st, compactar_razones=True)
    H.append(PageBreak())
    # 7 Cronología por autor (ficha de disponibilidad + T43/T44)
    _pdf_areas_comunes(ctx, H, m, st)
    _pdf_recomendaciones(ctx, H, m, st)
    H.append(Paragraph("8. Chronological analysis" if not es else "8. Análisis cronológico", st["h1"]))
    tiene_obras = bool(ctx.crono) and any((ctx.crono.get(eid) or {}).get("obras") for eid in ctx.crono)
    if tiene_obras:
        txt = ("The works WITH YEAR let us see when each topic starts, when it peaks and whether it keeps "
               "going: T43 lists the works by year and T44 groups them into phases. Works without a year "
               "(very common in ORCID when the record itself does not declare the date) cannot be dated: "
               "nothing is invented, and the card below explains what was available."
               if not es else
               "Las obras CON AÑO permiten ver cuándo empieza cada tema, cuándo alcanza su punto más alto y si "
               "se mantiene: T43 lista las obras por año y T44 las agrupa en fases. Las obras sin año (muy "
               "comunes en ORCID cuando el propio registro no declara la fecha) no se pueden fechar: no se "
               "inventa nada y la ficha de abajo explica qué datos había.")
        H.append(Paragraph(_x(txt), st["p"]))
        k_aut = 0
        for eid in sorted(ctx.crono):
            info = ctx.crono.get(eid) or {}
            nom = ctx.entidades[eid]["nombre"] if eid < len(ctx.entidades) else f"E{eid}"
            k_aut += 1
            H.append(Paragraph(f"9.{k_aut} {_x(nom)}", st["h2"]))
            disp = _disp_entidad(ctx, eid)
            linea_disp = (f"Retrieved works: {disp['obras']} ({disp['fechadas']} with year, {disp['sin_anio']} "
                          f"without)." if not es else
                          f"Obras recuperadas: {disp['obras']} ({disp['fechadas']} con año, {disp['sin_anio']} sin año).")
            H.append(Paragraph(_x(linea_disp), st["p"]))
            if not disp["fechadas"]:
                H.append(Paragraph("No chronology for this author: the sources do not store the year of their "
                                   "works (ORCID only has it when the record itself declares it). No dates are "
                                   "invented." if not es else
                                   "No hay cronología para este autor: las fuentes no guardan el año de sus obras "
                                   "(ORCID solo lo tiene si el propio registro lo declara). No se inventan fechas.",
                                   st["it"]))
            else:
                linea_anios = _crono_anios_linea(ctx, eid)
                if linea_anios:
                    H.append(Paragraph(_x(f"Production by year (works): {linea_anios}." if not es else
                                          f"Producción por año (obras): {linea_anios}."), st["p"]))
            # [v1.6.4] cronología temática detallada y REDACTADA (determinista, sin exigir LLM)
            for par in narrativa_cronologia(nom, _obras_detalle_entidad(ctx, eid), m):
                H.append(Paragraph(_x(par), st["p"]))
            llm = ctx.llm_crono.get(eid)
            if info.get("obras") and llm:
                for f in (llm.get("fases") or [])[:4]:
                    if not isinstance(f, dict):
                        continue
                    periodo = str(f.get("periodo") or f"{f.get('inicio', '')}–{f.get('fin', '')}")
                    nom_f = str(f.get("nombre_en") or f.get("nombre_es") or "") if not es else str(f.get("nombre_es") or f.get("nombre_en") or "")
                    cuerpo = str(f.get("descripcion_en") or "") if not es else str(f.get("descripcion_es") or "")
                    H.append(Paragraph(f"<b>{_x(nom_f)} ({_x(periodo)})</b>: {_x(cuerpo)}", st["p"]))
                txt_evo = str(llm.get("evolucion_en") or "").strip() if not es else str(llm.get("evolucion_es") or "").strip()
                if txt_evo:
                    H.append(Paragraph(_x(txt_evo), st["p"]))
    else:
        H.append(Paragraph("The sources provided no dated works: the statistical chronology is skipped "
                           "(T43/T44/G21/G22)." if not es else
                           "Las fuentes no aportaron obras con año: la cronología estadística se omite "
                           "(T43/T44/G21/G22).", st["it"]))
    if ctx.llm_info:
        H.append(Paragraph(f"Synthesis generated by the LLM engine «{(ctx.llm_info or {}).get('modelo') or (ctx.llm_info or {}).get('backend') or '?'}»; "
                           f"verify before use." if not es else
                           f"Síntesis generada por el motor LLM «{(ctx.llm_info or {}).get('modelo') or (ctx.llm_info or {}).get('backend') or '?'}»; "
                           f"verificar antes de usarla.", st["it"]))
    for tid in ("58", "43", "44"):
        t = next((x for x in ctx.tablas if x["id"] == tid), None)
        if t:
            _pdf_tabla(ctx, H, t, m, st)
    H.append(PageBreak())
    # 9 Fichas por autor (palabras clave / coautores / h / macroárea / veredicto)
    H.append(Paragraph("9. Author cards: keywords, co-authors and chronology" if not es else
                       "9. Fichas por autor: palabras clave, coautores y cronología", st["h1"]))
    txt = ("Each card gathers ALL the author's data: which sources were unified, how many works were retrieved "
           "and how many have a year (why there is or is not a chronology), their h-index and source, their "
           "KEYWORDS (topics, never names) and their CO-AUTHORS (people's names, never topics)."
           if not es else
           "Cada ficha reúne TODOS los datos del autor: qué fuentes se unificaron, cuántas obras se recuperaron "
           "y cuántas tienen año (por qué hay o no cronología), su índice h y su fuente, sus PALABRAS CLAVE "
           "(temas, nunca nombres) y sus COAUTORES (nombres de personas, nunca temas).")
    H.append(Paragraph(_x(txt), st["p"]))
    k_aut = 0
    for eid in sorted(ctx.por_entidad):
        ent = ctx.entidades[eid] if eid < len(ctx.entidades) else {}
        if str(ent.get("tipo", "autor")) != "autor":
            continue
        k_aut += 1
        nom = ent.get("nombre") or f"E{eid}"
        H.append(Paragraph(f"9.{k_aut} {_x(nom)}", st["h2"]))
        for txt_f, _tt in _ficha_autor_texto(ctx, eid, m):
            H.append(Paragraph(_x(txt_f), st["p"]))
    H.append(PageBreak())
    # 9 Taxonomía + 10 Todas las tablas (inventario completo; las ya mostradas se omiten)
    H.append(Paragraph("10. Taxonomy" if not es else "10. Taxonomía", st["h1"]))
    mostradas = {"50", "51", "52", "47", "43", "44", "58", "59"}
    for tid in ("19", "20"):
        t = next((x for x in ctx.tablas if x["id"] == tid), None)
        if t:
            _pdf_tabla(ctx, H, t, m, st)
    H.append(PageBreak())
    H.append(Paragraph("11. All tables" if not es else "11. Todas las tablas", st["h1"]))
    for t in ctx.tablas:
        if t["id"] in mostradas:
            continue
        _pdf_tabla(ctx, H, t, m, st)
    H.append(PageBreak())
    # 11 Gráficas
    H.append(Paragraph("12. Figures" if not es else "12. Gráficas", st["h1"]))
    for g in ctx.graficas:
        if g["path"] and Path(g["path"]).exists():
            H.append(RLImage(g["path"], width=16.2 * _cm, height=12.0 * _cm))
            H.append(Paragraph(_x(g["titulo_en"] if not es else g["titulo_es"]), st["cap"]))
        else:
            H.append(Paragraph(f"[{g['nombre']}: skipped — {g['motivo']}]" if not es else
                               f"[{g['nombre']}: omitida — {g['motivo']}]", st["it"]))
        H.append(Spacer(1, 8))
    H.append(Spacer(1, 6))
    H.append(Paragraph("Tables numbered 01-70 live in the Tablas/ folder (CSV), consolidated in "
                       "Excel_Nichos.xlsx; figures in Graficas/." if not es else
                       "Las tablas numeradas 01-70 están en la carpeta Tablas/ (CSV), consolidadas en "
                       "Excel_Nichos.xlsx; las gráficas en Graficas/.", st["it"]))


def _anchos_pdf(ncol, total=16.6):
    """Anchuras equilibradas para las tablas del PDF (cm)."""
    if ncol <= 1:
        return [total]
    ancho_total = total * _cm
    if ncol <= 4:
        pesos = [1.6] + [1.0] * (ncol - 1)
    else:
        pesos = [1.3] + [1.0] * (ncol - 1)
    s = sum(pesos)
    return [ancho_total * p / s for p in pesos]


def generar_excel(ctx, ruta):
    """[V1-S] Libro Excel consolidado: portada + una hoja por tabla (nombres ≤31 caracteres)."""
    if not HAVE_XLSX:
        raise RuntimeError("openpyxl no está instalado")
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    wb = Workbook()
    ws = wb.active
    ws.title = "Portada"
    ws["A1"] = f"Detector de nichos de conocimiento · nicho_pipeline v{VERSION}"
    ws["A1"].font = Font(bold=True, size=14)
    ws["A2"] = f"{ctx.cfg.t_inicio:%d/%m/%Y %H:%M} · modo: {ctx.modo} · perfiles: {len(ctx.perfiles)} · entidades: {len(ctx.entidades)}"
    ws["A3"] = "Hoja por tabla numerada T01-T70 · Sheet per numbered table T01-T70"
    ws.column_dimensions["A"].width = 95
    for t in ctx.tablas:
        nombre_hoja = _nombre_hoja(t)
        hoja = wb.create_sheet(nombre_hoja)
        if not t["tab"] or not t["tab"].get("filas"):
            hoja["A1"] = f"T{t['id']} {t['titulo_es']} — omitida: {t['motivo']}"
            hoja["A1"].font = Font(italic=True)
            continue
        cab = _cab_idioma(t["tab"])
        filas = _filas_idioma(t["tab"])
        hoja.append([f"T{t['id']}. {t['titulo_es']} / {t['titulo_en']}"])
        hoja.append(cab)
        for fila in filas:
            hoja.append([_valor_excel(v) for v in fila])
        fill = PatternFill("solid", fgColor="DBE9F4")
        for c in hoja[2]:
            c.font = Font(bold=True)
            c.fill = fill
            c.alignment = Alignment(wrap_text=True, vertical="top")
        hoja.freeze_panes = "A3"
        for i, col in enumerate(hoja.columns, 1):
            letra = hoja.cell(row=2, column=i).column_letter
            maximo = max((len(str(c.value)) for c in col if c.value is not None), default=8)
            hoja.column_dimensions[letra].width = min(42, max(9, maximo + 2))
    wb.save(str(ruta))
    return ruta


def _nombre_hoja(t):
    base = f"T{t['id']}_{t['nombre']}"
    return base[:31]


def _valor_excel(v):
    if isinstance(v, (int, float)):
        return v
    s = str(v)
    if s[:1] in ("=", "+", "-", "@", "\t", "\r"):
        s = "'" + s
    return s[:900]


def escribir_csvs(ctx, carpeta_tablas):
    """[V1-S] Un CSV por tabla (utf-8-sig para Excel)."""
    carpeta_tablas.mkdir(parents=True, exist_ok=True)
    escritos = []
    import csv as _csv
    for t in ctx.tablas:
        ruta = carpeta_tablas / f"T{t['id']}_{t['nombre']}.csv"
        try:
            with ruta.open("w", newline="", encoding="utf-8-sig") as f:
                w = _csv.writer(f, delimiter=";")
                if t["tab"] and t["tab"].get("filas"):
                    w.writerow(_cab_idioma(t["tab"]))
                    w.writerows([_valor_excel(v) if isinstance(v, str) else v for v in fila]
                                for fila in _filas_idioma(t["tab"]))
                else:
                    w.writerow([f"T{t['id']} {t['titulo_es']} — omitida: {t['motivo']}"])
            escritos.append(ruta)
        except Exception as e:  # noqa: BLE001
            ctx.errores.append(("CSV", t["nombre"], f"{type(e).__name__}: {e}", "error"))
    return escritos


def generar_leeme(ctx, ruta):
    """[V1-S] LEEME.txt bilingüe con el contenido de la carpeta y la lectura de resultados."""
    ent_1 = ctx.grupos_nicho.get(0, [("", [], 0.0)])
    txt = f"""Detector de nichos de conocimiento · nicho_pipeline v{VERSION}
Knowledge niche detector · nicho_pipeline v{VERSION}
{'=' * 78}

CARPETA / FOLDER
  {ctx.carpeta}

FECHA / DATE
  {ctx.cfg.t_inicio:%Y-%m-%d %H:%M:%S}  (modo «{ctx.modo}» / mode)

CONTENIDO / CONTENTS
  Informe_Nichos.docx    Informe Word: PARTE I en español + PARTE II en inglés, foto/índices al inicio, fuentes de información tras el método, TODAS las tablas y gráficas / Word report: PART I in Spanish + PART II in English, photo/indices first, information sources after the method, ALL tables and figures
  Informe_Nichos.pdf     El mismo informe en PDF / The same report as PDF
  Excel_Nichos.xlsx      Libro consolidado T01-T70 / Consolidated workbook T01-T70
  Tablas/                Un CSV por tabla (utf-8-sig, separador «;») / One CSV per table
  Graficas/              Gráficas PNG / PNG figures
  ejecucion.log          Registro completo de la corrida / Full run log
  Manifiesto.json        Parámetros y huella del corpus / Parameters and corpus fingerprint

RESUMEN / SUMMARY
  Perfiles / Profiles: {len(ctx.perfiles)}   Entidades / Entities: {len(ctx.entidades)}
  {_declaracion_opciones(ctx)[0]}
  {_declaracion_opciones(ctx)[1]}
"""
    nicho1 = ctx.grupos_nicho.get(0, [("", [], 0.0)])
    if nicho1 and nicho1[0][0]:
        txt += (f"  Nicho principal de «{ctx.entidades[0]['nombre']}» / Main niche of «{ctx.entidades[0]['nombre']}»: "
                f"«{nicho1[0][0]}» (score {_fmt_num(nicho1[0][2], 3)})\n")
    txt += f"""
MÉTODO / METHOD
  {RESUMEN_METODO_ES}

  {RESUMEN_METODO_EN}

CÓMO LEER LOS RESULTADOS / HOW TO READ THE RESULTS
  El nicho principal (tabla T11) es el término con MAYOR SCORE: combina peso TF-IDF, CONSISTENCIA
  (aparece en varios perfiles de la entidad), ESPECIFICIDAD frente a otras entidades e informatividad
  del n-grama. Los nichos secundarios (T12) agrupan términos afines. La consistencia (T13) muestra en
  cuántos perfiles aparece cada término: es la evidencia central del nicho. En modo instituciones, T32
  marca la masa crítica: temas donde convergen varios autores. Desempate determinista: scores iguales
  se ordenan alfabéticamente (resultados reproducibles).
  The main niche (table T11) is the HIGHEST-SCORE term: it combines TF-IDF weight, CONSISTENCY (appears
  in several entity profiles), SPECIFICITY against other entities and n-gram informativeness. Secondary
  niches (T12) group related terms. Consistency (T13) shows how many profiles contain each term: the
  core niche evidence. In institutions mode, T32 marks the critical mass: topics where several authors
  converge. Deterministic tie-breaking: equal scores order alphabetically (reproducible results).

CRONOLOGÍA [v1.2.0]
  T43/T44 y G21/G22 fechan los conceptos del nicho con las obras recuperadas (emergencia, pico,
  tendencia y fases por terciles con divergencia 1 − Jaccard). Las definiciones de los conceptos
  (T45) y los aportes por obra (T46) se generan SOLO si se configuró un motor LLM (pestaña
  Parámetros → «Motor LLM» o CLI --llm … --api-key): su contenido es interpretativo y debe
  verificarse. Sin motor, la corrida sigue siendo completa en la parte estadística.
  T43/T44 and G21/G22 date the niche concepts from the retrieved works (emergence, peak, trend and
  tertile phases with 1 − Jaccard divergence). Concept definitions (T45) and per-work contributions
  (T46) are generated ONLY if an LLM engine was configured (Parameters tab → «Motor LLM» or CLI
  --llm … --api-key): their content is interpretive and must be verified. Without an engine the run
  remains complete on the statistical side.

VEREDICTO DEL NICHO [v1.3.0]
  T47 responde «¿posee realmente un nicho académico?» en los CUATRO regímenes con tres condiciones:
  continuidad (cuadrante «nicho» de Callon + persistencia >= 0,6 + Mann-Kendall no declinante;
  en instituciones además masa crítica), distinción (SI > 1 en >= 2 términos core frente a la línea
  base del régimen + divergencia significativa de Jensen-Shannon) e impacto (citas del nicho >
  fuera). Escala: fuerte / moderado / emergente / débil / sin_evidencia; un dato ausente NUNCA
  cuenta como evidencia y se declara en las razones. T48 marca los nichos institucionales por masa
  crítica (>= 3 autores y >= 20 % de la plantilla), T49 la consistencia entre perfiles del mismo
  autor (>= 60 %) y G23 el mapa de Callon (densidad vs centralidad por clúster). Con motor LLM, la
  sección «Evaluación de existencia de nicho» incluye un párrafo interpretativo marcado para
  verificación humana.
  T47 answers «does the entity really have an academic niche?» across the FOUR regimes with three
  conditions: continuity (Callon «niche» quadrant + persistence >= 0.6 + Mann-Kendall not declining;
  institutions also need critical mass), distinction (SI > 1 in >= 2 core terms against the regime
  baseline + significant Jensen-Shannon divergence) and impact (in-niche citations > outside).
  Scale: strong / moderate / emerging / weak / no evidence; missing data NEVER counts as evidence
  and is declared in the reasons. T48 marks institutional niches by critical mass (>= 3 authors and
  >= 20 % of the staff), T49 the consistency across the same author's profiles (>= 60 %) and G23 the
  Callon map (density vs centrality per cluster). With an LLM engine, the «Niche assessment» section
  includes an interpretive paragraph marked for human verification.

UNIVERSIDADES: UNIFICACIÓN Y RANKING POR ÁREAS [v1.4.0]
  Con una URL de búsqueda institucional (universidad) el script RECORRE TODAS LAS PÁGINAS de autores
  (enlace «Siguiente» de Google Académico; si Google bloquea, la lista completa se reconstruye con
  OpenAlex y ORCID por afiliación), UNIFICA los perfiles de Google Académico, ResearchGate y ORCID
  de cada investigador en un solo perfil por persona (T50: lista completa) y calcula el TOP 1 de
  cada área UNESCO con las obras del AÑO EN CURSO y del HISTÓRICO (T51/T52, gráfica G24). El criterio
  histórico es citas totales si el área tiene, si no obras fechadas; desempate determinista.
  --tope-investigadores (40 por defecto; 0 = todos) limita SOLO los perfiles profundos, la LISTA es
  siempre completa; --tope-paginas-scholar (50) limita las páginas; --sin-unificar desactiva todo
  el flujo y recupera el comportamiento v1.3.1.
  With an institutional search URL (university) the script traverses EVERY author page (Google
  Scholar «Next» links; if Google blocks, the complete list is rebuilt via OpenAlex and ORCID by
  affiliation), UNIFIES each researcher's Google Scholar, ResearchGate and ORCID profiles into one
  profile per person (T50: complete list) and computes the TOP 1 of every UNESCO area for the
  CURRENT-YEAR works and the historical record (T51/T52, figure G24). Historical criterion: total
  citations when the area has any, otherwise dated works; deterministic tie-breaking.
  --tope-investigadores (default 40; 0 = all) limits ONLY the deep profiles, the LIST is always
  complete; --tope-paginas-scholar (50) caps pages; --sin-unificar disables the flow and restores
  the v1.3.1 behavior.
"""
    ruta.write_text(txt, encoding="utf-8")
    return ruta


def generar_manifiesto(ctx, ruta):
    """[V1-S] Manifiesto JSON con parámetros y huella del corpus."""
    d = dict(script=f"{NOMBRE_APP} v{VERSION}", fecha=f"{ctx.cfg.t_inicio:%Y-%m-%dT%H:%M:%S}",
             modo=ctx.modo, idioma=modo_idioma(), perfiles=len(ctx.perfiles), entidades=len(ctx.entidades),
             opciones_entre_profesores={c: bool(_opcion_ctx(ctx, c) and _n_autores_ctx(ctx) >= 2)
                                        for c in _OPCIONES_ENTRE_PROFESORES},
             opciones_entre_profesores_origen=dict(getattr(ctx, "opciones_origen", {}) or {}),
             opciones_entre_profesores_declaracion=_declaracion_opciones(ctx)[0],
             hash_corpus=_hash_texto("‖".join(p.texto for p in ctx.perfiles), 16),
             fuentes=sorted({p.fuente for p in ctx.perfiles}),
             bibliografia=[Path(str(r)).name for r in (getattr(ctx.cfg, "bibliografia", None) or [])],
             nombres=list(getattr(ctx.cfg, "nombres", None) or []),
             buscar_autores=bool(getattr(ctx.cfg, "buscar_autores", True)),
             busqueda_por_nombre={p.etiqueta: getattr(p, "busqueda", {}) for p in ctx.perfiles
                                  if getattr(p, "busqueda", None)},
             fuentes_info={p.etiqueta: [{k: v for k, v in i.items() if k != "perfil_scholar"}
                                        for i in (getattr(p, "fuentes_info", None) or [])]
                           for p in ctx.perfiles if getattr(p, "fuentes_info", None)},
             scholar_html=[Path(str(r)).name for r in (getattr(ctx.cfg, "scholar_html", None) or [])],
             taxonomia_3_niveles=dict(taxonomia3_resumen(),
                                      fichero=str(getattr(ctx.cfg, "taxonomia", "") or "")),
             via_tfidf=ctx.via_tfidf, embeddings=(ctx.emb_info or {}).get("via", "ninguno"),
             llm=(ctx.llm_info or {}).get("backend", "ninguno"), llm_modelo=(ctx.llm_info or {}).get("modelo", ""),
             tablas=sum(1 for t in ctx.tablas if t["tab"] and t["tab"].get("filas")),
             graficas=sum(1 for g in ctx.graficas if g.get("path")),
             dependencias={k: globals().get(k, False) for k in ("HAVE_PANDAS", "HAVE_SKLEARN", "HAVE_MPL",
                                                                "HAVE_DOCX", "HAVE_RL", "HAVE_XLSX", "HAVE_REQ", "HAVE_BS4")})
    ruta.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    return ruta




# ================================================================== [V1-S] PIPELINE
class Cancelled(Exception):
    pass


class _FatalPaso(Exception):
    """[V1-G] Error que aborta la corrida SIN generar entregables vacíos (p. ej., 0 perfiles adquiridos).
    La carpeta queda con ejecucion.log y FALLO.txt bilingüe con el diagnóstico y las sugerencias."""
    pass


def _escribir_fallo(carpeta, mensaje):
    """[V1-G] FALLO.txt bilingüe cuando la corrida aborta sin perfiles: diagnóstico + sugerencias."""
    try:
        (carpeta / "FALLO.txt").write_text(
            texto_idioma(
                "LA CORRIDA ABORTÓ SIN ENTREGABLES\n" + "=" * 62 + "\n" + str(mensaje) + "\n\n"
                "Sugerencias / consejos:\n"
                "  1) Reejecute desde su conexión doméstica: Google Académico y ResearchGate bloquean "
                "robots desde redes de servidores (403/CAPTCHA).\n"
                "  2) Indique la pista de nombre del autor (CLI --nombre-hint «Nombre Apellido» o el campo "
                "del GUI) para reconstruir el perfil con Semantic Scholar, Crossref y ORCID.\n"
                "  3) Abra el perfil en el navegador y pegue su texto a mano en «Fuentes de perfiles».",
                "THE RUN ABORTED WITHOUT DELIVERABLES\n" + "=" * 62 + "\n" + str(mensaje) + "\n\n"
                "Suggestions:\n"
                "  1) Rerun from your home connection: Google Scholar and ResearchGate block robots from "
                "datacenter networks (403/CAPTCHA).\n"
                "  2) Provide the author name hint (CLI --nombre-hint \"First Last\" or the GUI field) to "
                "rebuild the profile with Semantic Scholar, Crossref and ORCID.\n"
                "  3) Open the profile in your browser and paste its text manually into «Profile sources».")
            + "\n", encoding="utf-8")
    except OSError:
        pass


class Pipeline:
    """Ejecuta el análisis y comunica cada resultado mediante emit(kind, **datos).

    Eventos: log(msg, level) · step(name, status, detail) · progress(done, total, label) ·
             result(rtype, name, title, path, desc, rows) · done(summary)
    La capa de idioma [V1-I] aplica msg_idioma en el ÚNICO punto por el que pasan todos los
    mensajes dinámicos, como en el bibliometric_pipeline (v3.38-03/v3.39-02)."""

    def __init__(self, cfg, emit=None, cancel=None, preguntar_opcion=None):
        self.cfg = cfg
        self._emit = emit or self._console
        self.cancel = cancel or threading.Event()
        self.errors, self.files, self.figs = [], [], []
        self.done_units, self.total_units, self.logf = 0, 1, None
        self.ctx = Contexto(cfg)
        self.preguntar_opcion = preguntar_opcion  # [v1.6.2] callback interactivo por opción
        self._ult_linea_log = None
        self._n_rep_log = 0

    @staticmethod
    def _console(kind, **kw):
        if kind == "log":
            print(kw["msg"])
        elif kind == "step":
            print(f"> {kw['name']}: {kw['status']} {kw.get('detail', '')}")

    def emit(self, kind, **kw):
        try:
            if kind == "log" and isinstance(kw.get("msg"), str):
                kw["msg"] = msg_idioma(kw["msg"])
            elif kind == "step":
                if isinstance(kw.get("name"), str):
                    kw["name"] = msg_idioma(kw["name"])
                if isinstance(kw.get("detail"), str) and kw["detail"]:
                    kw["detail"] = msg_idioma(kw["detail"])
            elif kind == "progress" and isinstance(kw.get("label"), str):
                kw["label"] = msg_idioma(kw["label"])
            elif kind == "result":
                st = kw.get("status")
                if isinstance(st, str) and st and not st.startswith(("OK", "Error")):
                    kw["status"] = msg_idioma(st)
                if isinstance(kw.get("title"), str) and kw["title"]:
                    kw["title"] = ui_apilar(kw["title"])
                if isinstance(kw.get("desc"), str) and kw["desc"]:
                    kw["desc"] = ui_apilar(kw["desc"])
        except Exception:  # noqa: BLE001 — la capa de idioma es puramente presentacional
            pass
        if kind == "log" and self.logf:
            try:
                firma = (str(kw.get("level", "info")), str(kw.get("msg", "")))
                if firma == self._ult_linea_log:
                    self._n_rep_log += 1
                else:
                    if self._n_rep_log:
                        self.logf.write(f"[...] la línea anterior se repitió {self._n_rep_log} vez/veces más\n")
                        self._n_rep_log = 0
                    self._ult_linea_log = firma
                    self.logf.write(f"[{datetime.now():%H:%M:%S}] [{kw['level']}] {kw['msg']}\n")
                    self.logf.flush()
            except OSError:
                pass
        self._emit(kind, **kw)

    def log(self, msg, level="info"):
        self.emit("log", msg=msg, level=level)

    def tick(self, label, n=1):
        self.done_units = min(self.total_units, self.done_units + n)
        self.emit("progress", done=self.done_units, total=self.total_units, label=label)

    def check(self):
        if self.cancel.is_set():
            raise Cancelled()

    def step(self, name, fn):
        self.check()
        self.emit("step", name=name, status="running", detail="")
        t0 = time.time()
        try:
            res = fn()
            detalle = res if isinstance(res, str) else ""
            self.emit("step", name=name, status="ok", detail=detalle + ("" if not detalle else " ") + f"({time.time() - t0:.1f} s)")
        except Cancelled:
            raise
        except _FatalPaso:
            raise   # [V1-G] los fallos fatales abortan la corrida completa (no entregables vacíos)
        except Exception as e:  # noqa: BLE001 — un paso fallido no detiene el resto
            self.errors.append(f"{name}: {e}")
            self.ctx.errores.append(("paso", name, f"{type(e).__name__}: {e}", "error"))
            self.log(f"{name}: {type(e).__name__}: {e}", "error")
            self.log(traceback.format_exc(), "debug")
            self.emit("step", name=name, status="error", detail=f"{type(e).__name__}: {e}")
        self.tick(name)

    # ------------------------------------------------------------------ carpeta con la fecha
    def carpeta_fecha(self, output=None):
        """[V1-S] Carpeta de resultados con nombre de la fecha: AAAA-MM-DD_HHMM_Nichos (-2, -3 si existe)."""
        base = Path(output) if output else Path.cwd()
        base.mkdir(parents=True, exist_ok=True)
        nombre = f"{self.cfg.t_inicio:%Y-%m-%d_%H%M}_Nichos"
        carpeta = base / nombre
        n = 2
        while carpeta.exists():
            carpeta = base / f"{nombre}-{n}"
            n += 1
        carpeta.mkdir()
        self.log(f"La carpeta de resultados ya existía: se crea {carpeta.name}", "aviso") if n > 2 else None
        (carpeta / "Tablas").mkdir()
        (carpeta / "Graficas").mkdir()
        return carpeta

    # ------------------------------------------------------------------ corrida completa
    def run(self):
        """Corrida completa: adquisición → análisis → tablas → gráficas → Word/PDF/Excel/CSV."""
        cfg = self.cfg
        self.emit("step", name="0. Inicio", status="running", detail="")
        self.total_units = 27
        carpeta = self.carpeta_fecha(cfg.output)
        self.ctx.carpeta = carpeta
        cfg.carpeta_diag = carpeta      # [v1.5.0] HTML de diagnóstico de Google Académico → carpeta/diagnostico/
        self.logf = (carpeta / "ejecucion.log").open("w", encoding="utf-8")
        self.emit("step", name="0. Inicio", status="ok", detail=f"({carpeta.name})")
        self.tick("0. Inicio")
        try:
            self.step("1. Validación de entradas", lambda: self._p1_validacion())
            self.step("2. Adquisición de perfiles", lambda: self._p2_adquisicion())
            self.step("3. Normalización e idiomas", lambda: self._p3_normalizacion())
            self.step("4. Agrupación en entidades", lambda: self._p4_entidades())
            self.step("5. Corpus de términos", lambda: self._p5_corpus())
            self.step("6. Vocabulario y TF-IDF", lambda: self._p6_vocabulario())
            self.step("7. Nichos por perfil", lambda: self._p7_nichos_perfil())
            self.step("8. Nichos por entidad", lambda: self._p8_nichos_entidad())
            self.step("9. Temas del corpus", lambda: self._p9_temas())
            self.step("10. Co-ocurrencia", lambda: self._p10_cooc())
            self.step("11. Similitud (coseno/Jaccard)", lambda: self._p11_similitud())
            self.step("12. Embeddings (opcional)", lambda: self._p12_embeddings())
            self.step("13. Taxonomías UNESCO/FR", lambda: self._p13_taxonomia())
            self.step("14. Diversidad", lambda: self._p14_diversidad())
            self.step("15. Tendencias temporales", lambda: self._p15_anios())
            self.step("16. Nichos institucionales", lambda: "masa crítica calculada en T32/T48")
            self.step("17. Opciones entre profesores", lambda: texto_idioma(*_declaracion_opciones(self.ctx)))
            self.step("18. Análisis cronológico (+LLM opcional)", lambda: self._p17_crono())
            self.step("19. Evaluación del nicho (SI, Callon, Mann-Kendall)", lambda: self._p18_evaluacion())
            self.step("19b. Ranking por áreas universitarias", lambda: self._p19_ranking())
            self.step("20. Tablas (T01-T70)", lambda: self._p18_tablas())
            self.step("21. Gráficas", lambda: self._p19_graficas())
            self.step("22. CSV de tablas", lambda: self._p20_csv())
            self.step("23. Excel consolidado", lambda: self._p21_excel())
            self.step("24. LEEME y manifiesto", lambda: self._p22_leeme())
            self.step("25. Informe Word", lambda: self._p23_word())
            self.step("26. Informe PDF", lambda: self._p24_pdf())
        except _FatalPaso as e:   # [V1-G] 0 perfiles → aborto limpio con diagnóstico bilingüe
            self.log(str(e), "error")
            _escribir_fallo(carpeta, str(e))
            self.log("FALLO.txt escrito: la corrida abortó sin generar entregables", "aviso")
            self.emit("done", summary=dict(carpeta=str(carpeta), perfiles=0, entidades=0, tablas=0,
                                           graficas=0, errores=len(self.errors) + 1, fallo=True))
            return self.ctx
        except Cancelled:
            self.log("Ejecución cancelada por el usuario", "aviso")
            raise
        finally:
            if self.logf:
                try:
                    self.logf.close()
                except OSError:
                    pass
        self.emit("done", summary=dict(
            carpeta=str(carpeta), perfiles=len(self.ctx.perfiles), entidades=len(self.ctx.entidades),
            tablas=sum(1 for t in self.ctx.tablas if t["tab"] and t["tab"]["filas"]),
            graficas=sum(1 for g in self.ctx.graficas if g.get("path")),
            errores=len(self.errors)))
        return self.ctx

    # ------------------------------------------------------------------ pasos
    def _p1_validacion(self):
        cfg = self.cfg
        faltas = []
        if not (cfg.pegado_texto or "").strip() and not cfg.ficheros \
                and not (getattr(cfg, "bibliografia", None) or []) and not (cfg.orcid or []) \
                and not (cfg.openalex_autor or []) and not (cfg.openalex_institucion or []) \
                and not (cfg.urls or []) and not (cfg.researchgate or []) and not (cfg.scopus_autor or []) \
                and not (getattr(cfg, "scholar_html", None) or []) \
                and not (getattr(cfg, "nombres", None) or []):
            faltas.append("no hay ninguna fuente de perfiles")
        if faltas:
            raise _FatalPaso("No se indicó ninguna fuente de perfiles: " + "; ".join(faltas))
        return f"modo={cfg.autor}"

    def _p2_adquisicion(self):
        if not HAVE_REQ and (self.cfg.orcid or self.cfg.openalex_autor or self.cfg.openalex_institucion
                             or self.cfg.urls or self.cfg.researchgate or self.cfg.scopus_autor):
            self.log("Sin internet o sin módulo requests: fuentes en vivo omitidas", "aviso")
        perfiles = adquirir_perfiles(self.cfg, log=self.log)
        if not perfiles:
            raise _FatalPaso(
                "No se adquirió ningún perfil de las fuentes indicadas: revise los avisos anteriores "
                "(Google Académico y ResearchGate bloquean robots: use la pista de nombre --nombre-hint, "
                "reejecute desde su red doméstica o pegue el texto del perfil)")
        self.ctx.perfiles = perfiles
        # [v1.4.0] lista completa de investigadores y vía de unificación (flujo universidades)
        for p in perfiles:
            if getattr(p, "investigadores", None):
                self.ctx.investigadores = p.investigadores
                self.ctx.unif_via = getattr(p, "unif_via", "") or self.ctx.unif_via
        self.ctx.errores.extend(("adquisición", p.etiqueta[:40], p.error, "error")
                                for p in perfiles if p.estado == "error")
        return f"{len(perfiles)} perfiles"

    def _p3_normalizacion(self):
        excluidos = []
        for p in self.ctx.perfiles:
            p.texto = _limpiar_espacios(_quitar_html(p.texto))
            p.idioma = detectar_idioma(p.texto)
            if len(p.texto) < _MIN_CHARS:
                p.estado = "excluido"
                excluidos.append(p.uid)
        self.ctx.perfiles = [p for p in self.ctx.perfiles if p.estado != "excluido"]
        # [v1.5.2] coautores: se listan en cada perfil y sus apellidos salen del análisis de TODOS
        extra = [x.strip() for x in (getattr(self.cfg, "coautores", None) or []) if x.strip()]
        todos, por_perfil = list(extra), []
        for p in self.ctx.perfiles:
            det = _detectar_coautores(p.texto)
            todos.extend(det)
            por_perfil.append(_coautores_sin_propio(det + extra, p.nombre_detectado or p.etiqueta))
        apellidos = _apellidos(todos)
        for p, co in zip(self.ctx.perfiles, por_perfil):
            if co and p.tipo != "institucion":
                p.texto += "\nCoautores (detectados): " + "; ".join(co)
            p.texto_tema = _texto_tematico(p.texto, apellidos)
        if not self.ctx.perfiles:
            raise ValueError("ningún perfil tiene texto suficiente (>=%d caracteres)" % _MIN_CHARS)
        return f"{len(excluidos)} excluido(s), {len(self.ctx.perfiles)} activo(s)"

    def _p4_entidades(self):
        modo = self.cfg.autor
        if modo == "unico" and any(p.tipo == "institucion" or p.fuente == "institucional_unificada"
                                   for p in self.ctx.perfiles):
            modo = self.ctx.modo = "auto"     # [v1.5.2] una universidad nunca es «un autor»
            self.log("Hay perfiles de universidad: el modo «Un autor» se cambia a «Automático»", "aviso")
        if modo == "unico":            # [v1.5.5] un informe conjunto no convierte a dos personas en una
            nombres = [p.nombre_detectado for p in self.ctx.perfiles if p.nombre_detectado
                       and p.fuente in ("google_scholar", "orcid", "openalex_autor")]
            if any(not _coincide_nombre(a, b) for a in nombres for b in nombres):
                modo = self.ctx.modo = "auto"
                self.log("Los perfiles son de personas distintas: el modo «Un autor» se cambia a «Automático»", "aviso")
        entidades, asignacion = agrupar_entidades(self.ctx.perfiles, modo, log=self.log)
        self.ctx.entidades = entidades
        # [v1.6.2] resolver las tres opciones independientes entre profesores
        _n_aut = _n_autores_ctx(self.ctx)
        for _clave in _OPCIONES_ENTRE_PROFESORES:
            _preg = (lambda c=_clave: self.preguntar_opcion(c)) if self.preguntar_opcion else None
            _on, _origen = resolver_comparacion_autores(
                getattr(self.cfg, _clave, "preguntar"), _n_aut, preguntar=_preg)
            setattr(self.ctx, _clave, _on)
            self.ctx.opciones_origen[_clave] = _origen
        self.ctx.comparacion_origen = self.ctx.opciones_origen["comparar_autores"]
        if _n_aut >= 2:
            self.log(texto_idioma(*_declaracion_opciones(self.ctx)), "info")
        self.ctx.asignacion = asignacion
        self.ctx.por_entidad = {i: [p for p in self.ctx.perfiles if asignacion.get(p.uid) == i]
                                for i in range(len(entidades))}
        return f"{len(entidades)} entidades"

    def _p5_corpus(self):
        self.ctx.docs_tokens = [tokenizar(_tema(p)) for p in self.ctx.perfiles]
        total = sum(len(t) for t in self.ctx.docs_tokens)
        return f"{total} tokens"

    def _p6_vocabulario(self):
        ctx = self.ctx
        for p in ctx.perfiles:
            uni = tokenizar(_tema(p))
            todos = uni + ngramas_de_segmentos(_tema(p), 2) + ngramas_de_segmentos(_tema(p), 3)
            ctx.vocab_global.update(todos)
            ctx.docs_global.update(set(todos))
        docs_todos = [tokenizar(_tema(p)) + ngramas_de_segmentos(_tema(p), 2) + ngramas_de_segmentos(_tema(p), 3)
                      for p in ctx.perfiles]
        vocab, mat, _ = peso_tfidf(docs_todos)
        inv = {v: k for k, v in vocab.items()}
        for fila in mat:
            pares = fila.items() if isinstance(fila, dict) else zip(fila.indices, fila.data)
            for idx, w in pares:
                term = inv.get(idx)
                if term:
                    ctx.tfid_global[term] += float(w)
        ctx.via_tfidf = "scikit-learn" if HAVE_SKLEARN and not isinstance(mat, list) else "python puro"
        return f"{len(ctx.vocab_global)} términos únicos"

    def _p7_nichos_perfil(self):
        # top términos por perfil individual (tabla 10 se llena en generar_tablas)
        return f"{len(self.ctx.perfiles)} perfiles"

    def _p8_nichos_entidad(self):
        ctx = self.ctx
        for eid, pss in ctx.por_entidad.items():
            _tipo = str((ctx.entidades[eid] if eid < len(ctx.entidades) else {}).get("tipo", "autor"))
            _n_tot = len(ctx.perfiles) if (_tipo == "institucion" or _comparar_autores_ctx(ctx)) else len(pss)
            filas = nichos_de_entidad(pss, _n_tot, tope=cfg_tope(ctx.cfg))
            ctx.nichos_ent[eid] = filas
            ctx.grupos_nicho[eid] = agrupar_nichos(filas, pss, tope_grupos=8)
        return f"{len(ctx.nichos_ent)} entidades con nichos"

    def _p9_temas(self):
        via, temas = temas_documentos(self.ctx.docs_tokens, k=self.cfg.temas, palabras_por_tema=8)
        self.ctx.temas_via, self.ctx.temas = via, temas
        return f"{len(temas)} temas ({via})"

    def _p10_cooc(self):
        ctx = self.ctx
        frec = Counter()
        for p, toks in zip(ctx.perfiles, ctx.docs_tokens):
            un = [t for t in toks if len(t) >= 5]
            frec.update(set(un) | set(ngramas_de_segmentos(_tema(p), 2)))
        top = [t for t, f in _mc_det(frec) if f >= max(2, len(ctx.perfiles) // 3)][:14]
        if len(top) >= 3:
            ctx.cooc_terms, ctx.cooc_mat = matriz_coocurrencia(ctx.docs_tokens, top, n=14)
        return f"{len(ctx.cooc_terms)} términos"

    def _p11_similitud(self):
        ctx = self.ctx
        if not _comparar_autores_ctx(ctx) and _n_autores_ctx(ctx) >= 2:
            self.log(texto_idioma(
                "Similitud entre perfiles de personas distintas omitida: comparación entre "
                "autores no solicitada.",
                "Similarity between profiles of different people skipped: author comparison "
                "not requested."), "info")
            return "comparación no solicitada / comparison not requested"
        if len(ctx.perfiles) >= 2:
            ctx.jac_mat = jaccard_matriz([set(toks) for toks in ctx.docs_tokens])
            vecs = [dict(Counter(toks)) for toks in ctx.docs_tokens]
            ctx.sim_mat = similitud_coseno(vecs)
        return "OK" if ctx.jac_mat else "1 perfil"

    def _p12_embeddings(self):
        ctx = self.ctx
        via, config = embeddings_disponibles(self.cfg.embeddings, self.cfg.embeddings_api_key,
                                             self.cfg.embeddings_api_url, self.cfg.embeddings_modelo, log=self.log)
        if not via:
            self.log(f"Embeddings no disponibles ({config}): se usa similitud coseno TF-IDF", "aviso")
            return "sin embeddings"
        textos = [p.texto for p in ctx.perfiles]
        self.log("PRIVACIDAD: a la vía online de embeddings viaja el TEXTO COMPLETO disponible de cada perfil "
                 "(bloques de 8000 caracteres); revise la política del proveedor. La vía Ollama es local.", "aviso")
        vecs, info = calcular_embeddings(textos, via, config, log=self.log)
        n_ok = sum(1 for v in vecs if v is not None)
        if n_ok < max(2, len(textos) // 2):
            self.log(f"Embeddings no disponibles ({via}): se usa similitud coseno TF-IDF", "aviso")
            return "sin embeddings (fallos de vía)"
        info.update(documentos_ok=n_ok, dim=len(next(v for v in vecs if v is not None)))
        ctx.emb_vecs, ctx.emb_info = vecs, info
        if len(ctx.perfiles) >= 2 and n_ok >= 2:
            validos = [(i, v) for i, v in enumerate(vecs) if v is not None]
            nombres = _nombres_perfil(ctx)
            _ent_de = [ctx.asignacion.get(p.uid) for p in ctx.perfiles]
            for a in range(len(validos)):
                mejor, mejor_s = None, -1.0
                for b in range(len(validos)):
                    if a == b:
                        continue
                    if not _comparar_autores_ctx(ctx) and _n_autores_ctx(ctx) >= 2 and \
                            _ent_de[validos[a][0]] != _ent_de[validos[b][0]]:
                        continue  # [v1.6.2] vecino de otra persona = comparación no pedida
                    s = _cos_entre(validos[a][1], validos[b][1])
                    if s > mejor_s:
                        mejor, mejor_s = b, s
                if mejor is not None:
                    ctx.vecinos.append((nombres[validos[a][0]], nombres[validos[mejor][0]], mejor_s))
        self.log(f"Embeddings vía {via} modelo {config.get('modelo')} disponibles para {n_ok}/{len(textos)} documentos", "info")
        return f"{via}:{config.get('modelo')}"

    def _p13_taxonomia(self):
        ctx = self.ctx
        for eid, pss in ctx.por_entidad.items():
            filas = ctx.nichos_ent.get(eid, [])
            terminos = [(f["termino"], f["score"]) for f in filas]
            cx = _contexto_de(pss)
            ctx.unesco[eid] = mapear_taxonomia(terminos, tax="unesco", tope=8, contexto=cx)
            ctx.fr[eid] = mapear_taxonomia(terminos, tax="fr", tope=8, contexto=cx)
        return f"UNESCO: {sum(bool(v) for v in ctx.unesco.values())} entidades con evidencia"

    def _p14_diversidad(self):
        ctx = self.ctx
        for p, toks in zip(ctx.perfiles, ctx.docs_tokens):
            frec = Counter(toks)
            r = riqueza_lexica(toks)
            ctx.div_perfil[p.uid] = dict(**r, shannon=shannon(list(frec.values())),
                                         simpson=simpson(list(frec.values())),
                                         gini=gini_simpson(list(frec.values())))
        for eid, pss in ctx.por_entidad.items():
            frec = Counter()
            for f in ctx.nichos_ent.get(eid, []):
                frec[f["termino"]] = f["score"]
            if not frec:
                continue
            vals = list(frec.values())
            ctx.div_ent[eid] = dict(terminos=len(vals), shannon=shannon(vals), simpson=simpson(vals),
                                    dominancia=vals[0] / sum(vals) if vals else 0.0)
        return f"{len(ctx.div_perfil)} perfiles"

    def _p15_anios(self):
        for p in self.ctx.perfiles:
            for o in p.obras:
                anio = str(o[1] or "")
                if anio.isdigit() and 1900 <= int(anio) <= 2100:
                    self.ctx.anios[int(anio)] += 1
        return f"{sum(self.ctx.anios.values())} obras con año"

    def _p17_crono(self):
        """[V1-C]+[V1-L] Cronología estadística del nicho (T43/T44/G21/G22) y, si hay motor configurado,
        síntesis LLM (evolución, definiciones T45 y aportes T46). Nunca es fatal: sin motor o sin
        respuesta válida, la corrida continúa con la parte estadística."""
        ctx = self.ctx
        for eid in sorted(ctx.por_entidad):
            analisis_cronologico(ctx, eid, log=self.log)
        n_obras = sum(len((ctx.crono.get(eid) or {}).get("obras", [])) for eid in ctx.crono)
        conf = llm_resolver(self.cfg, log=self.log)
        if not conf:
            self.log("Motor LLM no configurado: cronología estadística únicamente "
                     "(T43/T44; defina «Motor LLM» + API Key para definiciones y aportes)", "aviso")
            return f"{n_obras} obras fechadas (sin LLM)"
        ok, motivo = llm_disponible(self.cfg, log=self.log)
        if not ok:
            self.log(f"Análisis LLM omitido ({motivo}): cronología estadística únicamente", "aviso")
            return f"{n_obras} obras fechadas (LLM no disponible)"
        self.log(f"PRIVACIDAD: al motor LLM «{conf['backend']}» ({conf['url']}) viajan títulos, años, "
                 "revistas y términos del nicho (NO el texto completo ni la API Key).", "aviso")
        for eid in sorted(ctx.por_entidad):
            res = analisis_llm_cronologico(self.cfg, ctx, eid, log=self.log)
            if res:
                ctx.llm_crono[eid] = res.get("crono") or {}
                ctx.llm_defs[eid] = res.get("defs") or {}
                ctx.llm_aportes[eid] = res.get("aportes") or {}
        if any(ctx.llm_crono.values()) or any(ctx.llm_defs.values()) or any(ctx.llm_aportes.values()):
            ctx.llm_info = dict(backend=conf["backend"], modelo=conf["modelo"])
            return f"{n_obras} obras fechadas · LLM {conf['backend']}"
        self.log("El motor LLM no produjo resultados utilizables: T45/T46 se declaran omitidas", "aviso")
        return f"{n_obras} obras fechadas (LLM sin resultados)"

    def _p18_evaluacion(self):
        """[V1-J] Evaluación de existencia de nicho en LOS CUATRO REGÍMENES (funciones puras 1-11):
        línea base + SI relativo, Callon, persistencia, Mann-Kendall, Rao-Stirling, selectividad/
        amplitud, trayectoria, convergencia institucional y consistencia; ensambla el veredicto de
        cada entidad y, si hay motor LLM, pide el párrafo interpretativo marcado para verificación.
        Nunca es fatal: cualquier fallo deja la entidad sin veredicto y la corrida continúa."""
        ctx = self.ctx
        n_eval = 0
        for eid in sorted(ctx.por_entidad):
            if evaluar_nicho_entidad(ctx, eid, log=self.log):
                n_eval += 1
        # [V1-L] párrafo interpretativo opcional del veredicto (solo indicadores viajan al motor)
        n_llm = 0
        conf = llm_resolver(self.cfg, log=self.log)
        if conf and n_eval:
            ok, motivo = llm_disponible(self.cfg, log=self.log)
            if ok:
                self.log(f"PRIVACIDAD: al motor LLM «{conf['backend']}» viajan SOLO los indicadores del veredicto "
                         "(no el texto de los perfiles ni la API Key).", "aviso")
                for eid in sorted(ctx.veredictos):
                    res = analisis_llm_veredicto(self.cfg, ctx, eid, log=self.log)
                    if res:
                        ctx.llm_veredicto[eid] = res
                        n_llm += 1
                if n_llm:
                    ctx.llm_info = ctx.llm_info or dict(backend=conf["backend"], modelo=conf["modelo"])
                    self.log(f"Párrafo interpretativo del veredicto generado para {n_llm}/{n_eval} entidades", "info")
            else:
                self.log(f"Párrafo interpretativo del veredicto omitido ({motivo})", "aviso")
        elif n_eval:
            self.log("Motor LLM no configurado: el veredicto se entrega sin párrafo interpretativo", "aviso")
        return f"{n_eval} entidades evaluadas con veredicto de nicho"

    def _p19_ranking(self):
        """[v1.4.0] Ranking TOP 1 por área universitaria (año en curso e histórico): asigna a cada
        investigador su área UNESCO dominante, cuenta sus obras históricas y del año en curso y
        arma el ranking (T51/T52/G24). Nunca es fatal: sin investigación unificada o sin áreas
        mapeadas, las tablas se declaran omitidas y la corrida continúa."""
        ctx = self.ctx
        if not getattr(ctx, "investigadores", None):
            return "sin búsqueda institucional unificada"
        anio_curso = int(ctx.cfg.t_inicio.year)
        try:
            filas = _filas_ranking(ctx, anio_curso)
            ctx.ranking_areas = ranking_top1_areas(filas, anio_curso)
        except Exception as e:  # noqa: BLE001
            self.log(f"Ranking por áreas omitido ({type(e).__name__}: {e})", "aviso")
            ctx.ranking_areas = ([], [])
            return "ranking omitido"
        top1, completo = ctx.ranking_areas
        if top1:
            self.log(f"Ranking por macroáreas: top 1 por índice h en {len(top1)} grandes áreas "
                     f"({len(completo)} investigadores clasificados, año en curso {anio_curso})", "info")
        else:
            self.log("Ranking por macroáreas omitido: ningún investigador con área asignada y obras fechadas", "aviso")
        return f"{len(top1)} áreas con top 1 · {len(completo)} investigadores"

    def _p18_tablas(self):
        self.ctx.tablas = generar_tablas(self.ctx)
        n = sum(1 for t in self.ctx.tablas if t["tab"] and t["tab"]["filas"])
        for t in self.ctx.tablas:
            if not (t["tab"] and t["tab"]["filas"]):
                self.log(f"Tabla {t['id']}_{t['nombre']} omitida: {t['motivo']}", "aviso")
        return f"{n} tablas generadas"

    def _p19_graficas(self):
        self.ctx.graficas = generar_graficas(self.ctx, self.ctx.carpeta / "Graficas")
        n = sum(1 for g in self.ctx.graficas if g.get("path"))
        for g in self.ctx.graficas:
            if not g.get("path"):
                self.log(f"Gráfica {g['id']}_{g['nombre']} omitida: {g['motivo']}", "aviso")
            else:
                self.emit("result", rtype="figure", name=g["nombre"], title=f"{g['titulo_en']} / {g['titulo_es']}",
                          path=g["path"], desc=g["alt"], rows=0, status="OK")
        return f"{n} gráficas generadas"

    def _p20_csv(self):
        escritos = escribir_csvs(self.ctx, self.ctx.carpeta / "Tablas")
        for ruta in escritos:
            self.ctx.ficheros.append([str(ruta), "CSV"])
        return f"{len(escritos)} CSV"

    def _p21_excel(self):
        if not HAVE_XLSX:
            self.log("Tabla Excel consolidada omitida: openpyxl no está instalado", "aviso")
            return "sin openpyxl"
        ruta = self.ctx.carpeta / "Excel_Nichos.xlsx"
        generar_excel(self.ctx, ruta)
        self.ctx.ficheros.append([str(ruta), "Excel"])
        self.emit("result", rtype="file", name="Excel_Nichos.xlsx", title="Excel consolidado / Consolidated Excel",
                  path=str(ruta), desc="", rows=0, status="OK")
        return f"{len(self.ctx.tablas)} hojas"

    def _p22_leeme(self):
        """LEEME + manifiesto ANTES de los informes: la T42 se reconstruye con TODOS los ficheros
        para que Word/PDF/Excel la incorporen completa."""
        ruta1 = generar_leeme(self.ctx, self.ctx.carpeta / "LEEME.txt")
        ruta2 = generar_manifiesto(self.ctx, self.ctx.carpeta / "Manifiesto.json")
        self.ctx.ficheros.append([str(ruta1), "LEEME"])
        self.ctx.ficheros.append([str(ruta2), "Manifiesto"])
        self.ctx.ficheros.append([str(self.ctx.carpeta / "ejecucion.log"), "Log"])
        # reconstruir la T42 con todos los ficheros y reescribir su CSV
        for t in self.ctx.tablas:
            if t["id"] != "42":
                continue
            filas = []
            for fch, tipo in self.ctx.ficheros:
                try:
                    tam = Path(fch).stat().st_size
                except Exception:  # noqa: BLE001
                    tam = 0
                filas.append([Path(fch).name, tipo, tam])
            t["tab"] = _tab(["Fichero", "Tipo", "Bytes"], ["File", "Type", "Bytes"], filas)
            t["motivo"] = ""
            import csv as _csv
            try:
                with (self.ctx.carpeta / "Tablas" / "T42_Manifiesto_ficheros.csv").open("w", newline="", encoding="utf-8-sig") as f:
                    w = _csv.writer(f, delimiter=";")
                    w.writerow(_cab_idioma(t["tab"]))
                    w.writerows(_filas_idioma(t["tab"]))
            except Exception:  # noqa: BLE001
                pass
            break
        return "OK"

    def _p23_word(self):
        if not HAVE_DOCX:
            self.log("Informe Word omitido: python-docx no está instalado", "aviso")
            return "sin python-docx"
        ruta = self.ctx.carpeta / "Informe_Nichos.docx"
        generar_word(self.ctx, ruta)
        self.ctx.ficheros.append([str(ruta), "Word"])
        self.emit("result", rtype="file", name="Informe_Nichos.docx", title="Informe Word / Word report",
                  path=str(ruta), desc="", rows=0, status="OK")
        return "OK"

    def _p24_pdf(self):
        if not HAVE_RL:
            self.log("Informe PDF omitido: reportlab no está instalado", "aviso")
            return "sin reportlab"
        ruta = self.ctx.carpeta / "Informe_Nichos.pdf"
        generar_pdf(self.ctx, ruta)
        self.ctx.ficheros.append([str(ruta), "PDF"])
        self.emit("result", rtype="file", name="Informe_Nichos.pdf", title="Informe PDF / PDF report",
                  path=str(ruta), desc="", rows=0, status="OK")
        return "OK"


def cfg_tope(cfg):
    try:
        return max(5, min(60, int(getattr(cfg, "top", 25))))
    except Exception:  # noqa: BLE001
        return 25




# ================================================================== [V1-I] CONFIGURACIÓN
@dataclass
class Cfg:
    """Configuración de una corrida (GUI o CLI)."""
    autor: str = "auto"                     # unico|varios|instituciones|auto
    # [v1.6.2] tres opciones INDEPENDIENTES entre profesores: preguntar|si|no cada una
    comparar_autores: str = "preguntar"         # métricas relativas entre personas
    explorar_areas_comunes: str = "preguntar"   # temas compartidos/puntos de contacto (T55)
    tareas_entre_varios: str = "preguntar"      # tareas conjuntas T54 «Entre varios»
    coautores: list = field(default_factory=list)
    pegado_texto: str = ""
    ficheros: list = field(default_factory=list)
    bibliografia: list = field(default_factory=list)  # [v1.6.3] ficheros BibTeX/RIS/CSV exportados
    nombres: list = field(default_factory=list)       # [v1.6.4] nombres completos a buscar (--nombre/--name)
    buscar_autores: bool = True                       # [v1.6.4] enriquecer pegado/fichero sin obras por búsqueda
    fotos: list = field(default_factory=list)         # [v1.6.4] fotos aportadas por el usuario (--foto)
    taxonomia: str = ""                               # [v1.6.5] taxonomía 3 niveles propia JSON/CSV (--taxonomia)
    umbral_nicho_obras: int = 5                       # [v1.6.5] mínimo artículos especialidad L3
    umbral_nicho_pct: float = 10.0                    # [v1.6.5] mínimo % corpus clasificado
    umbral_nicho_anios: int = 3                       # [v1.6.5] mínimo años distintos
    preguntar_candidato: object = None                # [v1.6.4] callback de desambiguación (GUI/CLI interactivo)
    orcid: list = field(default_factory=list)
    openalex_autor: list = field(default_factory=list)
    openalex_institucion: list = field(default_factory=list)
    urls: list = field(default_factory=list)
    researchgate: list = field(default_factory=list)
    scopus_autor: list = field(default_factory=list)
    scopus_key: str = ""
    linkedin: list = field(default_factory=list)
    informes: str = ""                      # [v1.5.4] separados|integrado («» = preguntar)
    nombre_hint: str = ""                   # pista de nombre para resolver perfiles de Google Académico
    output: str = ""
    top: int = 25
    temas: int = 4
    embeddings: str = "ninguno"             # auto|ollama|api|st|ninguno
    embeddings_proveedor: str = "openai"
    embeddings_api_url: str = ""
    embeddings_api_key: str = ""
    embeddings_modelo: str = ""
    llm: str = "ninguno"                    # [V1-L] ninguno|ollama|lmstudio|groq|openrouter|gemini|anthropic|…
    llm_api_key: str = ""                   # clave del motor LLM (nunca se registra en entregables ni log)
    llm_api_url: str = ""                   # URL del servicio (vacío: la del catálogo del backend)
    llm_modelo: str = ""                    # modelo (vacío: el del catálogo del backend)
    # [v1.4.0] unificación institucional (universidades)
    tope_investigadores: int = 40           # investigadores con perfil unificado profundo (0 = todos; la LISTA es completa)
    tope_paginas_scholar: int = 50          # páginas máximas de la búsqueda de autores (10 autores/página)
    sondeo_orcid: int = 250                 # candidatos ORCID con obras contadas Y afiliación verificada
    sin_unificar: bool = False              # desactiva la unificación GS/RG/ORCID y el recorrido multi-página
    scholar_html: list = field(default_factory=list)   # [v1.5.0] páginas HTML de la búsqueda guardadas del navegador
    verificar_afiliacion: str = "estricta"  # [v1.5.0] estricta|relajada|ninguna (afiliación ORCID de los candidatos)
    carpeta_diag: object = None             # [v1.5.0] carpeta para HTML de diagnóstico de Google Académico
    t_inicio: datetime = field(default_factory=datetime.now)
    palabra_clave: str = ""                 # no se usa en el análisis; reservada para filtros futuros


# ================================================================== [V1-I] INTERFAZ GRÁFICA
UI_ES_EN = {
    "Detector de nichos de conocimiento (perfiles académicos)": "Knowledge niche detector (academic profiles)",
    "Autor(es) o institución(es) desde texto pegado, ficheros, ORCID, OpenAlex, URLs, ResearchGate y Scopus":
        "Author(s) or institution(s) from pasted text, files, ORCID, OpenAlex, URLs, ResearchGate and Scopus",
    "Ejecutar": "Run", "Cancelar": "Cancel", "Ayuda": "Help",
    "Modo de análisis": "Analysis mode",
    "Opciones entre profesores (independientes, opcionales)":
        "Between-researcher options (independent, optional)",
    "Comparar autores (métricas relativas entre personas):":
        "Compare authors (relative metrics between people):",
    "Explorar áreas comunes / puntos de contacto (sin comparar):":
        "Explore common areas / contact points (without comparing):",
    "Tareas entre varios (propuestas conjuntas T54):":
        "Joint tasks (shared proposals T54):",
    "Preguntar": "Ask", "Sí": "Yes", "No": "No",
    "Un autor (todos los perfiles son de la misma persona)": "Single author (all profiles are the same person)",
    "Varios autores (desambiguación por ORCID y nombre)": "Multiple authors (disambiguation by ORCID and name)",
    "Instituciones (cada perfil/ID es una institución)": "Institutions (each profile/ID is an institution)",
    "Automático (se infiere de cada perfil)": "Automatic (inferred from each profile)",
    "Fuentes de perfiles": "Profile sources",
    "Texto de perfiles pegado a mano (bloques separados por líneas «----» o «PERFIL:»)":
        "Manually pasted profile text (blocks separated by «----» lines or «PROFILE:»)",
    "Añadir texto pegado": "Add pasted text", "Añadir ficheros…": "Add files…",
    "Añadir HTML de Google Académico…": "Add Google Scholar HTML…",
    "Añadir carpeta HTML…": "Add HTML folder…",
    "Añadir bibliografía BibTeX/RIS/CSV…": "Add BibTeX/RIS/CSV bibliography…",
    "HTML de Google Académico: páginas de la búsqueda de autores de una universidad guardadas "
    "desde el navegador (Ctrl+S / Guardar como). Útil si Google bloquea al script; añada también "
    "la URL de esa búsqueda institucional.":
        "Google Scholar HTML: pages of a university author search saved from the browser "
        "(Ctrl+S / Save as). Useful if Google blocks the script; also add that institutional "
        "search URL.",
    "Bibliografía exportada (BibTeX/RIS/CSV de Google Académico o de un gestor): cada fichero "
    "es un perfil autor con sus obras, años y citas si el fichero las trae.":
        "Exported bibliography (BibTeX/RIS/CSV from Google Scholar or a reference manager): "
        "each file is one author profile with its works, years and citations if the file has them.",
    "Falta la URL institucional": "Institutional URL missing",
    "Añadió páginas HTML de Google Académico sin la URL de la búsqueda institucional de esa "
    "universidad. Sin esa URL el script no sabe de qué universidad son y no podrá usarlas. "
    "¿Continuar igualmente (se avisará en el registro)?":
        "You added Google Scholar HTML pages without the institutional search URL of that "
        "university. Without that URL the script does not know which university they belong to "
        "and cannot use them. Continue anyway (a warning will be logged)?",
    "Añadir ORCID (uno por línea)": "Add ORCID (one per line)",
    "Añadir OpenAlex autor (IDs A… o ORCID)": "Add OpenAlex author (A… IDs or ORCID)",
    "Añadir OpenAlex institución (IDs I…)": "Add OpenAlex institution (I… IDs)",
    "Añadir URLs (una por línea; se admite Google Académico)": "Add URLs (one per line; Google Scholar supported)",
    "Añadir ResearchGate (URLs o perfiles)": "Add ResearchGate (URLs or profile slugs)",
    "Añadir Scopus autor (AU-IDs)": "Add Scopus author (AU-IDs)",
    "LinkedIn se descarta por sus condiciones de uso: pegue el texto de su perfil":
        "LinkedIn is discarded due to its terms of use: paste the profile text",
    "Quitar seleccionada": "Remove selected",
    "Cola de perfiles": "Profile queue",
    "Fuente": "Source", "Entrada": "Input", "Claves y conexiones": "Keys and connections",
    "Clave Elsevier/Scopus (opcional):": "Elsevier/Scopus key (optional):",
    "Clave API de embeddings (opcional):": "Embeddings API key (optional):",
    "Motor LLM del análisis cronológico (opcional)": "LLM engine for the chronological analysis (optional)",
    "Backend LLM:": "LLM backend:",
    "API Key del motor LLM (se pide si el backend la necesita):": "LLM engine API key (asked for when the backend requires it):",
    "URL del servicio (opcional, p. ej. http://localhost:11434):": "Service URL (optional, e.g. http://localhost:11434):",
    "Modelo del motor LLM (opcional):": "LLM engine model (optional):",
    "Probar motor LLM": "Test LLM engine",
    "Motor LLM listo: respuesta de prueba recibida.": "LLM engine ready: test reply received.",
    "El motor LLM no responde": "The LLM engine does not respond",
    "Falta la API Key del motor LLM": "Missing LLM engine API key",
    "El motor LLM elegido necesita una API Key para las definiciones y los aportes (T45/T46). Péguela en el campo «API Key del motor LLM» de la pestaña Parámetros.\n\n¿Desea ejecutar SIN análisis LLM (solo cronología estadística)?":
        "The selected LLM engine needs an API Key for the definitions and contributions (T45/T46). Paste it into the «LLM engine API key» field on the Parameters tab.\n\nRun WITHOUT LLM analysis (statistical chronology only)?",
    "Embeddings": "Embeddings",
    "Usar embeddings (auto → Ollama → API → sentence-transformers → TF-IDF)":
        "Use embeddings (auto → Ollama → API → sentence-transformers → TF-IDF)",
    "Proveedor:": "Provider:", "URL base:": "Base URL:", "Modelo:": "Model:",
    "Probar conexión": "Test connection",
    "Parámetros del análisis": "Analysis parameters",
    "Términos por nicho (top):": "Terms per niche (top):", "Temas:": "Themes:",
    "Carpeta de salida (opcional):": "Output folder (optional):",
    "Entregables": "Deliverables",
    "Word (.docx)": "Word (.docx)", "PDF (.pdf)": "PDF (.pdf)", "Excel (.xlsx)": "Excel (.xlsx)",
    "Progreso": "Progress", "Paso": "Step", "Estado": "Status", "Detalle": "Detail",
    "Barra de progreso": "Progress bar",
    "Resultados": "Results",
    "Abrir carpeta": "Open folder", "Abrir": "Open",
    "Registro": "Log",
    "Listo. Añada fuentes y pulse Ejecutar.": "Ready. Add sources and press Run.",
    "Sin iniciar": "Not started",
    "Estado inicial": "Initial state",
    "Ayuda del detector de nichos": "Niche detector help",
    "Cerrar": "Close",
    "Ejecutando…": "Running…",
    "Completado": "Completed", "Detenida": "Stopped", "Error fatal": "Fatal error",
    "Conexión correcta": "Connection OK", "Fallo de conexión": "Connection failed",
    "Confirme la eliminación": "Confirm removal",
    "¿Quitar la entrada seleccionada?": "Remove the selected entry?",
    "Texto pegado": "Pasted text", "Ficheros": "Files", "ORCID": "ORCID",
    "HTML Google Académico": "Google Scholar HTML", "Bibliografía": "Bibliography",
    "OpenAlex autor": "OpenAlex author", "OpenAlex institución": "OpenAlex institution",
    "URL": "URL", "ResearchGate": "ResearchGate", "Scopus": "Scopus", "LinkedIn": "LinkedIn",
    "Al menos una entrada es obligatoria.": "At least one input is required.",
    "Conexión correcta: vía disponible.": "Connection OK: route available.",
    "La vía no responde: se degradará a coseno TF-IDF.": "Route does not respond: it will degrade to TF-IDF cosine.",
    "Seleccione un resultado primero.": "Select a result first.",
    "La corrida terminó con avisos; revise el Registro.": "The run finished with warnings; check the Log.",
    "Corrida terminada. Carpeta:": "Run finished. Folder:",
    "Idioma / Language:": "Idioma / Language:",
    "Buscar autor por nombre completo": "Search author by full name",
    "Solo el nombre completo basta: el script busca todos sus artículos en OpenAlex, ORCID, "
    "Semantic Scholar, Crossref, Europe PMC y Google Scholar (intento directo), desambigua "
    "homónimos con puntuación explicable y declara cada sitio en «Fuentes de información».":
        "The full name alone is enough: the script searches all their articles in OpenAlex, ORCID, "
        "Semantic Scholar, Crossref, Europe PMC and Google Scholar (direct attempt), disambiguates "
        "homonyms with an explainable score and declares every site in «Information sources».",
    "Nombre completo (uno por línea o separados por ;):": "Full name (one per line or separated by ;):",
    "Añadir nombre a buscar": "Add name to search",
    "Enriquecer por búsqueda los perfiles pegados/ficheros sin obras fechadas (recomendado)":
        "Enrich pasted/file profiles without dated works by searching (recommended)",
    "Añadir foto aportada…": "Add supplied photo…",
    "Foto aportada por el usuario para el informe (opcional; si el perfil público no sirve foto, "
    "se muestra el recuadro de foto no disponible). Sin reconocimiento facial.":
        "User-supplied photo for the report (optional; if the public profile serves no photo, the "
        "photo-not-available box is shown). No facial recognition.",
    "Nombre a buscar": "Name to search", "Foto aportada": "Supplied photo",
    "Escriba primero el nombre completo.": "Type the full name first.",
    "Candidato ambiguo": "Ambiguous candidate",
    "Varios candidatos coinciden con el nombre. Elija la persona correcta; los demás se "
    "descartarán y quedarán declarados en «Fuentes de información».":
        "Several candidates match the name. Choose the right person; the rest will be discarded "
        "and declared in «Information sources».",
    "Elegir candidato": "Choose candidate",
    "Cargar taxonomía 3 niveles…": "Load 3-level taxonomy…",
    "Exportar taxonomía 3 niveles…": "Export 3-level taxonomy…",
    "Clasificación en 3 niveles (área > subárea > especialidad): taxonomía curada bilingüe "
    "incorporada; cargue la suya (JSON/CSV) si su disciplina necesita otras subáreas.":
        "Three-level classification (area > sub-area > speciality): built-in curated bilingual "
        "taxonomy; load your own (JSON/CSV) if your discipline needs other sub-areas.",
    "Taxonomía 3 niveles": "3-level taxonomy",
    "Taxonomía cargada": "Taxonomy loaded",
    "Umbral mínimo de nicho nivel 3 (artículos / % clasificado / años):":
        "Minimum level-3 niche threshold (articles / % classified / years):",
}


def _ui_t(es):
    return texto_idioma_ui(es)


TK_OK = True
try:
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk
    TK_OK = True
except Exception:  # noqa: BLE001
    TK_OK = False

if TK_OK:
    class ScrollFrame(ttk.Frame):
        """Frame con scroll vertical (misma idea del bibliometric_pipeline)."""
        def __init__(self, master, *a, **kw):
            super().__init__(master, *a, **kw)
            self.canvas = tk.Canvas(self, highlightthickness=0)
            vsb = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
            self.inner = ttk.Frame(self.canvas)
            self.inner.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
            self._win = self.canvas.create_window((0, 0), window=self.inner, anchor="nw", tags="inner")
            self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure("inner", width=e.width))
            self.canvas.configure(yscrollcommand=vsb.set)
            self.canvas.pack(side="left", fill="both", expand=True)
            vsb.pack(side="right", fill="y")
            self.canvas.bind_all("<MouseWheel>", self._rueda)
            self.canvas.bind_all("<Shift-MouseWheel>", self._rueda)

        def _rueda(self, e):
            try:
                self.canvas.yview_scroll(-1 * (e.delta // 120 or -1), "units")
            except Exception:  # noqa: BLE001
                pass


def abrir_gui():
    """Abre la ventana principal (requiere tkinter disponible)."""
    if not TK_OK:
        raise RuntimeError("tkinter no está disponible en este entorno (use la línea de comandos)")
    root = tk.Tk()
    App(root)
    root.mainloop()


def _fuentes_desde_cola(cola):
    """[v1.6.3] Cola GUI [(fuente, entrada)] → dict de fuentes para Cfg (pura, sin tkinter:
    la misma convergencia que usa el CLI). Incluye scholar_html y bibliografia."""
    fuentes = {k: [] for k in ("pegado", "fichero", "bibliografia", "scholar_html", "orcid",
                               "oa_autor", "oa_inst", "urls", "rg", "scopus", "nombre", "foto")}
    for fuente, entrada in cola or []:
        if fuente in fuentes:
            fuentes[fuente].append(entrada)
    return fuentes


def _scholar_html_sin_url_institucional(cola):
    """[v1.6.3] True si la cola GUI trae HTML de Scholar sin URL de búsqueda institucional."""
    fuentes = _fuentes_desde_cola(cola)
    if not fuentes["scholar_html"]:
        return False
    return not any(_es_url_scholar_busqueda(u) for u in _partir_urls(fuentes["urls"]))


class App:
    """[V1-I] Ventana principal con el mismo patrón del bibliometric_pipeline: cabecera, botones,
    selector de idioma en vivo, pestañas (Datos/Parámetros/Progreso/Resultados/Registro), worker en
    hilo de fondo, barra de progreso y registro retraducible."""

    def __init__(self, root):
        self.root = root
        root.title(texto_idioma(*UI_TEXTOS_TITULO))
        root.geometry("1180x800")
        root.minsize(940, 640)
        self.q = _queue.Queue()
        self.cancel = threading.Event()
        self.worker = None
        self.results_data = {}
        self.step_iid = {}
        self.out_dir = None
        self._img_ref = None
        self._ui_texts = []
        self._tab_texts = {}
        self.v = dict(
            modo=tk.StringVar(value="auto"),
            comparar_autores=tk.StringVar(value="preguntar"),
            explorar_areas_comunes=tk.StringVar(value="preguntar"),
            tareas_entre_varios=tk.StringVar(value="preguntar"),
            pegado=tk.StringVar(),
            scopus_key=tk.StringVar(),
            emb_key=tk.StringVar(),
            emb_on=tk.BooleanVar(value=False),
            emb_prov=tk.StringVar(value="openai"),
            emb_url=tk.StringVar(value=""),
            emb_modelo=tk.StringVar(value=""),
            llm=tk.StringVar(value="ninguno"),
            llm_key=tk.StringVar(value=os.environ.get("NICHOS_API_KEY", "")),
            llm_url=tk.StringVar(value=""),
            llm_modelo=tk.StringVar(value=""),
            top=tk.StringVar(value="25"),
            temas=tk.StringVar(value="4"),
            salida=tk.StringVar(),
            scholar_hint=tk.StringVar(),
            nombre_buscar=tk.StringVar(),
            buscar_autores=tk.BooleanVar(value=True),
            umbral_obras=tk.StringVar(value="5"), umbral_pct=tk.StringVar(value="10"),
            umbral_anios=tk.StringVar(value="3"),
            w_word=tk.BooleanVar(value=True), w_pdf=tk.BooleanVar(value=True), w_xls=tk.BooleanVar(value=True),
            status=tk.StringVar(value=_ui_t("Listo. Añada fuentes y pulse Ejecutar.")),
            pct=tk.StringVar(value="0 %"),
            idioma=tk.StringVar(value=_etiqueta_modo(modo_idioma(), modo_idioma())),
        )
        self.style = ttk.Style()
        try:
            self.style.theme_use("clam")
        except Exception:  # noqa: BLE001
            pass
        self._build()
        self._ui_aplicar_idioma()
        root.after(120, self._poll)

    # ------------------------------------------------------------------ construcción
    def _build(self):
        r = self.root
        r.columnconfigure(0, weight=1)
        r.rowconfigure(2, weight=1)
        head = ttk.Frame(r, padding=(12, 8))
        head.grid(row=0, column=0, sticky="ew")
        self.lbl_head1 = ttk.Label(head, text="", style="Title.TLabel")
        self.lbl_head1.pack(anchor="w")
        self.lbl_head2 = ttk.Label(head, text="")
        self.lbl_head2.pack(anchor="w")
        bar0 = ttk.Frame(r, padding=(12, 2))
        bar0.grid(row=1, column=0, sticky="ew")
        self.btn_run = ttk.Button(bar0, text="", style="Accent.TButton", command=self.start)
        self.btn_run.pack(side="left", padx=(0, 8), ipadx=10, ipady=3)
        self.btn_cancel = ttk.Button(bar0, text="", command=self.stop, state="disabled")
        self.btn_cancel.pack(side="left", padx=4)
        self.btn_help = ttk.Button(bar0, text="", command=self.show_help)
        self.btn_help.pack(side="right")
        fr_idi = ttk.Frame(bar0)
        fr_idi.pack(side="right", padx=(0, 12))
        self.lbl_idioma = ttk.Label(fr_idi, text="Idioma / Language:")
        self.lbl_idioma.pack(side="left", padx=(0, 4))
        self.cb_idioma = ttk.Combobox(fr_idi, textvariable=self.v["idioma"], state="readonly", width=30,
                                      values=tuple(_etiqueta_modo(m, modo_idioma()) for m in _UI_MODOS_ETIQUETAS))
        self.cb_idioma.pack(side="left")
        self.cb_idioma.bind("<<ComboboxSelected>>", self._idioma_elegido)
        self.nb = ttk.Notebook(r)
        self.nb.grid(row=2, column=0, sticky="nsew", padx=10, pady=4)
        self.tab = {}
        for k in ("datos", "param", "prog", "res", "log"):
            if k in ("datos", "param"):
                self.tab[k] = ScrollFrame(self.nb)
            else:
                self.tab[k] = ttk.Frame(self.nb, padding=10)
        self._tab_texts = {"datos": "tab_datos", "param": "tab_param", "prog": "tab_prog", "res": "tab_res", "log": "tab_log"}
        for k, clave in self._tab_texts.items():
            self.nb.add(self.tab[k], text="")
        self._construir_datos()
        self._construir_param()
        self._construir_prog()
        self._construir_res()
        self._construir_log()

    def _fr(self, tab, texto):
        fr = ttk.LabelFrame(self.tab[tab].inner, text="", padding=10)
        fr.pack(fill="both", expand=False, padx=8, pady=6)
        self._ui_texts.append((fr, "text", texto))
        return fr

    def _construir_datos(self):
        fr = self._fr("datos", "Modo de análisis")
        for val, texto in (("unico", "Un autor (todos los perfiles son de la misma persona)"),
                           ("varios", "Varios autores (desambiguación por ORCID y nombre)"),
                           ("instituciones", "Instituciones (cada perfil/ID es una institución)"),
                           ("auto", "Automático (se infiere de cada perfil)")):
            self._radio(fr, val, texto)
        frc = self._fr("datos", "Opciones entre profesores (independientes, opcionales)")
        for clave, etiqueta in (
                ("comparar_autores", "Comparar autores (métricas relativas entre personas):"),
                ("explorar_areas_comunes", "Explorar áreas comunes / puntos de contacto (sin comparar):"),
                ("tareas_entre_varios", "Tareas entre varios (propuestas conjuntas T54):")):
            fila = ttk.Frame(frc)
            fila.pack(fill="x", pady=2)
            lb = ttk.Label(fila, text=etiqueta, wraplength=520, justify="left")
            lb.pack(side="left")
            self._ui_texts.append((lb, "text", etiqueta))
            for valor, texto in (("preguntar", "Preguntar"), ("si", "Sí"), ("no", "No")):
                rb = ttk.Radiobutton(fila, value=valor, variable=self.v[clave], text=texto)
                rb.pack(side="left", padx=4)
                self._ui_texts.append((rb, "text", texto))
        # [v1.6.4] búsqueda SOLO por nombre completo, visible al abrir
        frn = self._fr("datos", "Buscar autor por nombre completo")
        self.lbl_nombre = ttk.Label(frn, text="", wraplength=900, justify="left")
        self.lbl_nombre.pack(anchor="w", pady=(2, 4))
        self._ui_texts.append((self.lbl_nombre, "text",
                               "Solo el nombre completo basta: el script busca todos sus artículos en OpenAlex, ORCID, "
                               "Semantic Scholar, Crossref, Europe PMC y Google Scholar (intento directo), desambigua "
                               "homónimos con puntuación explicable y declara cada sitio en «Fuentes de información»."))
        self._campo(frn, "nombre_buscar", "Nombre completo (uno por línea o separados por ;):", ancho=56)
        barn = ttk.Frame(frn)
        barn.pack(fill="x", pady=4)
        self.btn_nombre = ttk.Button(barn, text="", command=self._agregar_nombre)
        self.btn_nombre.pack(side="left", padx=2)
        self.btn_foto = ttk.Button(barn, text="", command=self._agregar_foto)
        self.btn_foto.pack(side="left", padx=2)
        self.btn_taxonomia = ttk.Button(barn, text="", command=self._cargar_taxonomia_gui)
        self.btn_taxonomia.pack(side="left", padx=2)
        self.btn_taxonomia_exp = ttk.Button(barn, text="", command=self._exportar_taxonomia_gui)
        self.btn_taxonomia_exp.pack(side="left", padx=2)
        self.taxonomia_ruta = ""
        cb_buscar = ttk.Checkbutton(frn, variable=self.v["buscar_autores"], text="")
        cb_buscar.pack(anchor="w", pady=(2, 0))
        self._ui_texts.append((cb_buscar, "text",
                               "Enriquecer por búsqueda los perfiles pegados/ficheros sin obras fechadas (recomendado)"))
        self.lbl_foto = ttk.Label(frn, text="", wraplength=900, justify="left")
        baru = ttk.Frame(frn)
        baru.pack(fill="x", pady=(4, 0))
        self.lbl_umbral = ttk.Label(baru, text="")
        self.lbl_umbral.pack(side="left", padx=2)
        self._ui_texts.append((self.lbl_umbral, "text",
                               "Umbral mínimo de nicho nivel 3 (artículos / % clasificado / años):"))
        for _clave_u in ("umbral_obras", "umbral_pct", "umbral_anios"):
            ttk.Entry(baru, textvariable=self.v[_clave_u], width=6).pack(side="left", padx=2)
        self.lbl_taxonomia = ttk.Label(frn, text="", wraplength=900, justify="left")
        self.lbl_taxonomia.pack(anchor="w", pady=(2, 0))
        self._ui_texts.append((self.lbl_taxonomia, "text",
                               "Clasificación en 3 niveles (área > subárea > especialidad): taxonomía curada bilingüe "
                               "incorporada; cargue la suya (JSON/CSV) si su disciplina necesita otras subáreas."))
        self.lbl_foto.pack(anchor="w", pady=(2, 0))
        self._ui_texts.append((self.lbl_foto, "text",
                               "Foto aportada por el usuario para el informe (opcional; si el perfil público no sirve foto, "
                               "se muestra el recuadro de foto no disponible). Sin reconocimiento facial."))
        fr2 = self._fr("datos", "Fuentes de perfiles")
        self.txt_pegado = tk.Text(fr2, height=8, width=110, wrap="word")
        self.txt_pegado.pack(fill="both", expand=False)
        self.lbl_linkedin = ttk.Label(fr2, text="")
        self.lbl_linkedin.pack(anchor="w", pady=(4, 0))
        self.en_hint = self._campo(fr2, "scholar_hint", "Pista de nombre para Google Académico (opcional):", ancho=46)
        bar = ttk.Frame(fr2)
        bar.pack(fill="x", pady=6)
        self.btn_pegado = ttk.Button(bar, text="", command=self._agregar_pegado)
        self.btn_pegado.pack(side="left", padx=2)
        self.btn_ficheros = ttk.Button(bar, text="", command=self._agregar_ficheros)
        self.btn_ficheros.pack(side="left", padx=2)
        for clave in ("orcid", "oa_autor", "oa_inst", "urls", "rg", "scopus"):
            btn = ttk.Button(bar, text="", command=lambda c=clave: self._pedir_lista(c))
            btn.pack(side="left", padx=2)
            setattr(self, f"btn_{clave}", btn)
        # [v1.6.3] HTML de Scholar guardado + bibliografía exportada, visibles al abrir
        self.lbl_scholar_html = ttk.Label(fr2, text="", wraplength=900, justify="left")
        self.lbl_scholar_html.pack(anchor="w", pady=(6, 0))
        self._ui_texts.append((self.lbl_scholar_html, "text",
                               "HTML de Google Académico: páginas de la búsqueda de autores de una universidad guardadas "
                               "desde el navegador (Ctrl+S / Guardar como). Útil si Google bloquea al script; añada también "
                               "la URL de esa búsqueda institucional."))
        self.lbl_bibliografia = ttk.Label(fr2, text="", wraplength=900, justify="left")
        self.lbl_bibliografia.pack(anchor="w", pady=(2, 0))
        self._ui_texts.append((self.lbl_bibliografia, "text",
                               "Bibliografía exportada (BibTeX/RIS/CSV de Google Académico o de un gestor): cada fichero "
                               "es un perfil autor con sus obras, años y citas si el fichero las trae."))
        bar2 = ttk.Frame(fr2)
        bar2.pack(fill="x", pady=6)
        self.btn_scholar_html = ttk.Button(bar2, text="", command=self._agregar_scholar_html)
        self.btn_scholar_html.pack(side="left", padx=2)
        self.btn_scholar_html_carpeta = ttk.Button(bar2, text="",
                                                   command=self._agregar_scholar_html_carpeta)
        self.btn_scholar_html_carpeta.pack(side="left", padx=2)
        self.btn_bibliografia = ttk.Button(bar2, text="", command=self._agregar_bibliografia)
        self.btn_bibliografia.pack(side="left", padx=2)
        fr3 = self._fr("datos", "Cola de perfiles")
        cols = ("fuente", "entrada")
        self.tv_cola = ttk.Treeview(fr3, columns=cols, show="tree headings", height=7)
        self.tv_cola.heading("#0", text="N.º")
        for c, w in zip(cols, (170, 380)):
            self.tv_cola.heading(c, text="")
            self.tv_cola.column(c, width=w, anchor="w")
        self.tv_cola.pack(side="left", fill="both", expand=True)
        bar3 = ttk.Frame(fr3)
        bar3.pack(side="left", fill="y")
        self.btn_quitar = ttk.Button(bar3, text="", command=self._quitar_entrada)
        self.btn_quitar.pack(pady=4, padx=4)
        self.cola = []   # (fuente, entrada)

    def _radio(self, fr, valor, texto_es):
        rb = ttk.Radiobutton(fr, value=valor, variable=self.v["modo"], text=texto_es)
        rb.pack(anchor="w")
        self._ui_texts.append((rb, "text", texto_es))

    def _construir_param(self):
        fr = self._fr("param", "Claves y conexiones")
        self._campo(fr, "scopus_key", "Clave Elsevier/Scopus (opcional):", show="•")
        self._campo(fr, "emb_key", "Clave API de embeddings (opcional):", show="•")
        frL = self._fr("param", "Motor LLM del análisis cronológico (opcional)")
        filaL = ttk.Frame(frL)
        filaL.pack(fill="x", pady=2)
        lbL = ttk.Label(filaL, text="Backend LLM:")
        lbL.pack(side="left")
        cbL = ttk.Combobox(filaL, textvariable=self.v["llm"], values=LLM_BACKENDS_ORDEN, width=16, state="readonly")
        cbL.pack(side="left", padx=6)
        self._ui_texts.append((lbL, "text", "Backend LLM:"))
        self._campo(frL, "llm_key", "API Key del motor LLM (se pide si el backend la necesita):", show="•")
        self._campo(frL, "llm_url", "URL del servicio (opcional, p. ej. http://localhost:11434):")
        self._campo(frL, "llm_modelo", "Modelo del motor LLM (opcional):")
        self.btn_llm_test = ttk.Button(frL, text="", command=self._probar_llm)
        self.btn_llm_test.pack(anchor="w", pady=3)
        fr2 = self._fr("param", "Embeddings")
        cb = ttk.Checkbutton(fr2, variable=self.v["emb_on"], text="")
        cb.pack(anchor="w")
        self._ui_texts.append((cb, "text", "Usar embeddings (auto → Ollama → API → sentence-transformers → TF-IDF)"))
        bar = ttk.Frame(fr2)
        bar.pack(fill="x", pady=3)
        self._combo(bar, "emb_prov", "Proveedor:", ["openai", "gemini", "mistral", "voyage", "jina", "together",
                                                    "openrouter", "huggingface", "lmstudio", "personalizado"])
        self._campo(bar, "emb_url", "URL base:")
        self._campo(bar, "emb_modelo", "Modelo:")
        self.btn_emb_test = ttk.Button(fr2, text="", command=self._probar_embeddings)
        self.btn_emb_test.pack(anchor="w", pady=3)
        fr3 = self._fr("param", "Parámetros del análisis")
        self._campo(fr3, "top", "Términos por nicho (top):", ancho=6)
        self._campo(fr3, "temas", "Temas:", ancho=6)
        self._campo(fr3, "salida", "Carpeta de salida (opcional):", ancho=44)
        fr4 = self._fr("param", "Entregables")
        for var, texto in (("w_word", "Word (.docx)"), ("w_pdf", "PDF (.pdf)"), ("w_xls", "Excel (.xlsx)")):
            cb = ttk.Checkbutton(fr4, variable=self.v[var], text=texto)
            cb.pack(anchor="w")
            self._ui_texts.append((cb, "text", texto))

    def _campo(self, fr, clave, texto_es, show="", ancho=34):
        fila = ttk.Frame(fr)
        fila.pack(fill="x", pady=2)
        lb = ttk.Label(fila, text=texto_es)
        lb.pack(side="left")
        en = ttk.Entry(fila, textvariable=self.v[clave], width=ancho, show=show)
        en.pack(side="left", padx=6)
        self._ui_texts.append((lb, "text", texto_es))
        return en

    def _combo(self, fr, clave, texto_es, valores):
        lb = ttk.Label(fr, text=texto_es)
        lb.pack(side="left")
        cb = ttk.Combobox(fr, textvariable=self.v[clave], values=valores, width=14, state="readonly")
        cb.pack(side="left", padx=6)
        self._ui_texts.append((lb, "text", texto_es))

    def _construir_prog(self):
        fr = ttk.LabelFrame(self.tab["prog"], text="", padding=8)
        fr.pack(fill="both", expand=True)
        self._ui_texts.append((fr, "text", "Progreso"))
        cols = ("estado", "detalle")
        self.tv_prog = ttk.Treeview(fr, columns=cols, show="tree headings", height=16)
        self.tv_prog.heading("#0", text="")
        self.tv_prog.column("#0", width=260, anchor="w")
        for c, w in zip(cols, (110, 420)):
            self.tv_prog.heading(c, text="")
            self.tv_prog.column(c, width=w, anchor="w")
        self.tv_prog.pack(fill="both", expand=True)
        self.pb = ttk.Progressbar(fr, maximum=100)
        self.pb.pack(fill="x", pady=6)
        fila = ttk.Frame(fr)
        fila.pack(fill="x")
        self.lbl_pct = ttk.Label(fila, textvariable=self.v["pct"])
        self.lbl_pct.pack(side="left")
        self.lbl_status = ttk.Label(fila, textvariable=self.v["status"])
        self.lbl_status.pack(side="left", padx=12)

    def _construir_res(self):
        fr = ttk.LabelFrame(self.tab["res"], text="", padding=8)
        fr.pack(fill="both", expand=True)
        self._ui_texts.append((fr, "text", "Resultados"))
        self.tv_res = ttk.Treeview(fr, columns=("tipo", "ruta"), show="tree headings", height=16)
        self.tv_res.heading("#0", text="")
        self.tv_res.column("#0", width=280, anchor="w")
        for c, w in zip(("tipo", "ruta"), (110, 430)):
            self.tv_res.heading(c, text="")
            self.tv_res.column(c, width=w, anchor="w")
        self.tv_res.pack(fill="both", expand=True)
        self.tv_res.bind("<Double-1>", lambda e: self._abrir_resultado())
        bar = ttk.Frame(fr)
        bar.pack(fill="x", pady=4)
        self.btn_abrir = ttk.Button(bar, text="", command=self._abrir_resultado)
        self.btn_abrir.pack(side="left", padx=2)
        self.btn_carpeta = ttk.Button(bar, text="", command=self._abrir_carpeta)
        self.btn_carpeta.pack(side="left", padx=2)

    def _construir_log(self):
        fr = ttk.LabelFrame(self.tab["log"], text="", padding=8)
        fr.pack(fill="both", expand=True)
        self._ui_texts.append((fr, "text", "Registro"))
        self.txt_log = tk.Text(fr, height=22, width=120, wrap="word", state="disabled")
        self.txt_log.pack(fill="both", expand=True)
        self.txt_log.tag_configure("error", foreground="#b00020")
        self.txt_log.tag_configure("aviso", foreground="#b26a00")
        self.txt_log.tag_configure("info", foreground="#1a1a1a")

    # ------------------------------------------------------------------ idioma en vivo [V1-I]
    def _ui_aplicar_idioma(self):
        m = modo_idioma()
        def t(es):
            en = UI_ES_EN.get(es, es)
            if m == "es":
                return es
            if m == "en":
                return en
            return es if en == es else f"{es}\n{en}"  # [v1.6.4] español primero
        self.root.title(t("Detector de nichos de conocimiento (perfiles académicos)").replace("\n", " — "))
        self.lbl_head1.config(text=t("Detector de nichos de conocimiento (perfiles académicos)").replace("\n", " "))
        self.lbl_head2.config(text=t("Autor(es) o institución(es) desde texto pegado, ficheros, ORCID, OpenAlex, URLs, ResearchGate y Scopus"))
        self.btn_run.config(text=t("Ejecutar"))
        self.btn_cancel.config(text=t("Cancelar"))
        self.btn_help.config(text=t("Ayuda"))
        self.lbl_idioma.config(text="Idioma / Language:")
        self.cb_idioma.config(values=tuple(_etiqueta_modo(mm, modo_idioma()) for mm in _UI_MODOS_ETIQUETAS))
        for k, clave in self._tab_texts.items():
            es, en = UI_TAB_NAMES[clave]
            self.nb.tab(self.tab[k], text=es if m == "es" else (en if m == "en" else f"{es}\n{en}"))
        for widget, attr, es in self._ui_texts:
            try:
                widget.config(**{attr: t(es)})
            except Exception:  # noqa: BLE001
                pass
        try:
            self.tv_cola.heading("fuente", text=t("Fuente"))
            self.tv_cola.heading("entrada", text=t("Entrada"))
            self.tv_prog.heading("estado", text=t("Estado"))
            self.tv_prog.heading("detalle", text=t("Detalle"))
            self.tv_res.heading("tipo", text=t("Estado"))
            self.tv_res.heading("ruta", text=t("Detalle"))
            self.lbl_linkedin.config(text=t("LinkedIn se descarta por sus condiciones de uso: pegue el texto de su perfil"))
        except Exception:  # noqa: BLE001
            pass
        self.btn_pegado.config(text=t("Añadir texto pegado"))
        self.btn_ficheros.config(text=t("Añadir ficheros…"))
        self.btn_scholar_html.config(text=t("Añadir HTML de Google Académico…"))
        self.btn_scholar_html_carpeta.config(text=t("Añadir carpeta HTML…"))
        self.btn_bibliografia.config(text=t("Añadir bibliografía BibTeX/RIS/CSV…"))
        self.btn_nombre.config(text=t("Añadir nombre a buscar"))
        self.btn_foto.config(text=t("Añadir foto aportada…"))
        self.btn_taxonomia.config(text=t("Cargar taxonomía 3 niveles…"))
        self.btn_taxonomia_exp.config(text=t("Exportar taxonomía 3 niveles…"))
        self.btn_orcid.config(text=t("Añadir ORCID (uno por línea)"))
        self.btn_oa_autor.config(text=t("Añadir OpenAlex autor (IDs A… o ORCID)"))
        self.btn_oa_inst.config(text=t("Añadir OpenAlex institución (IDs I…)"))
        self.btn_urls.config(text=t("Añadir URLs (una por línea; se admite Google Académico)"))
        self.btn_rg.config(text=t("Añadir ResearchGate (URLs o perfiles)"))
        self.btn_scopus.config(text=t("Añadir Scopus autor (AU-IDs)"))
        self.btn_quitar.config(text=t("Quitar seleccionada"))
        self.btn_emb_test.config(text=t("Probar conexión"))
        self.btn_llm_test.config(text=t("Probar motor LLM"))
        self.btn_abrir.config(text=t("Abrir"))
        self.btn_carpeta.config(text=t("Abrir carpeta"))

    def _idioma_elegido(self, _e=None):
        valor = self.v["idioma"].get()
        for mm, par in _UI_MODOS_ETIQUETAS.items():
            if valor in par:
                fijar_idioma(mm, "GUI")
                break
        self._ui_aplicar_idioma()

    # ------------------------------------------------------------------ acciones de la pestaña Datos
    def _cargar_taxonomia_gui(self):
        ruta = filedialog.askopenfilename(
            filetypes=[("Taxonomía JSON/CSV", "*.json *.csv")])
        if not ruta:
            return
        n, err = cargar_taxonomia3(ruta)
        if n:
            self.taxonomia_ruta = ruta
            messagebox.showinfo(msg_ui("Taxonomía 3 niveles"),
                                f"{n} especialidades / specialities" + (f"\n{err}" if err else ""))
        else:
            messagebox.showwarning(msg_ui("Taxonomía 3 niveles"), err)

    def _exportar_taxonomia_gui(self):
        ruta = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON", "*.json"), ("CSV", "*.csv")],
            initialfile="taxonomia_3_niveles.json")
        if ruta:
            exportar_taxonomia3(ruta)
            messagebox.showinfo(msg_ui("Taxonomía 3 niveles"), ruta)

    def _agregar_pegado(self):
        texto = self.txt_pegado.get("1.0", "end").strip()
        if not texto:
            messagebox.showwarning(msg_ui("Texto pegado"), msg_ui("Pegue primero el texto de los perfiles en el cuadro de la pestaña Datos."))
            return
        self.cola.append(("pegado", texto))
        self.txt_pegado.delete("1.0", "end")      # ya está en la lista: no se cuenta dos veces
        self._refrescar_cola()

    def _agregar_ficheros(self):
        rutas = filedialog.askopenfilenames(
            filetypes=[("Texto / Text", "*.txt *.md"),
                       ("Bibliografía / Bibliography", "*.bib *.ris *.csv *.tsv"),
                       ("Todos / All", "*.*")])
        for r in rutas:
            self.cola.append(("fichero", str(r)))
        self._refrescar_cola()

    def _agregar_scholar_html(self):
        """[v1.6.3] Páginas HTML de la búsqueda institucional de autores guardadas del navegador."""
        rutas = filedialog.askopenfilenames(
            filetypes=[("HTML de Google Académico / Google Scholar HTML", "*.html *.htm"),
                       ("Todos / All", "*.*")])
        for r in rutas:
            self.cola.append(("scholar_html", str(r)))
        self._refrescar_cola()

    def _agregar_scholar_html_carpeta(self):
        carpeta = filedialog.askdirectory()
        if carpeta:
            self.cola.append(("scholar_html", str(carpeta)))
            self._refrescar_cola()

    def _agregar_bibliografia(self):
        """[v1.6.3] Bibliografía exportada BibTeX/RIS/CSV como fuente estructurada."""
        rutas = filedialog.askopenfilenames(
            filetypes=[("Bibliografía / Bibliography", "*.bib *.ris *.csv *.tsv"),
                       ("BibTeX", "*.bib"), ("RIS", "*.ris"), ("CSV", "*.csv *.tsv"),
                       ("Todos / All", "*.*")])
        for r in rutas:
            self.cola.append(("bibliografia", str(r)))
        self._refrescar_cola()

    def _agregar_nombre(self):
        """[v1.6.4] Uno o varios nombres completos a la cola (fuente «nombre»)."""
        texto = self.v["nombre_buscar"].get().strip()
        if not texto:
            messagebox.showwarning(msg_ui("Buscar autor por nombre completo"),
                                   msg_ui("Escriba primero el nombre completo."))
            return
        for x in [p.strip() for p in texto.replace(";", "\n").splitlines() if p.strip()]:
            self.cola.append(("nombre", x))
        self.v["nombre_buscar"].set("")
        self._refrescar_cola()

    def _agregar_foto(self):
        """[v1.6.4] Foto aportada por el usuario (fuente «foto», en orden de autores)."""
        rutas = filedialog.askopenfilenames(
            filetypes=[("Imagen / Image", "*.png *.jpg *.jpeg *.gif *.webp"),
                       ("Todos / All", "*.*")])
        for r in rutas:
            self.cola.append(("foto", str(r)))
        self._refrescar_cola()

    def _pedir_lista(self, clave):
        titulos = {"orcid": ("ORCID (uno por línea):", "ORCID (one per line):"),
                   "oa_autor": ("OpenAlex autor (IDs A… o ORCID, uno por línea):", "OpenAlex author (A… IDs or ORCID, one per line):"),
                   "oa_inst": ("OpenAlex institución (IDs I…, uno por línea):", "OpenAlex institution (I… IDs, one per line):"),
                   "urls": ("URLs (una por línea):", "URLs (one per line):"),
                   "rg": ("ResearchGate (URLs o slugs, uno por línea):", "ResearchGate (URLs or slugs, one per line):"),
                   "scopus": ("Scopus autor (AU-IDs, uno por línea):", "Scopus author (AU-IDs, one per line):")}
        es, en = titulos[clave]
        ped = simpledialog_string(self.root, es, en)
        if not ped:
            return
        for x in [ln.strip() for ln in ped.splitlines() if ln.strip()]:
            self.cola.append((clave, x))
        self._refrescar_cola()

    def _quitar_entrada(self):
        sel = self.tv_cola.selection()
        if not sel:
            return
        if messagebox.askyesno(msg_ui("Confirme la eliminación"), msg_ui("¿Quitar la entrada seleccionada?")):
            idx = int(sel[0])
            if 0 <= idx < len(self.cola):
                self.cola.pop(idx)
                self._refrescar_cola()

    def _refrescar_cola(self):
        for iid in self.tv_cola.get_children():
            self.tv_cola.delete(iid)
        fuente_lbl = {"pegado": "pegado", "fichero": "fichero", "orcid": "ORCID", "oa_autor": "openalex_autor",
                      "oa_inst": "openalex_institucion", "urls": "url", "rg": "researchgate", "scopus": "scopus",
                      "scholar_html": "scholar_html", "bibliografia": "bibliografia",
                      "nombre": "nombre", "foto": "foto"}
        for i, (fuente, entrada) in enumerate(self.cola):
            if fuente == "pegado":
                entrada = f"{len(parse_bloques_pegado(entrada))} bloque(s) ({len(entrada)} caracteres)"
            self.tv_cola.insert("", "end", iid=str(i), text=str(i + 1),
                                values=(fuente_lbl.get(fuente, fuente), entrada))

    # ------------------------------------------------------------------ ejecución
    def start(self):
        if self.worker and self.worker.is_alive():
            return
        if not self.cola and not self.txt_pegado.get("1.0", "end").strip():
            messagebox.showwarning(msg_ui("Error fatal"), msg_ui("Al menos una entrada es obligatoria."))
            return
        try:
            cfg = self._cfg_desde_gui()
        except Exception as e:  # noqa: BLE001
            messagebox.showerror(msg_ui("Error fatal"), msg_ui(str(e)))
            return
        # [V1-L] el script PIDE la API Key cuando el backend elegido la necesita y no está
        conf = llm_resolver(cfg)
        if conf and conf["necesita_clave"] and not conf["clave"]:
            resp = messagebox.askyesno(
                msg_ui("Falta la API Key del motor LLM"),
                msg_ui("El motor LLM elegido necesita una API Key para las definiciones y los aportes "
                       "(T45/T46). Péguela en el campo «API Key del motor LLM» de la pestaña Parámetros.\n\n"
                       "¿Desea ejecutar SIN análisis LLM (solo cronología estadística)?"))
            if not resp:
                self.nb.select(self.tab["param"])
                return
        # [v1.6.2] opciones entre profesores en «preguntar»: se preguntan antes de correr
        if _scholar_html_sin_url_institucional(self.cola):
            _seguir = messagebox.askyesno(
                msg_ui("Falta la URL institucional"),
                msg_ui("Añadió páginas HTML de Google Académico sin la URL de la búsqueda institucional de esa "
                       "universidad. Sin esa URL el script no sabe de qué universidad son y no podrá usarlas. "
                       "¿Continuar igualmente (se avisará en el registro)?"))
            if not _seguir:
                return
        _personas = sum(1 for f, _e in self.cola if f not in ("oa_inst", "scholar_html", "foto")) + \
            len(parse_bloques_pegado(self.txt_pegado.get("1.0", "end").strip()))
        if cfg.autor in ("varios", "auto") and _personas >= 2:
            for _clave, _pregunta in (
                    ("comparar_autores",
                     "¿Comparar a los autores entre sí (métricas relativas entre personas)?"),
                    ("explorar_areas_comunes",
                     "¿Explorar áreas comunes / puntos de contacto entre profesores "
                     "(temas compartidos, sin comparar ni rankear personas)?"),
                    ("tareas_entre_varios",
                     "¿Proponer tareas entre varios profesores (propuestas conjuntas T54)?")):
                if normalizar_comparar_autores(getattr(cfg, _clave)) == "preguntar":
                    _resp = messagebox.askyesno(msg_ui("Opciones entre profesores"),
                                                msg_ui(_pregunta))
                    setattr(cfg, _clave, "si" if _resp else "no")
        plan = planificar_informes(cfg, preguntar=self._preguntar_informes)
        if not plan:
            return
        self.cancel.clear()
        self.btn_run.config(state="disabled")
        self.btn_cancel.config(state="normal")
        self.v["status"].set(_ui_t("Ejecutando…").replace("\n", " "))
        for iid in self.tv_prog.get_children():
            self.tv_prog.delete(iid)
        self.step_iid = {}
        self.worker = threading.Thread(target=self._correr, args=(plan,), daemon=True)
        self.worker.start()

    def stop(self):
        self.cancel.set()
        self.v["status"].set(_ui_t("Detenida").replace("\n", " "))

    def _cfg_desde_gui(self):
        pegado = self.txt_pegado.get("1.0", "end").strip()
        fuentes = _fuentes_desde_cola(self.cola)
        pegado_unido = "\n----\n".join(fuentes["pegado"]) if fuentes["pegado"] else ""
        pegado_total = (pegado + "\n----\n" + pegado_unido).strip() if pegado_unido else pegado
        return Cfg(
            autor=self.v["modo"].get(),
            comparar_autores=self.v["comparar_autores"].get(),
            explorar_areas_comunes=self.v["explorar_areas_comunes"].get(),
            tareas_entre_varios=self.v["tareas_entre_varios"].get(),
            pegado_texto=pegado_total,
            ficheros=fuentes["fichero"],
            bibliografia=fuentes["bibliografia"],
            scholar_html=fuentes["scholar_html"],
            orcid=fuentes["orcid"],
            openalex_autor=fuentes["oa_autor"],
            openalex_institucion=fuentes["oa_inst"],
            urls=fuentes["urls"],
            researchgate=fuentes["rg"],
            scopus_autor=fuentes["scopus"],
            scopus_key=self.v["scopus_key"].get(),
            nombre_hint=self.v["scholar_hint"].get().strip(),
            nombres=fuentes["nombre"],
            buscar_autores=bool(self.v["buscar_autores"].get()),
            fotos=fuentes["foto"], taxonomia=getattr(self, "taxonomia_ruta", ""),
            umbral_nicho_obras=int(float(self.v["umbral_obras"].get() or 5)),
            umbral_nicho_pct=float(self.v["umbral_pct"].get() or 10),
            umbral_nicho_anios=int(float(self.v["umbral_anios"].get() or 3)),
            preguntar_candidato=self._preguntar_candidato_gui,
            output=self.v["salida"].get().strip(),
            top=int(float(self.v["top"].get() or 25)),
            temas=int(float(self.v["temas"].get() or 4)),
            embeddings=("auto" if self.v["emb_on"].get() else "ninguno"),
            embeddings_proveedor=self.v["emb_prov"].get(),
            embeddings_api_url=self.v["emb_url"].get().strip(),
            embeddings_api_key=self.v["emb_key"].get(),
            embeddings_modelo=self.v["emb_modelo"].get().strip(),
            llm=self.v["llm"].get(),
            llm_api_key=self.v["llm_key"].get().strip(),
            llm_api_url=self.v["llm_url"].get().strip(),
            llm_modelo=self.v["llm_modelo"].get().strip(),
        )

    def _preguntar_informes(self, etiquetas):
        """Ventana: cada entrada elige su informe; las del mismo número van juntas. «» = cancelar."""
        n = len(etiquetas)
        win = tk.Toplevel(self.root)
        win.title("Informes juntos o separados / Combined or separate reports")
        win.transient(self.root)
        ttk.Label(win, text=_PREGUNTA_INFORMES.format(n=n), wraplength=560, justify="left").pack(padx=12, pady=8)
        marco = ttk.Frame(win)
        marco.pack(fill="both", expand=True, padx=12)
        lienzo = tk.Canvas(marco, width=560, height=min(320, 30 * n + 8), highlightthickness=0)
        barra = ttk.Scrollbar(marco, orient="vertical", command=lienzo.yview)
        filas = ttk.Frame(lienzo)
        filas.bind("<Configure>", lambda e: lienzo.configure(scrollregion=lienzo.bbox("all")))
        lienzo.create_window((0, 0), window=filas, anchor="nw")
        lienzo.configure(yscrollcommand=barra.set)
        lienzo.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        opciones = [f"Informe {i}" for i in range(1, n + 1)]
        cajas = []
        for i, etiqueta in enumerate(etiquetas):
            ttk.Label(filas, text=f"{i + 1}. {etiqueta[:70]}", width=62, anchor="w").grid(row=i, column=0, pady=2)
            caja = ttk.Combobox(filas, values=opciones, state="readonly", width=11)
            caja.current(i)
            caja.grid(row=i, column=1, padx=6)
            cajas.append(caja)
        win.update_idletasks()         # el ancho real depende de la fuente y del zoom del equipo
        lienzo.configure(width=filas.winfo_reqwidth())
        resultado = {"v": ""}

        def aceptar():
            grupos = {}
            for i, caja in enumerate(cajas):
                grupos.setdefault(caja.current(), []).append(str(i + 1))
            resultado["v"] = ",".join("+".join(g) for g in grupos.values())
            win.destroy()

        botones = ttk.Frame(win)
        botones.pack(pady=10)
        for texto, orden in (("Todo separado / All separate", lambda: [c.current(i) for i, c in enumerate(cajas)]),
                             ("Todo junto / All together", lambda: [c.current(0) for c in cajas]),
                             ("Ejecutar / Run", aceptar), ("Cancelar / Cancel", win.destroy)):
            ttk.Button(botones, text=texto, command=orden).pack(side="left", padx=4)
        win.grab_set()
        self.root.wait_window(win)
        return resultado["v"]

    def _correr(self, plan):
        def emit(kind, **kw):
            self.q.put(("ev", kind, kw))
        ultimo, fallos = None, []
        for i, (etiqueta, cfg) in enumerate(plan, 1):
            try:
                if len(plan) > 1:
                    emit("log", level="info", msg=f"=== Informe {i} de {len(plan)}: {etiqueta} ===")
                pl = Pipeline(cfg, emit=emit, cancel=self.cancel)
                pl.run()
                self.out_dir = pl.ctx.carpeta
                ultimo = pl.ctx
            except Cancelled:
                self.q.put(("fin", None, "cancel"))
                return
            except Exception as e:  # noqa: BLE001 — un informe fallido no detiene los demás
                fallos.append(f"{etiqueta}: {type(e).__name__}: {e}\n{traceback.format_exc()}")
        if len(plan) > 1 and ultimo:
            self.out_dir = Path(plan[0][1].output).parent
            ultimo.carpeta = self.out_dir
        self.q.put(("fin", None, "\n".join(fallos)) if fallos else ("fin", ultimo, None))

    def _preguntar_candidato_gui(self, nombre, candidatos):
        """[v1.6.4] Ambiguidad real: el worker pregunta y el diálogo corre en el hilo principal."""
        evento = threading.Event()
        resultado = {"i": 0}
        self.q.put(("candidato", (nombre, candidatos), (evento, resultado)))
        while not evento.wait(0.2):
            if self.cancel.is_set():
                return 0
        return resultado["i"]

    def _dialogo_candidato(self, nombre, candidatos, evento, resultado):
        win = tk.Toplevel(self.root)
        win.title(msg_ui("Candidato ambiguo").replace("\n", " — "))
        win.transient(self.root)
        ttk.Label(win, text=msg_ui("Varios candidatos coinciden con el nombre. Elija la persona "
                                   "correcta; los demás se descartarán y quedarán declarados en "
                                   "«Fuentes de información»."),
                  wraplength=560, justify="left").pack(padx=12, pady=8)
        ttk.Label(win, text=nombre, wraplength=560, justify="left").pack(padx=12)
        lista = tk.Listbox(win, width=92, height=min(8, max(2, len(candidatos))))
        for c in candidatos:
            lista.insert("end", f"{c.get('nombre', '')} — {c.get('puntuacion', '')} — "
                                f"{c.get('motivos', '')}"[:150])
        lista.selection_set(0)
        lista.pack(padx=12, pady=8, fill="both", expand=True)

        def elegir():
            sel = lista.curselection()
            resultado["i"] = int(sel[0]) if sel else 0
            evento.set()
            win.destroy()

        def cancelar():
            resultado["i"] = 0
            evento.set()
            win.destroy()

        botones = ttk.Frame(win)
        botones.pack(pady=10)
        ttk.Button(botones, text=msg_ui("Elegir candidato").replace("\n", " / "),
                   command=elegir).pack(side="left", padx=4)
        ttk.Button(botones, text=msg_ui("Cancelar").replace("\n", " / "),
                   command=cancelar).pack(side="left", padx=4)
        win.protocol("WM_DELETE_WINDOW", cancelar)
        win.grab_set()

    def _poll(self):
        try:
            while True:
                tipo, a, b = self.q.get_nowait()
                if tipo == "ev":
                    self._evento(a, **b)
                elif tipo == "fin":
                    self._fin(a, b)
                elif tipo == "candidato":
                    nombre, candidatos = a
                    evento, resultado = b
                    self._dialogo_candidato(nombre, candidatos, evento, resultado)
        except _queue.Empty:
            pass
        except Exception as e:  # noqa: BLE001
            self.v["status"].set(f"{type(e).__name__}: {e}")
        self.root.after(120, self._poll)

    def _evento(self, kind, **kw):
        m = modo_idioma()
        def apilar(txt):
            return ui_apilar(txt)
        if kind == "log":
            nivel = kw.get("level", "info")
            if nivel == "debug":
                return
            self.txt_log.config(state="normal")
            self.txt_log.insert("end", ui_apilar(kw.get("msg", "")) + "\n", nivel if nivel in ("error", "aviso") else "info")
            self.txt_log.see("end")
            self.txt_log.config(state="disabled")
        elif kind == "step":
            nombre = kw.get("name", "")
            iid = self.step_iid.get(nombre)
            if iid is None:
                iid = self.tv_prog.insert("", "end", text=nombre, values=("", ""))
                self.step_iid[nombre] = iid
            estado = kw.get("status", "")
            marca = {"running": "…", "ok": "OK", "error": "Error"}.get(estado, estado)
            if m == "en" and marca == "…":
                marca = "…"
            self.tv_prog.set(iid, "estado", marca)
            self.tv_prog.set(iid, "detalle", ui_apilar(kw.get("detail", "")))
        elif kind == "progress":
            total = max(1, kw.get("total", 1))
            pct = int(100 * kw.get("done", 0) / total)
            self.pb["value"] = pct
            self.v["pct"].set(f"{pct} %")
            self.v["status"].set(ui_apilar(kw.get("label", "")))
        elif kind == "result":
            if kw.get("rtype") == "figure" and not kw.get("path"):
                return
            iid = self.tv_res.insert("", "end", text=ui_apilar(kw.get("title", "")),
                                     values=(kw.get("rtype", ""), kw.get("path", "")))
            self.results_data[iid] = kw.get("path", "")

    def _fin(self, ctx, err):
        self.btn_run.config(state="normal")
        self.btn_cancel.config(state="disabled")
        m = modo_idioma()
        if err == "cancel":
            self.v["status"].set(ui_apilar(msg_idioma("Ejecución cancelada por el usuario")))
            return
        if err:
            messagebox.showerror(msg_ui("Error fatal"), msg_ui(err))
            self.v["status"].set(msg_ui("Error fatal"))
            return
        if ctx:
            resumen = msg_ui("Corrida terminada. Carpeta:") + " " + str(ctx.carpeta)
            self.v["status"].set(resumen)
            messagebox.showinfo(msg_ui("Completado"), resumen)

    # ------------------------------------------------------------------ resultados
    def _abrir_resultado(self):
        sel = self.tv_res.selection()
        if not sel:
            messagebox.showinfo(msg_ui("Resultados"), msg_ui("Seleccione un resultado primero."))
            return
        ruta = self.results_data.get(sel[0])
        if ruta and Path(ruta).exists():
            self._abrir_con_sistema(ruta)

    def _abrir_carpeta(self):
        if self.out_dir and Path(self.out_dir).exists():
            self._abrir_con_sistema(str(self.out_dir))

    @staticmethod
    def _abrir_con_sistema(ruta):
        try:
            if platform.system() == "Windows":
                os.startfile(ruta)  # noqa: S606
            elif platform.system() == "Darwin":
                import subprocess
                subprocess.Popen(["open", ruta])
            else:
                import subprocess
                subprocess.Popen(["xdg-open", ruta])
        except Exception:  # noqa: BLE001
            webbrowser.open("file://" + str(ruta))

    def _probar_llm(self):
        """[V1-L] Prueba real del motor: una llamada de chat mínima («Responde: OK»)."""
        class _CfgL:  # cfg mínima para la prueba sin iniciar una corrida
            llm = self.v["llm"].get()
            llm_api_key = self.v["llm_key"].get().strip()
            llm_api_url = self.v["llm_url"].get().strip()
            llm_modelo = self.v["llm_modelo"].get().strip()
        texto, err = llm_chat(_CfgL, "Eres un asistente de pruebas.", "Responde exactamente: OK",
                              max_tokens=12, timeout=30)
        if texto:
            messagebox.showinfo(msg_ui("Probar conexión"), msg_ui("Motor LLM listo: respuesta de prueba recibida."))
        else:
            messagebox.showwarning(msg_ui("Probar conexión"), msg_ui("El motor LLM no responde") + f"\n{err}")

    def _probar_embeddings(self):
        via, config = embeddings_disponibles(
            "api" if self.v["emb_prov"].get() not in ("ollama",) else "auto",
            self.v["emb_key"].get(), self.v["emb_url"].get().strip(),
            self.v["emb_modelo"].get().strip(), log=None)
        if via:
            messagebox.showinfo(msg_ui("Probar conexión"), msg_ui("Conexión correcta: vía disponible."))
        else:
            messagebox.showwarning(msg_ui("Probar conexión"),
                                   msg_ui("La vía no responde: se degradará a coseno TF-IDF."))

    def show_help(self):
        m = modo_idioma()
        texto = AYUDA_ES if m == "es" else (AYUDA_EN if m == "en" else AYUDA_EN + "\n\n" + AYUDA_ES)
        win = tk.Toplevel(self.root)
        win.title(msg_ui("Ayuda del detector de nichos"))
        win.geometry("860x560")
        txt = tk.Text(win, wrap="word")
        txt.pack(fill="both", expand=True, padx=8, pady=8)
        txt.insert("1.0", texto)
        txt.config(state="disabled")
        ttk.Button(win, text=msg_ui("Cerrar"), command=win.destroy).pack(pady=6)


UI_TAB_NAMES = {"tab_datos": ("Datos", "Data"), "tab_param": ("Parámetros", "Parameters"),
                "tab_prog": ("Progreso", "Progress"), "tab_res": ("Resultados", "Results"),
                "tab_log": ("Registro", "Log")}
UI_TEXTOS_TITULO = ("Detector de nichos de conocimiento (perfiles académicos)",
                    "Knowledge niche detector (academic profiles)")


def simpledialog_string(root, mensaje_es, mensaje_en=""):
    try:
        from tkinter import simpledialog
        m = modo_idioma()
        texto = mensaje_es if m == "es" else (mensaje_en or mensaje_es)
        if m == "bilingue" and mensaje_en and mensaje_en != mensaje_es:
            texto = f"{mensaje_en}\n{mensaje_es}"
        return simpledialog.askstring("nicho_pipeline", texto, parent=root)
    except Exception:  # noqa: BLE001
        return None


AYUDA_ES = """DETECTOR DE NICHOS DE CONOCIMIENTO · nicho_pipeline v""" + VERSION + """

QUÉ HACE
  Detecta el nicho de conocimiento de UN AUTOR a partir de varios perfiles de la misma persona,
  y el nicho de una INSTITUCIÓN a partir de varios de sus perfiles académicos. Calcula la mayor
  cantidad de estadísticas posible y entrega tablas y gráficas en un PDF y un Word guardados
  en una carpeta con nombre de la fecha (AAAA-MM-DD_HHMM_Nichos).

1) PESTAÑA DATOS
   · Tres opciones INDEPENDIENTES entre profesores (pestaña Datos / CLI): comparar autores
     (--comparar-autores), explorar áreas comunes/puntos de contacto sin comparar
     (--areas-comunes, T55) y tareas entre varios (--tareas-entre-varios, T54). Cada una:
     preguntar (defecto) | si | no; sin consola interactiva, «preguntar» = no, declarado.
     Puede no comparar y sí explorar áreas comunes y pedir tareas conjuntas.
   · Modo: «Un autor» fusiona todos los perfiles en una sola entidad; «Varios autores» desambigua
     por ORCID (ancla exacta) y por nombre+afiliación; «Instituciones» trata cada perfil/ID como
     institución; «Automático» infiere el tipo de cada perfil.
   · Pégue los perfiles en el cuadro de texto: sepárelos con líneas «----» o cabeceras «PERFIL:».
     Las líneas que son SOLO una URL se envían automáticamente a la adquisición.
   · Añada a la cola: ficheros .txt/.md, IDs de ORCID, IDs/URLs de OpenAlex (autor «A…» o institución
     «I…»), URLs de webs académicas, perfiles de GOOGLE ACADÉMICO, de ResearchGate y AU-IDs de
     Scopus (requiere clave).
   · HTML DE GOOGLE ACADÉMICO [v1.6.3]: botón «Añadir HTML de Google Académico…» (y carpeta):
     páginas de la búsqueda de autores de una universidad guardadas desde el navegador
     (Ctrl+S / Guardar como), útiles si Google bloquea al script. Añada también la URL de esa
     búsqueda institucional; sin ella se avisa y no se usan. CLI: --scholar-html FICHERO_O_CARPETA.
   · BIBLIOGRAFÍA EXPORTADA [v1.6.3]: botón «Añadir bibliografía BibTeX/RIS/CSV…» o CLI
     --bibliografia FICHERO… (también por extensión en --ficheros): cada fichero es un perfil
     autor con obras estructuradas (título, autores, año, revista, resumen, palabras clave, DOI
     y citas si el fichero las trae) para cronología, veredicto y tareas.
   · GOOGLE ACADÉMICO [v1.1]: se intenta la descarga directa del perfil; si Google la bloquea
     (CAPTCHA/403, habitual desde redes de servidores), el nombre del autor se resuelve con el ID
     (Wikidata → Bing → DuckDuckGo → pista de nombre) y el perfil se reconstruye con Semantic
     Scholar, Crossref y ORCID. Rellene la «Pista de nombre» si Google bloquea la resolución.
     Si al final no se obtiene ningún perfil, la corrida aborta con FALLO.txt y sugerencias.
   · LinkedIn NO se consulta: sus condiciones de uso no permiten el raspado automatizado; pegue su
     texto. ResearchGate puede bloquear (anti-bot 403): se avisa y se sugiere pegar el texto.

2) PESTAÑA PARÁMETROS
   · Clave Elsevier/Scopus y clave de embeddings (opcional; nunca se registran en el log).
   · MOTOR LLM [v1.2.0]: backend + API Key + URL del servicio + modelo, con botón de prueba real
     («Probar motor LLM»). Si el backend necesita clave y no está, el script la PIDE al iniciar.
     Alimenta las definiciones (T45) y los aportes (T46) del análisis cronológico; sin él, T43/T44
     estadísticas se generan igualmente. Locales recomendados: Ollama y LM Studio (sin clave).
   · Embeddings: auto → Ollama local → API (OpenAI/Gemini/Mistral/Voyage/Jina/Together/…) →
     sentence-transformers → degradación a coseno TF-IDF. Privacidad: a la API online viaja el
     texto del perfil (bloques de 8000 caracteres).
   · Top de términos por nicho, número de temas y carpeta de salida (vacío = junto al script).

3) EJECUCIÓN
   El árbol de Progreso muestra cada paso (adquisición, entidades, TF-IDF, nichos, temas,
   co-ocurrencia, similitud, embeddings, taxonomías, diversidad, evaluación del nicho, tablas,
   gráficas, informes). Al terminar: carpeta con la fecha con Informe_Nichos.docx,
   Informe_Nichos.pdf, Excel_Nichos.xlsx, Tablas/ (T01-T70 CSV), Graficas/ (PNG), LEEME.txt y
   ejecucion.log.

4) LECTURA DE RESULTADOS
   El nicho principal (T11) es el término con MAYOR SCORE = TF-IDF relativo (0,40) + CONSISTENCIA
   entre perfiles (0,35) + ESPECIFICIDAD (0,15) + informatividad del n-grama (0,10), con penalización
   de términos académicos genéricos y exclusión de los nombres propios de la entidad. T13 muestra en cuántos perfiles aparece cada término (la evidencia
   central del nicho). En instituciones, T32 marca la masa crítica (temas con varios autores).
   El VEREDICTO (T47) responde «¿posee realmente un nicho académico?» en los cuatro regímenes:
   continuidad (Callon + persistencia + Mann-Kendall), distinción (SI + divergencia) e impacto
   (citas); un dato ausente nunca cuenta como evidencia (se declara en las razones). T48 = nichos
   institucionales por masa crítica; T49 = consistencia entre perfiles del mismo autor; G23 = mapa
   de Callon.

LÍNEA DE COMANDOS
   python nicho_pipeline_v1.py --autor unico --orcid 0000-0002-1825-0097
   python nicho_pipeline_v1.py --autor varios --ficheros a.txt b.txt
   python nicho_pipeline_v1.py --autor unico --bibliografia mi_perfil.bib
   python nicho_pipeline_v1.py --urls "https://scholar.google.com/citations?view_op=search_authors&mauthors=universidad+de+Matanzas" --scholar-html carpeta_html
   python nicho_pipeline_v1.py --autor instituciones --openalex-institucion I123456789
   python nicho_pipeline_v1.py --urls "https://scholar.google.com/citations?user=zg5JCfwAAAAJ" --nombre-hint "Walfredo González Hernández"
   python nicho_pipeline_v1.py --idioma en --embeddings api --embeddings-proveedor openai ...
"""

AYUDA_EN = """KNOWLEDGE NICHE DETECTOR · nicho_pipeline v""" + VERSION + """

WHAT IT DOES
  Detects the knowledge niche of ONE AUTHOR from several profiles of the same person, and the niche
  of an INSTITUTION from several of its academic profiles. It computes as many statistics as possible
  and delivers tables and figures in a PDF and a Word report saved in a folder named after the date
  (YYYY-MM-DD_HHMM_Nichos).

1) DATA TAB
   · Three INDEPENDENT between-researcher options (Data tab / CLI): compare authors
     (--compare-authors), explore common areas/contact points without comparing
     (--common-areas, T55) and joint tasks (--joint-tasks, T54). Each: ask (default) |
     yes | no; without an interactive console, «ask» = no, declared in the outputs.
     You may skip comparison and still explore common areas and request joint tasks.
   · Mode: «Single author» merges all profiles into one entity; «Multiple authors» disambiguates by
     ORCID (exact anchor) and by name+affiliation; «Institutions» treats each profile/ID as an
     institution; «Automatic» infers the type of each profile.
   · Paste profiles into the text box: separate them with «----» lines or «PROFILE:» headers.
     Lines that are ONLY a URL are routed automatically to the acquisition.
   · Add to the queue: .txt/.md files, ORCID IDs, OpenAlex IDs/URLs (author «A…» or institution «I…»),
     URLs of academic webs, GOOGLE SCHOLAR profiles, ResearchGate profiles and Scopus AU-IDs (key
     required).
   · GOOGLE SCHOLAR HTML [v1.6.3]: «Add Google Scholar HTML…» button (and folder): pages of a
     university author search saved from the browser (Ctrl+S / Save as), useful if Google blocks
     the script. Also add that institutional search URL; without it you get a warning and the
     pages are not used. CLI: --scholar-html FILE_OR_FOLDER.
   · EXPORTED BIBLIOGRAPHY [v1.6.3]: «Add BibTeX/RIS/CSV bibliography…» button or CLI
     --bibliography FILE… (also by extension in --ficheros): each file is one author profile with
     structured works (title, authors, year, journal, abstract, keywords, DOI and citations if
     the file has them) for chronology, verdict and tasks.
   · GOOGLE SCHOLAR [v1.1]: the profile HTML download is attempted first; if Google blocks it
     (CAPTCHA/403, usual from datacenter networks), the author name is resolved from the ID
     (Wikidata → Bing → DuckDuckGo → name hint) and the profile is rebuilt with Semantic Scholar,
     Crossref and ORCID. Fill in the «Name hint» field if Google blocks the resolution. If no
     profile can be acquired at all, the run aborts with FALLO.txt and suggestions.
   · LinkedIn is NOT queried: its terms of use forbid automated scraping; paste its text.
     ResearchGate may block (anti-bot 403): you get a warning and a suggestion to paste the text.

2) PARAMETERS TAB
   · Elsevier/Scopus key and embeddings API key (optional; keys are never logged).
   · LLM ENGINE [v1.2.0]: backend + API Key + service URL + model, with a real test button
     («Probar motor LLM»). If the backend needs a key and it is missing, the script ASKS for it
     before running. It feeds the chronological definitions (T45) and contributions (T46); without
     it, the statistical T43/T44 are still produced. Local backends recommended: Ollama/LM Studio.
   · Embeddings: auto → local Ollama → API (OpenAI/Gemini/Mistral/Voyage/Jina/Together/…) →
     sentence-transformers → degradation to TF-IDF cosine. Privacy: the profile text travels to the
     online API (8000-character blocks).
   · Top terms per niche, number of themes and output folder (empty = next to the script).

3) EXECUTION
   The Progress tree shows every step (acquisition, entities, TF-IDF, niches, themes, co-occurrence,
   similarity, embeddings, taxonomies, diversity, niche assessment, tables, figures, reports). When
   done: dated folder with Informe_Nichos.docx, Informe_Nichos.pdf, Excel_Nichos.xlsx, Tablas/
   (T01-T70 CSV), Graficas/ (PNG), LEEME.txt and ejecucion.log.

4) READING RESULTS
   The main niche (T11) is the HIGHEST-SCORE term = relative TF-IDF (0.40) + CONSISTENCY across profiles
   (0.35) + SPECIFICITY (0.15) + n-gram informativeness (0.10), with generic academic terms penalized and
   the entity's own names excluded. T13
   shows how many profiles contain each term (the core niche evidence). In institutions mode, T32
   marks the critical mass (topics with several authors). The VERDICT (T47) answers «does the entity
   really have an academic niche?» across the four regimes: continuity (Callon + persistence +
   Mann-Kendall), distinction (SI + divergence) and impact (citations); missing data never counts as
   evidence (it is declared in the reasons). T48 = institutional niches by critical mass; T49 =
   consistency across the same author's profiles; G23 = Callon map.

COMMAND LINE
   python nicho_pipeline_v1.py --autor unico --orcid 0000-0002-1825-0097
   python nicho_pipeline_v1.py --autor varios --ficheros a.txt b.txt
   python nicho_pipeline_v1.py --autor instituciones --openalex-institucion I123456789
   python nicho_pipeline_v1.py --urls "https://scholar.google.com/citations?user=zg5JCfwAAAAJ" --nombre-hint "Walfredo González Hernández"
   python nicho_pipeline_v1.py --idioma en --embeddings api --embeddings-proveedor openai ...
"""



# ================================================================== [V1-I] UI_EXTRA
UI_ES_EN.update({
    "Pista de nombre para Google Académico (opcional):": "Name hint for Google Scholar (optional):",
    "Pegue primero el texto de los perfiles en el cuadro de la pestaña Datos.":
        "First paste the profile text into the box on the Data tab.",
    "Fuentes de perfiles": "Profile sources",
    "vía disponible": "route available",
})


# ================================================================== [V1-I] LÍNEA DE COMANDOS
def _argparse():
    ap = argparse.ArgumentParser(
        description=("Detector de nichos de conocimiento de autores e instituciones a partir de varios perfiles. "
                     "Sin argumentos abre la interfaz gráfica. Tablas T01-T70 (veredicto del nicho T47-T49, "
                     "ranking universitario por macroáreas e índice h T50-T53, índices/fuentes/cienciometría "
                     "ampliada T56-T64), gráficas, Word/PDF en dos partes (PARTE I en español y PARTE II en "
                     "inglés) y Excel en una carpeta con nombre de la fecha. Con solo --nombre «Nombre "
                     "Completo» busca al autor y captura todos sus artículos recuperables."),
        formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    ap.add_argument("--comparar-autores", "--compare-authors", default="preguntar",
                    choices=("preguntar", "si", "no", "ask", "yes"),
                    help="comparar autores entre sí (métricas relativas entre personas): "
                         "preguntar (defecto; sin consola interactiva = no) | si | no")
    ap.add_argument("--areas-comunes", "--common-areas", default="preguntar",
                    choices=("preguntar", "si", "no", "ask", "yes"),
                    help="explorar áreas comunes/puntos de contacto entre profesores (T55, sin "
                         "comparar ni rankear personas): preguntar (defecto) | si | no")
    ap.add_argument("--tareas-entre-varios", "--joint-tasks", default="preguntar",
                    choices=("preguntar", "si", "no", "ask", "yes"),
                    help="proponer tareas entre varios profesores (T54 conjuntas, independiente "
                         "de comparar): preguntar (defecto) | si | no")
    ap.add_argument("--autor", default="auto",
                    help="modo: unico (un autor, todos sus perfiles) | varios (varios autores) | instituciones | auto")
    ap.add_argument("--pegado", default="", help="texto de perfiles pegado en la línea de comandos (bloques «----»)")
    ap.add_argument("--ficheros", nargs="+", default=[],
                    help="ficheros .txt/.md con perfiles (un .bib/.ris/.csv/.tsv se lee como bibliografía)")
    ap.add_argument("--bibliografia", "--bibliography", nargs="+", default=[], metavar="FICHERO",
                    help="bibliografía exportada BibTeX/RIS/CSV (p. ej. de Google Académico o un gestor): "
                         "cada fichero es un perfil autor con obras estructuradas (título, autores, año, "
                         "revista, resumen, palabras clave, DOI y citas si el fichero las trae)")
    ap.add_argument("--nombre", "--name", action="append", default=[], metavar="NOMBRE_COMPLETO",
                    help="buscar autor SOLO por nombre completo (repetible): captura todos sus artículos "
                         "recuperables en OpenAlex, ORCID, Semantic Scholar, Crossref, Europe PMC y "
                         "Google Académico (directo), con desambiguación de homónimos declarada")
    ap.add_argument("--sin-buscar-autores", "--no-search-authors", action="store_true",
                    help="desactiva el enriquecimiento automático por búsqueda de perfiles pegados/"
                         "ficheros con nombre y sin obras fechadas (por defecto se busca y se declara)")
    ap.add_argument("--taxonomia", "--taxonomy", default="", metavar="FICHERO",
                    help="taxonomía 3 niveles propia JSON/CSV (área>subárea>especialidad); "
                         "sin ella se usa la incorporada bilingüe v1.6.5")
    ap.add_argument("--exportar-taxonomia", "--export-taxonomy", default="", metavar="FICHERO",
                    help="exporta la taxonomía activa a JSON/CSV y sale (para editarla)")
    ap.add_argument("--umbral-nicho-obras", "--niche-threshold-works", type=int, default=5,
                    help="mínimo de artículos en la especialidad L3 para declarar nicho (defecto 5)")
    ap.add_argument("--umbral-nicho-pct", "--niche-threshold-pct", type=float, default=10.0,
                    help="mínimo %% del corpus clasificado en la especialidad (defecto 10)")
    ap.add_argument("--umbral-nicho-anios", "--niche-threshold-years", type=int, default=3,
                    help="mínimo de años distintos con presencia (defecto 3)")
    ap.add_argument("--foto", "--photo", action="append", default=[], metavar="FICHERO",
                    help="foto de la persona aportada por el usuario (repetible, en el orden de los "
                         "autores); si no se aporta, se usa la foto pública del perfil accesible o se "
                         "declara «foto no disponible en las fuentes accesibles»")
    ap.add_argument("--orcid", nargs="+", default=[], help="IDs ORCID (0000-0000-0000-0000)")
    ap.add_argument("--openalex-autor", nargs="+", default=[], help="IDs de autor OpenAlex (A…) o ORCID")
    ap.add_argument("--openalex-institucion", nargs="+", default=[], help="IDs de institución OpenAlex (I…)")
    ap.add_argument("--urls", nargs="+", default=[],
                    help="URLs de webs académicas e institucionales, de Google Académico de AUTOR (citations?user=…) "
                         "o de BÚSQUEDA institucional (citations?view_op=search_authors&mauthors=…)")
    ap.add_argument("--informes", default=None,
        help="con varias entradas: separados, integrado, o grupos como 1+2,3 (si se omite, se pregunta)")
    ap.add_argument("--coautores", default="",
        help="nombres de coautores separados por «;» (se listan y salen del análisis temático)")
    ap.add_argument("--nombre-hint", default="",
                    help="pista de nombre del autor para resolver un perfil de Google Académico cuando Google bloquea el acceso")
    ap.add_argument("--researchgate", nargs="+", default=[], help="URLs o slugs de ResearchGate (puede bloquear 403)")
    ap.add_argument("--scopus-autor", nargs="+", default=[], help="AU-IDs de Scopus (requiere --scopus-key)")
    ap.add_argument("--scopus-key", default=os.environ.get("ELSEVIER_API_KEY", ""), help="clave Elsevier (o ELSEVIER_API_KEY)")
    ap.add_argument("--linkedin", nargs="+", default=[], help="solo genera el aviso de descarte (condiciones de uso)")
    ap.add_argument("--output", default="", help="carpeta padre de resultados (vacío: junto al script)")
    ap.add_argument("--idioma", "--lang", default=os.environ.get("NICHOS_IDIOMA", "bilingue"),
                    help="idioma de mensajes e informes: bilingue | es | en")
    ap.add_argument("--top", type=int, default=25, help="términos por nicho")
    ap.add_argument("--temas", type=int, default=4, help="número de temas del corpus")
    ap.add_argument("--embeddings", default="ninguno", choices=("auto", "ollama", "api", "st", "ninguno"),
                    help="vía de embeddings (degrada a TF-IDF si falla)")
    ap.add_argument("--embeddings-proveedor", default="openai",
                    help="proveedor de la vía API: openai|gemini|mistral|voyage|jina|together|openrouter|huggingface|lmstudio|personalizado")
    ap.add_argument("--embeddings-api-url", default="", help="URL base de la API de embeddings (vacío: la del catálogo)")
    ap.add_argument("--embeddings-api-key", default=os.environ.get("EMBEDDINGS_API_KEY", os.environ.get("OPENAI_API_KEY", "")),
                    help="clave de la API de embeddings (o EMBEDDINGS_API_KEY/OPENAI_API_KEY)")
    ap.add_argument("--embeddings-modelo", default="", help="modelo de embeddings (vacío: el del catálogo)")
    ap.add_argument("--listar-proveedores-embeddings", action="store_true", help="muestra el catálogo y sale")
    ap.add_argument("--llm", default=os.environ.get("NICHOS_LLM", "ninguno"),
                    help="motor LLM opcional del análisis cronológico: ninguno|ollama|lmstudio|groq|openrouter|gemini|"
                         "anthropic|cerebras|nvidia|sambanova|mistral|together|xai (definiciones T45 y aportes T46)")
    ap.add_argument("--api-key", default=os.environ.get("NICHOS_API_KEY", ""),
                    help="API Key del motor LLM (o NICHOS_API_KEY o la variable del proveedor, p. ej. GROQ_API_KEY); "
                         "si falta y la consola lo permite, el script la PIDE por teclado")
    ap.add_argument("--api-url", default="", help="URL del servicio LLM (vacío: la del catálogo; p. ej. http://localhost:11434)")
    ap.add_argument("--modelo", default="", help="modelo del motor LLM (vacío: el del catálogo del backend)")
    ap.add_argument("--selftest", action="store_true", help="ejecuta las pruebas internas y sale")
    ap.add_argument("--tope-investigadores", type=int, default=40,
                    help="universidades: investigadores con perfil unificado profundo (GS+ORCID+RG); "
                         "0 = todos; la LISTA COMPLETA (T50) se recorre siempre en todas las páginas")
    ap.add_argument("--tope-paginas-scholar", type=int, default=50,
                    help="universidades: páginas máximas de la búsqueda de autores de Google Académico (10 autores/página)")
    ap.add_argument("--sin-unificar", action="store_true",
                    help="universidades: desactiva la unificación de perfiles GS/RG/ORCID y el ranking por áreas")
    ap.add_argument("--scholar-html", nargs="+", default=[], metavar="FICHERO_O_CARPETA",
                    help="universidades: páginas HTML de la búsqueda de autores de Google Académico GUARDADAS "
                         "desde el navegador (Guardar como…). Da la lista completa aunque Google bloquee el "
                         "script; admite varios ficheros o una carpeta")
    ap.add_argument("--verificar-afiliacion", default="estricta", choices=("estricta", "relajada", "ninguna"),
                    help="universidades: los candidatos ORCID solo reciben perfil profundo si su registro "
                         "declara la universidad (employments/educations, variantes ES/EN). «relajada» los "
                         "acepta todos; «ninguna» también omite la verificación")
    ap.add_argument("--sondeo-orcid", type=int, default=250,
                    help="universidades: candidatos ORCID cuyas obras se cuentan Y cuya afiliación se "
                         "verifica (2 peticiones baratas por persona) para elegir los perfiles profundos; "
                         "0 = sin sondeo")
    return ap


def _listar_proveedores():
    print("Catálogo de proveedores de embeddings (fechado " + FEC_DOC + ") / Embeddings provider catalog:")
    for nombre, p in PROVEEDORES_EMB.items():
        gratis = "gratis" if p.get("gratis") is True else (str(p.get("gratis")) if p.get("gratis") else "pago")
        print(f"  {nombre:<14} tipo={p['tipo']:<7} gratis={gratis:<8} modelo={p['modelo'] or '(personalizado)':<44} {p['nota']}")


_PREGUNTA_INFORMES = ("Hay {n} entradas. Elija cuáles van JUNTAS en un mismo informe y cuáles APARTE.\n"
                      "Lo que va aparte no se mezcla ni se compara (la «distinción» de una persona sola puede "
                      "quedar sin evaluar).")


_PAT_FLECHA = re.compile(r"\s*(?:-{1,3}>|=>|→)\s*")


def normalizar_entradas(cfg):
    """[v1.6.0] Admite «URL --> Nombre» (también en líneas pegadas) y devuelve una Cfg con las URL
    limpias y, para los perfiles personales, el nombre como pista (en el orden de las URL)."""
    brutas, resto = list(cfg.urls or []), []
    for linea in str(cfg.pegado_texto or "").split("\n"):
        (brutas if re.match(r"\s*https?://\S+\s*(?:-{1,3}>|=>|→)", linea) else resto).append(linea)
    if not any(_PAT_FLECHA.search(str(u)) for u in brutas):
        return cfg
    urls, nombres = [], {}
    for trozo in _partir_urls(brutas):
        partes = _PAT_FLECHA.split(trozo, maxsplit=1)
        u = partes[0].strip().rstrip(",;")
        if u not in urls:
            urls.append(u)
        if len(partes) > 1:
            nombres[u] = partes[1].strip(" ,;.")
    perfiles = [u for u in urls if _es_url_scholar(u)]
    previas = [x.strip() for x in str(cfg.nombre_hint or "").split(";")]
    pistas = [nombres.get(u) or (previas[i] if i < len(previas) else "") for i, u in enumerate(perfiles)]
    return dataclasses.replace(cfg, urls=urls, pegado_texto="\n".join(resto).strip(),
                               nombre_hint=";".join(pistas) if any(pistas) else "")


def dividir_entradas(cfg):
    """[v1.5.5] Una configuración por cada entrada (pura): [(etiqueta, Cfg), …]. Cada URL, fichero,
    bloque pegado o identificador cuenta, aunque se escriban varios juntos en la misma opción."""
    vacio = dict(pegado_texto="", ficheros=[], bibliografia=[], nombres=[], fotos=[], orcid=[],
                 openalex_autor=[], openalex_institucion=[],
                 urls=[], researchgate=[], scopus_autor=[], linkedin=[], scholar_html=[], nombre_hint="",
                 carpeta_diag=None)
    sal = []

    def nueva(etiqueta, **campos):
        sal.append((etiqueta, dataclasses.replace(cfg, **dict(vacio, **campos))))

    cfg = normalizar_entradas(cfg)
    texto, pegadas = _separar_urls_pegadas(cfg.pegado_texto) if (cfg.pegado_texto or "").strip() else ("", [])
    for i, bloque in enumerate(parse_bloques_pegado(texto), 1):
        nueva("Texto pegado: " + _nombre_de_bloque(bloque, str(i)), pegado_texto=bloque)
    for ruta in cfg.ficheros or []:
        nueva("Fichero: " + Path(ruta).name, ficheros=[ruta])
    for ruta in getattr(cfg, "bibliografia", None) or []:
        nueva("Bibliografía: " + Path(ruta).name, bibliografia=[ruta])
    _fotos = list(getattr(cfg, "fotos", None) or [])
    for i, nombre in enumerate(getattr(cfg, "nombres", None) or []):
        nueva("Nombre: " + str(nombre), nombres=[nombre],
              fotos=[_fotos[i]] if i < len(_fotos) else [])
    # [v1.6.3] páginas HTML de Scholar sin URL institucional: entrada propia para que el
    # plan la incluya y la adquisición avise qué falta (antes se perdían en silencio)
    _urls_todas = _partir_urls(list(cfg.urls or []) + list(pegadas))
    if (cfg.scholar_html or []) and not any(_es_url_scholar_busqueda(u) for u in _urls_todas):
        nueva("HTML Google Académico: " + ", ".join(Path(str(r)).name for r in cfg.scholar_html),
              scholar_html=list(cfg.scholar_html or []))
    urls = _partir_urls(list(cfg.urls or []) + list(pegadas))
    for u in urls:
        consulta = _es_url_scholar_busqueda(u)
        if consulta:
            nueva("URL universidad: " + consulta, urls=[u], scholar_html=list(cfg.scholar_html or []))
        else:
            es_gs = _es_url_scholar(u)
            pista = _pista_para(u, urls, cfg.nombre_hint) if es_gs else ""
            etiqueta = ("URL persona: " + (pista or es_gs)) if es_gs else "URL: " + u.rstrip("/").split("/")[-1]
            nueva(etiqueta, urls=[u], nombre_hint=pista)
    for campo, rotulo in (("orcid", "ORCID"), ("openalex_autor", "OpenAlex autor"),
                          ("openalex_institucion", "OpenAlex institución"),
                          ("researchgate", "ResearchGate"), ("scopus_autor", "Scopus")):
        for valor in getattr(cfg, campo) or []:
            for x in re.split(r"[,;\s]+", str(valor).strip()):
                if x:
                    nueva(f"{rotulo}: {x}", **{campo: [x]})
    return sal


def leer_grupos(eleccion, n):
    """[v1.5.5] «separados», «integrado» o «1+2,3» → lista de grupos de posiciones 0…n-1 (pura).
    «+» junta, «,» separa; lo que no se nombra va solo. None si la elección no es válida."""
    e = str(eleccion or "").strip().lower().replace(" ", "")
    if e in ("separados", "s"):
        return [[i] for i in range(n)]
    if e in ("integrado", "t", "todo"):
        return [list(range(n))]
    if not re.fullmatch(r"\d+(\+\d+)*(,\d+(\+\d+)*)*", e):
        return None
    grupos = [[int(x) - 1 for x in g.split("+")] for g in e.split(",")]
    usados = [i for g in grupos for i in g]
    if len(usados) != len(set(usados)) or any(i < 0 or i >= n for i in usados):
        return None
    grupos += [[i] for i in range(n) if i not in usados]
    return sorted((sorted(g) for g in grupos), key=lambda g: g[0])


def _unir_configuraciones(cfgs):
    """Une las entradas de un mismo grupo en una sola configuración (pura)."""
    if len(cfgs) == 1:
        return cfgs[0]
    campos = {c: [x for cfg in cfgs for x in (getattr(cfg, c) or [])] for c in
              ("ficheros", "bibliografia", "nombres", "fotos", "orcid", "openalex_autor",
               "openalex_institucion", "urls", "researchgate", "scopus_autor")}
    paginas = list(dict.fromkeys(x for c in cfgs for x in (c.scholar_html or [])))
    pistas = [c.nombre_hint for c in cfgs if c.urls and _es_url_scholar(c.urls[0])]
    return dataclasses.replace(
        cfgs[0], **campos, preguntar_candidato=getattr(cfgs[0], "preguntar_candidato", None),
        scholar_html=paginas, nombre_hint=";".join(pistas) if any(pistas) else "",
        pegado_texto="\n----\n".join(c.pegado_texto for c in cfgs if c.pegado_texto))


def planificar_informes(cfg, preguntar=None):
    """[v1.5.5] [(etiqueta, Cfg), …] según lo que el usuario quiera junto y aparte. Sin elección y
    sin forma de preguntar → todo separado. Lista vacía = cancelado. ValueError = elección no válida."""
    partes = dividir_entradas(cfg)
    if len(partes) <= 1:
        return [("", cfg)]
    etiquetas = [e for e, _ in partes]
    eleccion = (cfg.informes or "").strip() or (preguntar(etiquetas) if preguntar else "separados")
    if not eleccion:
        return []
    grupos = leer_grupos(eleccion, len(partes))
    if grupos is None:
        lista = "\n".join(f"  {i}. {e}" for i, e in enumerate(etiquetas, 1))
        raise ValueError(f"Elección de informes no válida: «{eleccion}». Entradas:\n{lista}")
    if len(grupos) == 1:
        return [("", cfg)]
    base = Path(cfg.output) if cfg.output else Path.cwd()
    raiz = base / f"{cfg.t_inicio:%Y-%m-%d_%H%M}_Informes_separados"
    plan = []
    for i, grupo in enumerate(grupos, 1):
        etiqueta = " + ".join(etiquetas[j] for j in grupo)
        c = _unir_configuraciones([partes[j][1] for j in grupo])
        nombre = "_y_".join(etiquetas[j].partition(": ")[2] for j in grupo)
        # Parche de compatibilidad Python 3.11 (ejecutables): la
        # f-string original llevaba una barra invertida dentro de la
        # expresión (PEP 701, solo 3.12+); comportamiento idéntico.
        seguro = re.sub(r"[^\w\-]+", "_", nombre).strip("_")[:60] \
            or "entrada"
        c.output = str(raiz / f"{i:02d}_{seguro}")
        plan.append((etiqueta, c))
    return plan


def _preguntar_consola(etiquetas):
    """Muestra las entradas numeradas y pregunta; sin consola interactiva las deja separadas."""
    for i, e in enumerate(etiquetas, 1):
        print(f"  {i}. {e}")
    if not (sys.stdin and getattr(sys.stdin, "isatty", lambda: False)()):
        print("No se indicó --informes: se genera un informe para cada entrada.")
        return "separados"
    print(_PREGUNTA_INFORMES.format(n=len(etiquetas)))
    print("  Junte con «+» y separe con «,». Ejemplo: 1+2,3   (s = todo separado, t = todo junto)")
    while True:
        r = input("  Informes: ").strip()
        if leer_grupos(r, len(etiquetas)) is not None:
            return r
        print("  No válido: use cada número una sola vez, entre 1 y", len(etiquetas))


def main(argv=None):
    args = _argparse().parse_args(argv)
    fijar_idioma(args.idioma, "CLI")
    if args.listar_proveedores_embeddings:
        _listar_proveedores()
        return 0
    if getattr(args, "exportar_taxonomia", ""):
        print(exportar_taxonomia3(args.exportar_taxonomia))
        return 0
    if getattr(args, "taxonomia", ""):
        _n_tax, _err_tax = cargar_taxonomia3(args.taxonomia)
        print(f"Taxonomía 3 niveles cargada: {_n_tax} especialidades"
              + (f" ({_err_tax})" if _err_tax else "") + " / 3-level taxonomy loaded")
        if not _n_tax:
            return 2
    if args.selftest:
        return _selftest()
    tiene_fuente = any([args.pegado.strip(), args.ficheros, getattr(args, "bibliografia", []),
                        getattr(args, "nombre", []), args.orcid,
                        args.openalex_autor, args.openalex_institucion, args.urls, args.researchgate,
                        args.scopus_autor, args.linkedin, getattr(args, "scholar_html", [])])
    if not tiene_fuente:
        try:
            abrir_gui()
            return 0
        except RuntimeError as e:
            print(msg_idioma(f"Error: {e}"))
            return 2
    cfg = Cfg(comparar_autores=normalizar_comparar_autores(args.comparar_autores),
              explorar_areas_comunes=normalizar_comparar_autores(args.areas_comunes),
              tareas_entre_varios=normalizar_comparar_autores(args.tareas_entre_varios),
              coautores=[x for x in args.coautores.split(";") if x.strip()], autor=tipo_autor_modo(args.autor), pegado_texto=args.pegado, ficheros=args.ficheros,
              bibliografia=list(getattr(args, "bibliografia", []) or []),
              nombres=[x.strip() for x in (getattr(args, "nombre", []) or []) if str(x).strip()],
              buscar_autores=not bool(getattr(args, "sin_buscar_autores", False)),
              fotos=list(getattr(args, "foto", []) or []), taxonomia=str(getattr(args, "taxonomia", "") or ""),
              umbral_nicho_obras=int(getattr(args, "umbral_nicho_obras", 5) or 5),
              umbral_nicho_pct=float(getattr(args, "umbral_nicho_pct", 10.0) or 10.0),
              umbral_nicho_anios=int(getattr(args, "umbral_nicho_anios", 3) or 3),
              orcid=args.orcid, openalex_autor=args.openalex_autor, openalex_institucion=args.openalex_institucion,
              urls=args.urls, researchgate=args.researchgate, scopus_autor=args.scopus_autor,
              scopus_key=args.scopus_key, linkedin=args.linkedin, output=args.output,
              nombre_hint=(getattr(args, "nombre_hint", "") or "").strip(),
              top=max(5, min(60, args.top)), temas=max(2, min(8, args.temas)), embeddings=args.embeddings,
              embeddings_proveedor=args.embeddings_proveedor, embeddings_api_url=args.embeddings_api_url,
              embeddings_api_key=args.embeddings_api_key, embeddings_modelo=args.embeddings_modelo,
              llm=args.llm, llm_api_key=args.api_key, llm_api_url=args.api_url, llm_modelo=args.modelo,
              tope_investigadores=max(0, int(getattr(args, "tope_investigadores", 40) or 0)),
              tope_paginas_scholar=max(1, int(getattr(args, "tope_paginas_scholar", 50) or 50)),
              sondeo_orcid=max(0, int(getattr(args, "sondeo_orcid", 250) or 0)),
              sin_unificar=bool(getattr(args, "sin_unificar", False)),
              scholar_html=list(getattr(args, "scholar_html", []) or []),
              verificar_afiliacion=str(getattr(args, "verificar_afiliacion", "estricta") or "estricta"))
    # [V1-L] el script PIDE la API Key del motor LLM si falta y hay consola interactiva
    _conf_llm = llm_resolver(cfg)
    if _conf_llm and _conf_llm["necesita_clave"] and not _conf_llm["clave"]:
        _pide = bool(sys.stdin) and getattr(sys.stdin, "isatty", lambda: False)()
        if _pide:
            try:
                import getpass
                _clave = getpass.getpass(msg_idioma(
                    f"API Key para el motor LLM «{_conf_llm['backend']}» "
                    "(entrada oculta; Enter para continuar sin análisis LLM): ")).strip()
                if _clave:
                    cfg.llm_api_key = _clave
            except Exception:  # noqa: BLE001
                pass
            _conf_llm = llm_resolver(cfg)
            if _conf_llm and not _conf_llm["clave"]:
                print(msg_idioma("Sin API Key: T45 (definiciones) y T46 (aportes) se omiten; "
                                 "la cronología estadística T43/T44 se genera igualmente."))
        else:
            print(msg_idioma(f"Aviso: sin API Key para «{_conf_llm['backend']}» (use --api-key o NICHOS_API_KEY): "
                             "el análisis LLM (T45/T46) se omitirá."))
    # [v1.6.4] desambiguación interactiva: si hay consola, se pregunta ante ambigüedad real
    if sys.stdin and getattr(sys.stdin, "isatty", lambda: False)():
        def _preguntar_candidato(nombre, candidatos):
            print(texto_idioma(f"Ambigüedad al buscar «{nombre}»: elija el candidato correcto:",
                               f"Ambiguity searching «{nombre}»: choose the right candidate:"))
            for i, c in enumerate(candidatos, 1):
                print(f"  {i}. {c.get('nombre')} ({c.get('id') or 's/id'}, "
                      f"score {_fmt_num(c.get('score'), 2)}; {'; '.join(c.get('motivos') or [])})")
            try:
                r = input("  Número / Number [1]: ").strip()
                return int(r) - 1 if r.isdigit() else 0
            except Exception:  # noqa: BLE001
                return 0
        cfg.preguntar_candidato = _preguntar_candidato
    cfg.informes = args.informes or ""
    try:
        plan = planificar_informes(cfg, preguntar=_preguntar_consola)
    except ValueError as e:
        print(e)
        return 2
    codigo = 0
    for i, (etiqueta, c) in enumerate(plan, 1):
        if len(plan) > 1:
            print(f"\n=== Informe {i} de {len(plan)}: {etiqueta} ===")
        codigo = max(codigo, _correr_cli(c))
    return codigo


def _preguntar_opcion_consola(clave):
    preguntas = {
        "comparar_autores": ("¿Comparar a los autores entre sí (métricas relativas entre personas)? [s/N] ",
                             "Compare the authors with each other (relative metrics between people)? [y/N] "),
        "explorar_areas_comunes": ("¿Explorar áreas comunes / puntos de contacto entre profesores "
                                   "(sin comparar ni rankear personas)? [s/N] ",
                                   "Explore common areas / contact points among researchers "
                                   "(without comparing or ranking people)? [y/N] "),
        "tareas_entre_varios": ("¿Proponer tareas entre varios profesores (T54 conjuntas)? [s/N] ",
                                "Propose joint tasks among researchers (T54)? [y/N] ")}
    es, en = preguntas.get(clave, preguntas["comparar_autores"])
    try:
        return input(texto_idioma(es, en)).strip().lower() in ("s", "si", "sí", "y", "yes")
    except Exception:  # noqa: BLE001
        return False


def _correr_cli(cfg):
    """Una corrida completa desde la línea de comandos, con su resumen."""
    t0 = time.time()
    _interactiva = bool(sys.stdin) and getattr(sys.stdin, "isatty", lambda: False)()
    pl = Pipeline(cfg, preguntar_opcion=_preguntar_opcion_consola if _interactiva else None)
    try:
        pl.run()
    except Cancelled:
        return 1
    except Exception as e:  # noqa: BLE001
        pl.log(f"Error fatal: {type(e).__name__}: {e}", "error")
        return 1
    ctx = pl.ctx
    n_tab = sum(1 for t in ctx.tablas if t["tab"] and t["tab"]["filas"])
    n_fig = sum(1 for g in ctx.graficas if g.get("path"))
    nicho1 = ctx.grupos_nicho.get(0, [("", [], 0.0)])
    resumen_es = (f"Corrida terminada en {time.time() - t0:.1f} s · carpeta: {ctx.carpeta} · "
                  f"{len(ctx.perfiles)} perfiles · {len(ctx.entidades)} entidades · {n_tab} tablas · {n_fig} gráficas · "
                  f"{len(pl.errors)} errores internos")
    resumen_en = (f"Run finished in {time.time() - t0:.1f} s · folder: {ctx.carpeta} · "
                  f"{len(ctx.perfiles)} profiles · {len(ctx.entidades)} entities · {n_tab} tables · {n_fig} figures · "
                  f"{len(pl.errors)} internal errors")
    nd = _nicho_demostrado(ctx)
    if nd:
        resumen_es += f" · Nicho principal: «{nd[1]}»"
        resumen_en += f" · Main niche: «{nd[1]}»"
    else:
        resumen_es += " · Ningún nicho demostrado todavía"
        resumen_en += " · No niche demonstrated yet"
    print(texto_idioma(resumen_es, resumen_en))
    return 0 if not pl.errors else 0   # los errores internos de paso no cambian el código de salida


# ================================================================== [V1-V] SELFTEST
def _ctx_sintetico():
    """Contexto de análisis sintético para el selftest y las pruebas de entregables."""
    cfg = Cfg(autor="varios", comparar_autores="si", explorar_areas_comunes="si",
              tareas_entre_varios="si", t_inicio=datetime(2026, 12, 26, 12, 0))
    txt_m1 = ("Nombre: María Pérez\nAfiliaciones: Universidad Central (profesora titular, 2010)\n"
              "Palabras clave: aprendizaje automático; minería de datos; redes neuronales\n"
              "Obras (4): Deep learning para minería de datos | Redes neuronales convolucionales aplicadas a imágenes | "
              "Aprendizaje automático en salud | Minería de texto con redes neuronales\n"
              "Resúmenes: investigamos aprendizaje automático y redes neuronales para minería de datos clínica. "
              "Los modelos de deep learning mejoran la detección temprana en imágenes médicas.")
    txt_m2 = ("PERFIL: María Pérez\nBiografía: profesora titular de informática; investigación en aprendizaje automático "
              "y minería de datos desde 2010; interesada en redes neuronales y deep learning aplicados a salud.\n"
              "Afiliaciones: Universidad Central\nObras (3): Aprendizaje automático para series temporales | "
              "Minería de datos clínica con deep learning | Redes neuronales recurrentes")
    txt_j1 = ("Nombre: Juan López\nAfiliaciones: Universidad Norte (ingeniería civil)\n"
              "Palabras clave: estructuras; hormigón; puentes; geotecnia\n"
              "Obras (3): Diseño de estructuras de hormigón armado | Puentes de hormigón pretensado | "
              "Análisis geotécnico de cimentaciones\n"
              "Resúmenes: estructuras de hormigón y puentes; modelización geotécnica de cimentaciones y túneles.")
    txt_i1 = ("Institución: Universidad Central\nPaís: ES\nConceptos: Informática (90); Inteligencia artificial (72); "
              "Minería de datos (61)\nAutores (3): María Pérez; Ana Ruiz; Carlos Vidal\n"
              "Líneas de María Pérez: inteligencia artificial; aprendizaje automático; minería de datos\n"
              "Líneas de Ana Ruiz: visión por computador; redes neuronales\n"
              "Obras recientes (3): Aprendizaje automático federado | Minería de datos en salud pública | "
              "Ética de la inteligencia artificial")
    ps = []
    for fuente, etiqueta, texto in (("pegado", "María Pérez", txt_m1), ("orcid", "María Pérez", txt_m2),
                                    ("pegado", "Juan López", txt_j1), ("openalex_institucion", "Universidad Central", txt_i1)):
        p = Perfil(fuente=fuente, etiqueta=etiqueta, texto=texto, tipo="institucion" if fuente == "openalex_institucion" else "autor",
                   nombre_detectado=etiqueta, estado="ok", idioma="es")
        if fuente == "orcid":
            p.orcid = "0000-0002-1234-5678"
        ps.append(p)
    # [V1-C] obras fechadas para la cronología (con un duplicado para probar la deduplicación)
    ps[0].obras = [("Deep learning para minería de datos", "2015", "Revista IA", 12),
                   ("Redes neuronales convolucionales aplicadas a imágenes", "2017", "Visión", 8),
                   ("Aprendizaje automático en salud", "2019", "Salud Digital", 15),
                   ("Minería de texto con redes neuronales", "2020", "Revista IA", 9),
                   ("Aprendizaje automático para series temporales", "2021", "Series", 5),
                   ("Minería de datos clínica con deep learning", "2022", "Salud Digital", 7),
                   ("Redes neuronales recurrentes", "2023", "Revista IA", 4)]
    ps[1].obras = [("Deep learning para minería de datos", "2015", "Revista IA", 12),
                   ("Aprendizaje automático federado", "2024", "IA", 2)]
    ps[2].obras = [("Diseño de estructuras de hormigón armado", "2016", "Estructuras", 6),
                   ("Puentes de hormigón pretensado", "2018", "Puentes", 9),
                   ("Análisis geotécnico de cimentaciones", "2019", "Geotecnia", 4),
                   ("Modelización de puentes mixtos", "2021", "Puentes", 3),
                   ("Monitorización estructural de puentes", "2023", "Estructuras", 2)]
    ps[3].obras = [("Aprendizaje automático federado", "2023", "IA", 1),
                   ("Minería de datos en salud pública", "2024", "Salud", 1),
                   ("Ética de la inteligencia artificial", "2025", "Ética", 1)]
    ctx = Contexto(cfg)
    ctx.perfiles = ps
    ctx.entidades, ctx.asignacion = agrupar_entidades(ps, "varios", log=None)
    ctx.por_entidad = {i: [p for p in ps if ctx.asignacion.get(p.uid) == i] for i in range(len(ctx.entidades))}
    ctx.docs_tokens = [tokenizar(_tema(p)) for p in ps]
    for toks in ctx.docs_tokens:
        todos = toks + ngramas(toks, 2) + ngramas(toks, 3)
        ctx.vocab_global.update(todos)
        ctx.docs_global.update(set(todos))
    for eid, pss in ctx.por_entidad.items():
        ctx.nichos_ent[eid] = nichos_de_entidad(pss, len(ps), tope=25)
        ctx.grupos_nicho[eid] = agrupar_nichos(ctx.nichos_ent[eid], pss)
    ctx.temas_via, ctx.temas = temas_documentos(ctx.docs_tokens, k=3)
    frec = Counter()
    for toks in ctx.docs_tokens:
        frec.update(set([t for t in toks if len(t) >= 5]) | set(ngramas(toks, 2)))
    top = [t for t, f in _mc_det(frec) if f >= 2][:10]
    if len(top) >= 3:
        ctx.cooc_terms, ctx.cooc_mat = matriz_coocurrencia(ctx.docs_tokens, top)
    if len(ps) >= 2:
        ctx.jac_mat = jaccard_matriz([set(toks) for toks in ctx.docs_tokens])
        ctx.sim_mat = [[0.5] * len(ps) for _ in ps]
        for i in range(len(ps)):
            ctx.sim_mat[i][i] = 1.0
    for eid in ctx.por_entidad:
        ctx.unesco[eid] = mapear_taxonomia([(f["termino"], f["score"]) for f in ctx.nichos_ent[eid]], "unesco")
        ctx.fr[eid] = mapear_taxonomia([(f["termino"], f["score"]) for f in ctx.nichos_ent[eid]], "fr")
    for p, toks in zip(ps, ctx.docs_tokens):
        frecp = Counter(toks)
        r = riqueza_lexica(toks)
        ctx.div_perfil[p.uid] = dict(**r, shannon=shannon(list(frecp.values())),
                                     simpson=simpson(list(frecp.values())), gini=gini_simpson(list(frecp.values())))
    ctx.errores.append(("adquisición", "ORCID 0000-0000-0000-0000", "HTTP 429", "error"))
    return ctx


def _selftest():
    """[V1-V] Pruebas internas: OK / omitidas (motivo) / fallidas. Código de salida 1 solo si hay fallidas."""
    ok, omitidas, fallidas = 0, [], []

    def chk(nombre, fn):
        nonlocal ok
        try:
            fn()
            ok += 1
            print(f"  OK       {nombre}")
        except Exception as e:  # noqa: BLE001
            fallidas.append(nombre)
            print(f"  FALLIDA  {nombre}: {type(e).__name__}: {e}")

    print("Selftest nicho_pipeline v" + VERSION)
    print("=" * 70)

    def igual(a, b, msg=""):
        if a != b:
            raise AssertionError(f"{msg} {a!r} != {b!r}" if msg else f"{a!r} != {b!r}")

    def verdadero(v, msg=""):
        if not v:
            raise AssertionError(msg or "se esperaba verdadero")

    # --- motor bilingüe [V1-I]
    def t_bilingue():
        fijar_idioma("bilingue", "selftest")
        igual(texto_idioma("Hola", "Hello"), "Hola ‖ Hello")
        igual(texto_idioma_ui("Hola", "Hello"), "Hola\nHello")
        igual(ui_apilar("Hola ‖ Hello"), "Hola\nHello")
    chk("bilingue: texto_idioma español primero y apilado UI [v1.6.4]", t_bilingue)

    def t_es():
        fijar_idioma("es", "selftest")
        igual(texto_idioma("Hola", "Hello"), "Hola")
        fijar_idioma("bilingue", "selftest")
    chk("es: texto_idioma devuelve el español intacto", t_es)

    def t_msg_idempotente():
        fijar_idioma("bilingue", "selftest")
        t1 = msg_idioma("Informe Word generado")
        verdadero(" ‖ " in t1, "debe contener el separador")
        igual(msg_idioma(t1), t1, "idempotente")
    chk("msg_idioma idempotente", t_msg_idempotente)

    def t_msg_dinamico():
        fijar_idioma("bilingue", "selftest")
        t1 = msg_idioma("ORCID 0000-0002-1825-0097 adquirido: María Pérez (1234 caracteres)")
        verdadero("ORCID 0000-0002-1825-0097 acquired: María Pérez (1234 characters)" in t1, t1)
    chk("msg_idioma traduce mensajes con datos dinámicos", t_msg_dinamico)

    def t_msg_reserva():
        fijar_idioma("bilingue", "selftest")
        original = "Mensaje sin patrón de traducción xyzzy"
        igual(msg_idioma(original), original, "sin traducción: reserva el original")
        fijar_idioma("en", "selftest")
        igual(msg_idioma(original), original, "en sin patrón: reserva el original")
        fijar_idioma("bilingue", "selftest")
    chk("msg_idioma reserva honesta cuando no hay patrón", t_msg_reserva)

    def t_mc_det():
        igual(_mc_det({"b": 2, "a": 2, "c": 3}), [("c", 3), ("a", 2), ("b", 2)])
    chk("_mc_det desempate determinista alfabético", t_mc_det)

    def t_ui_sano():
        for k, v in UI_ES_EN.items():
            verdadero(isinstance(k, str) and k.strip(), f"clave vacía en UI_ES_EN")
            verdadero(isinstance(v, str) and v.strip(), f"valor vacío para {k!r}")
    chk("UI_ES_EN sin claves ni valores vacíos", t_ui_sano)

    # --- NLP [V1-A]
    def t_tokenizar():
        toks = tokenizar("Redes neuronales y minería de DATOS, 2024")
        verdadero("neuronal" in toks and "minería" in toks, toks)
        verdadero("y" not in toks and "de" not in toks and "2024" not in toks, toks)
    chk("tokenizar elimina stopwords y dígitos (con lemas)", t_tokenizar)

    def t_lema():
        igual(_lema_simple("conocimientos"), "conocimiento")
        igual(_lema_simple("models"), "model")
        igual(_lema_simple("redes"), "red")           # ES: -es tras consonante
        igual(_lema_simple("puentes"), "puente")      # ES: -tes quita la s
        igual(_lema_simple("variables"), "variable")  # ES: -les con anterior consonante
        igual(_lema_simple("neuronales"), "neuronal")  # ES: -les con anterior vocal
        igual(_lema_simple("bases"), "base")
        igual(_lema_simple("claves"), "clave")
        verdadero(_lema_simple("datos") in ("dato", "datos"), _lema_simple("datos"))
    chk("lematización ligera de plurales ES/EN", t_lema)

    def t_ngramas():
        igual(ngramas(["a", "b", "c"], 2), ["a b", "b c"])
        igual(ngramas(["a"], 3), [])
    chk("n-gramas contiguos", t_ngramas)

    def t_ngramas_segmentos():
        ngs = ngramas_de_segmentos("aprendizaje automático; minería de datos", 2)
        verdadero("aprendizaje automático" in ngs, ngs)
        verdadero("automático minería" not in ngs, f"cruce falso: {ngs}")
    chk("n-gramas por segmentos: la puntuación delimita", t_ngramas_segmentos)

    def t_idioma():
        igual(detectar_idioma("La investigación de los datos con los modelos y los resultados"), "es")
        igual(detectar_idioma("The research of the data with the models and the results"), "en")
    chk("detección de idioma ES/EN", t_idioma)

    def t_html():
        igual(_limpiar_espacios(_quitar_html("<p>Hola <b>mundo</b></p>")), "Hola mundo")
        verdadero("script" not in _quitar_html("<script>alert(1)</script>texto"), "script eliminado")
    chk("limpieza de HTML", t_html)

    def t_clave():
        igual(_normalizar_clave("María  Pérez"), "maria perez")
        igual(_normalizar_clave("Universidad Central"), "universidad central")
    chk("normalización de claves sin acentos", t_clave)

    # --- parsing y entidades [V1-E/V1-M]
    def t_bloques():
        t = "PERFIL: A\nuno\n----\nPERFIL: B\ndos"
        bloques = parse_bloques_pegado(t)
        verdadero(len(bloques) == 2, len(bloques))
        t2 = "a\n----\nb\n----\nc"
        igual(len(parse_bloques_pegado(t2)), 3)
    chk("parse_bloques_pegado separa por ---- y PERFIL:", t_bloques)

    def t_perfiles_pegado():
        ps = perfiles_desde_pegado("Nombre: María Pérez\naprendizaje automático\n----\nNombre: Juan\nestructuras de hormigón", log=None)
        igual(len(ps), 2)
        verdadero("María" in ps[0].nombre_detectado, ps[0].nombre_detectado)
    chk("perfiles_desde_pegado crea perfiles con nombre", t_perfiles_pegado)

    # --- Google Académico [V1-G] (v1.1: funciones puras, sin red)
    def t_scholar_url():
        igual(_es_url_scholar("https://scholar.google.com/citations?user=zg5JCfwAAAAJ&hl=es&oi=ao"),
              "zg5JCfwAAAAJ")
        igual(_es_url_scholar("https://scholar.google.es/citations?hl=es&user=zg5JCfwAAAAJ"), "zg5JCfwAAAAJ")
        igual(_es_url_scholar("https://scholar.google.com/citations?hl=es&view_op=list_works&user=zg5JCfwAAAAJ&cstart=100"),
              "zg5JCfwAAAAJ")
        igual(_es_url_scholar("https://www.orcid.org/0000-0002-1825-0097"), "")
        igual(_es_url_scholar(""), "")
    chk("detector de URL de Google Académico extrae el ID en cualquier TLD", t_scholar_url)

    def t_scholar_busqueda_url():
        # [v1.3.1] la URL de BÚSQUEDA del usuario: mauthors decodificado como texto de consulta
        igual(_es_url_scholar_busqueda("https://scholar.google.com/citations?view_op=search_authors&hl=es&"
                                       "mauthors=universidad+de+Matanzas&after_author=IP-EAWD3__8J&astart=10"),
              "universidad de Matanzas")
        igual(_es_url_scholar_busqueda("https://scholar.google.es/citations?hl=es&view_op=search_authors&"
                                       "mauthors=universidad+de+la+habana"), "universidad de la habana")
        igual(_es_url_scholar_busqueda("https://scholar.google.com/citations?user=zg5JCfwAAAAJ&hl=es"), "",
              "perfil de autor NO es búsqueda")
        igual(_es_url_scholar_busqueda("https://scholar.google.com/citations?view_op=search_works&mauthors=x"), "")
        igual(_es_url_scholar_busqueda(""), "")
    chk("detector de URL de BÚSQUEDA institucional de Google Académico (v1.3.1)", t_scholar_busqueda_url)

    def t_scholar_busqueda_parse():
        html = ('<ol><div class="gsc_1usr"><div class="gs_ai_name"><a href="#">María Pérez</a></div>'
                '<div class="gs_ai_aff">Universidad de Matanzas</div>'
                '<span class="gs_ai_one_int">Inteligencia artificial</span>'
                '<span class="gs_ai_one_int">Minería de datos</span>'
                '<div class="gs_ai_cby">Cited by 220</div></div>'
                '<div class="gsc_1usr"><div class="gs_ai_name"><a href="#">Juan López</a></div>'
                '<div class="gs_ai_aff">Universidad de Matanzas</div>'
                '<div class="gs_ai_cby">Citado por 45</div></div></ol>')
        autores, _cont = _scholar_parse_busqueda(html)
        igual(len(autores), 2)
        igual(autores[0]["nombre"], "María Pérez")
        igual(autores[0]["afiliacion"], "Universidad de Matanzas")
        igual(autores[0]["citas"], "220")
        verdadero("Minería de datos" in autores[0]["intereses"], autores[0]["intereses"])
        igual(autores[1]["nombre"], "Juan López")
        igual(_scholar_parse_busqueda("<html>sin resultados</html>"), ([], ""))
    chk("parser del HTML de búsqueda de autores de Google Académico (v1.3.1)", t_scholar_busqueda_parse)

    def t_elegir_inst_oa():
        resp = '{"results": [' + ', '.join([
            '{"display_name": "Universidad Central de Venezuela", "cited_by_count": 900000, "ids": {"openalex": "https://openalex.org/I123"}}',
            '{"display_name": "Universidad de Matanzas", "cited_by_count": 120000, "ids": {"openalex": "https://openalex.org/I456"}}',
            '{"display_name": "Matanzas Province Library", "cited_by_count": 5000, "ids": {}}',
        ]) + ']}'
        elegida = _elegir_institucion_oa(resp, "universidad de Matanzas")
        verdadero(elegida is not None and elegida.get("display_name") == "Universidad de Matanzas", elegida)
        verdadero(_elegir_institucion_oa("{bad json", "x") is None)
        vacia = _elegir_institucion_oa('{"results": []}', "x")
        verdadero(vacia is None)
    chk("elección determinista de la institución OpenAlex más parecida a la consulta", t_elegir_inst_oa)

    def t_scholar_parse():
        html = ('<div id="gsc_prf_in">Ana Torres Vega</div>'
                '<div class="gsc_prf_il" id="gsc_prf_il">Universidad Central</div>'
                '<span class="gsc_prf_ivh" id="gsc_prf_ivh">Verified email at uc.edu</span>'
                '<a class="gsc_prf_inta gsc_prf_inta" href="#"><span class="gsc_prf_int">Machine learning</span></a>'
                '<a class="gsc_prf_inta gsc_prf_inta" href="#"><span class="gsc_prf_int">Data mining</span></a>'
                '<table><tr><td class="gsc_rsb_std">178</td><td class="gsc_rsb_std">20</td>'
                '<td class="gsc_rsb_std">7</td><td class="gsc_rsb_std">2</td>'
                '<td class="gsc_rsb_std">5</td><td class="gsc_rsb_std">1</td></tr></table>')
        d = _scholar_parse_perfil(html)
        igual(d["nombre"], "Ana Torres Vega")
        igual(d["afiliacion"], "Universidad Central")
        igual(len(d["intereses"]), 2, d["intereses"])
        igual(d["estadisticas"][0], 178)
        igual(d["estadisticas"][2], 7)
    chk("parser del HTML de perfil de Google Académico", t_scholar_parse)

    def t_scholar_obras():
        html = ('<tr class="gsc_a_tr"><td><a class="gsc_a_at" href="#">Título A</a></td>'
                '<div class="gs_gray">A. Autor</div><div class="gs_gray">Revista X, 2013</div>'
                '<td class="gsc_a_h gsc_a_hc icc">2013</td><a class="gsc_a_c" href="#">Cited by 12</a></tr>'
                '<tr class="gsc_a_tr"><td><a class="gsc_a_at" href="#">Título B</a></td>'
                '<div class="gs_gray">B. Autor</div><div class="gs_gray">Revista Y, 2020</div>'
                '<td class="gsc_a_h gsc_a_hc icc">2020</td><a class="gsc_a_c" href="#">Citado por 3</a></tr>')
        obras = _scholar_parse_obras(html)
        igual(len(obras), 2)
        igual(obras[0][0], "Título A")
        igual(obras[0][1], "2013")
        igual(obras[0][2], "Revista X, 2013")
        igual(obras[0][3], 12)
        igual(obras[1][3], 3)
    chk("parser de la tabla de obras de Google Académico (Cited by/Citado por)", t_scholar_obras)

    def t_captcha():
        verdadero(_es_captcha("<html>Our systems have detected unusual traffic</html>"))
        verdadero(_es_captcha('<div class="g-recaptcha"></div>'))
        verdadero(not _es_captcha("<div id='gsc_prf_in'>Perfil normal</div>"))
    chk("detección de CAPTCHA/anti-bot de Google", t_captcha)

    def t_separar_urls():
        pegado = ("https://scholar.google.com/citations?user=zg5JCfwAAAAJ&hl=es&oi=ao\n"
                  "Nombre: María Pérez\naprendizaje automático\n"
                  "https://orcid.org/0000-0002-1825-0097")
        texto, urls = _separar_urls_pegadas(pegado)
        igual(len(urls), 2, urls)
        verdadero("scholar.google.com" not in texto, "la URL salió del texto")
        verdadero("María Pérez" in texto and "aprendizaje automático" in texto, "la prosa queda intacta")
        texto2, urls2 = _separar_urls_pegadas("solo prosa académica")
        igual(len(urls2), 0)
        igual(texto2, "solo prosa académica")
    chk("las URLs pegadas se enrutan a adquisición y la prosa no se toca", t_separar_urls)

    def t_elegir_s2():
        blancos_ok = [{"name": "Walfredo González-Hernández", "paperCount": 85, "citationCount": 178, "hIndex": 7}]
        elegido = _elegir_autor_s2("Walfredo González Hernández", blancos_ok)
        verdadero(elegido is not None and elegido.get("paperCount") == 85, elegido)
        homonimo = [{"name": "María González Hernández", "paperCount": 300, "citationCount": 900, "hIndex": 12}]
        verdadero(_elegir_autor_s2("Walfredo González Hernández", homonimo) is None,
                  "un homónimo sin el nombre propio no se elige")
        verdadero(_elegir_autor_s2("Walfredo González Hernández", []) is None)
    chk("elección del autor S2 con guarda de homónimos", t_elegir_s2)

    def t_clave_obra():
        igual(_clave_obra("Creativity Development in Informatics Teaching"),
              _clave_obra("creativity development in informatics teaching"))
        igual(len({_clave_obra("Aprendizaje creativo (2020)"), _clave_obra("Aprendizaje creativo")}), 1)
    chk("clave de desduplicación de obras", t_clave_obra)

    def t_fatal_paso():
        pl = Pipeline(Cfg())
        try:
            pl._p2_adquisicion()
            raise AssertionError("se esperaba _FatalPaso con 0 perfiles")
        except _FatalPaso:
            pass
    chk("adquisición sin perfiles lanza _FatalPaso (aborto limpio)", t_fatal_paso)

    def t_fallo_txt():
        import tempfile as _tf
        with _tf.TemporaryDirectory() as td:
            _escribir_fallo(Path(td), "mensaje de diagnóstico")
            t = (Path(td) / "FALLO.txt").read_text(encoding="utf-8")
            verdadero("THE RUN ABORTED" in t and "LA CORRIDA ABORT" in t, t[:120])
            verdadero("--nombre-hint" in t, "sugerencia de pista de nombre")
    chk("FALLO.txt bilingüe con sugerencias", t_fallo_txt)

    def t_orcid_pat():
        verdadero(_PAT_ORCID.match("0000-0002-1825-0097"))
        verdadero(not _PAT_ORCID.match("12345"))
    chk("patrón ORCID", t_orcid_pat)

    def t_modo():
        igual(tipo_autor_modo("unico"), "unico")
        igual(tipo_autor_modo("single"), "unico")
        igual(tipo_autor_modo("institutions"), "instituciones")
        igual(tipo_autor_modo("xyz"), "auto")
    chk("tipo_autor_modo alias", t_modo)

    def t_jaccard():
        verdadero(0.99 < _jaccard("maria perez", "maria perez") <= 1.0)
        igual(_jaccard("maria perez", "juan lopez"), 0.0)
    chk("Jaccard de nombres", t_jaccard)

    def t_agrup_unico():
        ps = perfiles_desde_pegado("PERFIL: María\naaa bbb ccc ddd\n----\nPERFIL: Maria Pérez\naaa bbb ccc ddd", log=None)
        ents, asig = agrupar_entidades(ps, "unico", log=None)
        igual(len(ents), 1)
        igual(len(ents[0]["perfiles"]), 2)
    chk("modo «Un autor» fusiona todos los perfiles", t_agrup_unico)

    def t_agrup_orcid():
        ps = perfiles_desde_pegado("Nombre: María\naprendizaje automático datos redes\n----\nNombre: Juan\nestructuras hormigón puentes cimentaciones", log=None)
        ps[0].orcid, ps[1].orcid = "0000-0001-1111-1111", "0000-0002-2222-2222"
        ents, asig = agrupar_entidades(ps, "varios", log=None)
        igual(len(ents), 2, "dos ORCID distintos → dos entidades")
    chk("desambiguación por ORCID como ancla", t_agrup_orcid)

    def t_agrup_inst():
        ps = perfiles_desde_pegado("Institución: Universidad Central\ndatos datos datos\n----\nInstitución: Universidad Central\ntexto texto", log=None)
        ents, asig = agrupar_entidades(ps, "instituciones", log=None)
        igual(len(ents), 1, "misma institución → una entidad")
    chk("agrupación de instituciones por nombre", t_agrup_inst)

    # --- score y nichos [V1-N]
    def t_tfidf_vocab():
        vocab, mat, _ = peso_tfidf([["mineria", "dato", "aprendizaje automatico"], ["mineria", "dato", "clinica"]])
        verdadero("mineria" in vocab, f"vocab: {list(vocab)[:5]}")
        inv = {v: k for k, v in vocab.items()}
        tfid = Counter()
        for fila in mat:
            pares = fila.items() if isinstance(fila, dict) else zip(fila.indices, fila.data)
            for idx, w in pares:
                term = inv.get(idx)
                verdadero(term is not None, f"índice {idx} sin término en vocab (vocab invertido)")
                if term:
                    tfid[term] += float(w)
        verdadero(len(tfid) >= 2, f"TF-IDF acumulado vacío: {len(tfid)}")
    chk("TF-IDF: vocab {término: índice} y acumulación funcionan", t_tfidf_vocab)

    def t_score_consistencia():
        sc_alto = score_nicho(10, 3.0, 3, 3, 6, "minería de datos")
        sc_bajo = score_nicho(10, 3.0, 1, 3, 6, "minería de datos")
        verdadero(sc_alto > sc_bajo, f"{sc_alto} <= {sc_bajo}")
    chk("score de nicho: la consistencia entre perfiles pesa", t_score_consistencia)

    def t_score_generico():
        sc_gen = score_nicho(10, 5.0, 3, 3, 6, "research")
        sc_tec = score_nicho(10, 5.0, 3, 3, 6, "redes neuronales")
        verdadero(sc_tec > sc_gen, f"genérico no penalizado: {sc_gen} >= {sc_tec}")
    chk("score de nicho penaliza términos académicos genéricos", t_score_generico)

    def t_nichos_entidad():
        ctx = _ctx_sintetico()
        filas = ctx.nichos_ent[0]
        verdadero(len(filas) >= 3, f"pocos nichos: {len(filas)}")
        verdadero(filas[0]["score"] >= filas[-1]["score"], "orden descendente")
        # el nicho de María (aprendizaje automático / minería de datos / redes neuronales) debe salir arriba
        arriba = " ".join(f["termino"] for f in filas[:6])
        verdadero(any(k in arriba for k in ("aprendizaje automático", "minería de datos", "redes neuronales")), arriba)
    chk("nichos_de_entidad ordena y encuentra el nicho correcto", t_nichos_entidad)

    def t_agrup_nichos():
        ctx = _ctx_sintetico()
        grupos = ctx.grupos_nicho[0]
        verdadero(len(grupos) >= 1, "al menos el nicho principal")
        verdadero(grupos[0][0], "nicho principal con término")
    chk("agrupar_nichos produce nicho principal + secundarios", t_agrup_nichos)

    def t_temas():
        ctx = _ctx_sintetico()
        verdadero(ctx.temas and len(ctx.temas) >= 1, "temas generados")
    chk("temas_documentos genera temas (NMF o co-ocurrencia)", t_temas)

    def t_cooc():
        ctx = _ctx_sintetico()
        if ctx.cooc_terms:
            n = len(ctx.cooc_terms)
            igual(len(ctx.cooc_mat), n)
            igual(len(ctx.cooc_mat[0]), n)
            verdadero(all(ctx.cooc_mat[i][j] == ctx.cooc_mat[j][i] for i in range(n) for j in range(n)))
        else:
            verdadero(True)
    chk("matriz de co-ocurrencia simétrica", t_cooc)

    def t_coseno():
        a = {"x": 1.0, "y": 1.0}
        b = {"x": 1.0, "y": 0.0}
        verdadero(0.7 < _cos_entre(a, b) < 0.71)
        verdadero(_cos_entre(a, a) > 0.99)
    chk("similitud coseno entre dicts", t_coseno)

    def t_jac_mat():
        m = jaccard_matriz([{"a", "b"}, {"b", "c"}, {"a", "b"}])
        igual(m[0][0], 1.0)
        verdadero(0.3 < m[0][1] < 0.4)   # {a,b} vs {b,c} = 1/3
        igual(m[0][2], 1.0)
    chk("matriz Jaccard con diagonal 1", t_jac_mat)

    def t_diversidad():
        igual(shannon([10]), 0.0)
        verdadero(simpson([10]) > 0.99)
        s2 = shannon([5, 5])
        verdadero(0.68 < s2 < 0.70, s2)
        r = riqueza_lexica(["a", "b", "a"])
        igual(r["tipos"], 2)
    chk("Shannon/Simpson/riqueza en sus límites", t_diversidad)

    def t_taxonomia():
        cats = mapear_taxonomia([("machine learning", 1.0), ("deep learning", 0.8), ("neural networks", 0.5)], "unesco")
        verdadero(any(c[0] in ("07", "11") for c in cats), cats)
        verdadero(mapear_taxonomia([("xyz qwq", 1.0)], "desconocida") == [])
        cats_fr = mapear_taxonomia([("artificial intelligence", 1.0), ("data mining", 0.8)], "fr")
        verdadero(any(c[0] == "08" for c in cats_fr), cats_fr)
    chk("mapeo taxonómico UNESCO/FR por evidencia", t_taxonomia)

    def t_abstract():
        ab = _oa_reconstruir_abstract({"hola": [0, 3], "mundo": [1], "saludos": [2]})
        igual(ab, "hola mundo saludos hola")
    chk("reconstrucción de abstract de OpenAlex", t_abstract)

    # --- embeddings [V1-A]
    def t_bloques():
        bl = _bloques_texto("x" * 17000, tamaño=8000, max_bloques=6)
        igual(len(bl), 3)
        verdadero(all(len(b) <= 8000 for b in bl))
    chk("bloques de texto para embeddings (8000, máx. 6)", t_bloques)

    def t_emb_ninguno():
        via, motivo = embeddings_disponibles("ninguno")
        igual(via, None)
        verdadero("desactivado" in motivo, motivo)
    chk("embeddings_disponibles con «ninguno» degrada con motivo", t_emb_ninguno)

    def t_emb_auto():
        via, config = embeddings_disponibles("auto", log=None)
        verdadero(isinstance(via, str) or via is None, f"vía={via}")
    chk("embeddings_disponibles auto nunca lanza", t_emb_auto)

    # --- entregables [V1-S]
    def t_carpeta_fecha():
        cfg = Cfg(t_inicio=datetime(2026, 12, 26, 9, 30))
        pl = Pipeline(cfg)
        import tempfile as _tf
        with _tf.TemporaryDirectory() as td:
            c1 = pl.carpeta_fecha(td)
            igual(c1.name, "2026-12-26_0930_Nichos", c1.name)
            c2 = pl.carpeta_fecha(td)
            igual(c2.name, "2026-12-26_0930_Nichos-2", c2.name)
            verdadero((c1 / "Tablas").exists() and (c1 / "Graficas").exists())
    chk("carpeta con nombre de la fecha + sufijo -2", t_carpeta_fecha)

    def t_cab_idioma():
        ctx = _ctx_sintetico()
        ctx.tablas = generar_tablas(ctx)
        t01 = ctx.tablas[0]
        fijar_idioma("bilingue", "selftest")
        cabs = _cab_idioma(t01["tab"])
        verdadero(any(" ‖ " in c for c in cabs), cabs)
        fijar_idioma("es", "selftest")
        verdadero(not any(" ‖ " in c for c in _cab_idioma(t01["tab"])))
        fijar_idioma("bilingue", "selftest")
    chk("cabeceras bilingües «inglés ‖ español»", t_cab_idioma)

    def t_celda_en():
        fijar_idioma("en", "selftest")
        igual(_celda_en("OpenAlex (autor)"), "OpenAlex (author)")
        fijar_idioma("bilingue", "selftest")
    chk("traducción del vocabulario de celdas en modo inglés", t_celda_en)

    def t_42_tablas():
        ctx = _ctx_sintetico()
        ctx.tablas = generar_tablas(ctx)
        igual(len(ctx.tablas), 70, "70 tablas")
        ids = [t["id"] for t in ctx.tablas]
        igual(ids[0], "01")
        igual(ids[-1], "70")
        verdadero(all(t["motivo"] or (t["tab"] is not None) for t in ctx.tablas))
        t48 = next(t for t in ctx.tablas if t["id"] == "48")
        verdadero(t48["motivo"], "T48 sin instituciones → omitida con motivo")
        t49 = next(t for t in ctx.tablas if t["id"] == "49")
        verdadero(t49["motivo"], "T49 sin evaluación previa → omitida con motivo")
        t50 = next(t for t in ctx.tablas if t["id"] == "50")
        verdadero(t50["motivo"], "T50 sin unificación institucional → omitida con motivo")
        t51 = next(t for t in ctx.tablas if t["id"] == "51")
        verdadero(t51["motivo"], "T51 sin ranking → omitida con motivo")
        t52 = next(t for t in ctx.tablas if t["id"] == "52")
        verdadero(t52["motivo"], "T52 sin ranking → omitida con motivo")
        t53 = next(t for t in ctx.tablas if t["id"] == "53")
        verdadero(t53["motivo"] or (t53["tab"] is not None), "T53 declarada u omitida con motivo")
    chk("70 tablas numeradas T01-T70 (omitidas con motivo si no procede)", t_42_tablas)

    def t_v160():
        c = normalizar_entradas(Cfg(urls=["https://scholar.google.com/citations?user=zg5JCfwAAAAJ&hl=es--> Ana,"
                                          "https://scholar.google.com/citations?user=-jrFQv8AAAAJ--> Luis"]))
        igual(c.nombre_hint, "Ana;Luis")
        verdadero(all("-->" not in u for u in c.urls))
        verdadero(_org_afin("Universitat de València", _variantes_org("universidad de Valencia")))
        for a in ("Universitat Politècnica de València", "Universidad Católica de Valencia",
                  "Catholic University of Valencia", "Universidad de Ciencias Médicas de Matanzas"):
            verdadero(_es_universidad_medica_ajena(a, "universidad de " + a.split()[-1]), a)
        verdadero(not _es_universidad_medica_ajena("Universidad de Valencia, cooperación internacional",
                                                   "universidad de Valencia"))
        ctx = _ctx_sintetico()
        ctx.tablas = generar_tablas(ctx)
        verdadero(all(r["tarea"][0] and r["tarea"][1] and r["motivo"][0] for r in recomendar_tareas(ctx)))

    chk("v1.6.0: flechas, universidades homónimas y tareas recomendadas", t_v160)

    def t_unif_puras():
        # [v1.4.0] unificación institucional: paginación, dedupe, coincidencia y ranking
        html_pag = ('<div class="gsc_1usr"><div class="gs_ai_name">'
                    '<a href="/citations?hl=es&user=zg5JCfwAAAAJ">Ana Pérez</a></div>'
                    '<div class="gs_ai_aff">Universidad de Matanzas</div>'
                    '<div class="gs_ai_cby">Citado por 120</div></div>'
                    '<a class="gs_ai_pnext" href="/citations?hl=es&view_op=search_authors&amp;mauthors=x&amp;astart=20">'
                    'Siguiente</a>')
        igual(_scholar_parse_siguiente(html_pag),
              "/citations?hl=es&view_op=search_authors&mauthors=x&astart=20")
        igual(_scholar_parse_siguiente("<div>sin enlace de paginación</div>"), "")
        igual(_scholar_parse_siguiente('<a aria-label="Next" href="/citations?astart=30">t</a>'),
              "/citations?astart=30")
        igual(_scholar_url_base_busqueda("https://scholar.google.com/citations?view_op=search_authors&hl=es&"
                                         "mauthors=universidad+de+Matanzas&after_author=IP-EAWD3__8J&astart=10"),
              "https://scholar.google.com/citations?view_op=search_authors&hl=es&mauthors=universidad+de+Matanzas")
        parseados, _cont = _scholar_parse_busqueda(html_pag)
        verdadero(parseados and parseados[0].get("user") == "zg5JCfwAAAAJ" and
                  parseados[0]["nombre"] == "Ana Pérez" and parseados[0]["citas"] == "120",
                  "el parser de búsqueda captura nombre, ID user y citas")
        verdadero(len(_autores_dedupe(parseados + parseados)) == 1, "dedupe por ID user")
        sin_id = [dict(nombre="Ana Pérez", user=""), dict(nombre="ana  perez", user=""),
                  dict(nombre="Berta Ruiz", user="")]
        igual(len(_autores_dedupe(sin_id)), 2, "dedupe por nombre normalizado")
        verdadero(_coincide_nombre("Yusef El Assafiri Ojeda", "Yusef El-Assafiri Ojeda"), "coincide nombre con guion")
        verdadero(_coincide_nombre("Ana Pérez Márquez", "Ana Pérez"), "nombre contenido en el completo")
        verdadero(not _coincide_nombre("Ana Pérez", "Berta Ruiz Gómez"), "nombres distintos no coinciden")
        verdadero(not _coincide_nombre("Ana", "Ana Ruiz"), "un solo token compartido no basta (contención)")
        verdadero(_rg_parse_busqueda('<a href="/profile/Ana-Perez/UM">Ana Pérez</a>')[0][0] == "/profile/Ana-Perez/UM",
                  "parser de búsqueda de ResearchGate")
        igual(_area_dominante([("07", "Informática", "Computer sciences", 0.6, ["x"])]),
              ("07", "Informática", "Computer sciences"))
        igual(_area_dominante([]), ("", "", ""))
        filas_r = [dict(autor="B", area_cod="07", area_es="Informática", area_en="Computer sciences",
                        obras_historico=3, citas_historico=0, obras_anio_curso=1, veredicto="emergente"),
                   dict(autor="A", area_cod="07", area_es="Informática", area_en="Computer sciences",
                        obras_historico=3, citas_historico=5, obras_anio_curso=0, veredicto="moderado"),
                   dict(autor="C", area_cod="04", area_es="Economía y negocios", area_en="Economics and business",
                        obras_historico=9, citas_historico=0, obras_anio_curso=4, veredicto="fuerte"),
                   dict(autor="D", area_cod="04", area_es="Economía y negocios", area_en="Economics and business",
                        obras_historico=0, citas_historico=0, obras_anio_curso=0, veredicto="sin_evidencia")]
        t1, comp = ranking_top1_areas(filas_r, anio_curso=2026)
        igual(len(t1), 2, "dos áreas en el ranking (la de D se filtra por umbral de obras)")
        igual([r["area_cod"] for r in t1], ["04", "07"], "áreas ordenadas por código")
        igual(t1[0]["autor_historico"], "C", "top 1 histórico por obras (criterio obras)")
        igual(t1[0]["autor_anio"], "C", "top 1 del año en curso por obras del año")
        igual(t1[0]["obras_anio"], 4, "obras del año en curso del top 1")
        igual(t1[1]["autor_historico"], "A", "histórico con citas por delante (criterio citas)")
        igual(t1[1]["criterio"], "citas (sin índice h disponible)", "criterio citas cuando nadie del área tiene h")
        igual(t1[1]["obras_historico"], 3, "desempate correcto del top 1 histórico")
        igual(next(f["posicion"] for f in comp if f["autor"] == "C"), 1, "posición 1 en el ranking completo")
        igual(next(f["posicion"] for f in comp if f["autor"] == "B"), 2, "posición 2 en el ranking completo")
        t1b, _ = ranking_top1_areas(filas_r, anio_curso=2026, umbral_obras=10)
        igual(len(t1b), 0, "umbral alto de obras filtra todas las áreas")
    chk("v1.4.0: paginación GS, dedupe, coincidencia de nombres y ranking por áreas", t_unif_puras)

    # --- [v1.5.0] Scholar: parser multi-formato, botón gs_btnPR, before_author, diagnóstico e importación
    def t_scholar_v15():
        html_alt = ('<div class="gs_scl"><div class="gs_ai_name">'
                    '<a href="/citations?hl=es&user=AbCdEf12345">Berta Ruiz</a></div>'
                    '<div class="gs_ai_aff">Universidad de Matanzas</div></div>')
        autores, cont = _scholar_parse_busqueda(html_alt)
        igual(cont, "gs_scl")
        igual(len(autores), 1)
        igual(autores[0]["nombre"], "Berta Ruiz")
        igual(autores[0]["user"], "AbCdEf12345")
        html_nom = ('<p>txt</p><h3 class="gs_ai_name"><a href="/citations?user=XY09876">Carlos Díaz</a></h3>'
                    '<div class="gs_ai_aff">UM</div>')
        autores2, cont2 = _scholar_parse_busqueda(html_nom)
        igual(cont2, "gs_ai_name")
        igual(len(autores2), 1)
        igual(autores2[0]["nombre"], "Carlos Díaz")
        html_btn = ('<button class="gs_btnPR gs_in_ib" onclick="window.location='
                    "'/citations?view_op\\x3dsearch_authors\\x26hl\\x3des\\x26mauthors\\x3duniversidad+de+Matanzas"
                    "\\x26after_author\\x3d3BDJ_X0IAAAJ\\x26astart\\x3d10';return false;\">Siguiente</button>")
        url_sig = _scholar_parse_siguiente(html_btn, "https://scholar.google.com/citations?view_op=search_authors"
                                           "&hl=es&mauthors=universidad+de+Matanzas")
        verdadero(url_sig.startswith("https://scholar.google.com/citations?"), url_sig)
        verdadero("after_author=3BDJ_X0IAAAJ" in url_sig and "astart=10" in url_sig, url_sig)
        igual(_scholar_url_base_busqueda("https://scholar.google.com/citations?view_op=search_authors&hl=es&"
                                         "mauthors=universidad+de+Matanzas&before_author=3BDJ_X0IAAAJ&astart=0"),
              "https://scholar.google.com/citations?view_op=search_authors&hl=es&mauthors=universidad+de+Matanzas")
        diag = _scholar_diagnostico("<html><title>Página sin autores</title></html>")
        verdadero("titulo" in diag and diag["gsc_1usr"] == 0)
        import tempfile as _tf
        with _tf.TemporaryDirectory() as td:
            f1 = Path(td) / "p1.html"
            f1.write_text(html_alt, encoding="utf-8")
            f2 = Path(td) / "p2.html"
            f2.write_text(html_nom, encoding="utf-8")
            autores_i, estado_i, det_i = _scholar_html_importar([str(f1), str(f2)])
            igual(estado_i, "ok")
            igual(len(autores_i), 2, det_i)
    chk("v1.5.0 GS: parser multi-formato, botón gs_btnPR, before_author, diagnóstico e --scholar-html", t_scholar_v15)

    # --- [v1.5.0] ORCID: variantes de institución, afinidad y cálculo del índice h
    def t_orcid_v15():
        var = _variantes_org("Universidad de Matanzas")
        verdadero("universidad de matanzas" in var, var)
        verdadero("university of matanzas" in var, var)
        verdadero(_org_afin("Universidad de Matanzas Camilo Cienfuegos", var))
        verdadero(_org_afin("University of Matanzas", var))
        verdadero(not _org_afin("Universidad Central Marta Abreu de las Villas", var))
        verdadero(not _org_afin("", var))
        igual(_h_index_de_citas([10, 8, 5, 2, 1]), 3)
        igual(_h_index_de_citas([]), 0)
        igual(_h_index_de_citas(["x", None]), 0)
        igual(_h_index_de_citas([5, 5, 5, 5, 5]), 5)
    chk("v1.5.0 ORCID: variantes de institución, afinidad y cálculo del índice h", t_orcid_v15)

    # --- [v1.5.0] macroáreas y ranking por índice h
    def t_macroareas_v15():
        (cod, es, _en), _votos = _macroarea_de_texto("administración de empresas y gestión comercial")
        igual(cod, "adm")
        igual(es, "Administración de empresas")
        (cod2, _es2, _en2), _v2 = _macroarea_de_texto("educación superior y pedagogía universitaria")
        igual(cod2, "edu")
        (cod3, _es3, _en3), _v3 = _macroarea_de_texto("")
        igual(cod3, "otra")
        filas = [
            dict(autor="P1", area_cod="adm", area_es="Administración de empresas", area_en="Business administration",
                 h_index=12, h_fuente="perfil de Google Académico", obras_historico=30, citas_historico=400,
                 obras_anio_curso=2, veredicto="fuerte"),
            dict(autor="P2", area_cod="adm", area_es="Administración de empresas", area_en="Business administration",
                 h_index=None, h_fuente="", obras_historico=25, citas_historico=500,
                 obras_anio_curso=3, veredicto="moderado"),
            dict(autor="P3", area_cod="adm", area_es="Administración de empresas", area_en="Business administration",
                 h_index=9, h_fuente="obras", obras_historico=20, citas_historico=300,
                 obras_anio_curso=0, veredicto="emergente"),
        ]
        t1, comp = ranking_top1_areas(filas, anio_curso=2026)
        igual(len(t1), 1)
        igual(t1[0]["autor_historico"], "P1", "top 1 por índice h (12)")
        igual(t1[0]["criterio"], "índice h")
        igual(t1[0]["autor_anio"], "P2", "año en curso: más obras (3)")
        igual(t1[0]["h_historico"], 12)
        pos = {f["autor"]: f["posicion"] for f in comp}
        igual(pos["P1"], 1)
        igual(pos["P3"], 2)
        igual(pos["P2"], 3, "sin h → al final del histórico")
        filas2 = [dict(autor="Q1", area_cod="edu", area_es="Educación", area_en="Education",
                       h_index=None, h_fuente="", obras_historico=10, citas_historico=7,
                       obras_anio_curso=1, veredicto="débil"),
                  dict(autor="Q2", area_cod="edu", area_es="Educación", area_en="Education",
                       h_index=None, h_fuente="", obras_historico=10, citas_historico=9,
                       obras_anio_curso=0, veredicto="débil")]
        t12, _c2 = ranking_top1_areas(filas2, anio_curso=2026)
        igual(t12[0]["autor_historico"], "Q2")
        verdadero("citas" in t12[0]["criterio"])
    chk("v1.5.0 macroáreas (aglutinación) y ranking por índice h", t_macroareas_v15)

    # --- [v1.5.0] cómo leer este informe (lenguaje llano + mapa de tablas)
    def t_como_leer_v15():
        ctx = _ctx_sintetico()
        ctx.tablas = generar_tablas(ctx)
        pars_es = _como_leer_parrafos(ctx, "es")
        verdadero(any("PALABRAS CLAVE Y COAUTORES" in p for p in pars_es))
        verdadero(any(p.startswith("T53") for p in pars_es), "el mapa de tablas incluye T53")
        pars_en = _como_leer_parrafos(ctx, "en")
        verdadero(any("KEYWORDS AND CO-AUTHORS" in p for p in pars_en))
        igual(len(pars_es), len(pars_en))
        verdadero(any("nicho" in p.lower() for p in pars_es))
    chk("v1.5.0 cómo leer (lenguaje llano) y mapa de tablas T01-T55", t_como_leer_v15)

    def t_hoja():
        ctx = _ctx_sintetico()
        ctx.tablas = generar_tablas(ctx)
        nombre = _nombre_hoja(ctx.tablas[0])
        verdadero(len(nombre) <= 31, len(nombre))
    chk("nombres de hoja Excel ≤31 caracteres", t_hoja)

    def t_csvs():
        import tempfile as _tf
        ctx = _ctx_sintetico()
        ctx.tablas = generar_tablas(ctx)
        with _tf.TemporaryDirectory() as td:
            rutas = escribir_csvs(ctx, Path(td))
            verdadero(len(rutas) >= 40, len(rutas))
            primera = rutas[0]
            contenido = primera.read_text(encoding="utf-8-sig")
            verdadero("N.º" in contenido or "No." in contenido or "Entity" in contenido, contenido[:80])
    chk("CSV por tabla (utf-8-sig) en carpeta temporal", t_csvs)

    def t_word_pdf_excel():
        import tempfile as _tf
        ctx = _ctx_sintetico()
        ctx.tablas = generar_tablas(ctx)
        ctx.graficas = []
        with _tf.TemporaryDirectory() as td:
            n_ok = 0
            if HAVE_DOCX:
                ruta = Path(td) / "informe.docx"
                generar_word(ctx, ruta)
                verdadero(ruta.stat().st_size > 5000, "Word demasiado pequeño")
                n_ok += 1
            if HAVE_RL:
                ruta = Path(td) / "informe.pdf"
                generar_pdf(ctx, ruta)
                verdadero(ruta.stat().st_size > 5000, "PDF demasiado pequeño")
                n_ok += 1
            if HAVE_XLSX:
                ruta = Path(td) / "libro.xlsx"
                generar_excel(ctx, ruta)
                verdadero(ruta.stat().st_size > 5000, "Excel demasiado pequeño")
                n_ok += 1
            verdadero(n_ok >= 1, "ningún informe generado")
    chk("informes Word/PDF/Excel reales en carpeta temporal", t_word_pdf_excel)

    def t_determinismo():
        ctx1 = _ctx_sintetico()
        ctx1.tablas = generar_tablas(ctx1)
        ctx2 = _ctx_sintetico()
        ctx2.tablas = generar_tablas(ctx2)
        t04a = next(t for t in ctx1.tablas if t["id"] == "04")
        t04b = next(t for t in ctx2.tablas if t["id"] == "04")
        igual(t04a["tab"]["filas"], t04b["tab"]["filas"], "vocabulario global reproducible")
    chk("determinismo: dos corridas → mismas tablas", t_determinismo)

    def t_pipeline_config():
        cfg = Cfg()
        verdadero(cfg.autor in ("unico", "varios", "instituciones", "auto"))
        verdadero(cfg.t_inicio is not None)
        verdadero(cfg.llm == "ninguno")
    chk("Cfg por defecto válida", t_pipeline_config)

    # --- [v1.2.0] cronología y motor LLM
    def t_crono_pura():
        obras = [("Deep learning para minería de datos", 2015, "R", 3),
                 ("Minería de datos clínica", 2016, "R", 1),
                 ("Redes neuronales y deep learning", 2017, "R", 2),
                 ("Aprendizaje automático en salud", 2018, "R", 5),
                 ("Minería de datos y redes neuronales", 2019, "R", 1),
                 ("Deep learning aplicado", 2020, "R", 2)]
        duplicadas = list(obras) + [obras[0]]   # duplicado deliberado
        class _Px:
            obras = duplicadas
        dedup = obras_fecheadas([_Px()])
        igual(len(dedup), len(obras), "deduplicación de obras")
        matriz = matriz_termino_anio(dedup, ["deep learning", "minería de datos", "redes neuronales"])
        verdadero(matriz, "matriz término-año con series")
        verdadero(all(isinstance(v, dict) and v for v in matriz.values()))
        fases = fases_cronologicas(dedup, 3)
        igual(len(fases), 3, "3 fases por terciles")
        div = divergencia_fases(fases[0], fases[2])
        verdadero(0.0 <= div <= 1.0, div)
        igual(_tendencia_serie({2015: 1, 2016: 2, 2017: 3, 2018: 6}), "ascendente")
        igual(_tendencia_serie({2015: 6, 2016: 3, 2017: 2, 2018: 1}), "declinante")
    chk("cronología pura: obras, matriz término-año, fases, divergencia y tendencia", t_crono_pura)

    def t_json_llm():
        texto = "Blabla ```json\n{\"a\": {\"b\": [1, 2]}, \"c\": \"x\"}\n``` fin"
        igual(_extraer_json_llm(texto), {"a": {"b": [1, 2]}, "c": "x"}, "JSON entre cercas")
        verdadero(_extraer_json_llm("respuesta sin llaves") is None)
        verdadero(_extraer_json_llm("") is None)
    chk("extracción de JSON de respuestas LLM", t_json_llm)

    def t_llm_resolver():
        class _C:
            llm = "groq"
            llm_api_key = ""
            llm_api_url = ""
            llm_modelo = ""
        os.environ.pop("GROQ_API_KEY", None)
        os.environ.pop("NICHOS_API_KEY", None)
        conf = llm_resolver(_C())
        verdadero(conf is not None and conf["backend"] == "groq")
        verdadero(not conf["clave"], "sin clave en el entorno")
        os.environ["GROQ_API_KEY"] = "clave-de-prueba"
        conf2 = llm_resolver(_C())
        igual(conf2["clave"], "clave-de-prueba", "clave desde la variable del proveedor")
        os.environ.pop("GROQ_API_KEY", None)
        texto, err = llm_chat(_C(), "s", "u")
        verdadero(not texto and err, "sin clave → motivo y sin excepción")
        class _N:
            llm = "ninguno"
            llm_api_key = ""
            llm_api_url = ""
            llm_modelo = ""
        verdadero(llm_resolver(_N()) is None)
        verdadero(llm_disponible(_N())[0] is False)
    chk("resolución del motor LLM y comportamiento sin clave", t_llm_resolver)

    def t_tablas_crono():
        ctx = _ctx_sintetico()
        for eid in sorted(ctx.por_entidad):
            analisis_cronologico(ctx, eid, log=None)
        ctx.tablas = generar_tablas(ctx)
        igual(len(ctx.tablas), 70, "70 tablas con cronología")
        t43 = next(t for t in ctx.tablas if t["id"] == "43")
        verdadero(t43["tab"] and t43["tab"]["filas"], "T43 con filas de obras fechadas")
        t44 = next(t for t in ctx.tablas if t["id"] == "44")
        verdadero(t44["tab"] and t44["tab"]["filas"], "T44 con fases")
        t45 = next(t for t in ctx.tablas if t["id"] == "45")
        verdadero(t45["motivo"] and t45["tab"] is None, "T45 omitida sin motor LLM")
        t46 = next(t for t in ctx.tablas if t["id"] == "46")
        verdadero(t46["motivo"] and t46["tab"] is None, "T46 omitida sin motor LLM")
    chk("tablas de cronología T43-T46", t_tablas_crono)

    # --- [v1.3.0] evaluación de existencia de nicho [V1-J] (funciones 1-11)
    def t_si_relativo():
        si = calcular_si_relativo({"a": 6, "b": 2, "c": 2}, {"a": 2, "b": 6, "c": 2})
        igual(si["a"], 3.0, "SI de a sobrerrepresentado")
        igual(si["c"], 1.0, "SI proporcional = 1")
        verdadero(si["b"] < 0.4, f"SI infrarrepresentado: {si['b']}")
        igual(calcular_si_relativo({}, {"a": 1}), {}, "entidad vacía → dict vacío")
        igual(calcular_si_relativo({"a": 1}, {}), {}, "base vacía → dict vacío")
        si2 = calcular_si_relativo({"x": 1}, {"a": 1})
        igual(si2["x"], 2.0, "término ausente en la base → suavizado add-½ conservador")
    chk("1) SI relativo (X_s/X_T)/(N_s/N_T) con suavizado add-½", t_si_relativo)

    def t_baseline():
        ents = [dict(tipo="autor"), dict(tipo="autor"), dict(tipo="autor")]
        dists = {0: {"a": 2}, 1: {"b": 1}, 2: {"c": 1}}
        b = construir_baseline(ents, "varios", eid_objetivo=0, distribuciones=dists)
        verdadero(b["disponible"] and b["fuente"] == "lote", b)
        igual(dict(b["distribucion"]).get("b"), 1.0, "base = resto del lote")
        b2 = construir_baseline([dict(tipo="autor")], "varios", eid_objetivo=0, distribuciones={0: {"a": 1}})
        verdadero(not b2["disponible"] and b2["fuente"] == "propio", "sin pares → no disponible")
        b3 = construir_baseline([dict(tipo="autor")], "unico", conceptos_campo={"física": 5.0}, eid_objetivo=0)
        verdadero(b3["disponible"] and b3["fuente"] == "campo", "unico < 3 entidades con conceptos de campo")
        b4 = construir_baseline([dict(tipo="autor")], "unico", eid_objetivo=0)
        verdadero(not b4["disponible"], "unico < 3 sin conceptos → propio/no disponible")
        ents_i = [dict(tipo="institucion"), dict(tipo="institucion"), dict(tipo="autor")]
        b5 = construir_baseline(ents_i, "instituciones", eid_objetivo=0, distribuciones={1: {"x": 1}, 2: {"y": 9}})
        verdadero(b5["disponible"] and "y" not in dict(b5["distribucion"]),
                  "instituciones: la base solo suma instituciones")
        b6 = construir_baseline(ents_i, "auto", eid_objetivo=2, distribuciones={0: {"x": 1}, 1: {"z": 1}})
        verdadero(b6["disponible"], "auto: entidad institución → pares institucionales")
    chk("2) línea base por régimen (varios/instituciones/unico/campo/auto)", t_baseline)

    def t_selectividad_amplitud():
        obras = [(2015, "redes neuronales profundas", "", 1), (2016, "redes neuronales y visión", "", 2),
                 (2017, "redes neuronales en salud", "", 3), (2018, "aprendizaje automático clínico", "", 0)]
        res, mot = calcular_selectividad_amplitud(obras, 5)
        verdadero(res is not None and not mot, mot)
        verdadero(0 <= res["selectividad"] <= 1 and res["amplitud"] >= 1.0, res)
        verdadero(res["terminos_nucleo"] and res["n_obras"] == 4, res)
        res2, mot2 = calcular_selectividad_amplitud(obras, 5, tipo_entidad="institucion")
        verdadero(res2 is None and "institucional" in mot2, mot2)
        res3, mot3 = calcular_selectividad_amplitud([], 5)
        verdadero(res3 is None and mot3 == "sin obras fechadas", mot3)
    chk("3) selectividad/amplitud del autor (None con motivo en instituciones)", t_selectividad_amplitud)

    def t_rao_cuadrantes():
        D, mot = calcular_rao_stirling({"física": 1, "biología": 1})
        verdadero(D is not None and not mot, mot)
        igual(D, 0.5, "dos temas disjuntos p=0.5 → D = 2·0.5·0.5·1")
        D0, _ = calcular_rao_stirling({"x": 1, "y": 1}, {("x", "y"): 0.0})
        igual(D0, 0.0, "disimilitud 0 explícita → D 0")
        D3, _ = calcular_rao_stirling({"x": 1, "y": 1}, [[0.0, 0.8], [0.8, 0.0]], temas_orden=["x", "y"])
        igual(D3, 0.4, "matriz como lista de listas alineada con temas_orden")
        Dn, motn = calcular_rao_stirling({})
        verdadero(Dn is None and motn, "distribución vacía → None con motivo")
        igual(cuadrante_rao_si(0.2, 2.5), "nicho fuerte")
        igual(cuadrante_rao_si(0.8, 2.5), "multi-nicho")
        igual(cuadrante_rao_si(0.2, 0.5), "mainstream")
        igual(cuadrante_rao_si(0.8, 0.5), "fragmentado")
        verdadero(cuadrante_rao_si(None, 1.0) is None and cuadrante_rao_si(0.3, None) is None)
    chk("4) Rao-Stirling (dict/lista/defecto Jaccard) + cuadrantes D×SI", t_rao_cuadrantes)

    def t_callon():
        # t1: c0 denso y central (motor); c1 poco denso y poco central (emergente)
        clusters = [["a", "b"], ["c", "d", "e"]]
        cooc = {("a", "b"): 8, ("c", "d"): 1, ("c", "e"): 1, ("d", "e"): 1,
                ("a", "c"): 1, ("a", "d"): 1, ("a", "e"): 1, ("b", "c"): 1, ("b", "d"): 1, ("b", "e"): 1}
        filas = mapeo_callon(clusters, cooc)
        igual(len(filas), 2)
        igual(filas[0]["densidad"], 4.0, "densidad = Σ co interna / nº términos")
        igual(filas[0]["centralidad"], 3.0, "centralidad = Σ co externa / nº términos")
        igual(filas[1]["densidad"], 1.0)
        igual(filas[1]["centralidad"], 2.0)
        igual(filas[0]["etiqueta"], "motor", "alta C y alta D → motor")
        igual(filas[1]["etiqueta"], "emergente/declinante", "baja C y baja D → emergente/declinante")
        # t2: sin co-ocurrencia externa → nicho (alta D, baja C) y emergente
        cooc2 = {("a", "b"): 4, ("c", "d"): 1, ("c", "e"): 1, ("d", "e"): 1}
        filas2 = mapeo_callon(clusters, cooc2)
        igual(filas2[0]["etiqueta"], "nicho", "baja C y alta D → nicho")
        igual(filas2[1]["etiqueta"], "emergente/declinante", "baja C y baja D → emergente/declinante")
        # t3: básico (baja D, alta C) frente a nicho (alta D, baja C)
        filas3 = mapeo_callon([["a"], ["b", "c"]], {("b", "c"): 4, ("a", "b"): 2, ("a", "c"): 2})
        igual(filas3[0]["etiqueta"], "básico", "baja D y alta C → básico")
        igual(filas3[1]["etiqueta"], "nicho")
        # t4: clúster único
        filas4 = mapeo_callon([["a", "b"]], {("a", "b"): 3})
        igual(filas4[0]["etiqueta"], "nicho", "clúster único con densidad > 0 → nicho")
        filas5 = mapeo_callon([["a"]], {})
        igual(filas5[0]["etiqueta"], "emergente/declinante", "clúster único sin co-ocurrencia")
        igual(mapeo_callon([], {}), [], "sin clústeres → lista vacía")
    chk("5) mapa de Callon: densidad/centralidad, cuadrantes y clúster único", t_callon)

    def t_mann_kendall():
        r, mot = test_mann_kendall({2015: 1, 2016: 2, 2017: 3, 2018: 4, 2019: 5})
        verdadero(r is not None and not mot, mot)
        igual(r["s"], 10, "S de una serie perfectamente ascendente")
        verdadero(r["p_valor"] < 0.05 and r["tendencia"] == "ascendente", r)
        r2, _ = test_mann_kendall({2015: 5, 2016: 4, 2017: 3, 2018: 2, 2019: 1})
        verdadero(r2["p_valor"] < 0.05 and r2["tendencia"] == "declinante", r2)
        r3, _ = test_mann_kendall({2015: 1, 2016: 2, 2017: 3, 2018: 5})
        verdadero(r3["tendencia"] == "sin tendencia", "con n=4 el test no alcanza alfa 0,05")
        r4, _ = test_mann_kendall({2015: 1, 2016: 2, 2017: 3, 2018: 5}, alfa=0.1)
        verdadero(r4["tendencia"] == "ascendente", "alfa configurable")
        r5, _ = test_mann_kendall({2015: 2, 2016: 2, 2017: 2})
        verdadero(r5["p_valor"] == 1.0 and r5["tendencia"] == "sin tendencia", "serie con empates")
        r6, mot6 = test_mann_kendall({2015: 2, 2016: 3})
        verdadero(r6 is None and mot6 == "datos insuficientes", "< 3 años → None con motivo")
        verdadero(test_mann_kendall({})[0] is None and test_mann_kendall(None)[0] is None)
    chk("6) Mann-Kendall puro (S, empates, p bilateral, alfa, datos insuficientes)", t_mann_kendall)

    def t_estabilidad():
        ventanas = [{"a": 9, "b": 5, "c": 1}, {"a": 8, "b": 6, "c": 2}, {"a": 7, "b": 4, "c": 3}]
        r, mot = estabilidad_niche(["a", "b", "c"], ventanas, k=2)
        verdadero(r is not None and not mot, mot)
        igual(r["terminos"]["a"]["persistencia"], 1.0, "a está en el top-2 de las 3 ventanas")
        igual(r["terminos"]["c"]["persistencia"], 0.0, "c nunca entra en el top-2")
        verdadero(r["terminos"]["a"]["estable"] and not r["terminos"]["c"]["estable"])
        verdadero(r["nicho_estable"] and r["persistencia_media"] > 0.5, r)
        r2, mot2 = estabilidad_niche(["a"], [ventanas[0]])
        verdadero(r2 is None and "ventanas" in mot2, mot2)
        r3, mot3 = estabilidad_niche([], ventanas)
        verdadero(r3 is None and mot3 == "sin términos del nicho", mot3)
    chk("7) persistencia temporal (top-k por ventana, umbral 0,6, < 2 ventanas)", t_estabilidad)

    def t_trayectoria():
        tempranas = ["minería de datos textual temprana",
                     "aprendizaje no supervisado de grafos",
                     "sistemas de recomendación basados en contenido"]
        tardias = ["redes neuronales profundas", "redes neuronales profundas en salud",
                   "redes neuronales profundas recurrentes", "redes neuronales profundas convolucionales",
                   "redes neuronales profundas federadas", "redes neuronales profundas cuánticas",
                   "redes neuronales profundas Bayesianas", "redes neuronales profundas temporales",
                   "redes neuronales profundas multimodales"]
        obras = {}
        for i, t in enumerate(tempranas):
            obras.setdefault(2010 + i, []).append(t)
        for i, t in enumerate(tardias):
            obras.setdefault(2016 + i, []).append(t)
        r, mot = trayectoria_exploracion_explotacion(obras)
        verdadero(r is not None and not mot, mot)
        igual(len(r["ventanas"]), 3, "3 ventanas por terciles")
        igual(r["ventanas"][0]["estado"], "exploración", "ventana inicial diversa")
        verdadero(r["ventanas"][-1]["estado"] == "explotación", r["ventanas"][-1])
        verdadero(r["transicion"] and r["anio_transicion"], r)
        r2, mot2 = trayectoria_exploracion_explotacion({2015: ["a b c"], 2016: ["d e f"]})
        verdadero(r2 is None and "insuficientes" in mot2, mot2)
        verdadero(trayectoria_exploracion_explotacion({})[0] is None)
    chk("8) trayectoria exploración→explotación (terciles, umbral 0,25, transición)", t_trayectoria)

    def t_convergencia():
        entidad = dict(nombre="Universidad Central", tipo="institucion", perfiles=["a", "b"])
        matriz = {"María": {"aprendizaje automático": 2, "minería": 1}, "Ana": {"aprendizaje automático": 1},
                  "Carlos": {"aprendizaje automático": 3}, "Luis": {"estructuras": 1}}
        r = convergencia_institucional(entidad, matriz)
        verdadero(not r["datos_insuficientes"] and r["total_autores"] == 4, r)
        f = next(x for x in r["temas"] if x["tema"] == "aprendizaje automático")
        igual(f["autores_distintos"], 3, "3 autores distintos con el tema")
        igual(f["convergencia"], 0.75, "3/4 de la plantilla")
        verdadero(f["masa_critica"], ">= 3 autores y >= 20 % → masa crítica")
        verdadero(not f["nicho_institucional"], "sin cuadrante/persistencia aún no es nicho institucional")
        r2 = convergencia_institucional(entidad, matriz, cuadrantes={"aprendizaje automático": "nicho"},
                                        persistencias={"aprendizaje automático": 0.8})
        igual(r2["nichos"], ["aprendizaje automático"], "masa crítica + cuadrante nicho + persistencia")
        r3 = convergencia_institucional(entidad, matriz, cuadrantes={"aprendizaje automático": "motor"},
                                        persistencias={"aprendizaje automático": 0.8})
        igual(r3["nichos"], [], "cuadrante motor → no es nicho institucional")
        r4 = convergencia_institucional(entidad, {}, umbral_masa=2, umbral_convergencia=0.1)
        verdadero(r4["datos_insuficientes"] and r4["motivo"], "sin desglose → datos insuficientes")
    chk("9) convergencia institucional (masa crítica, cuadrante, persistencia, insuficiente)", t_convergencia)

    def t_consistencia():
        ps = perfiles_desde_pegado(
            "Nombre: María\naprendizaje automático y minería clínica de imágenes\n----\n"
            "Nombre: María Pérez\naprendizaje automático en salud digital", log=None)
        r, mot = consistencia_entre_perfiles(ps, ["aprendizaje automático", "minería clínica"])
        verdadero(r is not None and not mot, mot)
        igual(r["terminos"]["aprendizaje automático"], 1.0, "término en los 2 perfiles")
        igual(r["terminos"]["minería clínica"], 0.5, "término solo en el primer perfil")
        verdadero(r["consistencia_global"] >= 0.6 and r["señal_fuerte"], r)
        r2, mot2 = consistencia_entre_perfiles(ps[:1], ["aprendizaje automático"])
        verdadero(r2 is None and mot2 == "un solo perfil", mot2)
        r3, mot3 = consistencia_entre_perfiles(ps, [])
        verdadero(r3 is None and mot3 == "sin términos core", mot3)
    chk("10) consistencia entre perfiles (fracción por término, señal >= 0,6)", t_consistencia)

    def t_veredicto_niche():
        base_ok = dict(
            baseline=dict(distribucion={"a": 1, "b": 1}, fuente="lote", disponible=True),
            si={"t1": 2.5, "t2": 1.8, "t3": 0.4}, terminos_core=["t1", "t2", "t3"],
            callon=[dict(cluster=0, terminos=["t1"], n_terminos=1, densidad=0.8, centralidad=0.2,
                         etiqueta="nicho")],
            persistencia=dict(persistencia_media=0.75, terminos={}, n_ventanas=3),
            mk=dict(significativo=False, tendencia="sin tendencia", p_valor=0.4, n_anios=5),
            divergencia=dict(js=0.35, coseno=0.4, significativa=True),
            citas_nicho=dict(hay_citas=True, comparable=True, media_en=5.0, media_fuera=2.0,
                             favorable=True, n_en=2, n_fuera=3),
            motivo_persistencia="", motivo_mk="", motivo_consistencia="",
            motivo_selectividad="", motivo_trayectoria="",
            selectividad=dict(selectividad=0.8, amplitud=1.4), rao=0.2, cuadrante="nicho fuerte",
            trayectoria=None, consistencia=None, convergencia=None, citas=None)
        ent = dict(nombre="Autor X", tipo="autor", perfiles=["p1", "p2"])
        v = veredicto_niche(ent, "varios", base_ok)
        igual(v["veredicto"], "fuerte", "3 condiciones TRUE → fuerte")
        verdadero(v["condicion_continuidad"] is True and v["condicion_distincion"] is True
                  and v["condicion_impacto"] is True, v)
        verdadero(v["razones"] and v["regimen"] == "varios" and v["regimen_efectivo"] == "varios")
        verdadero(v["consistencia_perfiles"] is None, "consistencia solo en «unico»")
        # 2 TRUE + 1 None → moderado (sin citas)
        v2 = veredicto_niche(ent, "varios", dict(base_ok, citas_nicho=dict(hay_citas=False, comparable=False,
                                                                          motivo="sin citas")))
        igual(v2["veredicto"], "moderado", "2 TRUE + None → moderado")
        # 2 TRUE + 1 None → moderado; sin línea base → distinción None → emergente
        v3 = veredicto_niche(ent, "varios", dict(base_ok, baseline=dict(distribucion={}, fuente="propio",
                                                                       disponible=False), si={}))
        igual(v3["veredicto"], "moderado", "continuidad + impacto TRUE, distinción None → moderado")
        # datos insuficientes → sin_evidencia
        v4 = veredicto_niche(ent, "varios", {})
        igual(v4["veredicto"], "sin_evidencia", "sin datos → sin_evidencia")
        # entidad sin términos → sin_evidencia
        v5 = veredicto_niche(ent, "varios", dict(base_ok, terminos_core=[]))
        igual(v5["veredicto"], "sin_evidencia", "sin términos → sin_evidencia")
        # MK declinante significativo → continuidad False (2 TRUE + 1 False → moderado)
        v6 = veredicto_niche(ent, "varios", dict(base_ok, mk=dict(significativo=True, tendencia="declinante",
                                                                  p_valor=0.01, n_anios=6)))
        igual(v6["veredicto"], "moderado", "continuidad False con 2 TRUE → moderado")
        # continuidad False y sin citas (1 TRUE + 1 False + 1 None → emergente)
        v6b = veredicto_niche(ent, "varios", dict(base_ok, mk=dict(significativo=True, tendencia="declinante",
                                                                   p_valor=0.01, n_anios=6),
                                                  citas_nicho=dict(hay_citas=False, comparable=False,
                                                                   motivo="sin citas")))
        igual(v6b["veredicto"], "emergente", "1 TRUE → emergente")
        # instituciones: convergencia con datos insuficientes → continuidad None
        v7 = veredicto_niche(dict(nombre="Inst", tipo="institucion", perfiles=["p"]), "instituciones",
                             dict(base_ok, convergencia=dict(datos_insuficientes=True, motivo="x")))
        verdadero(v7["condicion_continuidad"] is None, v7)
        igual(v7["regimen_efectivo"], "instituciones", "auto→tipo: institución")
        # auto con autor → regimen efectivo varios
        v8 = veredicto_niche(ent, "auto", dict(base_ok))
        igual(v8["regimen_efectivo"], "varios")
        # unico con consistencia fuerte
        v9 = veredicto_niche(dict(nombre="Autor U", tipo="autor", perfiles=["p1", "p2", "p3"]), "unico",
                             dict(base_ok, consistencia=dict(terminos={"t1": 1.0}, consistencia_global=0.9,
                                                             señal_fuerte=True, n_perfiles=3)))
        verdadero(v9["consistencia_perfiles"] is True, "unico con >1 perfil y señal fuerte")
    chk("11) veredicto_niche: escalas, None no cuenta como TRUE, cuatro regímenes", t_veredicto_niche)

    def t_razon_en():
        fijar_idioma("en", "selftest")
        igual(razon_en("Persistencia media del nicho 0.73 (umbral 0,6; estable)"),
              "Mean niche persistence 0.73 (threshold 0.6; stable)")
        igual(razon_en("SI > 1 en 3 de 5 términos core (SI máx 2.41)"),
              "SI > 1 in 3 of 5 core terms (max SI 2.41)")
        igual(razon_en("Clúster principal del nicho en cuadrante «nicho» de Callon (densidad 0.8, centralidad 0.2)"),
              "Main niche cluster in Callon «niche» quadrant (density 0.8, centrality 0.2)")
        verdadero(razon_en("razón sin plantilla xyz") == "razón sin plantilla xyz", "sin patrón → original")
        fijar_idioma("bilingue", "selftest")
    chk("traducción exacta de las razones del veredicto", t_razon_en)

    def t_evaluador_y_tablas():
        ctx = _ctx_sintetico()
        for eid in sorted(ctx.por_entidad):
            analisis_cronologico(ctx, eid, log=None)
        for eid in sorted(ctx.por_entidad):
            v = evaluar_nicho_entidad(ctx, eid, log=None)
            verdadero(v is not None, f"entidad {eid} sin veredicto")
            verdadero(v["veredicto"] in ("fuerte", "moderado", "emergente", "débil", "sin_evidencia"), v)
            igual(v["regimen"], "varios")
        verdadero(len(ctx.veredictos) == len(ctx.por_entidad))
        verdadero(0 in ctx.veredicto_datos and "si" in ctx.veredicto_datos[0], "SI calculado con pares")
        ctx.tablas = generar_tablas(ctx)
        igual(len(ctx.tablas), 70)
        t47 = next(t for t in ctx.tablas if t["id"] == "47")
        verdadero(t47["tab"] and t47["tab"]["filas"], "T47 con veredictos")
        t48 = next(t for t in ctx.tablas if t["id"] == "48")
        verdadero(t48["tab"] and t48["tab"]["filas"], "T48 con convergencia institucional")
        t49 = next(t for t in ctx.tablas if t["id"] == "49")
        verdadero(t49["tab"] and t49["tab"]["filas"], "T49 con consistencia (María tiene 2 perfiles)")
    chk("evaluador por entidad en modo «varios» + tablas T47/T48/T49", t_evaluador_y_tablas)

    def t_regimenes():
        ctx = _ctx_sintetico()
        for modo in ("unico", "varios", "instituciones", "auto"):
            ents, asig = agrupar_entidades(ctx.perfiles, modo, log=None)
            ctx.entidades, ctx.asignacion = ents, asig
            ctx.por_entidad = {i: [p for p in ctx.perfiles if asig.get(p.uid) == i]
                               for i in range(len(ents))}
            ctx.nichos_ent, ctx.grupos_nicho, ctx.crono = {}, {}, {}
            ctx.veredictos, ctx.veredicto_datos = {}, {}
            for eid, pss in ctx.por_entidad.items():
                ctx.nichos_ent[eid] = nichos_de_entidad(pss, len(ctx.perfiles), tope=25)
                ctx.grupos_nicho[eid] = agrupar_nichos(ctx.nichos_ent[eid], pss)
                analisis_cronologico(ctx, eid, log=None)
            ctx.modo = modo
            for eid in sorted(ctx.por_entidad):
                v = evaluar_nicho_entidad(ctx, eid, log=None)
                verdadero(v is not None, f"modo {modo}: entidad {eid} sin veredicto")
                igual(v["regimen"], modo, f"regimen de la corrida en modo {modo}")
                verdadero(v["veredicto"] in ("fuerte", "moderado", "emergente", "débil", "sin_evidencia"))
                if modo == "instituciones":
                    conv = ctx.veredicto_datos[eid].get("convergencia") or {}
                    verdadero(isinstance(conv, dict), "instituciones: convergencia calculada o insuficiente")
        # «unico»: la consistencia entre perfiles debe evaluarse (2 perfiles de María fusionados)
    chk("los cuatro regímenes: veredicto por entidad en unico/varios/instituciones/auto", t_regimenes)

    def t_g23():
        if not HAVE_MPL:
            return
        import tempfile as _tf
        ctx = _ctx_sintetico()
        for eid in sorted(ctx.por_entidad):
            analisis_cronologico(ctx, eid, log=None)
        for eid in sorted(ctx.por_entidad):
            evaluar_nicho_entidad(ctx, eid, log=None)
        with _tf.TemporaryDirectory() as td:
            graficas = generar_graficas(ctx, Path(td))
            g23 = next((g for g in graficas if g["id"] == "G23"), None)
            verdadero(g23 is not None, "G23 presente")
            verdadero(g23.get("path") and Path(g23["path"]).exists(), "G23 PNG generada")
    chk("gráfica G23 mapa de Callon generada", t_g23)

    def t_opciones_entre_profesores():
        # [v1.6.2] tres opciones INDEPENDIENTES: comparar / áreas comunes / tareas entre varios
        def ctx2(comp, areas, tareas):
            cfg = Cfg(autor="varios", comparar_autores=comp, explorar_areas_comunes=areas,
                      tareas_entre_varios=tareas, t_inicio=datetime(2026, 12, 27, 12, 0))
            ctx = Contexto(cfg)
            ps = []
            for nombre, obras in (
                    ("Ana Ruiz", [("Minería de datos clínica", "2020", "R", 3),
                                  ("Minería de datos educativa", "2022", "R", 2),
                                  ("Redes neuronales aplicadas", "2023", "R", 1)]),
                    ("Beto Sosa", [("Minería de datos en salud", "2021", "R", 4),
                                   ("Minería de datos y aprendizaje", "2024", "R", 2),
                                   ("Puentes de hormigón", "2019", "R", 1)])):
                pf = Perfil(fuente="pegado", etiqueta=nombre, tipo="autor",
                            nombre_detectado=nombre, estado="ok", idioma="es",
                            texto=(f"Nombre: {nombre}\nObras: " +
                                   " | ".join(o[0] for o in obras) +
                                   "\nInvestigación en minería de datos y aprendizaje automático "
                                   "con redes neuronales y datos clínicos educativos."))
                pf.obras = obras
                ps.append(pf)
            ctx.perfiles = ps
            ctx.entidades = [dict(nombre="Ana Ruiz", tipo="autor", perfiles=[ps[0].uid], confianza=1.0, orcid=""),
                             dict(nombre="Beto Sosa", tipo="autor", perfiles=[ps[1].uid], confianza=1.0, orcid="")]
            ctx.asignacion = {ps[0].uid: 0, ps[1].uid: 1}
            ctx.por_entidad = {0: [ps[0]], 1: [ps[1]]}
            ctx.docs_tokens = [tokenizar(_tema(x)) for x in ps]
            for eid, pss in ctx.por_entidad.items():
                ctx.nichos_ent[eid] = nichos_de_entidad(pss, len(pss), tope=25)
                ctx.grupos_nicho[eid] = agrupar_nichos(ctx.nichos_ent[eid], pss)
            return ctx

        def entre_varios(ctx):
            return [r for r in recomendar_tareas(ctx) if r["tipo"][0] == "Entre varios"]

        # (a) todo no → solo individual: sin áreas, sin tareas conjuntas, sin SI de lote
        ctx = ctx2("no", "no", "no")
        igual(entre_varios(ctx), [], "(a) sin tareas entre varios")
        ctx.tablas = generar_tablas(ctx)
        t55 = next(t for t in ctx.tablas if t["id"] == "55")
        verdadero(not (t55["tab"] and t55["tab"]["filas"]) and "no solicitadas" in t55["motivo"],
                  "(a) T55 omitida declarada")
        t37 = next(t for t in ctx.tablas if t["id"] == "37")
        verdadero(not (t37["tab"] and t37["tab"]["filas"]) and "no solicitada" in t37["motivo"],
                  "(a) T37 omitida declarada")
        base = construir_baseline(ctx.entidades, "varios", eid_objetivo=0,
                                  distribuciones={0: {"a": 1}, 1: {"b": 1}},
                                  comparar_autores=False)
        verdadero(base["fuente"] != "lote", "(a) sin línea base de lote")
        igual(regimen_efectivo("varios", {"tipo": "autor"}, False), "unico", "(a) régimen individual")
        # (b) comparar=no + áreas=sí + tareas=no → áreas sin comparación ni tareas conjuntas
        ctx = ctx2("no", "si", "no")
        comunes = areas_comunes(ctx)
        verdadero(any("minería" in f["tema"] or "mineria" in f["tema"]
                      for f in comunes), f"(b) área común detectada: {[f['tema'] for f in comunes]}")
        igual(entre_varios(ctx), [], "(b) sin tareas conjuntas")
        ctx.tablas = generar_tablas(ctx)
        t55 = next(t for t in ctx.tablas if t["id"] == "55")
        verdadero(t55["tab"] and t55["tab"]["filas"], "(b) T55 con filas")
        t37 = next(t for t in ctx.tablas if t["id"] == "37")
        verdadero(not (t37["tab"] and t37["tab"]["filas"]), "(b) T37 sigue omitida")
        # (c) comparar=no + áreas=sí + tareas=sí → el caso de Walfredo
        ctx = ctx2("no", "si", "si")
        verdadero(areas_comunes(ctx), "(c) áreas comunes")
        verdadero(entre_varios(ctx), "(c) tareas conjuntas sin comparar")
        # tareas=sí con áreas=no: tarea sí, informe de áreas no (dependencia declarada)
        ctx = ctx2("no", "no", "si")
        verdadero(entre_varios(ctx), "tareas sin informe de áreas")
        verdadero("usan internamente" in _declaracion_opciones(ctx)[0], "dependencia declarada")
        # (d) comparar=sí + tareas=no → comparación sin tareas conjuntas
        ctx = ctx2("si", "no", "no")
        igual(entre_varios(ctx), [], "(d) sin tareas conjuntas")
        base = construir_baseline(ctx.entidades, "varios", eid_objetivo=0,
                                  distribuciones={0: {"a": 1}, 1: {"b": 1}},
                                  comparar_autores=True)
        igual(base["fuente"], "lote", "(d) línea base de lote al comparar")
        # (e) defecto no interactivo: preguntar sin callback = no, declarado
        for clave in _OPCIONES_ENTRE_PROFESORES:
            on, origen = resolver_comparacion_autores("preguntar", 2, preguntar=None)
            verdadero(on is False and origen == "defecto_no_interactivo", f"(e) {clave}")
        on, origen = resolver_comparacion_autores("preguntar", 2, preguntar=lambda: True)
        verdadero(on is True and origen == "preguntada_si", "(e) preguntado sí")
        verdadero("no solicitado" in _declaracion_opciones(ctx2("no", "no", "no"))[0],
                  "(e) declaración no solicitado")
        verdadero("not requested" in _declaracion_opciones(ctx2("no", "no", "no"))[1],
                  "(e) declaration not requested")
    chk("v1.6.2: comparar/áreas comunes/tareas entre varios, tres opciones independientes",
        t_opciones_entre_profesores)

    def t_bibliografia_v163():
        # [v1.6.3] BibTeX/RIS/CSV estructurados + cola GUI (sin pantalla) + corrida sintética
        import tempfile as _tf2
        bib = ("@article{perez2020, title={Miner\\'ia de datos {cl\\'inica} y aprendizaje}, "
               "author={P\\'erez, Mar\\'ia and Ruiz, Ana}, year={2020}, journal={Revista IA}, "
               "abstract={Minería de datos clínica con aprendizaje automático y redes neuronales.}, "
               "keywords={minería de datos; aprendizaje automático}, doi={10.1000/xyz}}\n"
               "@inproceedings{perez2023, title=\"Redes neuronales para minería de datos\", "
               "author={María Pérez}, year=2023, booktitle={Congreso IA}}\n"
               "@misc{sinTitulo, author={Anónimo}, year={2021}}\n"
               "@string{ria = {Revista IA}}\n")
        ris = ("TY  - JOUR\nTI  - Minería de datos educativa\nAU  - Pérez, María\nAU  - Sosa, Beto\n"
               "PY  - 2022\nJO  - Revista Educación\nAB  - Minería de datos en educación y aprendizaje.\n"
               "KW  - minería de datos\nDO  - 10.1000/ris\nER  - \n"
               "TY  - JOUR\nAU  - Sin Título\nER  - \n")
        csv_txt = ("Título;Autores;Año;Revista;Resumen;Palabras clave;Citas\n"
                   "Aprendizaje automático en salud;María Pérez;2024;Revista Salud;"
                   "Aprendizaje automático y minería de datos en salud clínica.;aprendizaje automático;17\n"
                   "Obra sin año;María Pérez;;Revista Salud;Minería de datos y redes neuronales.;minería de datos;\n"
                   ";María Pérez;2020;Revista Salud;Sin título, se omite.;;3\n")
        with _tf2.TemporaryDirectory() as td:
            td = Path(td)
            (td / "perez.bib").write_text(bib, encoding="utf-8")
            (td / "perez.ris").write_text(ris, encoding="utf-8")
            (td / "perez.csv").write_bytes(csv_txt.encode("latin-1"))
            (td / "vacio.bib").write_text("", encoding="utf-8")
            logs = []
            ps = perfiles_desde_bibliografia(
                [str(td / "perez.bib"), str(td / "perez.ris"), str(td / "perez.csv"),
                 str(td / "vacio.bib")], log=lambda m, n="info": logs.append(m))
            igual(len(ps), 3, "tres perfiles bibliográficos (el vacío se descarta con aviso)")
            verdadero(any("fichero vacío" in m for m in logs), "vacío declarado en el registro")
            pb, pr, pc = ps
            igual(len(pb.obras), 2, "BibTeX: 2 obras (sin título y @string omitidos)")
            verdadero("Minería de datos clínica" in pb.obras[0][0], f"BibTeX acentos LaTeX: {pb.obras[0][0]}")
            igual(pb.obras[0][1], "2020", "BibTeX año")
            igual(pb.obras_detalle[0]["doi"], "10.1000/xyz", "BibTeX DOI")
            verdadero("María Pérez" in pb.obras_detalle[0]["autores"], "BibTeX autores Apellido, Nombre")
            igual(pb.etiqueta, "María Pérez", "etiqueta = autora más frecuente")
            igual(len(pr.obras), 1, "RIS: 1 obra (sin título omitida)")
            igual(pr.obras[0][1], "2022", "RIS año PY")
            igual(pr.obras_detalle[0]["doi"], "10.1000/ris", "RIS DOI")
            igual(len(pc.obras), 2, "CSV ; cabeceras ES: 2 obras (sin título omitida)")
            igual(pc.obras[0][3], 17, "CSV citas conservadas")
            igual(pc.obras[1][1], "", "CSV año ausente = vacío, no inventado")
            # detección por extensión en --ficheros
            igual(len(perfiles_desde_ficheros([str(td / "perez.bib")])), 1, "--ficheros .bib = bibliografía")
            # cola GUI a nivel de código (sin pantalla): convergencia con Cfg y aviso sin URL
            cola = [("scholar_html", "pagina.html"), ("bibliografia", "perez.bib"),
                    ("urls", "https://scholar.google.com/citations?user=abc")]
            fuentes = _fuentes_desde_cola(cola)
            igual(fuentes["scholar_html"], ["pagina.html"], "cola GUI scholar_html")
            igual(fuentes["bibliografia"], ["perez.bib"], "cola GUI bibliografia")
            verdadero(_scholar_html_sin_url_institucional(cola), "HTML sin URL institucional detectado")
            cola2 = cola + [("urls", "https://scholar.google.com/citations?view_op=search_authors&mauthors=universidad+de+Matanzas")]
            verdadero(not _scholar_html_sin_url_institucional(cola2), "con URL institucional no avisa")
            # planificar: bibliografía y HTML huérfano son entradas propias
            cfgp = Cfg(bibliografia=[str(td / "perez.bib")], scholar_html=[str(td / "x.html")],
                       informes="separados")
            etiquetas = [e for e, _c in planificar_informes(cfgp)]
            verdadero(any(e.startswith("Bibliografía:") for e in etiquetas), f"plan bibliografía {etiquetas}")
            verdadero(any(e.startswith("HTML Google Académico:") for e in etiquetas), f"plan HTML {etiquetas}")
            # corrida sintética completa solo con bibliografía: tablas + cronología T43
            cfg = Cfg(autor="unico", comparar_autores="no", explorar_areas_comunes="no",
                      tareas_entre_varios="no", bibliografia=[str(td / "perez.bib"),
                                                              str(td / "perez.csv")],
                      output=str(td / "salida"), informes="integrado")
            pl = Pipeline(cfg)
            pl.run()
            verdadero(pl.ctx.carpeta and Path(pl.ctx.carpeta).exists(), "corrida bibliografía: carpeta")
            t43 = next((t for t in pl.ctx.tablas if t["id"] == "43"), None)
            verdadero(t43 is not None and t43["tab"] and t43["tab"]["filas"],
                      "corrida bibliografía: cronología T43 con filas")
            verdadero(any(p.fuente == "bibliografia" and p.obras for p in pl.ctx.perfiles),
                      "corrida bibliografía: perfiles con obras estructuradas")
    chk("v1.6.3: bibliografía BibTeX/RIS/CSV, botón/cola Scholar HTML y corrida sintética",
        t_bibliografia_v163)

    def t_v164():
        # [v1.6.4] búsqueda por nombre (simulada declarada), cienciometría T56-T64, informe ES→EN
        import tempfile as _tf3
        # desambiguación: homónimo con mismos apellidos y otro nombre propio, descartado
        cands = [dict(nombre="Walfredo González Hernández", id="A1", orcid="0000-1",
                      afiliaciones=["Universidad de Matanzas"], temas=["educación"], obras=40),
                 dict(nombre="Ernesto González Hernández", id="A2", afiliaciones=[],
                      temas=[], obras=200),
                 dict(nombre="W. González Hernández", id="A3", afiliaciones=[],
                      temas=["educación"], obras=38)]
        elegido, evaluados = _elegir_candidatos("Walfredo González Hernández", cands)
        igual(elegido["id"], "A1", "candidato correcto elegido")
        verdadero(any(c["id"] == "A2" and not c["aceptable"] and c["motivos"] for c in evaluados),
                  "homónimo descartado con motivo")
        verdadero(not _puntuar_candidato("Lourdes Tarifa Lozano",
                                         dict(nombre="María de Lourdes Lozano Vilano"))[2],
                  "homónimo de un apellido descartado")
        verdadero(_puntuar_candidato("Lourdes Tarifa Lozano",
                                     dict(nombre="Lourdes Tarifa",
                                          afiliaciones=["Universidad de Matanzas"]))[2],
                  "nombre + un apellido con corroboración aceptable")
        verdadero(not _puntuar_candidato("Lourdes Tarifa Lozano",
                                         dict(nombre="Lourdes Lozano"))[2],
                  "nombre + un apellido sin corroboración descartado")
        verdadero("González Hernández, Walfredo" in _variantes_nombre("Walfredo González Hernández"),
                  "variantes del nombre")
        # ambigüedad real + elección del usuario honrada
        dos = [dict(nombre="Ana Ruiz Pérez", id="B1", afiliaciones=["UM"], temas=["educación"], obras=10),
               dict(nombre="Ana Ruiz Pérez", id="B2", afiliaciones=["UM"], temas=["educación"], obras=10)]
        el, _ev = _elegir_candidatos("Ana Ruiz Pérez", dos, preguntar=lambda n, cs: 1)
        verdadero(el.get("ambiguedad"), "ambigüedad declarada")
        igual(el["id"], "B2", "elección del usuario honrada")
        # fusión DOI/título tras enriquecer
        o1 = _obra_detalle("Aprendizaje en educación superior", 2010, "R1", 10, fuente="OpenAlex",
                           doi="10.1/a", autores=["Walfredo González Hernández", "Ana Ruiz"],
                           paises=["CU"], oa=True, oa_tipo="gold", percentil=95)
        o1b = _obra_detalle("Aprendizaje en educación superior", 2010, "R1", 12, fuente="Semantic Scholar",
                            autores=["Walfredo González Hernández"])
        o2 = _obra_detalle("Docencia y aprendizaje", 2012, "R1", 5, fuente="Crossref", doi="10.1/b",
                           autores=["Walfredo González Hernández", "Beto Sosa"],
                           paises=["CU", "ES"], percentil=92)
        o3 = _obra_detalle("Enseñanza de la pedagogía", 2014, "R2", 1, fuente="Crossref",
                           autores=["Walfredo González Hernández"], percentil=50)
        o4 = _obra_detalle("Minería de datos e informática", 2020, "R1", 20, fuente="OpenAlex",
                           doi="10.1/d", autores=["Ana Ruiz", "Walfredo González Hernández"],
                           paises=["CU"], oa=True, oa_tipo="green", percentil=99,
                           citas_por_anio={2024: 6, 2025: 4, 2019: 10})
        o5 = _obra_detalle("Software y redes de computación", 2022, "R2", 8, fuente="OpenAlex",
                           autores=["Walfredo González Hernández", "Ana Ruiz"], percentil=10)
        o6 = _obra_detalle("Inteligencia artificial y aprendizaje automático", 2024, "R3", 2,
                           fuente="OpenAlex", autores=["Walfredo González Hernández"])
        for o, pos in ((o1, "first"), (o4, "last"), (o6, "single")):
            o["posicion"] = pos
        obras = _fusionar_obras([[o1, o2, o3], [o1b, o4, o5, o6]])
        igual(len(obras), 6, "deduplicación por título/DOI")
        igual(obras[0]["citas"], 12, "citas = máximo entre fuentes")
        igual(obras[0]["citas_por_fuente"].get("OpenAlex"), 10, "citas por fuente conservadas")
        igual([o["titulo"][:12] for o in _mas_citadas(obras, 2)],
              ["Minería de d", "Aprendizaje "], "más citados determinista")
        # cronología año × área + narrativa ES/EN
        filas_c, resumen_c = cronologia_areas(obras)
        verdadero(any(f["anio"] == 2010 for f in filas_c), "cronología con años")
        nar_es = narrativa_cronologia("Walfredo González Hernández", obras, "es")
        nar_en = narrativa_cronologia("Walfredo González Hernández", obras, "en")
        verdadero(any("Áreas temáticas fundamentales" in p for p in nar_es), "narrativa ES")
        verdadero(any("Fundamental thematic areas" in p for p in nar_en), "narrative EN")
        # índices con cálculo manual: citas 20,12,8,5,2,1 → h=4, i10=2, g=6, mediana 6,5
        cfg = Cfg(autor="unico", comparar_autores="no", t_inicio=datetime(2026, 12, 27))
        ctx = Contexto(cfg)
        pf = Perfil(fuente="busqueda_nombre", etiqueta="Walfredo González Hernández", tipo="autor",
                    nombre_detectado="Walfredo González Hernández", estado="ok", idioma="es",
                    texto="Nombre: Walfredo González Hernández\nObras: educación informática minería de datos")
        pf.obras = [(o["titulo"], str(o["anio"]), o["revista"], o["citas"]) for o in obras]
        pf.obras_detalle = obras
        pf.fuentes_info = [_fuente_info("OpenAlex", "https://api.openalex.org/authors?search=x",
                                        "Walfredo González Hernández", "ok",
                                        candidatos=["Walfredo González Hernández (A1, score 1: nombre completo)"],
                                        elegidos=["Walfredo González Hernández (A1)"],
                                        obras=4, total=4, aporto="obras y citas")]
        ctx.perfiles = [pf]
        ctx.entidades = [dict(nombre="Walfredo González Hernández", tipo="autor",
                              perfiles=[pf.uid], confianza=1.0, orcid="")]
        ctx.asignacion = {pf.uid: 0}
        ctx.por_entidad = {0: [pf]}
        ctx.docs_tokens = [tokenizar(_tema(pf))]
        ctx.nichos_ent[0] = nichos_de_entidad([pf], 1, tope=25)
        ctx.grupos_nicho[0] = agrupar_nichos(ctx.nichos_ent[0], [pf])
        inds = {f["indice_es"]: f["valor"] for f in indices_entidad(ctx, 0, anio_actual=2026)}
        igual(inds["Obras recuperadas (deduplicadas)"], 6, "índice obras")
        igual(inds["Índice h"], 4, "h manual")
        igual(inds["Índice i10 (obras con ≥10 citas)"], 2, "i10 manual")
        igual(inds["Índice g (Egghe)"], 6, "g manual")
        verdadero(str(inds["Mediana de citas por obra"]).replace(",", ".") == "6.5", "mediana manual")
        # impacto normalizado: percentiles 95,92,50,99,10 → media 69.2, top10 60 %, top1 20 %
        imp = impacto_normalizado(obras)
        igual(imp["n"], 5, "percentil n")
        verdadero(abs(imp["media"] - 69.2) < 0.01, f"media percentil {imp['media']}")
        igual(imp["top10"], 60.0, "top10 manual")
        igual(imp["top1"], 20.0, "top1 manual")
        # distribución: núcleo h 4 obras, citas 20+12+8+5=45, exceso 45-16=29
        dist = distribucion_citas(obras, anio_actual=2026)
        igual(dist["h"], 4, "dist h")
        igual(dist["nucleo_citas"], 45, "citas núcleo h")
        igual(dist["nucleo_exceso"], 29, "exceso h")
        verdadero(dist["gini"] is not None and 0 < dist["gini"] < 1, "Gini calculado")
        igual(dist["recientes"], 10, "citas recientes 5 años (2024+2025)")
        # coautoría / revistas / OA / trayectoria / emergencia
        co = coautoria_entidad(obras, "Walfredo González Hernández")
        igual(co["coautores"], 2, "coautores distintos")
        verdadero(co["internacional_pct"] == 33.3, f"internacional {co['internacional_pct']}")
        rev = revistas_oa_doi(obras)
        igual(rev["revistas"], 3, "revistas distintas")
        igual(rev["nucleo"], [("R1", 3)], "núcleo Bradford")
        verdadero(rev["oa_pct"] == 100.0 and rev["oa_n"] == 2, "OA % con denominador declarado")
        tray = trayectoria_quinquenal(obras)
        igual([t["obras"] for t in tray], [3, 0, 3], "quinquenios 2010/2015/2020")
        verdadero(emergencia_tematica(obras, anio_actual=2026), "emergencia temática")
        # foto: extracción pura + ausente/aportada
        igual(_foto_de_html('<img id="gsc_prf_pup" src="https://x.test/f.jpg">'),
              "https://x.test/f.jpg", "foto Scholar")
        igual(_foto_de_html('<meta property="og:image" content="/f.png">', "https://x.test"),
              "https://x.test/f.png", "foto og:image")
        igual(_foto_de_html("<html></html>"), "", "foto ausente")
        ruta_foto, fuente_foto, es_local = _foto_entidad(ctx, 0)
        igual((ruta_foto, es_local), ("", False), "sin foto → recuadro declarado")
        # cola GUI nombre/foto (sin pantalla)
        fuentes = _fuentes_desde_cola([("nombre", "Ana Ruiz"), ("foto", "ana.jpg")])
        igual(fuentes["nombre"], ["Ana Ruiz"], "cola GUI nombre")
        igual(fuentes["foto"], ["ana.jpg"], "cola GUI foto")
        # búsqueda simulada declarada: OpenAlex paginado + Crossref con homónimo descartado
        respuestas = {}
        def fake_get(proveedor, url, cabeceras=None, timeout=30):
            if proveedor == "OpenAlex" and "/authors?" in url:
                return (json.dumps({"results": [
                    dict(id="https://openalex.org/A1", display_name="Walfredo González Hernández",
                         orcid="https://orcid.org/0000-0001-8974-3721", works_count=2,
                         last_known_institutions=[{"display_name": "Universidad de Matanzas"}],
                         topics=[{"display_name": "education", "count": 2}])]}), "ok", "")
            if proveedor == "OpenAlex" and "cursor=%2A" in url or (proveedor == "OpenAlex" and "cursor=*" in url):
                return (json.dumps({"meta": {"count": 2, "next_cursor": "c2"}, "results": [
                    dict(title="Aprendizaje en educación", publication_year=2010, cited_by_count=7,
                         doi="https://doi.org/10.1/a", authorships=[],
                         primary_location={"source": {"display_name": "R1"}})]}), "ok", "")
            if proveedor == "OpenAlex" and "cursor=c2" in url:
                return (json.dumps({"meta": {"count": 2, "next_cursor": None}, "results": [
                    dict(title="Minería de datos", publication_year=2020, cited_by_count=9,
                         doi="https://doi.org/10.1/d", authorships=[],
                         primary_location={"source": {"display_name": "R2"}})]}), "ok", "")
            if proveedor == "Crossref":
                return (json.dumps({"message": {"total-results": 2, "items": [
                    dict(title=["Obra ajena"], author=[{"given": "Ernesto", "family": "González Hernández"}],
                         published={"date-parts": [[2019]]}, **{"is-referenced-by-count": 3}),
                    dict(title=["Docencia universitaria"],
                         author=[{"given": "Walfredo", "family": "González Hernández"}],
                         published={"date-parts": [[2015]]}, **{"is-referenced-by-count": 4})]}}), "ok", "")
            return (None, "bloqueo", "HTTP 429 simulado")
        original_get = globals()["_get_fuente"]
        globals()["_get_fuente"] = fake_get
        _PROVEEDORES_429.clear()
        try:
            obras_oa, info_oa = _buscar_openalex("Walfredo González Hernández")
            obras_cr, info_cr = _buscar_crossref("Walfredo González Hernández")
        finally:
            globals()["_get_fuente"] = original_get
            _PROVEEDORES_429.clear()
        igual(len(obras_oa), 2, "OpenAlex paginación simulada")
        igual(len(obras_cr), 1, "Crossref homónimo descartado simulado")
        verdadero(any("descartados" in c for c in info_cr["candidatos"]), "descarte declarado")
        # tablas T56-T64 + informe Word ES primero con foto/índices/fuentes
        for eid in sorted(ctx.por_entidad):
            analisis_cronologico(ctx, eid, log=None)
            evaluar_nicho_entidad(ctx, eid, log=None)
        ctx.tablas = generar_tablas(ctx)
        igual(len(ctx.tablas), 70, "70 tablas T01-T70")
        for tid in ("56", "57", "58", "59", "60", "61", "62", "63"):
            t = next(x for x in ctx.tablas if x["id"] == tid)
            verdadero(t["tab"] and t["tab"]["filas"], f"T{tid} con filas")
        t64 = next(x for x in ctx.tablas if x["id"] == "64")
        verdadero(t64["motivo"], "T64 omitida con motivo sin institución")
        if HAVE_DOCX:
            with _tf3.TemporaryDirectory() as td:
                ctx.carpeta = Path(td)
                ruta = Path(td) / "Informe_Nichos.docx"
                generar_word(ctx, ruta)
                from docx import Document as _Doc
                _doc = _Doc(str(ruta))
                texto = "\n".join([p.text for p in _doc.paragraphs] +
                                  [c.text for t in _doc.tables for f in t.rows for c in f.cells])
                verdadero(texto.index("PARTE I — INFORME COMPLETO EN ESPAÑOL") <
                          texto.index("PART II — COMPLETE REPORT IN ENGLISH"),
                          "informe: español primero")
                verdadero("Foto no disponible en las fuentes accesibles" in texto,
                          "recuadro de foto no disponible")
                verdadero("3. Foto, índices y especialización en 3 niveles por persona" in texto,
                          "sección foto/índices al inicio")
                verdadero("5. Fuentes de información" in texto, "fuentes tras el método")
                verdadero(texto.index("4. Método") < texto.index("5. Fuentes de información"),
                          "método antes que fuentes")
                verdadero("Áreas temáticas fundamentales de Walfredo" in texto, "cronología redactada")
    chk("v1.6.4: búsqueda por nombre, cienciometría T56-T64, foto/índices/fuentes, ES→EN",
        t_v164)

    def t_v165():
        # [v1.6.5] clasificación 3 niveles ES/EN, multietiqueta, rollup, nicho L3, taxonomía externa
        res = taxonomia3_resumen()
        verdadero(res["nivel1"] >= 10 and res["nivel2"] >= 30 and res["nivel3"] >= 60,
                  f"taxonomía incorporada {res}")
        o_es = _obra_detalle("Aproximación al aprendizaje desarrollador en la Educación Superior",
                             2018, "Educação", 7, fuente="Semantic Scholar")
        sel = clasificar_obra3(o_es)
        verdadero(sel and sel[0]["ruta_es"].startswith("Educación > Aprendizaje > Aprendizaje desarrollador"),
                  f"ruta ES {sel}")
        verdadero(abs(sum(c["peso"] for c in sel) - 1.0) < 0.001, "peso fraccionado suma 1")
        o_en = _obra_detalle("Creativity development in informatics teaching using the project focus",
                             2013, "iJEP", 19, fuente="Semantic Scholar")
        rutas_en = [c["ruta_en"] for c in clasificar_obra3(o_en)]
        verdadero(any("Didactics of informatics" in r for r in rutas_en), f"ruta EN {rutas_en}")
        verdadero(any("Creative learning" in r for r in rutas_en), "multietiqueta creatividad")
        o_ia = _obra_detalle("Alfabetización en IA y entornos virtuales de aprendizaje",
                             2024, "R", 2, fuente="Crossref")
        rutas_ia = [c["ruta_es"] for c in clasificar_obra3(o_ia)]
        verdadero(any(r.endswith("Alfabetización en IA") for r in rutas_ia), f"IA {rutas_ia}")
        igual(clasificar_obra3(_obra_detalle("Quantum chromodynamics lattice", 2020, "R", 1)), [],
              "sin clasificar declarado, no forzado")
        obras = [o_es, o_en, o_ia,
                 _obra_detalle("La competencia desarrollar sistemas web en la formación del profesional informático",
                               2019, "R", 5, fuente="Crossref"),
                 _obra_detalle("Definición del aprendizaje desarrollador de la informática",
                               2019, "R", 5, fuente="Crossref"),
                 _obra_detalle("Instrumento para evaluar interacciones en foros virtuales",
                               2011, "R", 8, fuente="Crossref")]
        nn = nicho_nivel3(obras)
        verdadero(nn["perfil"]["clasificadas"] >= 5, f"clasificadas {nn['perfil']}")
        # con umbral por defecto (≥5) este corpus pequeño NO declara nicho fino: sin forzar
        verdadero(nn["nivel"] != 3 and nn["veredicto_global"] in ("sin_nicho", "sin_evidencia"),
                  f"sin nicho con corpus pequeño {nn['veredicto_global']}")
        nn2 = nicho_nivel3(obras, umbral=dict(obras=2, pct=10.0, anios=2))
        verdadero(nn2["nivel"] == 3 and nn2["principal"] is not None, f"nicho L3 umbral bajo {nn2['principal']}")
        nn = nn2
        verdadero(">" in nn["principal"]["ruta_es"], "ruta completa, no área amplia sola")
        verdadero(nn["principal"]["veredicto"] in ("fuerte", "moderado", "emergente", "débil"),
                  "veredicto por especialidad")
        verdadero(nn["perfil"]["nivel2"] and nn["perfil"]["nivel1"], "rollup L2/L1")
        cron = cronologia_nivel3(obras)
        verdadero(any(d["nivel"] == 3 for d in cron) and any(d["nivel"] == 2 for d in cron),
                  "cronología año × L3 y L2")
        nar = narrativa_cronologia("Walfredo González Hernández", obras, "es")
        verdadero(any("Especialidades de nivel 3" in x for x in nar), "cronología redactada L3")
        # taxonomía externa exportar/cargar (JSON y CSV) y restaurar incorporada
        import tempfile as _tf5
        with _tf5.TemporaryDirectory() as td:
            rj = str(Path(td) / "tax.json")
            exportar_taxonomia3(rj)
            n, err = cargar_taxonomia3(rj)
            verdadero(n == res["nivel3"] and not err, f"taxonomía JSON {n} {err}")
            rc = str(Path(td) / "tax.csv")
            exportar_taxonomia3(rc)
            n2, err2 = cargar_taxonomia3(rc)
            verdadero(n2 == res["nivel3"], f"taxonomía CSV {n2} {err2}")
            globals()["_TAX3_ACTIVA"] = None
            globals()["_TAX3_ORIGEN"] = "incorporada v1.6.5 / built-in v1.6.5"
        # recurrencia != citas + umbral mínimo + autor sin nicho
        def _o(t, a, c=0):
            return _obra_detalle(t, a, "R", c, fuente="X")
        corpus = [_o(f"Aprendizaje desarrollador estudio {i}", 2015 + i, 1) for i in range(6)]
        corpus.append(_o("Alfabetización en IA", 2024, 100))
        nnr = nicho_nivel3(corpus)
        verdadero(nnr["mas_recurrente"]["ruta_es"].endswith("Aprendizaje desarrollador"),
                  "más recurrente = aprendizaje desarrollador")
        verdadero(nnr["mas_citada"]["ruta_es"].endswith("Alfabetización en IA"),
                  "más citada = alfabetización en IA (diverge)")
        verdadero(nnr["principal"]["ruta_es"].endswith("Aprendizaje desarrollador"),
                  "nicho pondera recurrencia+persistencia, no solo citas")
        verdadero(not [d for d in nnr["rutas"] if d["obras"] < 5 and d["supera_umbral"]],
                  "2-3 artículos nunca superan el umbral")
        disperso = [_o("Marketing digital", 2020, 5), _o("Historia local", 2021, 5),
                    _o("Física cuántica", 2022, 5), _o("Derecho civil", 2023, 5),
                    _o("Biología marina", 2024, 5), _o("Economía rural", 2024, 5)]
        igual(nicho_nivel3(disperso)["veredicto_global"], "sin_nicho",
              "autor disperso = sin nicho (no sin evidencia)")
    chk("v1.6.5: taxonomía 3 niveles, nicho fino L3, cronología L3, taxonomía externa", t_v165)

    # --- resumen
    print("=" * 70)
    total = ok + len(omitidas) + len(fallidas)
    print(f"Selftest: {ok}/{total} OK · {len(omitidas)} omitidas · {len(fallidas)} fallidas")
    if fallidas:
        print("FALLIDAS: " + "; ".join(fallidas))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
