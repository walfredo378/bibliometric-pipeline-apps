#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Análisis Comparativo de Sentimientos en Redes Sociales y Conversaciones  ·  v4.0
=========================================================================================
v4.0 · CUALQUIER RED SOCIAL + WHATSAPP INDIVIDUAL Y GRUPAL:
  · Ya no solo Facebook/TikTok ni solo Excel: cualquier red social o mensajería desde el archivo que el
    investigador exportó o descargó legítimamente (Excel, CSV/TSV, JSON, JSONL, TXT, HTML, Parquet, ZIP),
    con detección de plataforma, texto, fecha, AUTOR, grupo e interacciones, y nombre libre para redes
    no catalogadas. El programa NO hace scraping ni pide credenciales de ninguna red.
  · WhatsApp: exportación oficial del chat entre dos personas o de un grupo, en .txt (Android e iOS) o
    en el .zip, con mensajes multilínea, sistema/multimedia/eliminados/editados clasificados y CONTADOS
    pero nunca puntuados como texto neutral; fecha día/mes o mes/día inferida y declarada si es ambigua.
  · Nueva sección «Conversación / Conversation» para WhatsApp y para cualquier red con autor: tabla por
    participante (volumen exacto n/%, sentimiento, emoción, días activos, multimedia, inicios, respuestas
    y latencia mediana), quién responde a quién, evolución y actividad horaria por participante, silencios
    más largos y equilibrio de la palabra. Anonimización opcional P01, P02… también dentro del texto.
  · CLI: --whatsapp Nombre=chat.txt|chat.zip, --anonimizar, --orden-fecha, --ventana-respuesta, --selftest.
v3.2 · CORRECCIÓN DE PORCENTAJES EXACTOS: todos los valores porcentuales que el programa
  reporta (tablas KPI, conclusiones automáticas, gráficas y registro) se calculan AHORA como
  cociente exacto de conteos absolutos (n / N × 100) redondeado a 2 decimales, y se acompañan
  de los conteos absolutos (n Positivo, n Neutral, n Negativo, n Sarcasmo, n Urgencia alta,
  n emoción dominante). Así ningún porcentaje implica fracciones de comentarios imposibles
  (p. ej. 53,3 % de 880 = 469,04 → ahora se reporta el cociente real de los conteos).
  Además: las columnas de identificador (p. ej. ID_COMENTARIO) ya no se detectan como métricas
  de interacción (engagement).
Evolución de «Sentiments.py» v2.0: añade un módulo de IA/ML (scikit-learn) que profundiza el análisis.

QUÉ HACE
  1. Interfaz gráfica (Tkinter) donde se selecciona un archivo por red social o chat
     (Excel, CSV/TSV, JSON/JSONL, TXT, HTML, Parquet o ZIP de WhatsApp), con vista previa de lo detectado.
  2. Aplica a CADA red el mismo análisis híbrido: polaridad, sarcasmo, emociones,
     aspectos (con su polaridad local), intención y urgencia, evolución temporal,
     nubes de palabras.
  3. Genera el análisis COMPARATIVO entre redes: KPIs, polaridad, distribución de
     scores, emociones, aspectos, evolución temporal, día/franja horaria,
     intención/urgencia, engagement, vocabulario distintivo, correlación temporal
     y pruebas estadísticas (Kruskal-Wallis, Mann-Whitney con Holm, chi-cuadrado).
  4. NUEVO · MÓDULO DE MACHINE LEARNING (scikit-learn), por red y entre redes:
       · Clasificación: modelos comparados con validación cruzada (regresión logística, SVM,
         Naive Bayes, red neuronal MLP, ensamble; modo «completo» añade Random Forest), multitarea (polaridad, emoción,
         intención, urgencia), términos más influyentes y mensajes donde el ML discrepa del léxico.
       · Regresión: predicción del score continuo y de las interacciones (Gradient Boosting).
       · Agrupamiento: K-Means (k por silueta) sobre TF-IDF+LSA y modelado de temas con NMF.
       · Pronóstico: series temporales con selección de modelo por backtest e intervalos de confianza.
       · Anomalías: Isolation Forest (mensajes) y z-score robusto (periodos/crisis).
       · Entre redes: transferencia de modelos, similitud de vocabulario, huella lingüística,
         temas conjuntos y pronósticos comparados.
  5. Los informes y gráficos aparecen en pestañas a medida que se generan.
  6. Al terminar se GUARDA AUTOMÁTICAMENTE una carpeta «Resultados_Sentimientos_<fecha>» con el
     informe en Word (.docx), HTML autocontenido, Excel y gráficos PNG. Además hay botones de
     exportación (Word, Excel, HTML, PNG, Guardar todo, Abrir carpeta) siempre visibles.

USO
  python analisis_sentimientos_redes.py                    -> abre la interfaz gráfica
  python analisis_sentimientos_redes.py --headless \\
         --red Instagram=ig.xlsx --red TikTok=tk.xlsx --salida resultados/
  python analisis_sentimientos_redes.py --headless --red X=x.xlsx --sin-ml          -> sin Machine Learning
  python analisis_sentimientos_redes.py --headless --red X=x.xlsx --ml-completo     -> ML con Random Forest (más lento)
  python analisis_sentimientos_redes.py --headless --red X=x.xlsx --sin-word --sin-png
  python analisis_sentimientos_redes.py --headless --red X=x.xlsx --clusters 5 --horizonte 8
  python Sentiments4.py --headless --whatsapp "Grupo curso=chat.zip" --red TikTok=tiktok.json --salida resultados/
  python Sentiments4.py --headless --whatsapp "Pareja=chat.txt" --anonimizar --sin-ml
  python Sentiments4.py --selftest        -> pruebas sintéticas de WhatsApp y formatos (sin datos reales)

DEPENDENCIAS: ver requirements.txt (obligatorias: pandas, numpy, matplotlib, openpyxl;
recomendadas: scikit-learn (ML) y python-docx (informe Word); opcionales: scipy, vaderSentiment, wordcloud, pyyaml,
transformers+torch).
"""
from __future__ import annotations

import argparse
import base64
import csv
import zipfile
import copy
import html as htmllib
import io
import json
import logging
import math
import os
import queue
import re
import sys
import threading
import time
import traceback
import unicodedata
import warnings
from collections import Counter, OrderedDict
from dataclasses import dataclass, field
from datetime import datetime
from functools import lru_cache
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")
warnings.filterwarnings("ignore", module="sklearn")
warnings.filterwarnings("ignore", message="Glyph .* missing from font")   # emojis que la fuente no dibuja
warnings.filterwarnings("ignore", category=UserWarning, message=".*stop_words.*")

import numpy as np
import pandas as pd
import matplotlib
from matplotlib.figure import Figure
from matplotlib.patches import Wedge, Circle

# ---- dependencias opcionales (el programa degrada con elegancia sin ellas) ----
try:
    from scipy import stats as sps
except ImportError:                                   # pragma: no cover
    sps = None
try:
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
except ImportError:                                   # pragma: no cover
    SentimentIntensityAnalyzer = None
try:
    from wordcloud import WordCloud
except ImportError:                                   # pragma: no cover
    WordCloud = None
try:
    import yaml
except ImportError:                                   # pragma: no cover
    yaml = None
try:
    import docx as _docx                              # informe Word (se intenta instalar automáticamente si falta)
except ImportError:                                   # pragma: no cover
    _docx = None
try:                                                  # Machine Learning (si falta, el resto del programa sigue funcionando)
    from sklearn.base import clone
    from sklearn.cluster import KMeans
    from sklearn.decomposition import NMF, PCA, TruncatedSVD
    from sklearn.ensemble import (HistGradientBoostingRegressor, IsolationForest, RandomForestClassifier,
                                  VotingClassifier)
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.impute import SimpleImputer
    from sklearn.inspection import permutation_importance
    from sklearn.linear_model import LogisticRegression, Ridge
    from sklearn.metrics import (accuracy_score, balanced_accuracy_score, confusion_matrix, f1_score,
                                 mean_absolute_error, r2_score, silhouette_score)
    from sklearn.model_selection import KFold, StratifiedKFold, cross_val_predict, train_test_split
    from sklearn.naive_bayes import ComplementNB
    from sklearn.neural_network import MLPClassifier
    from sklearn.pipeline import Pipeline, make_pipeline
    from sklearn.preprocessing import Normalizer, StandardScaler
    from sklearn.svm import LinearSVC
    SKLEARN_OK = True
except ImportError:                                   # pragma: no cover
    SKLEARN_OK = False

APP_NAME = "Análisis de Sentimientos en Redes Sociales y Conversaciones"
APP_VERSION = "4.0"

# ============================================================================
# 1. CONFIGURACIÓN
# ============================================================================
EMOTIONS = ["Alegría", "Tristeza", "Enojo", "Miedo", "Sorpresa", "Asco", "Neutral"]
POL_ORDER = ["Positivo", "Neutral", "Negativo"]
INTENTS = ["Pregunta", "Agradecimiento", "Queja", "Recomendación", "Promoción/Spam", "Elogio", "Información"]
URG_ORDER = ["Bajo", "Medio", "Alto"]

DEFAULT_CONFIG: Dict[str, Any] = {
    "analysis": {
        "polarity_thresholds": {"positive": 0.05, "negative": -0.05},
        "batch_size": 32,
        "min_chars": 3,
        "min_aspect_mentions": 3,
        "context_window": 5,
        "adjust_sarcasm": False,
        "drop_duplicates": False,
        "transformer_weight": 0.5,
    },
    "ml": {
        "enabled": True,              # activa todo el módulo de Machine Learning
        "random_state": 42,
        "cv_folds": 5,                # folds de validación cruzada
        "max_features": 6000,         # tamaño máximo del vocabulario TF-IDF
        "mode": "rapido",             # "rapido" (recomendado) | "completo" (añade Random Forest; 3-5 veces más lento)
        "max_cv_samples": 3000,       # máx. de mensajes para comparar modelos (acelera redes grandes)
        "min_messages": 60,           # mínimo de mensajes válidos para entrenar
        "models": ["logreg", "svm", "nb", "mlp", "voting"],
        "k_max": 8,                   # k máximo a explorar en K-Means
        "n_clusters": 0,              # 0 = k automático por silueta
        "n_topics": 0,                # 0 = nº de temas automático
        "forecast_horizon": 4,        # periodos a pronosticar
        "anomaly_contamination": 0.03,  # proporción esperada de mensajes atípicos
        "anomaly_z": 3.0,             # umbral del z-score robusto para periodos anómalos
    },
    "output": {
        "auto_save": True,            # guardar automáticamente al terminar (GUI)
        "word": True,                 # incluir informe .docx
        "png": True,                  # incluir gráficos PNG
        "folder": "",                 # vacío = carpeta del primer archivo .xlsx
    },
    "conversation": {               # WhatsApp y cualquier fuente con autor (v4.0)
        "response_window_min": 60,  # respuesta = otro participante en <= estos minutos
        "initiation_gap_hours": 6,  # inicio = tras un silencio >= estas horas
        "top_participants": 15,     # participantes en las gráficas principales
    },
    "use_transformers": False,
    "sentiment_model": "pysentimiento/robertuito-sentiment-analysis",
    "emotions_model": "pysentimiento/robertuito-emotion-analysis",
    # '*' al final = prefijo (video* -> video, videos, videoclip...). Sin tildes da igual.
    "aspects": OrderedDict([
        ("Contenido", ["contenido*", "video*", "foto*", "publicacion*", "post*", "historia*", "reel*",
                       "canal", "serie*", "episodio*", "transmision*", "live", "directo"]),
        ("Producto/Servicio", ["producto*", "servicio*", "calidad", "funcion*", "diseno", "modelo*",
                               "app", "aplicacion*", "version", "actualizacion*", "funcionalidad*"]),
        ("Precio", ["precio*", "caro*", "barato*", "costo*", "cuesta*", "oferta*", "descuento*",
                    "pago*", "cobr*", "tarifa*", "suscripcion*"]),
        ("Atención al cliente", ["atencion", "soporte", "servicio al cliente", "respuesta*", "respond*",
                                 "ayuda", "trato", "reclamo*", "queja*", "asistencia"]),
        ("Entrega/Envío", ["envio*", "entrega*", "pedido*", "paquete*", "llego", "demora*", "retraso*"]),
        ("Usabilidad/Plataforma", ["plataforma*", "interfaz", "error*", "falla*", "fallo*", "bug*",
                                   "crash*", "pagina*", "sitio", "login", "cuenta*", "algoritmo*"]),
        ("Marca/Reputación", ["marca*", "empresa*", "compania*", "reputacion", "imagen", "publicidad",
                              "campana*", "anuncio*", "influencer*"]),
        ("Comunidad/Interacción", ["comunidad*", "comentario*", "seguidor*", "usuario*", "gente",
                                   "moderacion", "troll*", "spam*", "bot", "bots"]),
        ("Seguridad/Privacidad", ["privacidad", "seguridad", "datos", "hack*", "estafa*", "fraude*",
                                  "robo", "phishing", "clonad*"]),
        ("Comunicación/Conversación", ["mensaje*", "respuesta*", "llamada*", "chat", "conversacion*",
                                       "audio*", "nota de voz", "videollamada*", "grupo*"]),
        ("Relaciones/Familia", ["familia", "madre", "padre", "hijo*", "hija*", "pareja", "amigo*",
                                "amiga*", "esposo", "esposa", "hermano*", "hermana*"]),
    ]),
    "urgency_keywords": ["urgente", "urgencia", "inmediato", "inmediatamente", "ahora mismo", "cuanto antes",
                         "lo antes posible", "ayuda", "auxilio", "emergencia", "sos", "hoy mismo",
                         "ya mismo", "asap", "plazo", "vence", "no puedo mas", "respondan"],
}


def deep_merge(base: dict, over: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in (over or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict) and k != "aspects":
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def load_config(path: Optional[str]) -> dict:
    """Carga un config.yaml (compatible con el de la v1.0) y lo fusiona con los valores por defecto."""
    if not path:
        return copy.deepcopy(DEFAULT_CONFIG)
    if yaml is None:
        raise RuntimeError("Para cargar un YAML instale pyyaml:  pip install pyyaml")
    with open(path, "r", encoding="utf-8") as f:
        user = yaml.safe_load(f) or {}
    return deep_merge(DEFAULT_CONFIG, user)


def parse_aspects_text(txt: str) -> "OrderedDict[str, List[str]]":
    out: "OrderedDict[str, List[str]]" = OrderedDict()
    for line in txt.splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        kws = [w.strip() for w in v.split(",") if w.strip()]
        if k.strip() and kws:
            out[k.strip()] = kws
    return out


def aspects_to_text(aspects: dict) -> str:
    return "\n".join(f"{k}: {', '.join(v)}" for k, v in aspects.items())


# ============================================================================
# 2. UTILIDADES DE TEXTO
# ============================================================================
def strip_accents(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def emo_col(e: str) -> str:
    return "emo_" + strip_accents(e).lower()


WORD_RE = re.compile(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?")
TOK_RE = re.compile(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?|,")   # incluye la coma como límite de cláusula
SENT_SPLIT = re.compile(r"[.!?;\n]+")
URL_RE = re.compile(r"(?:https?://|www\.)\S+", re.I)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
MENTION_RE = re.compile(r"(?<![\w@])@\w+")
HASHTAG_RE = re.compile(r"#(\w+)")
PHONE_RE = re.compile(r"\b\d{9,15}\b")
RT_RE = re.compile(r"^\s*RT\s+@\w+:?\s*", re.I)
CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\u200b\u200c\u200d\ufeff]")
ELONG_RE = re.compile(r"(\w)\1{3,}")
LETTER_RE = re.compile(r"[A-Za-zÀ-ÿ]")
EMOJI_RE = re.compile("[\U0001F1E6-\U0001F1FF\U0001F300-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u2300-\u23FF]")


def to_text(v: Any) -> str:
    if v is None or v is pd.NA:
        return ""
    if isinstance(v, float) and math.isnan(v):
        return ""
    return str(v)


def _split_camel(m: "re.Match") -> str:
    tag = m.group(1).replace("_", " ")
    return " " + re.sub(r"([a-záéíóúñ0-9])([A-ZÁÉÍÓÚÑ])", r"\1 \2", tag) + " "


def clean_text(text: Any) -> Tuple[str, Dict[str, int]]:
    """Limpieza pensada para redes sociales. Conserva emojis, mayúsculas y signos (aportan señal).
    Devuelve (texto_limpio, metadatos{n_urls, n_menciones, n_hashtags})."""
    t = htmllib.unescape(to_text(text))
    t = CTRL_RE.sub("", t)
    meta = {"n_urls": len(URL_RE.findall(t)), "n_menciones": len(MENTION_RE.findall(t)),
            "n_hashtags": len(HASHTAG_RE.findall(t))}
    t = RT_RE.sub("", t)
    t = URL_RE.sub(" ", t)
    t = EMAIL_RE.sub(" ", t)
    t = MENTION_RE.sub(" ", t)
    t = HASHTAG_RE.sub(_split_camel, t)      # '#NoMeGusta' -> 'No Me Gusta'
    t = PHONE_RE.sub(" ", t)
    t = ELONG_RE.sub(r"\1\1\1", t)           # 'buenísimooooo' -> 'buenísimooo'
    t = re.sub(r"\s+", " ", t).strip()
    return t, meta


_ES_STOP = set("""a al algo algun alguna algunas alguno algunos ante antes aqui asi aun aunque bajo cada casi como con contra
cual cuales cuando de del desde donde dos el ella ellas ello ellos en entre era eran eres es esa esas ese eso esos esta
estaba estan estar este esto estos estoy fue fueron ha haber habia han hasta hay he hemos la las le les lo los mas me mi
mis mucho muy nada ni no nos nosotros o os otra otro otros para pero poco por porque que quien se sea ser si sido sin
sobre su sus tambien te tenia tengo ti todo todos tu tus un una uno unos vamos van voy vez y ya yo ha han fue son soy
somos eso esa ahi alla asi ese esas ver va vas dar da dan hacer hace hizo cosa cosas q xq pq pa tan tanto tiene tienen
jaja jajaja jeje jiji rt via https http com www""".split())
_EN_STOP = set("""a about after all also am an and any are as at be been but by can could did do does for from had has have he her
here him his how i if in into is it its just me my no not of on or our out she so some than that the their them then there
these they this to too up us was we were what when where which who why will with would you your dont im ive thats""".split())
STOPWORDS = {strip_accents(w) for w in (_ES_STOP | _EN_STOP)}
_ES_ONLY = _ES_STOP - _EN_STOP
_EN_ONLY = _EN_STOP - _ES_STOP


def content_tokens(text: str) -> List[str]:
    """Palabras 'de contenido' (minúsculas, con tilde, sin stopwords) para nubes y vocabulario."""
    out = []
    for w in re.findall(r"[A-Za-zÀ-ÿ]{3,}", text.lower()):
        if strip_accents(w) in STOPWORDS:
            continue
        out.append(w)
    return out


# ============================================================================
# 3. LÉXICOS (español sin tildes + inglés básico). Escala tipo VADER: -4 … +4
# ============================================================================
def _parse_lex(block: str) -> Dict[str, float]:
    d = {}
    for tok in block.split():
        w, v = tok.rsplit(":", 1)
        d[w] = float(v)
    return d


_LEX_POS_ES = """
excelente:3.2 genial:3.0 increible:2.8 fantastico:3.0 maravilloso:3.0 espectacular:3.0 perfecto:2.9 brillante:2.6
magnifico:3.0 extraordinario:2.9 impecable:2.8 hermoso:2.8 divino:2.6 sensacional:3.0 estupendo:2.8 fabuloso:2.9
excelencia:2.8 buenisimo:3.0 bueno:1.9 buena:1.9 bonito:2.2 lindo:2.2 precioso:2.7 feliz:2.7 felicidad:2.7 alegre:2.3
alegria:2.6 contento:2.3 satisfecho:2.3 satisfaccion:2.3 agradable:2.0 amable:2.0 gracias:1.8 exito:2.5 exitoso:2.5
mejor:2.0 mejora:1.8 mejoro:1.8 mejorado:1.8 progreso:1.5 facil:1.4 rapido:1.4 eficiente:2.2 efectivo:2.0 confiable:2.3
confianza:2.0 calidad:1.5 recomendable:2.3 recomiendo:2.0 recomendado:2.0 inspirador:2.8 inspirar:2.0 amor:3.0 amo:2.6
adoro:3.0 querido:2.0 carino:2.5 top:2.0 crack:2.0 joya:2.0 brutal:1.8 chido:2.0 bacan:2.3 guay:2.0 mola:1.8 copado:2.2
piola:1.8 genio:2.5 bravo:2.5 felicidades:3.0 enhorabuena:3.0 bendiciones:2.5 victoria:2.2 logro:2.2 logrado:2.0 ideal:2.2
favorito:2.2 honesto:2.0 respeto:1.8 respetuoso:2.0 solidario:2.2 apoyo:1.8 valiente:2.2 gusta:2.0 gustan:2.0 encanta:3.0
encantan:3.0 util:2.5 claro:2.0 bien:1.5 aprobado:2.5 motivador:3.0 agradecido:3.0 gran:1.5 mejores:2.2 gratis:1.2
"""
_LEX_NEG_ES = """
malo:-2.3 mala:-2.3 mal:-2.0 pesimo:-3.3 terrible:-3.0 horrible:-3.2 horroroso:-3.2 horrendo:-3.2 asqueroso:-3.2 asco:-3.0
desastre:-3.0 desastroso:-3.0 fatal:-3.0 basura:-3.0 porqueria:-3.0 estafa:-3.5 fraude:-3.5 robo:-3.0 ladron:-3.0
mentira:-2.5 mentiroso:-2.8 engano:-2.8 falso:-2.2 odio:-3.2 odia:-3.0 odian:-3.0 odiar:-3.0 odiamos:-3.0 detesto:-3.0
detestable:-3.0 aburrido:-2.0 aburrimiento:-2.0 lento:-1.5 lenta:-1.5 caro:-1.5 carisimo:-2.5 tardanza:-1.8 problema:-1.8
error:-1.8 falla:-1.8 fallo:-1.8 bug:-1.5 roto:-1.8 danado:-2.0 inservible:-2.5 inutil:-2.5 ridiculo:-2.3 vergonzoso:-2.6
verguenza:-2.0 lamentable:-2.8 penoso:-2.2 patetico:-2.8 pobre:-1.2 idiota:-3.0 estupido:-2.8 imbecil:-3.2 tonto:-2.0
maldito:-2.8 odioso:-2.8 toxico:-2.5 racista:-3.0 mierda:-2.8 maldicion:-2.0 triste:-2.3 tristeza:-2.5 dolor:-2.3
sufrimiento:-2.6 deprimido:-2.8 depresion:-2.8 soledad:-2.0 miedo:-2.3 terror:-2.8 panico:-2.5 preocupante:-2.0
enojo:-2.3 enojado:-2.5 furioso:-3.0 rabia:-2.8 molesto:-2.0 molestia:-2.0 indignante:-3.0 indignado:-2.8 harto:-2.3
cansado:-1.5 estres:-2.0 estresante:-2.3 ansiedad:-2.5 angustia:-2.6 injusto:-3.0 injusticia:-3.0 abuso:-3.0 abusivo:-3.0
violencia:-2.7 violento:-2.7 amenaza:-2.2 peligro:-2.2 peligroso:-2.3 inseguro:-2.0 inseguridad:-2.2 inaceptable:-3.0
inadmisible:-3.0 intolerable:-3.0 queja:-2.0 reclamo:-1.8 denuncia:-1.8 confuso:-2.0 confusion:-2.0 complicado:-1.5
dificil:-1.0 imposible:-1.8 cancelado:-1.8 spam:-2.2 troll:-2.3 fake:-2.2 peor:-2.8 empeora:-2.2 deterioro:-2.2 fracaso:-2.8
fracasado:-2.6 derrota:-2.2 pesadilla:-3.0 caos:-2.5 caotico:-2.5 insoportable:-3.0 desagradable:-2.4 decepcion:-2.8
suspenso:-3.0 reprobado:-3.0 urgente:-1.5 frustrante:-3.0 lag:-1.5 cayo:-1.5 caida:-1.8 caido:-1.8 colapso:-2.2 colapsado:-2.2 censura:-2.2 censurado:-2.2 bloqueado:-1.8 baneado:-2.0
"""
_LEX_EN = """
good:1.9 great:3.1 excellent:3.2 amazing:2.8 awesome:3.1 love:3.2 loved:3.0 best:3.2 perfect:2.7 happy:2.7 nice:1.8
beautiful:2.9 wonderful:2.7 fantastic:2.6 thanks:1.9 thank:1.5 recommend:1.5 enjoy:2.2 fun:2.3 cool:1.3 bad:-2.5 worst:-3.1
terrible:-2.1 horrible:-2.5 awful:-2.0 hate:-2.7 hated:-2.7 sucks:-1.5 disappointing:-2.2 disappointed:-2.2 scam:-3.0
fraud:-3.0 slow:-1.0 expensive:-1.0 broken:-1.5 useless:-2.0 annoying:-1.7 boring:-1.3 angry:-2.3 sad:-2.1 poor:-1.8
waste:-1.8 fail:-2.0 failed:-2.0 problem:-1.7 problems:-1.7 issue:-1.0 garbage:-2.0 trash:-1.8 disgusting:-2.4 stupid:-2.4
worse:-2.1 lies:-1.8 liar:-2.3 fake:-2.2 wow:1.5
"""
LEXICON: Dict[str, float] = {}
for _blk in (_LEX_POS_ES, _LEX_NEG_ES, _LEX_EN):
    LEXICON.update(_parse_lex(_blk))

# Prefijos (raíces seguras). Se evalúan después del léxico exacto y de las variantes morfológicas.
PREFIXES: List[Tuple[str, float]] = sorted([
    ("encant", 3.0), ("fascin", 3.0), ("adora", 2.8), ("felicit", 2.6), ("agradec", 2.4), ("disfrut", 2.5),
    ("celebr", 2.0), ("orgull", 2.2), ("entusias", 2.3), ("maravill", 3.0), ("bendic", 2.5), ("sonri", 2.0),
    ("divert", 2.3), ("gust", 2.0), ("recomiend", 1.8), ("recomend", 1.5), ("espectacul", 3.0), ("excelent", 3.0),
    ("decepcion", -2.8), ("desilusion", -2.5), ("frustr", -2.8), ("asquer", -3.2), ("repugn", -3.0), ("molest", -2.0),
    ("indign", -2.8), ("irrit", -2.2), ("furi", -3.0), ("estaf", -3.2), ("amenaz", -2.2), ("abus", -2.8),
    ("fracas", -2.6), ("lament", -2.4), ("sufr", -2.3), ("llor", -2.0), ("deprim", -2.7), ("angusti", -2.5),
    ("preocup", -1.8), ("asust", -2.0), ("aterr", -2.6), ("discrimin", -2.8), ("acoso", -3.0), ("acosad", -3.0),
    ("insult", -3.0), ("ofens", -2.5), ("incompet", -2.8), ("negligen", -2.8), ("demora", -1.8), ("retraso", -2.0),
], key=lambda x: -len(x[0]))

BOOSTERS = {**{w: 0.30 for w in "muy super sumamente extremadamente increiblemente demasiado tan totalmente completamente "
                                 "absolutamente realmente verdaderamente mega ultra hiper re very really extremely so "
                                 "absolutely totally".split()},
            "bastante": 0.20,
            **{w: -0.29 for w in "poco apenas algo casi medio ligeramente relativamente kinda".split()}}
NEGATIONS = set("no nunca jamas tampoco ni sin nada nadie ningun ninguno ninguna not never dont isnt cant wont didnt "
                "doesnt wasnt arent neither nor without nt".split())
CONTRAST = {"pero", "but", "however"}
GREET_RE = re.compile(r"\bbuen(?:os|as|a|o)?\s+(?:dias?|tardes?|noches?)\b", re.I)

EMOJI_SENT: Dict[str, float] = {}
for _chars, _v in [("😍🥰🤩❤💕💖💗🎉🥳💯", 3.0), ("😘😊😁😄😃😀😆👏🙌💙💚💛💜🧡😇", 2.5), ("😂🤣😎👍🔥💪✨🌟⭐🤗😌✅👌", 2.0),
                   ("🙂😉🙏", 1.3), ("😡🤬😠🤮🤢💔💩🖕", -3.2), ("😢😭😞😔😩😫😟😥😿🙁☹😖😣😨😰", -2.2),
                   ("👎😤❌🚫😒🙄🤡😱😓", -1.8), ("😕😑⚠", -1.0)]:
    for _c in _chars:
        EMOJI_SENT[_c] = _v
EMOJI_EMO: Dict[str, str] = {}
for _e, _chars in [("Alegría", "😍🥰😘😊😁😄😃😀😆😂🤣😎👍👏🙌🎉🥳🤩😌😇🤗❤💕💖💗💙💚💛💜🧡😉🙂🔥💯"),
                   ("Tristeza", "😢😭😞😔😟😩😫💔😥😿🥺☹🙁"), ("Enojo", "😡🤬😠😤👎🖕😒🙄"),
                   ("Miedo", "😱😨😰😧"), ("Sorpresa", "😮😲🤯😳😯"), ("Asco", "🤮🤢💩😖")]:
    for _c in _chars:
        EMOJI_EMO[_c] = _e
EMOTICONS = [(re.compile(r"(?<![\w])(?::-?\)+|:-?D|=\)|\^_\^|:3)(?![\w])"), 1.8),
             (re.compile(r":'\(|T_T|;_;"), -2.2), (re.compile(r"(?<![\w]):-?\(+|=\("), -1.6),
             (re.compile(r"<3"), 2.5), (re.compile(r"(?<![\w])[xX][dD]+(?![\w])"), 1.5)]

_EMO_WORDS = {
    "Alegría": "love loved happy great amazing awesome feliz felicidad alegr* content* encant* fascin* genial excelente amor amo adoro adora* divert* risa jaja* "
               "jeje* jiji* disfrut* celebr* felicit* gracias agradec* orgull* emocionad* emocionante entusias* "
               "maravill* espectacular gust* bendi* ilusion* fantastic* hermos* lind* bonit* perfect* ganamos "
               "victoria exito bravo bueno* buena* recomiend* top crack",
    "Tristeza": "sad trist* llor* deprim* dolor lament* soledad pena desanim* melanc* nostalg* perdida duele "
                "decepcion* desilusion* sufr* abandon* vacio destroz* luto fallec* murio muerte",
    "Enojo": "hate hated angry worst awful enoj* furi* rabia odio odia odian odiar molest* indign* irrit* harto harta hartaz* cabre* injust* maldit* "
             "mierda estaf* abus* ridicul* idiot* basta inaceptable reclam* queja* exijo insult* ofens* pesim* "
             "terrible fatal malo* mala* desastre* vergonz* lamentable inutil* censur*",
    "Miedo": "miedo temor asust* panic* preocup* ansied* ansios* nervios* inseguridad riesgo peligr* amenaz* aterr* "
             "terror alarm* incertidumbre estres* angusti* pavor espanto paranoi* inquiet* hack* phishing",
    "Sorpresa": "sorpres* sorprend* increible wow guau uau impactante inesperad* asombr* alucin* impresionante "
                "flipante shock omg",
    "Asco": "disgusting asco asquer* repugn* repulsiv* nausea* vomit* desagradable porquer* sucio* inmund* cochin* guarr* "
            "basura horrible horrend* horror*",
}
_EMO_EXACT: Dict[str, List[str]] = {}
_EMO_PREFIX: List[Tuple[str, str]] = []
for _emo, _words in _EMO_WORDS.items():
    for _w in _words.split():
        if _w.endswith("*"):
            _EMO_PREFIX.append((_w[:-1], _emo))
        else:
            _EMO_EXACT.setdefault(_w, []).append(_emo)
_EMO_PREFIX.sort(key=lambda x: -len(x[0]))


@lru_cache(maxsize=100000)
def emotion_lookup(w: str) -> Tuple[str, ...]:
    if w in _EMO_EXACT:
        return tuple(_EMO_EXACT[w])
    for pre, emo in _EMO_PREFIX:
        if w.startswith(pre):
            return (emo,)
    return ()


def _variants(w: str):
    """Variantes morfológicas ligeras del español: plural, género, -mente, superlativo, alargamientos."""
    if w.endswith("mente") and len(w) > 7:
        b = w[:-5]
        yield b, 1.0
        if b.endswith("a"):
            yield b[:-1] + "o", 1.0
    for suf in ("isimo", "isima", "isimos", "isimas"):
        if w.endswith(suf) and len(w) > len(suf) + 2:
            b = w[: -len(suf)]
            for end in ("o", "e", ""):
                yield b + end, 1.25
    stems = [w]
    if w.endswith("es") and len(w) > 4:
        stems.append(w[:-2])
    if w.endswith("s") and len(w) > 3:
        stems.append(w[:-1])
    for s in list(stems):
        if s.endswith("a") and len(s) > 2:
            stems.append(s[:-1] + "o")
    for s in stems[1:]:
        yield s, 1.0
    if re.search(r"(.)\1\1", w):
        yield re.sub(r"(.)\1{2,}", r"\1", w), 1.0
        yield re.sub(r"(.)\1{2,}", r"\1\1", w), 1.0


@lru_cache(maxsize=100000)
def lookup_valence(w: str) -> float:
    if len(w) < 3 and w not in LEXICON:
        return 0.0
    if w in LEXICON:
        return LEXICON[w]
    for cand, factor in _variants(w):
        if cand in LEXICON:
            return LEXICON[cand] * factor
    for pre, v in PREFIXES:
        if w.startswith(pre):
            return v
    return 0.0


# ============================================================================
# 4. MOTOR DE ANÁLISIS HÍBRIDO
# ============================================================================
EMO_LABEL_MAP = {"joy": "Alegría", "love": "Alegría", "optimism": "Alegría", "happy": "Alegría", "happiness": "Alegría",
                 "sadness": "Tristeza", "sad": "Tristeza", "anger": "Enojo", "angry": "Enojo", "fear": "Miedo",
                 "surprise": "Sorpresa", "disgust": "Asco", "neutral": "Neutral", "others": "Neutral", "other": "Neutral"}

_THANKS = re.compile(r"\b(gracias|agradezco|agradecid[oa]s?|thanks|thank you|thx)\b")
_COMPLAINT = re.compile(r"\b(queja\w*|problema\w*|error\w*|injust\w*|fatal|pesim\w*|no funciona\w*|reclam\w*|estaf\w*|"
                        r"fraude|decepcion\w*|horrible|basura|inaceptable|exijo|denunci\w*|asco|vergonz\w*|"
                        r"nunca (?:llego|respond\w*|contest\w*)|worst|scam|awful)\b|no (?:lo |la |los |las )?recomiend\w*")
_QUESTION_START = re.compile(r"^\W*(como|cuando|donde|por que|cual|cuales|cuanto|cuantos|quien|alguien (?:sabe|puede)|"
                             r"hay alguien|how|when|where|why|who)\b")
_RECOMMEND = re.compile(r"\b(recomiend\w*|recomend\w*|sugiero|suger\w*|deberian?|habria que|propongo|"
                        r"ojala (?:agreguen|pongan|hagan)|should|please add)\b")
_PROMO = re.compile(r"(\bsigueme\b|\bsiguenos\b|follow me|\bsuscribete\b|\bsorteo\b|\bpromo\w*|link en (?:la )?bio|"
                    r"compra ya|\bgana\w* (?:un|una|gratis)|click aqui|escribeme al (?:dm|privado)|\bdm me\b|"
                    r"ganar dinero|inversion segura)")
_SARC_1 = re.compile(r"\b(que bien|genial|fantastic\w*|maravillos\w*|excelente|perfecto|buenisimo)\b.*"
                     r"\b(mal|fatal|terrible|nunca|otra vez|de nuevo|como siempre|no funciona\w*)\b")
_SARC_2 = re.compile(r"\b(claro|por supuesto|obvio|si claro|aja|ya claro|como no)\b\s*[,]?\s*\.{2,}")
_SARC_3 = re.compile(r"\b(gracias por nada|vaya vaya|que casualidad|quien lo diria|sarcasmo|ironia|/s)\b|(?<!\w)/s(?!\w)")
SARC_EMOJI = set("🙄😒🤡")


def _kw_regex(kws: List[str]) -> "re.Pattern":
    parts = []
    for kw in kws:
        k = strip_accents(kw.strip().lower())
        if not k:
            continue
        star = k.endswith("*")
        k = k.rstrip("*")
        parts.append(re.escape(k).replace(r"\ ", r"\s+") + (r"\w*" if star else ""))
    return re.compile(r"(?<![a-z0-9])(?:" + "|".join(parts or ["(?!x)x"]) + r")(?![a-z0-9])", re.I)


class SentimentEngine:
    """Orquesta léxico español (estilo VADER) + VADER inglés (si está instalado) + Transformers (opcional)."""

    def __init__(self, cfg: dict, log: logging.Logger, use_transformers: bool = False,
                 sent_pipe: Optional[Callable] = None, emo_pipe: Optional[Callable] = None):
        self.cfg, self.log = cfg, log
        an = cfg["analysis"]
        self.t_pos = float(an["polarity_thresholds"]["positive"])
        self.t_neg = float(an["polarity_thresholds"]["negative"])
        self.window = int(an.get("context_window", 5))
        self.adjust_sarcasm = bool(an.get("adjust_sarcasm", False))
        self.w_tr = float(an.get("transformer_weight", 0.5))
        self.batch = int(an.get("batch_size", 32))
        self.vader = None
        if SentimentIntensityAnalyzer:
            try:
                self.vader = SentimentIntensityAnalyzer()
            except Exception:
                # p4a empaqueta el .py de vaderSentiment pero NO sus
                # ficheros de datos: usar los léxicos incluidos junto a
                # este script (vader_lexicon.txt va en la APK porque
                # buildozer.spec incluye *.txt en el código fuente).
                # p4a ships vaderSentiment's .py but NOT its data files:
                # use the lexicons bundled next to this script.
                try:
                    _dir = os.path.dirname(os.path.abspath(__file__))
                    self.vader = SentimentIntensityAnalyzer(
                        lexicon_file=os.path.join(_dir, "vader_lexicon.txt"),
                        emoji_lexicon=os.path.join(_dir, "emoji_utf8_lexicon.txt"))
                    log.info("ℹ️ VADER cargado con el léxico incluido en la app. / "
                             "VADER loaded with the lexicon bundled in the app.")
                except Exception as _e:
                    self.vader = None
                    e = _e
            if self.vader is None:
                log.warning(f"⚠️ VADER no disponible ({e}); los textos en inglés "
                            f"usan el léxico básico integrado. / VADER unavailable; "
                            f"English texts use the built-in basic lexicon.")
        self.aspect_re = {name: _kw_regex(kws) for name, kws in cfg.get("aspects", {}).items()}
        urg = [strip_accents(w.lower()) for w in cfg.get("urgency_keywords", [])]
        self.urg_re = re.compile(r"(?<![a-z0-9])(?:" + "|".join(re.escape(w) for w in urg) + r")(?![a-z0-9])") if urg else None
        self.sent_pipe, self.emo_pipe = sent_pipe, emo_pipe
        if use_transformers and sent_pipe is None and emo_pipe is None:
            self._load_transformers()
        if not self.vader:
            self.log.info("ℹ️ vaderSentiment no instalado: los textos en inglés usan el léxico básico integrado.")

    # ---------------------------------------------------------------- Transformers
    def _load_transformers(self):
        try:
            from transformers import pipeline
            import torch
            device = 0 if torch.cuda.is_available() else -1
            kw = dict(top_k=None, device=device, truncation=True, max_length=128)
            sm, em = self.cfg.get("sentiment_model"), self.cfg.get("emotions_model")
            self.log.info(f"🔄 Cargando modelo de sentimiento: {sm}")
            self.sent_pipe = pipeline("text-classification", model=sm, tokenizer=sm, **kw)
            self.log.info(f"🔄 Cargando modelo de emociones: {em}")
            self.emo_pipe = pipeline("text-classification", model=em, tokenizer=em, **kw)
        except Exception as e:                                          # noqa: BLE001
            self.sent_pipe = self.emo_pipe = None
            self.log.warning(f"⚠️ No se pudieron cargar los modelos Transformers ({e}). Se usa solo el análisis léxico.")

    def _run_pipe(self, pipe, texts, progress, label, cancel):
        """Inferencia por lotes. Acelera: deduplica textos idénticos y agrupa por longitud (menos relleno/padding)."""
        uniq: Dict[str, int] = {}
        for t in texts:
            uniq.setdefault(t, len(uniq))
        ut = list(uniq)
        order = sorted(range(len(ut)), key=lambda i: len(ut[i]))
        res: List[Any] = [None] * len(ut)
        for k in range(0, len(order), self.batch):
            if cancel is not None and cancel.is_set():
                raise InterruptedError("Cancelado por el usuario")
            idx = order[k:k + self.batch]
            preds = pipe([ut[i][:600] for i in idx])
            if preds and isinstance(preds[0], dict):
                preds = [preds]
            for i, p in zip(idx, preds):
                res[i] = p
            if progress:
                progress(min(1.0, (k + self.batch) / max(1, len(order))), label)
        return [res[uniq[t]] for t in texts]

    def _transformer_sentiment(self, texts, progress, cancel) -> Optional[np.ndarray]:
        if self.sent_pipe is None:
            return None
        try:
            res = []
            for preds in self._run_pipe(self.sent_pipe, texts, progress, "Sentimiento (Transformers)", cancel):
                p = {"pos": 0.0, "neg": 0.0}
                for d in preds:
                    lab = d["label"].lower()
                    if lab in ("pos", "positive", "positivo", "label_2"):
                        p["pos"] += d["score"]
                    elif lab in ("neg", "negative", "negativo", "label_0"):
                        p["neg"] += d["score"]
                res.append(p["pos"] - p["neg"])
            return np.array(res, dtype=float)
        except InterruptedError:
            raise
        except Exception as e:                                          # noqa: BLE001
            self.log.warning(f"⚠️ Falló el modelo de sentimiento ({e}); se continúa con el léxico.")
            self.sent_pipe = None
            return None

    def _transformer_emotions(self, texts, progress, cancel) -> Optional[List[Dict[str, float]]]:
        if self.emo_pipe is None:
            return None
        try:
            res = []
            for preds in self._run_pipe(self.emo_pipe, texts, progress, "Emociones (Transformers)", cancel):
                d = {e: 0.0 for e in EMOTIONS}
                for p in preds:
                    d[EMO_LABEL_MAP.get(p["label"].lower(), "Neutral")] += p["score"]
                res.append(d)
            return res
        except InterruptedError:
            raise
        except Exception as e:                                          # noqa: BLE001
            self.log.warning(f"⚠️ Falló el modelo de emociones ({e}); se usa el léxico de emociones.")
            self.emo_pipe = None
            return None

    # ---------------------------------------------------------------- Léxico
    @staticmethod
    def detect_lang(toks: List[str]) -> str:
        es = sum(t in _ES_ONLY for t in toks)
        en = sum(t in _EN_ONLY for t in toks)
        return "en" if (en >= 2 and en > es) else "es"

    def lex_score(self, nt: str) -> float:
        """Compuesto [-1,1] estilo VADER sobre texto SIN tildes: negación, intensificadores, MAYÚSCULAS,
        alargamientos, 'pero', emojis/emoticonos y signos de exclamación."""
        total = 0.0
        shouting = nt.isupper()
        for sent in SENT_SPLIT.split(nt):
            sent = re.sub(r"\bsin embargo\b|\bno obstante\b", " pero ", sent, flags=re.I)
            sent = re.sub(r"\bsin duda\b", " ", sent, flags=re.I)
            sent = GREET_RE.sub(" ", sent)                                   # saludos ≠ opinión
            words = TOK_RE.findall(sent)
            if not any(w != "," for w in words):
                continue
            low = [w.lower().replace("'", "") for w in words]
            vals = []
            for i, w in enumerate(low):
                v = lookup_valence(w)
                if not v:
                    vals.append(0.0)
                    continue
                sgn = 1.0 if v > 0 else -1.0
                if words[i].isupper() and len(words[i]) > 2 and not shouting:
                    v += 0.73 * sgn
                if re.search(r"(.)\1\1", w):
                    v += 0.3 * sgn
                for k in (1, 2, 3):
                    j = i - k
                    if j < 0 or low[j] == ",":
                        break
                    b = BOOSTERS.get(low[j])
                    if b is not None:
                        v += b * sgn * (1.0, 0.95, 0.9)[k - 1]
                for k in (1, 2, 3):
                    j = i - k
                    if j < 0 or low[j] == ",":
                        break
                    if low[j] in NEGATIONS:
                        v *= -0.74
                        break
                vals.append(v)
            cidx = next((i for i, w in enumerate(low) if w in CONTRAST), None)
            if cidx is not None:
                vals = [x * (0.5 if j < cidx else 1.5 if j > cidx else 1.0) for j, x in enumerate(vals)]
            total += sum(vals)
        total += sum(EMOJI_SENT.get(ch, 0.0) for ch in nt)
        for rx, v in EMOTICONS:
            total += v * len(rx.findall(nt))
        ex = min(nt.count("!"), 4) * 0.292
        total += ex if total > 0 else (-ex if total < 0 else 0.0)
        return total / math.sqrt(total * total + 15)

    def lex_emotions(self, nt: str, toks: List[str]) -> Dict[str, float]:
        counts = {e: 0.0 for e in EMOTIONS}
        for i, t in enumerate(toks):
            emos = emotion_lookup(t)
            if not emos:
                continue
            neg = False
            for j in range(i - 1, max(-1, i - 4), -1):
                if toks[j] == ",":
                    break
                if toks[j] in NEGATIONS:
                    neg = True
                    break
            for e in emos:
                if neg:
                    if e == "Alegría":
                        counts["Tristeza"] += 0.3
                        counts["Enojo"] += 0.3
                    continue
                counts[e] += 1.0
        for ch in nt:
            e = EMOJI_EMO.get(ch)
            if e:
                counts[e] += 1.0
        total = sum(counts.values())
        z = total + 0.5
        probs = {e: counts[e] / z for e in EMOTIONS}
        probs["Neutral"] = 0.5 / z
        return probs

    @staticmethod
    def _coherent(probs: Dict[str, float], pol: str) -> Dict[str, float]:
        """Atenúa emociones incompatibles con la polaridad final (p. ej. 'jajaja' en un mensaje negativo)."""
        p = dict(probs)
        if pol == "Negativo":
            p["Alegría"] *= 0.3
        elif pol == "Positivo":
            for e in ("Tristeza", "Enojo", "Asco"):
                p[e] *= 0.3
        z = sum(p.values()) or 1.0
        return {e: v / z for e, v in p.items()}

    # ---------------------------------------------------------------- Heurísticas
    @staticmethod
    def sarcasm(raw: str, low: str, score: float) -> bool:
        if _SARC_1.search(low) or _SARC_2.search(low) or _SARC_3.search(low):
            return True
        return score > 0.05 and any(ch in SARC_EMOJI for ch in raw)

    def urgency(self, raw: str, low: str, score: float) -> str:
        pts = len(self.urg_re.findall(low)) if self.urg_re else 0
        if re.search(r"\burgente\b", low):
            pts += 2
        if score < 0:                                   # énfasis solo cuenta si el tono es negativo
            if "!!!" in raw:
                pts += 1
            letters = [c for c in raw if c.isalpha()]
            if len(letters) >= 12 and sum(c.isupper() for c in letters) / len(letters) > 0.6:
                pts += 1
        return "Alto" if pts >= 2 else "Medio" if pts == 1 else "Bajo"

    @staticmethod
    def intent(raw: str, low: str, score: float, thr_neg: float) -> str:
        if _PROMO.search(low):
            return "Promoción/Spam"
        if _THANKS.search(low) and "por nada" not in low and score >= thr_neg:
            return "Agradecimiento"
        if _COMPLAINT.search(low) and score < 0:
            return "Queja"
        if "?" in raw or _QUESTION_START.match(low):
            return "Pregunta"
        if _RECOMMEND.search(low):
            return "Recomendación"
        if score >= 0.35:
            return "Elogio"
        return "Información"

    def aspects(self, nt: str) -> List[Dict[str, Any]]:
        """Aspectos con polaridad local. La ventana se mide en TOKENS (corrige el uso de tok.idx de la v1.0)."""
        spans = [(m.start(), m.end()) for m in WORD_RE.finditer(nt)]
        if not spans:
            return []
        starts = [s for s, _ in spans]
        found: Dict[str, List[Tuple[float, str]]] = {}
        for name, rx in self.aspect_re.items():
            for m in rx.finditer(nt):
                ti = max(0, int(np.searchsorted(starts, m.start(), side="right")) - 1)
                a, b = max(0, ti - self.window), min(len(spans), ti + self.window + 1)
                ctx = nt[spans[a][0]:spans[b - 1][1]]
                found.setdefault(name, []).append((self.lex_score(ctx), ctx))
        return [{"aspecto": n, "score_aspecto": round(float(np.mean([s for s, _ in v])), 3),
                 "menciones": len(v), "contexto": v[0][1]} for n, v in found.items()]

    # ---------------------------------------------------------------- API principal
    def analyze(self, texts: List[str], progress: Optional[Callable] = None,
                cancel: Optional[threading.Event] = None) -> Tuple[pd.DataFrame, pd.DataFrame]:
        n = len(texts)
        recs, asp_rows = [], []
        for i, raw in enumerate(texts):
            if cancel is not None and cancel.is_set():
                raise InterruptedError("Cancelado por el usuario")
            nt = strip_accents(raw)
            low = nt.lower()
            toks = [t.lower().replace("'", "") for t in TOK_RE.findall(GREET_RE.sub(" ", nt))]
            lang = self.detect_lang(toks)
            lex = self.lex_score(nt)
            base = float(self.vader.polarity_scores(raw)["compound"]) if (lang == "en" and self.vader) else lex
            recs.append({"idioma": lang, "score_lexico": round(base, 3), "_sarc": self.sarcasm(raw, low, base),
                         "_emo": self.lex_emotions(nt, toks), "_low": low,
                         "_asp": self.aspects(nt)})
            if progress and (i % 200 == 0 or i == n - 1):
                progress((i + 1) / max(1, n) * 0.7, "Análisis léxico, aspectos y heurísticas")
        sub = (lambda f, t: progress(0.7 + f * 0.3, t)) if progress else None
        tr = self._transformer_sentiment(texts, sub, cancel)
        emo_tr = self._transformer_emotions(texts, sub, cancel)
        rows = []
        for i, r in enumerate(recs):
            score = r["score_lexico"]
            s_tr = np.nan
            if tr is not None:
                s_tr = float(tr[i])
                score = (1 - self.w_tr) * score + self.w_tr * s_tr
            if self.adjust_sarcasm and r["_sarc"] and score > 0:
                score = -0.5 * score
            score = round(float(score), 3)
            pol = "Positivo" if score >= self.t_pos else "Negativo" if score <= self.t_neg else "Neutral"
            probs = emo_tr[i] if emo_tr is not None else self._coherent(r["_emo"], pol)
            emo_main = max(EMOTIONS, key=lambda e: (probs[e], -EMOTIONS.index(e)))
            asp = r["_asp"] or [{"aspecto": "General", "score_aspecto": score, "menciones": 1, "contexto": r["_low"][:100]}]
            for a in asp:
                asp_rows.append({"row": i, **a})
            row = {"idioma": r["idioma"], "polaridad": pol, "score": score, "score_lexico": r["score_lexico"],
                   "score_transformer": round(s_tr, 3) if not np.isnan(s_tr) else np.nan,
                   "posible_sarcasmo": r["_sarc"], "emocion_principal": emo_main,
                   "intencion": self.intent(texts[i], r["_low"], score, self.t_neg),
                   "urgencia": self.urgency(texts[i], r["_low"], score),
                   "aspectos_detectados": ", ".join(sorted({a["aspecto"] for a in asp if a["aspecto"] != "General"})) or "General"}
            for e in EMOTIONS:
                row[emo_col(e)] = round(float(probs[e]), 3)
            rows.append(row)
        if progress:
            progress(1.0, "Análisis completado")
        return pd.DataFrame(rows), pd.DataFrame(asp_rows)


# ============================================================================
# 5. CARGA DE ARCHIVOS Y DETECCIÓN DE COLUMNAS
# ============================================================================
TEXT_KEYS = ["mensaje", "texto", "contenido", "cuerpo", "comentario", "comment", "publicacion", "post", "tweet",
             "caption", "descripcion", "text", "content", "message", "body", "review", "opinion", "resena",
             "comunicacion", "titulo", "title"]
DATE_KEYS = ["fecha", "date", "created", "publicad", "timestamp", "datetime", "posted", "hora", "time"]
GROUP_KEYS = ["asignatura", "curso", "materia", "subject", "categoria", "category", "tema", "topic", "canal",
              "segmento", "campana", "formato", "tipo de contenido", "idioma_origen"]
ENG_KEYS = ["like", "me gusta", "megusta", "favorit", "reaccion", "reaction", "compartid", "share", "retweet",
            "repost", "comentario", "comment", "replies", "reply", "respuestas", "guardado", "saves"]
AUTHOR_KEYS = ["autor", "author", "usuario", "username", "user_name", "sender", "remitente", "participante",
               "participant", "screen_name", "handle", "from_name", "nombre_usuario", "creador", "creator",
               "channel_title", "subreddit"]


def _nm(c: Any) -> str:
    return strip_accents(str(c)).lower().strip()


def _str_ratio(s: pd.Series) -> float:
    v = s.dropna()
    return float(v.map(lambda x: isinstance(x, str)).mean()) if len(v) else 0.0


def _avg_len(s: pd.Series) -> float:
    v = s.dropna().map(to_text)
    return float(v.str.len().mean()) if len(v) else 0.0


def list_sheets(path: str) -> List[str]:
    with pd.ExcelFile(path) as xf:
        return list(xf.sheet_names)


def peek_columns(path: str, sheet: Any = 0, nrows: int = 200) -> pd.DataFrame:
    df = pd.read_excel(path, sheet_name=sheet, nrows=nrows)
    df.columns = [str(c) for c in df.columns]
    return df


def detect_columns(df: pd.DataFrame) -> Dict[str, Any]:
    """Detecta columnas de texto, fecha, grupo/categoría y métricas de interacción."""
    cols = [str(c) for c in df.columns]
    nm = {c: _nm(c) for c in cols}
    is_date_name = lambda c: any(k in nm[c] for k in DATE_KEYS)                         # noqa: E731
    cand = [c for c in cols if any(k in nm[c] for k in TEXT_KEYS) and not is_date_name(c) and _str_ratio(df[c]) > 0.5]
    if cand:
        text = max(cand, key=lambda c: _avg_len(df[c]))
    else:
        strc = [c for c in cols if not is_date_name(c) and _str_ratio(df[c]) > 0.7]
        text = max(strc, key=lambda c: _avg_len(df[c])) if strc else None
    date = None
    for k in DATE_KEYS:
        hit = [c for c in cols if k in nm[c] and c != text and "update" not in nm[c]]
        if hit:
            date = hit[0]
            break
    if date is None:
        dt_cols = [c for c in cols if pd.api.types.is_datetime64_any_dtype(df[c])]
        date = dt_cols[0] if dt_cols else None
    author = None
    for k in AUTHOR_KEYS:
        hit = [c for c in cols if (nm[c] == k or k in nm[c]) and c not in (text, date)
               and _str_ratio(df[c]) > 0.5 and df[c].nunique(dropna=True) >= 1]
        if hit:
            author = hit[0]
            break
    group = None
    for k in GROUP_KEYS:
        for c in cols:
            if k in nm[c] and c not in (text, date, author) and 2 <= df[c].nunique(dropna=True) <= 30:
                group = c
                break
        if group:
            break
    eng = []
    for c in cols:
        if c in (text, date, group, author) or not any(k in nm[c] for k in ENG_KEYS):
            continue
        if nm[c].startswith("id") or nm[c].startswith("identificador") or nm[c].startswith("url"):
            continue          # los identificadores y enlaces NO son métricas de interacción
        num = pd.to_numeric(df[c], errors="coerce")
        if num.notna().mean() > 0.5:
            eng.append(c)
    return {"text": text, "date": date, "group": group, "engagement": eng, "author": author}


def parse_dates(s: pd.Series) -> pd.Series:
    """Convierte a datetime (naive, UTC) soportando fechas de Excel, seriales numéricos y textos mixtos."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        if pd.api.types.is_datetime64_any_dtype(s):
            out = s
        elif pd.api.types.is_numeric_dtype(s):
            num = pd.to_numeric(s, errors="coerce")
            nn = num.dropna()
            if len(nn) and nn.between(20000, 80000).mean() > 0.8:
                out = pd.to_datetime(num, unit="D", origin="1899-12-30", errors="coerce")
            elif len(nn) and nn.between(9e8, 4e9).mean() > 0.8:
                out = pd.to_datetime(num, unit="s", errors="coerce")
            elif len(nn) and nn.between(9e11, 4e12).mean() > 0.8:      # epoch en milisegundos (Meta/Instagram)
                out = pd.to_datetime(num, unit="ms", errors="coerce")
            else:
                out = pd.Series(pd.NaT, index=s.index)
        else:
            out = pd.to_datetime(s, errors="coerce", dayfirst=True)
            if s.notna().any() and (out.isna().mean() - s.isna().mean()) > 0.2:
                out = pd.to_datetime(s, errors="coerce", dayfirst=True, format="mixed")
        out = pd.to_datetime(out, errors="coerce")
        if getattr(out.dt, "tz", None) is not None:
            out = out.dt.tz_convert(None)
    return out


# ============================================================================
# 5B. FUENTES UNIVERSALES: CUALQUIER RED SOCIAL + WHATSAPP (v4.0)
# ----------------------------------------------------------------------------
# Principio: el programa NO extrae (scraping) datos de ninguna red ni pide
# credenciales. Analiza el archivo que el investigador ya exportó o descargó
# legítimamente de CUALQUIER red social o mensajería: Excel, CSV/TSV, JSON,
# JSONL, TXT, HTML, Parquet o ZIP. WhatsApp se reconoce por su formato de
# exportación (Android e iOS) tanto en .txt como dentro del .zip oficial.
# ============================================================================
PLATFORM_CATALOG: "OrderedDict[str, List[str]]" = OrderedDict([
    ("Facebook", ["facebook", "fb", "meta"]),
    ("Instagram", ["instagram", "ig", "insta"]),
    ("X (Twitter)", ["twitter", "tweet", "retweet", "x.com"]),
    ("TikTok", ["tiktok", "tik tok", "douyin"]),
    ("YouTube", ["youtube", "yt", "video_id"]),
    ("LinkedIn", ["linkedin"]),
    ("Reddit", ["reddit", "subreddit"]),
    ("Telegram", ["telegram", "tg_"]),
    ("WhatsApp", ["whatsapp", "wa_chat", "chat de whatsapp", "whatsapp chat"]),
    ("Threads", ["threads", "threads.net"]),
    ("Snapchat", ["snapchat", "snap"]),
    ("Pinterest", ["pinterest", "pin_"]),
    ("Mastodon", ["mastodon", "toot", "fediverse"]),
    ("Bluesky", ["bluesky", "bsky", "atproto"]),
    ("Discord", ["discord", "guild", "channel_id"]),
    ("Twitch", ["twitch", "stream"]),
    ("Signal", ["signal"]),
    ("Messenger", ["messenger"]),
    ("WeChat", ["wechat", "weixin"]),
    ("VK", ["vk.com", "vkontakte"]),
    ("Tumblr", ["tumblr"]),
    ("Quora", ["quora"]),
    ("Spotify", ["spotify"]),
    ("Google Reviews", ["google reviews", "reseñas de google", "google maps"]),
    ("TripAdvisor", ["tripadvisor"]),
    ("Otra / Other", ["otra", "other", "personalizada", "custom"]),
])
SUPPORTED_EXTS = {".xlsx", ".xlsm", ".xls", ".ods", ".csv", ".tsv", ".psv", ".txt", ".json",
                  ".jsonl", ".ndjson", ".zip", ".html", ".htm", ".parquet"}
FILE_TYPES_GUI = [("Redes sociales y chats / Social networks & chats",
                   "*.xlsx *.xlsm *.xls *.ods *.csv *.tsv *.psv *.txt *.json *.jsonl *.ndjson *.zip *.html *.htm *.parquet"),
                  ("Excel", "*.xlsx *.xlsm *.xls *.ods"), ("CSV / TSV", "*.csv *.tsv *.psv"),
                  ("JSON / JSONL", "*.json *.jsonl *.ndjson"), ("WhatsApp (.txt / .zip)", "*.txt *.zip"),
                  ("Todos / All", "*.*")]


def detect_platform(name: str = "", path: str = "", columns: Optional[List[str]] = None) -> Optional[str]:
    """Detecta la plataforma por el nombre dado, el archivo o las columnas (sin adivinar si no hay pista)."""
    hay = _nm(f"{name} {Path(path).name} {' '.join(columns or [])}")
    for plat, aliases in PLATFORM_CATALOG.items():
        if plat.startswith("Otra"):
            continue
        if _nm(plat) in hay or any(a in hay for a in aliases):
            return plat
    return None


def _decode_bytes(data: bytes) -> str:
    for enc in ("utf-8-sig", "utf-16", "utf-8", "cp1252", "latin-1"):
        try:
            return data.decode(enc)
        except (UnicodeDecodeError, LookupError):
            continue
    return data.decode("utf-8", errors="replace")


def _read_text_file(path: str) -> str:
    return _decode_bytes(Path(path).read_bytes())


# ---------------------------------------------------------------- WhatsApp
_WA_MARKS = "‎‏‪‫‬‭‮﻿"
_WA_HEAD = re.compile(
    r"^\[?(?P<d1>\d{1,4})[/.\-](?P<d2>\d{1,2})[/.\-](?P<d3>\d{1,4}),?\s+"
    r"(?P<h>\d{1,2}):(?P<mi>\d{2})(?::(?P<s>\d{2}))?\s*(?P<ampm>[aApP]\.?\s?[mM]\.?)?\]?\s*"
    r"(?:[-–—]\s*)?(?P<rest>.*)$")
_WA_MEDIA = ["<multimedia omitido>", "<media omitted>", "<archivo multimedia omitido>", "imagen omitida",
             "image omitted", "video omitido", "video omitted", "audio omitido", "audio omitted",
             "sticker omitido", "sticker omitted", "gif omitido", "gif omitted", "documento omitido",
             "document omitted", "<multimedia omitida>", "foto omitida", "photo omitted"]
_WA_DELETED = ["este mensaje fue eliminado", "eliminaste este mensaje", "this message was deleted",
               "you deleted this message", "mensagem apagada", "esta mensagem foi apagada"]
_WA_SYSTEM_HINTS = ["cifrados de extremo a extremo", "end-to-end encrypted", "creó el grupo", "created group",
                    "creaste el grupo", "you created group", "añadió a", "added", "salió", "left",
                    "se unió", "joined", "cambió el asunto", "changed the subject", "cambió el icono",
                    "changed this group's icon", "cambió la descripción", "changed the group description",
                    "eliminó a", "removed", "ahora eres administrador", "now an admin",
                    "cambió su número", "changed their phone number", "código de seguridad cambió",
                    "security code changed", "los mensajes y las llamadas están cifrados",
                    "messages and calls are end-to-end", "activó los mensajes temporales",
                    "turned on disappearing messages", "desactivó los mensajes temporales",
                    "turned off disappearing messages", "fijó un mensaje", "pinned a message"]
_WA_EDITED = ["<este mensaje fue editado>", "<this message was edited>", "<mensagem editada>"]


def _wa_infer_order(samples: List[Tuple[int, int, int]], requested: str = "auto") -> Tuple[str, bool]:
    """Devuelve (orden, ambiguo). ISO si el primer campo es un año de 4 dígitos."""
    if samples and samples[0][0] > 31:
        return "ymd", False
    if requested in ("dmy", "mdy"):
        return requested, False
    if any(a > 12 for a, _, _ in samples):
        return "dmy", False
    if any(b > 12 for _, b, _ in samples):
        return "mdy", False
    return "dmy", True          # ambiguo: se asume día/mes (locale es) y se declara


def _wa_datetime(m: "re.Match", order: str) -> Optional[datetime]:
    a, b, c = int(m.group("d1")), int(m.group("d2")), int(m.group("d3"))
    if order == "ymd":
        y, mo, d = a, b, c
    elif order == "mdy":
        mo, d, y = a, b, c
    else:
        d, mo, y = a, b, c
    if y < 100:
        y += 2000
    h, mi, s = int(m.group("h")), int(m.group("mi")), int(m.group("s") or 0)
    ampm = (m.group("ampm") or "").lower().replace(".", "").replace(" ", "")
    if ampm.startswith("p") and h < 12:
        h += 12
    elif ampm.startswith("a") and h == 12:
        h = 0
    try:
        return datetime(y, mo, d, h, mi, s)
    except ValueError:
        return None


def is_whatsapp_text(text: str, min_headers: int = 3) -> bool:
    n = 0
    for line in text.splitlines()[:400]:
        if _WA_HEAD.match(line.strip(_WA_MARKS)):
            n += 1
            if n >= min_headers:
                return True
    return False


def parse_whatsapp_text(text: str, date_order: str = "auto", anonymize: bool = False) -> Tuple[pd.DataFrame, dict]:
    """Parsea una exportación de WhatsApp (Android/iOS, individual o grupal).

    Mensajes multilínea, de sistema, multimedia omitido, eliminados y editados
    se clasifican y se cuentan aparte: NUNCA entran al denominador del
    sentimiento como si fueran texto neutral.
    """
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    heads = []
    for i, raw in enumerate(lines):
        m = _WA_HEAD.match(raw.strip(_WA_MARKS))
        if m:
            heads.append((i, m))
    if not heads:
        raise ValueError("No se reconoció el formato de exportación de WhatsApp / "
                         "WhatsApp export format not recognised.")
    order, ambiguous = _wa_infer_order([(int(m.group("d1")), int(m.group("d2")), int(m.group("d3")))
                                        for _, m in heads], date_order)
    rows: List[dict] = []
    for k, (i, m) in enumerate(heads):
        end = heads[k + 1][0] if k + 1 < len(heads) else len(lines)
        rest = m.group("rest").strip(_WA_MARKS)
        body_lines = [rest] + [ln.strip(_WA_MARKS) for ln in lines[i + 1:end]]
        while body_lines and body_lines[-1] == "":
            body_lines.pop()
        full = "\n".join(body_lines).strip()
        low = _nm(full)
        author, msg = None, full
        if ": " in full.split("\n", 1)[0]:
            cand, tail = full.split(": ", 1)
            if 0 < len(cand) <= 80 and not any(h in _nm(cand) for h in _WA_SYSTEM_HINTS):
                author, msg = cand.strip(_WA_MARKS), tail
        is_system = author is None or any(h in low for h in _WA_SYSTEM_HINTS) and author is None
        mlow = _nm(msg)
        edited = any(e in mlow for e in _WA_EDITED)
        for e in ("<Este mensaje fue editado>", "<This message was edited>", "<Mensagem editada>"):
            msg = msg.replace(e, "").strip()
        is_media = any(x in mlow for x in _WA_MEDIA) or bool(
            re.search(r"(archivo adjunto|file attached|attached):", mlow)) or bool(
            re.match(r"^(img|vid|aud|ptt|stk|doc)[-_].+\.(jpe?g|png|mp4|opus|ogg|mp3|pdf|webp)\b", mlow))
        is_deleted = any(x in mlow for x in _WA_DELETED)
        if is_system:
            tipo = "sistema / system"
        elif is_deleted:
            tipo = "eliminado / deleted"
        elif is_media:
            tipo = "multimedia / media"
        elif "ubicacion:" in mlow or "location:" in mlow or "maps.google" in mlow:
            tipo = "ubicación / location"
        else:
            tipo = "texto / text"
        rows.append({"fecha": _wa_datetime(m, order), "autor": author, "texto": msg,
                     "tipo_mensaje": tipo, "es_sistema": bool(is_system),
                     "es_multimedia": bool(is_media and not is_system),
                     "es_eliminado": bool(is_deleted and not is_system), "editado": bool(edited),
                     "tiene_enlace": bool(URL_RE.search(msg)), "linea_inicio": i + 1})
    df = pd.DataFrame(rows)
    participants = [a for a in dict.fromkeys(df.loc[~df["es_sistema"], "autor"].dropna()) if str(a).strip()]
    kind = ("grupal / group" if len(participants) > 2 else
            "individual / one-to-one" if len(participants) == 2 else
            "unipersonal / single participant" if len(participants) == 1 else "sin participantes / no participants")
    mapping: Dict[str, str] = {}
    if anonymize and participants:
        mapping = {a: f"P{j + 1:02d}" for j, a in enumerate(participants)}
        df["autor"] = df["autor"].map(lambda a: mapping.get(a, a))
        for real, alias in sorted(mapping.items(), key=lambda kv: -len(str(kv[0]))):
            df["texto"] = df["texto"].map(
                lambda t, r=str(real), al=alias: re.sub(re.escape(r), al, str(t), flags=re.I))
        participants = [mapping[a] for a in participants]
    meta = {"es_whatsapp": True, "tipo_conversacion": kind, "participantes": participants,
            "n_participantes": len(participants), "orden_fecha": order, "fecha_ambigua": bool(ambiguous),
            "anonimizado": bool(anonymize), "n_sistema": int(df["es_sistema"].sum()),
            "n_multimedia": int(df["es_multimedia"].sum()), "n_eliminados": int(df["es_eliminado"].sum()),
            "n_editados": int(df["editado"].sum()), "n_con_enlace": int(df["tiene_enlace"].sum()),
            "lineas_previas": int(heads[0][0])}
    return df, meta


# ---------------------------------------------------------------- JSON genérico
def _flatten_cell(v: Any) -> Any:
    if isinstance(v, list):
        parts = []
        for it in v:
            if isinstance(it, dict):
                parts.append(str(it.get("text") or it.get("content") or it.get("value") or ""))
            elif it is not None:
                parts.append(str(it))
        joined = "".join(parts).strip()
        return joined if joined else None
    if isinstance(v, dict):
        for k in ("text", "content", "message", "name", "value", "title"):
            if v.get(k) not in (None, ""):
                return _flatten_cell(v[k])
        return json.dumps(v, ensure_ascii=False)[:500]
    return v


def _records_from_json(data: Any) -> List[dict]:
    """Encuentra la lista de registros más grande (Facebook/Instagram/TikTok/Telegram/APIs genéricas)."""
    best: List[dict] = []

    def walk(node: Any, depth: int = 0):
        nonlocal best
        if depth > 6:
            return
        if isinstance(node, list):
            dicts = [x for x in node if isinstance(x, dict)]
            if len(dicts) > len(best) and dicts:
                best = dicts
            for x in node[:50]:
                walk(x, depth + 1)
        elif isinstance(node, dict):
            for v in node.values():
                walk(v, depth + 1)

    walk(data)
    if best:
        return best
    if isinstance(data, dict):
        return [data]
    return [{"texto": str(data)}]


def _df_from_records(records: List[dict]) -> pd.DataFrame:
    flat = []
    for r in records:
        row = {}
        for k, v in r.items():
            if isinstance(v, dict) and k.lower() in ("from", "author", "user", "sender", "actor"):
                row["autor"] = _flatten_cell(v)
            elif isinstance(v, dict) and any(isinstance(x, (str, int, float)) for x in v.values()):
                for kk, vv in v.items():
                    if not isinstance(vv, (dict, list)):
                        row[f"{k}.{kk}"] = vv
            else:
                row[str(k)] = _flatten_cell(v)
        flat.append(row)
    df = pd.DataFrame(flat)
    # alias frecuentes de exportaciones conocidas -> columnas canónicas detectables
    alias = {"from": "autor", "text": "texto", "date": "fecha",
             "sender_name": "autor", "from_name": "autor", "username": "autor", "user_name": "autor",
             "author_name": "autor", "content": "texto", "message_text": "texto", "full_text": "texto",
             "timestamp_ms": "fecha", "timestamp": "fecha", "created_at": "fecha", "date_utc": "fecha",
             "comment": "texto", "caption_text": "texto"}
    rename = {c: alias[c] for c in df.columns if c in alias and alias[c] not in df.columns}
    return df.rename(columns=rename)


def _load_delimited(path: str) -> pd.DataFrame:
    for kwargs in ({"sep": None, "engine": "python"}, {"sep": ","}, {"sep": ";"}, {"sep": "\t"}):
        try:
            df = pd.read_csv(path, dtype=str, keep_default_na=False, encoding_errors="replace", **kwargs)
            if df.shape[1] >= 2 or kwargs.get("sep") is None:
                df.columns = [str(c) for c in df.columns]
                return df.replace({"": None})
        except Exception:                                           # noqa: BLE001
            continue
    raise ValueError(f"No se pudo leer el archivo delimitado / Could not read delimited file: {path}")


def _load_html(path: str) -> pd.DataFrame:
    """HTML con tabla (lxml si existe; si no, parser de la stdlib) o con
    texto (párrafos como mensajes). En Android básico no hay lxml y
    pandas pedía html5lib, que tampoco va en la APK: eso era un rc=1
    con mensaje críptico. Nunca exige dependencias opcionales."""
    try:
        tables = pd.read_html(path, flavor="lxml")
        if tables:
            return max(tables, key=lambda d: d.shape[0] * max(1, d.shape[1]))
    except Exception:  # sin lxml, sin tablas o HTML irregular: stdlib
        pass
    from html.parser import HTMLParser

    class _P(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.tablas, self.fila, self.celda = [], None, None
            self.textos, self._buf, self._skip = [], [], 0

        def handle_starttag(self, tag, attrs):
            if tag in ("script", "style"):
                self._skip += 1
            elif tag == "table":
                self.tablas.append([])
            elif tag == "tr" and self.tablas:
                self.fila = []
            elif tag in ("td", "th") and self.fila is not None:
                self.celda = []
            elif tag in ("p", "li", "div", "br", "h1", "h2", "h3"):
                self._flush()

        def handle_endtag(self, tag):
            if tag in ("script", "style") and self._skip:
                self._skip -= 1
            elif tag in ("td", "th") and self.celda is not None:
                self.fila.append(" ".join("".join(self.celda).split()))
                self.celda = None
            elif tag == "tr" and self.fila is not None:
                if any(self.fila):
                    self.tablas[-1].append(self.fila)
                self.fila = None
            elif tag in ("p", "li", "div"):
                self._flush()

        def handle_data(self, data):
            if self._skip:
                return
            if self.celda is not None:
                self.celda.append(data)
            elif data.strip():
                self._buf.append(data.strip())

        def _flush(self):
            texto = " ".join(" ".join(self._buf).split())
            if len(texto) >= 3:
                self.textos.append(texto)
            self._buf = []

    parser = _P()
    parser.feed(_read_text_file(path))
    parser._flush()
    tablas = [t for t in parser.tablas if len(t) >= 2]
    if tablas:
        tabla = max(tablas, key=lambda t: len(t) * max(len(f) for f in t))
        ancho = max(len(f) for f in tabla)
        filas = [f + [""] * (ancho - len(f)) for f in tabla]
        cabecera = [c or f"columna_{i + 1}" for i, c in enumerate(filas[0])]
        if len(set(cabecera)) != len(cabecera):
            cabecera = [f"{c}_{i + 1}" for i, c in enumerate(cabecera)]
        return pd.DataFrame(filas[1:], columns=cabecera)
    if parser.textos:
        return pd.DataFrame({"texto": parser.textos})
    raise ValueError("El HTML no contiene tablas ni texto aprovechable / "
                     "HTML contains no usable tables or text.")


def load_source(spec: dict) -> Tuple[pd.DataFrame, dict]:
    """Carga CUALQUIER fuente soportada y devuelve (DataFrame, metadatos de origen)."""
    path = str(spec["path"])
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"No existe el archivo / File not found: {path}")
    ext = p.suffix.lower()
    fmt = str(spec.get("formato") or "auto").lower()
    anon = bool(spec.get("anonimizar"))
    order = str(spec.get("orden_fecha") or "auto").lower()
    meta: Dict[str, Any] = {"formato": ext.lstrip(".") or "?", "plataforma_detectada":
                            detect_platform(str(spec.get("name", "")), path), "es_whatsapp": False}

    if fmt == "whatsapp" and ext not in (".txt", ".zip"):
        fmt = "auto"  # heurística del lanzador: un CSV/XLSX no es un chat
    if fmt == "whatsapp" or (fmt == "auto" and ext == ".zip"):
        if ext == ".zip":
            with zipfile.ZipFile(path) as z:
                infos = [i for i in z.infolist() if not i.is_dir()]
                total = sum(i.file_size for i in infos)
                if total > 500 * 1024 * 1024:
                    raise ValueError("El ZIP supera 500 MB sin comprimir / ZIP exceeds 500 MB uncompressed.")
                txts = [i for i in infos if i.filename.lower().endswith(".txt")]
                if not txts:
                    datos = [i for i in infos if i.filename.lower().endswith(
                        (".csv", ".tsv", ".json", ".jsonl", ".html", ".htm"))]
                    if datos:
                        import tempfile
                        elegido = max(datos, key=lambda i: i.file_size)
                        sufijo = Path(elegido.filename).suffix.lower()
                        with tempfile.NamedTemporaryFile(
                                suffix=sufijo, delete=False) as tmp:
                            tmp.write(z.read(elegido.filename))
                            ruta_tmp = tmp.name
                        try:
                            df, meta2 = load_source(
                                {**spec, "path": ruta_tmp, "formato": "auto"})
                        finally:
                            os.unlink(ruta_tmp)
                        meta.update(meta2)
                        meta["formato"] = "zip-" + sufijo.lstrip(".")
                        meta["miembro_zip"] = elegido.filename
                        return df, meta
                    raise ValueError("El ZIP no contiene el .txt del chat ni datos "
                                     "CSV/JSON/HTML / ZIP has no chat .txt nor "
                                     "CSV/JSON/HTML data inside.")
                pick = max(txts, key=lambda i: (("_chat" in i.filename.lower() or
                                                 "whatsapp" in i.filename.lower()), i.file_size))
                text = _decode_bytes(z.read(pick.filename))
                meta["archivos_en_zip"] = len(infos)
                meta["multimedia_en_zip"] = len(infos) - len(txts)
                meta["miembro_zip"] = pick.filename
        else:
            text = _read_text_file(path)
        df, wa = parse_whatsapp_text(text, order, anon)
        meta.update(wa)
        meta["formato"] = "whatsapp-zip" if ext == ".zip" else "whatsapp-txt"
        meta["plataforma_detectada"] = "WhatsApp"
        return df, meta

    if ext in (".xlsx", ".xlsm", ".xls", ".ods"):
        sheet = spec.get("sheet")
        try:
            df = pd.read_excel(path, sheet_name=0 if sheet in (None, "") else sheet)
        except ImportError as e:
            falta = {".xls": "xlrd", ".ods": "odfpy"}.get(ext, "openpyxl")
            raise ValueError(
                f"Esta variante de la app no incluye {falta} para leer {ext}; "
                f"use la APK completa o convierta el archivo a .xlsx/.csv. / "
                f"This app variant does not include {falta} to read {ext}; "
                f"use the full APK or convert the file to .xlsx/.csv. ({e})") from e
    elif ext in (".csv", ".tsv", ".psv"):
        df = _load_delimited(path)
    elif ext in (".json", ".jsonl", ".ndjson"):
        text = _read_text_file(path)
        if ext == ".json":
            data = json.loads(text)
            # Telegram result.json: messages con text_entities / text lista
            df = _df_from_records(_records_from_json(data))
            if "text_entities" in df.columns and "texto" not in df.columns:
                pass                                    # ya aplanado por _flatten_cell
        else:
            recs = [json.loads(ln) for ln in text.splitlines() if ln.strip()]
            df = _df_from_records([r if isinstance(r, dict) else {"texto": r} for r in recs])
    elif ext == ".html" or ext == ".htm":
        df = _load_html(path)
    elif ext == ".parquet":
        try:
            df = pd.read_parquet(path)
        except ImportError as e:
            raise ValueError(
                "Parquet necesita pyarrow, no incluido en Android/iOS; "
                "convierta el archivo a CSV o Excel. / Parquet needs "
                "pyarrow, not included on Android/iOS; convert the file "
                f"to CSV or Excel. ({e})") from e
    elif ext == ".txt" or fmt == "texto":
        text = _read_text_file(path)
        if fmt == "auto" and is_whatsapp_text(text):
            df, wa = parse_whatsapp_text(text, order, anon)
            meta.update(wa)
            meta["formato"] = "whatsapp-txt"
            meta["plataforma_detectada"] = "WhatsApp"
            return df, meta
        paras = [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]
        lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
        # Con líneas en blanco el autor separó párrafos/mensajes; sin ellas, un mensaje por línea.
        use_paras = str(spec.get("texto_modo") or "auto") == "parrafos" or (
            str(spec.get("texto_modo") or "auto") != "lineas" and len(paras) >= 2
            and bool(re.search(r"\n\s*\n", text)))
        df = pd.DataFrame({"texto": paras if use_paras else lines})
        meta["formato"] = "texto-párrafos" if use_paras else "texto-líneas"
    elif ext == ".zip":
        raise ValueError("ZIP sin chat de WhatsApp reconocible / ZIP without a recognisable WhatsApp chat.")
    else:
        raise ValueError(f"Formato no soportado ({ext}). Soportados: {', '.join(sorted(SUPPORTED_EXTS))} / "
                         f"Unsupported format ({ext}).")
    df.columns = [str(c) for c in df.columns]
    df = df.dropna(how="all").reset_index(drop=True)
    if meta["plataforma_detectada"] is None:
        meta["plataforma_detectada"] = detect_platform(str(spec.get("name", "")), path, list(df.columns))
    return df, meta


def peek_source(path: str, spec: Optional[dict] = None) -> dict:
    """Vista previa para la GUI: formato, columnas/hojas y resumen de la conversación si es WhatsApp."""
    spec = dict(spec or {})
    spec["path"] = path
    spec.setdefault("name", "")
    p = Path(path)
    out: Dict[str, Any] = {"sheets": [], "columns": [], "summary": "", "platform": None, "is_whatsapp": False}
    if p.suffix.lower() in (".xlsx", ".xlsm", ".xls", ".ods"):
        out["sheets"] = list_sheets(path)
        sheet = spec.get("sheet") or (out["sheets"][0] if out["sheets"] else 0)
        df = peek_columns(path, sheet)
        out["columns"] = list(df.columns)
        d = detect_columns(df)
        out["platform"] = detect_platform(spec["name"], path, out["columns"])
        out["summary"] = (f"Excel · hoja «{sheet}» · texto: {d['text'] or '¿?'} · fecha: {d['date'] or '—'} · "
                          f"autor: {d.get('author') or '—'} · grupo: {d['group'] or '—'} · "
                          f"interacciones: {', '.join(d['engagement']) or '—'}")
        return out
    df, meta = load_source(spec)
    out["columns"] = list(df.columns)
    out["platform"] = meta.get("plataforma_detectada")
    out["is_whatsapp"] = bool(meta.get("es_whatsapp"))
    if out["is_whatsapp"]:
        fechas = pd.to_datetime(df["fecha"], errors="coerce").dropna()
        rango = (f"{fechas.min():%d/%m/%Y} – {fechas.max():%d/%m/%Y}" if len(fechas) else "sin fechas")
        out["summary"] = (f"WhatsApp {meta['tipo_conversacion']} · {meta['n_participantes']} participante(s): "
                          f"{', '.join(map(str, meta['participantes'][:8]))}"
                          f"{'…' if meta['n_participantes'] > 8 else ''} · {len(df)} registros "
                          f"({meta['n_sistema']} de sistema, {meta['n_multimedia']} multimedia, "
                          f"{meta['n_eliminados']} eliminados) · {rango}"
                          + (" · ⚠️ fecha día/mes ambigua: verifique el orden" if meta.get("fecha_ambigua") else ""))
    else:
        d = detect_columns(df.head(300))
        out["summary"] = (f"{meta['formato']} · {len(df)} filas · texto: {d['text'] or '¿?'} · "
                          f"fecha: {d['date'] or '—'} · autor: {d.get('author') or '—'} · "
                          f"grupo: {d['group'] or '—'} · interacciones: {', '.join(d['engagement']) or '—'}")
    return out


# ============================================================================
# 6. ESTRUCTURAS DE RESULTADO
# ============================================================================
@dataclass
class Section:
    title: str
    items: List[Tuple[str, str, Any]] = field(default_factory=list)   # (kind: fig|table|text, caption, payload)

    def fig(self, caption, fig): self.items.append(("fig", caption, fig)); return self
    def table(self, caption, df): self.items.append(("table", caption, df)); return self
    def text(self, caption, txt): self.items.append(("text", caption, txt)); return self


@dataclass
class Report:
    title: str
    sections: List[Section] = field(default_factory=list)


@dataclass
class NetworkData:
    name: str
    path: str
    df: pd.DataFrame
    aspects: pd.DataFrame
    meta: Dict[str, Any]
    kpi: Dict[str, Any] = field(default_factory=dict)
    ml: Dict[str, Any] = field(default_factory=dict)          # resultados del módulo de Machine Learning
    conversation: Dict[str, Any] = field(default_factory=dict)  # tablas por participante (v4.0)


@dataclass
class AnalysisResult:
    networks: "OrderedDict[str, NetworkData]" = field(default_factory=OrderedDict)
    net_reports: Dict[str, Report] = field(default_factory=dict)
    cmp_report: Optional[Report] = None
    kpi: Optional[pd.DataFrame] = None
    tables: Dict[str, pd.DataFrame] = field(default_factory=dict)
    conclusions: List[str] = field(default_factory=list)
    ml_cmp: Dict[str, Any] = field(default_factory=dict)      # ML entre redes
    config: dict = field(default_factory=dict)
    elapsed: float = 0.0


class _CallbackHandler(logging.Handler):
    def __init__(self, cb):
        super().__init__()
        self.cb = cb

    def emit(self, record):
        try:
            self.cb(self.format(record))
        except Exception:                                               # noqa: BLE001
            pass


def setup_logging(callback: Optional[Callable[[str], None]] = None, console: bool = False,
                  logfile: Optional[str] = "analisis_sentimientos.log") -> logging.Logger:
    log = logging.getLogger("sentimientos")
    log.setLevel(logging.INFO)
    log.handlers.clear()
    log.propagate = False
    fmt = logging.Formatter("%(asctime)s | %(levelname)-7s | %(message)s", "%H:%M:%S")
    handlers: List[logging.Handler] = []
    if callback:
        handlers.append(_CallbackHandler(callback))
    if console:
        handlers.append(logging.StreamHandler(sys.stdout))
    if logfile:
        try:
            handlers.append(logging.FileHandler(logfile, encoding="utf-8"))
        except OSError:
            pass
    for h in handlers:
        h.setFormatter(fmt)
        log.addHandler(h)
    return log


# ============================================================================
# 7. ANÁLISIS DE UNA RED SOCIAL
# ============================================================================
def analyze_network(spec: dict, engine: SentimentEngine, cfg: dict, log: logging.Logger,
                    progress: Optional[Callable[[float, str], None]] = None,
                    cancel: Optional[threading.Event] = None) -> NetworkData:
    name, path = spec["name"], spec["path"]
    an = cfg["analysis"]
    log.info(f"📂 [{name}] Cargando {path}")
    raw, source_meta = load_source(spec)
    raw.columns = [str(c) for c in raw.columns]
    raw = raw.dropna(how="all")
    n_raw = len(raw)
    det = detect_columns(raw)
    if source_meta.get("es_whatsapp"):
        det = {"text": "texto", "date": "fecha", "group": None, "engagement": [], "author": "autor"}
    text_col = spec.get("text_col") if spec.get("text_col") in raw.columns else det["text"]
    if not text_col:
        raise ValueError(f"[{name}] No se pudo identificar la columna de texto "
                         f"(columnas disponibles: {', '.join(raw.columns)}). / "
                         f"[{name}] Could not identify the text column "
                         f"(available columns: {', '.join(raw.columns)}).")
    date_col = None if spec.get("no_date") else (spec.get("date_col") if spec.get("date_col") in raw.columns else det["date"])
    author_col = None if spec.get("author_col") == "__none__" else (
        spec.get("author_col") if spec.get("author_col") in raw.columns else det.get("author"))
    group_col, eng_cols = det["group"], det["engagement"]
    log.info(f"   [{name}] {n_raw} filas · formato={source_meta.get('formato')} · "
             f"plataforma={source_meta.get('plataforma_detectada') or 'no detectada'} · texto='{text_col}' · "
             f"fecha='{date_col}' · autor='{author_col}' · grupo='{group_col}' · "
             f"interacciones={eng_cols or '—'}".replace("'None'", "—"))
    if source_meta.get("es_whatsapp"):
        log.info(f"💬 [{name}] WhatsApp {source_meta['tipo_conversacion']}: "
                 f"{source_meta['n_participantes']} participante(s), {source_meta['n_sistema']} de sistema, "
                 f"{source_meta['n_multimedia']} multimedia y {source_meta['n_eliminados']} eliminados "
                 f"(contados, no puntuados como neutrales)"
                 + (" · ⚠️ orden día/mes ambiguo: se asumió día/mes; verifíquelo" if source_meta.get("fecha_ambigua") else "")
                 + (" · participantes anonimizados" if source_meta.get("anonimizado") else ""))

    texts = raw[text_col].map(to_text)
    cleaned = [clean_text(t) for t in texts]
    df = pd.DataFrame({"red": name, "id_msg": raw.index.to_numpy() + 2, "texto_original": texts.values,
                       "texto_limpio": [c[0] for c in cleaned]})
    df = pd.concat([df, pd.DataFrame([c[1] for c in cleaned])], axis=1)
    df["fecha"] = parse_dates(raw[date_col]).values if date_col else pd.NaT
    df["autor"] = (raw[author_col].map(lambda v: None if v is None or (isinstance(v, float) and np.isnan(v))
                                       else str(v).strip() or None).values if author_col else None)
    df["grupo"] = raw[group_col].astype(str).str.strip().values if group_col else None
    for _c, _def in (("tipo_mensaje", "texto / text"), ("es_sistema", False), ("es_multimedia", False),
                     ("es_eliminado", False), ("editado", False), ("tiene_enlace", False)):
        df[_c] = raw[_c].values if _c in raw.columns else _def
    autor_conteos: Dict[str, Dict[str, int]] = {}
    if author_col:
        for _a, _g in raw.groupby(raw[author_col].astype(str)):
            autor_conteos[str(_a)] = {
                "multimedia": int(_g["es_multimedia"].sum()) if "es_multimedia" in _g else 0,
                "eliminados": int(_g["es_eliminado"].sum()) if "es_eliminado" in _g else 0,
                "enlaces": int(_g["tiene_enlace"].sum()) if "tiene_enlace" in _g else 0}
    if eng_cols:
        df["engagement"] = sum(pd.to_numeric(raw[c], errors="coerce").fillna(0) for c in eng_cols).values
    else:
        df["engagement"] = np.nan

    # En una conversación «sí», «ok» o un emoji SON mensajes: no se les aplica el mínimo de comentarios.
    es_conversacion = bool(source_meta.get("es_whatsapp"))
    min_chars = 1 if es_conversacion else int(an.get("min_chars", 3))
    has_sig = df["texto_limpio"].map(lambda t: bool(LETTER_RE.search(t) or EMOJI_RE.search(t)))
    has_emoji = df["texto_limpio"].map(lambda t: bool(EMOJI_RE.search(t)))
    no_texto = df["es_sistema"].astype(bool) | df["es_multimedia"].astype(bool) | df["es_eliminado"].astype(bool)
    n_no_texto = int(no_texto.sum())
    valid = has_sig & ((df["texto_limpio"].str.len() >= min_chars) | has_emoji) & ~no_texto
    n_rejected = int((~valid).sum()) - n_no_texto
    df = df[valid].reset_index(drop=True)
    n_dup = 0
    if an.get("drop_duplicates"):
        before = len(df)
        subset = ["autor", "texto_limpio", "fecha"] if df["autor"].notna().any() else ["texto_limpio"]
        df = df.drop_duplicates(subset).reset_index(drop=True)
        n_dup = before - len(df)
    if n_no_texto:
        log.info(f"   [{name}] {n_no_texto} registros no textuales excluidos del sentimiento "
                 f"(sistema/multimedia/eliminados), contados en el informe de conversación")
    if n_rejected:
        log.warning(f"⚠️ [{name}] {n_rejected} filas descartadas (vacías, sin letras/emoji o demasiado cortas)")
    if n_dup:
        log.info(f"   [{name}] {n_dup} mensajes duplicados eliminados")
    if df.empty:
        raise ValueError(
            f"[{name}] No quedaron mensajes válidos tras la limpieza "
            f"(leídas {n_raw}, descartadas {n_rejected}, no textuales {n_no_texto}). "
            f"Revise que el archivo contenga mensajes de texto. / "
            f"[{name}] No valid messages remained after cleaning "
            f"(read {n_raw}, rejected {n_rejected}, non-text {n_no_texto}). "
            f"Check that the file contains text messages.")

    log.info(f"🔍 [{name}] Analizando {len(df)} mensajes…")
    res, asp = engine.analyze(df["texto_limpio"].tolist(), progress, cancel)
    df = pd.concat([df, res], axis=1)
    df["texto_tokens"] = df["texto_limpio"].map(lambda t: " ".join(content_tokens(t)))
    df["longitud"] = df["texto_original"].str.len()
    rows = asp["row"].to_numpy()
    asp["row_id"] = df["id_msg"].to_numpy()[rows]
    asp["grupo"] = df["grupo"].to_numpy()[rows]
    asp["emocion_principal"] = df["emocion_principal"].to_numpy()[rows]
    asp["polaridad"] = df["polaridad"].to_numpy()[rows]
    asp.insert(0, "red", name)
    asp = asp.drop(columns=["row"])

    secuencia = []
    if author_col:
        _seq = pd.DataFrame({"id_msg": raw.index.to_numpy() + 2,
                             "autor": raw[author_col].map(lambda v: None if v is None else str(v).strip() or None),
                             "fecha": parse_dates(raw[date_col]).values if date_col else pd.NaT,
                             "es_sistema": raw["es_sistema"].values if "es_sistema" in raw.columns else False})
        _seq = _seq[_seq["autor"].notna() & ~_seq["es_sistema"].astype(bool)]
        secuencia = _seq.to_dict("records")
    nd = NetworkData(name, path, df, asp, {
        **source_meta, "autor_conteos": autor_conteos, "author_col": author_col,
        "secuencia_conversacional": secuencia,
        "n_no_texto": n_no_texto, "min_chars_aplicado": min_chars,
        "text_col": text_col, "date_col": date_col, "group_col": group_col, "eng_cols": eng_cols,
        "n_raw": n_raw, "n_rejected": n_rejected, "n_dup": n_dup, "n_valid": len(df),
        "has_dates": bool(date_col and df["fecha"].notna().any()),
        "has_group": bool(group_col), "has_eng": bool(eng_cols),
        "transformers": engine.sent_pipe is not None or engine.emo_pipe is not None})
    nd.kpi = compute_kpi(df, name)
    log.info(f"✅ [{name}] score medio {nd.kpi['Score medio']:+.3f} · "
             f"{nd.kpi['n Positivo']}/{nd.kpi['Mensajes']} ({nd.kpi['% Positivo']:.2f}%) pos / "
             f"{nd.kpi['n Neutral']}/{nd.kpi['Mensajes']} ({nd.kpi['% Neutral']:.2f}%) neu / "
             f"{nd.kpi['n Negativo']}/{nd.kpi['Mensajes']} ({nd.kpi['% Negativo']:.2f}%) neg")
    return nd


def compute_kpi(df: pd.DataFrame, name: str) -> Dict[str, Any]:
    """KPI de una red. v3.2: porcentajes EXACTOS calculados desde los conteos absolutos
    (cociente n / N × 100 redondeado a 2 decimales) y siempre acompañados del conteo n.
    Así, multiplicar el porcentaje por N reproduce el conteo reportado (sin fracciones)."""
    n = len(df)
    s = df["score"]
    sd = float(s.std(ddof=1)) if n > 1 else 0.0
    se = sd / math.sqrt(n) if n > 1 else 0.0
    cnt = df["polaridad"].value_counts()
    n_pos, n_neu, n_neg = int(cnt.get("Positivo", 0)), int(cnt.get("Neutral", 0)), int(cnt.get("Negativo", 0))
    p_pos, p_neu, p_neg = n_pos / n * 100.0, n_neu / n * 100.0, n_neg / n * 100.0
    emo = df["emocion_principal"].value_counts().drop("Neutral", errors="ignore")
    dom_emo = emo.idxmax() if len(emo) else "Neutral"
    n_emo = int(emo.max()) if len(emo) else 0
    inten = df["intencion"].value_counts()
    n_sarc = int(df["posible_sarcasmo"].sum())
    n_urg = int((df["urgencia"] == "Alto").sum())
    fechas = df["fecha"].dropna()
    return {
        "Red": name, "Mensajes": n,
        "n Positivo": n_pos, "n Neutral": n_neu, "n Negativo": n_neg,
        "% Positivo": round(p_pos, 2), "% Neutral": round(p_neu, 2), "% Negativo": round(p_neg, 2),
        "NSS (pp)": round(p_pos - p_neg, 2),
        "Score medio": round(float(s.mean()), 3),
        "IC95% inf": round(float(s.mean()) - 1.96 * se, 3), "IC95% sup": round(float(s.mean()) + 1.96 * se, 3),
        "Mediana": round(float(s.median()), 3), "Desv. est.": round(sd, 3),
        "% Sarcasmo": round(n_sarc / n * 100.0, 2), "n Sarcasmo": n_sarc,
        "% Urgencia alta": round(n_urg / n * 100.0, 2), "n Urgencia alta": n_urg,
        "Emoción dominante": dom_emo, "n emoción dom.": n_emo,
        "% emoción dom.": round(n_emo / n * 100.0, 2) if n_emo else 0.0,
        "Intención dominante": inten.idxmax(),
        "Longitud media (car.)": round(float(df["longitud"].mean()), 1),
        "Engagement mediano": round(float(df["engagement"].median()), 1) if df["engagement"].notna().any() else np.nan,
        "Desde": fechas.min().strftime("%Y-%m-%d") if len(fechas) else "—",
        "Hasta": fechas.max().strftime("%Y-%m-%d") if len(fechas) else "—",
    }


# ============================================================================
# 8. ESTADÍSTICA Y TABLAS COMPARATIVAS
# ============================================================================
matplotlib.rcParams.update({
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.alpha": 0.25,
    "font.size": 9, "axes.titlesize": 10.5, "axes.titleweight": "bold", "axes.labelsize": 9,
    "legend.fontsize": 8, "figure.facecolor": "white",
})
POL_COLORS = {"Positivo": "#2ecc71", "Neutral": "#b2bec3", "Negativo": "#e74c3c"}
EMO_COLORS = {"Alegría": "#f1c40f", "Tristeza": "#3498db", "Enojo": "#e74c3c", "Miedo": "#8e44ad",
              "Sorpresa": "#e67e22", "Asco": "#27ae60", "Neutral": "#bdc3c7"}
INT_COLORS = dict(zip(INTENTS, ["#3498db", "#2ecc71", "#e74c3c", "#9b59b6", "#95a5a6", "#f1c40f", "#bdc3c7"]))
URG_COLORS = {"Bajo": "#a8e6cf", "Medio": "#ffd36b", "Alto": "#e74c3c"}
NET_PALETTE = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b", "#e377c2", "#7f7f7f",
               "#bcbd22", "#17becf"]
WEEKDAYS = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
DAYPARTS = ["Madrugada (0-5)", "Mañana (6-11)", "Tarde (12-17)", "Noche (18-23)"]


def net_colors(names: List[str]) -> Dict[str, str]:
    return {n: NET_PALETTE[i % len(NET_PALETTE)] for i, n in enumerate(names)}


def choose_freq(dates: pd.Series) -> Tuple[str, str]:
    d = dates.dropna()
    if d.empty:
        return "D", "día"
    span = (d.max() - d.min()).days
    return ("D", "día") if span <= 45 else ("W", "semana") if span <= 400 else ("M", "mes")


def add_period(df: pd.DataFrame, freq: str) -> pd.DataFrame:
    out = df.dropna(subset=["fecha"]).copy()
    out["periodo"] = out["fecha"].dt.to_period(freq).dt.start_time
    return out


def holm(pvals: List[float]) -> List[float]:
    m = len(pvals)
    adj, running = np.empty(m), 0.0
    for rank, idx in enumerate(np.argsort(pvals)):
        running = max(running, (m - rank) * pvals[idx])
        adj[idx] = min(1.0, running)
    return adj.tolist()


def _mag(x: float, cuts: Tuple[float, float, float]) -> str:
    x = abs(x)
    return "insignificante" if x < cuts[0] else "pequeño" if x < cuts[1] else "mediano" if x < cuts[2] else "grande"


def statistical_tests(df_all: pd.DataFrame, names: List[str]) -> Dict[str, Any]:
    """Kruskal-Wallis (score), Mann-Whitney por pares con corrección de Holm y chi-cuadrado de homogeneidad."""
    out: Dict[str, Any] = {"global": pd.DataFrame(), "pairwise": pd.DataFrame(), "chi": pd.DataFrame(), "notes": []}
    if sps is None:
        out["notes"].append("Pruebas estadísticas omitidas: instale scipy (pip install scipy).")
        return out
    groups = {n: df_all.loc[df_all["red"] == n, "score"].to_numpy() for n in names}
    groups = {n: g for n, g in groups.items() if len(g) >= 3}
    if len(groups) >= 2:
        try:
            H, p = sps.kruskal(*groups.values())
            N, k = sum(len(g) for g in groups.values()), len(groups)
            eps = max(0.0, (H - k + 1) / (N - k)) if N > k else float("nan")
            out["global"] = pd.DataFrame([{"Prueba": "Kruskal-Wallis (score entre redes)", "Estadístico": round(H, 3),
                                           "p-valor": p, "Tamaño del efecto (ε²)": round(eps, 4),
                                           "Magnitud": _mag(eps, (0.01, 0.08, 0.26)),
                                           "Significativa (α=0.05)": "Sí" if p < 0.05 else "No"}])
        except ValueError as e:
            out["notes"].append(f"Kruskal-Wallis no aplicable: {e}")
        rows, pv = [], []
        from itertools import combinations
        for a, b in combinations(groups, 2):
            try:
                U, p = sps.mannwhitneyu(groups[a], groups[b], alternative="two-sided")
            except ValueError:
                continue
            delta = 2 * U / (len(groups[a]) * len(groups[b])) - 1
            rows.append({"Red A": a, "Red B": b, "Media A": round(groups[a].mean(), 3),
                         "Media B": round(groups[b].mean(), 3), "Diferencia (A−B)": round(groups[a].mean() - groups[b].mean(), 3),
                         "U": U, "p-valor": p, "Cliff δ": round(delta, 3), "Magnitud": _mag(delta, (0.147, 0.33, 0.474))})
            pv.append(p)
        if rows:
            for r, pa in zip(rows, holm(pv)):
                r["p ajustado (Holm)"] = pa
                r["Significativa (α=0.05)"] = "Sí" if pa < 0.05 else "No"
            out["pairwise"] = pd.DataFrame(rows)
    crow = []
    for label, col in [("Polaridad × red", "polaridad"), ("Emoción principal × red", "emocion_principal"),
                       ("Intención × red", "intencion"), ("Urgencia × red", "urgencia")]:
        ct = pd.crosstab(df_all["red"], df_all[col])
        if ct.shape[0] < 2 or ct.shape[1] < 2:
            continue
        chi2, p, dof, exp = sps.chi2_contingency(ct)
        v = math.sqrt(chi2 / (ct.values.sum() * (min(ct.shape) - 1)))
        crow.append({"Prueba": f"Chi-cuadrado: {label}", "Estadístico": round(chi2, 2), "gl": dof, "p-valor": p,
                     "V de Cramér": round(v, 3), "Magnitud": _mag(v, (0.1, 0.3, 0.5)),
                     "Significativa (α=0.05)": "Sí" if p < 0.05 else "No",
                     "% celdas con esperado<5": round(float((exp < 5).mean() * 100), 1)})
    if crow:
        out["chi"] = pd.DataFrame(crow)
    return out


def aspect_tables(asp_all: pd.DataFrame, df_all: pd.DataFrame, names: List[str], min_m: int):
    a = asp_all[asp_all["aspecto"] != "General"]
    if a.empty:
        return None, None, pd.DataFrame()
    g = a.groupby(["aspecto", "red"]).agg(mensajes=("row_id", "nunique"), score=("score_aspecto", "mean")).reset_index()
    nmsg = df_all.groupby("red").size()
    g["pct"] = g.apply(lambda r: r["mensajes"] / nmsg[r["red"]] * 100, axis=1)
    sc = g.pivot(index="aspecto", columns="red", values="score").reindex(columns=names)
    cnt = g.pivot(index="aspecto", columns="red", values="mensajes").reindex(columns=names)
    sc = sc.where(cnt >= min_m)
    share = g.pivot(index="aspecto", columns="red", values="pct").reindex(columns=names).fillna(0)
    gap = []
    for asp_name, row in sc.iterrows():
        v = row.dropna()
        if len(v) >= 2:
            gap.append({"Aspecto": asp_name, "Red más positiva": v.idxmax(), "Score (máx)": round(v.max(), 3),
                        "Red más negativa": v.idxmin(), "Score (mín)": round(v.min(), 3),
                        "Brecha": round(v.max() - v.min(), 3)})
    gap_df = pd.DataFrame(gap).sort_values("Brecha", ascending=False) if gap else pd.DataFrame()
    return sc, share, gap_df


def distinctive_terms(df_all: pd.DataFrame, names: List[str], topn: int = 10, min_count: int = 3) -> Dict[str, pd.DataFrame]:
    """Palabras características de cada red (z-score de log-odds con prior informativo, Monroe et al. 2008)."""
    counts = {n: Counter(w for t in df_all.loc[df_all["red"] == n, "texto_tokens"] for w in t.split()) for n in names}
    total: Counter = Counter()
    for c in counts.values():
        total.update(c)
    V, a = max(1, len(total)), 0.5
    grand = sum(total.values())
    res = {}
    for n in names:
        cn = counts[n]
        Nn = sum(cn.values())
        Nr = grand - Nn
        rows = []
        for w, c in cn.items():
            if c < min_count:
                continue
            r = total[w] - c
            lo_n = math.log((c + a) / (Nn - c + a * V))
            lo_r = math.log((r + a) / (Nr - r + a * V))
            rows.append((w, c, (lo_n - lo_r) / math.sqrt(1 / (c + a) + 1 / (r + a))))
        rows.sort(key=lambda x: -x[2])
        res[n] = pd.DataFrame(rows[:topn], columns=["palabra", "frecuencia", "z"])
    return res


def trend_table(df_all: pd.DataFrame, names: List[str]) -> pd.DataFrame:
    d = df_all.dropna(subset=["fecha"])
    if d.empty:
        return pd.DataFrame()
    freq, label = choose_freq(d["fecha"])
    d = add_period(d, freq)
    rows = []
    for n in names:
        s = d[d["red"] == n].groupby("periodo")["score"].mean()
        if len(s) >= 4:
            slope = float(np.polyfit(np.arange(len(s)), s.values, 1)[0])
            rows.append({"Red": n, f"Periodos ({label})": len(s), "Primer periodo": round(float(s.iloc[0]), 3),
                         "Último periodo": round(float(s.iloc[-1]), 3), f"Pendiente por {label}": round(slope, 4),
                         "Tendencia": "al alza" if slope > 0.002 else "a la baja" if slope < -0.002 else "estable",
                         "Volatilidad (desv. de periodos)": round(float(s.std(ddof=1)), 3)})
    return pd.DataFrame(rows)


# ============================================================================
# 9. GRÁFICOS (matplotlib.figure.Figure, sin pyplot: seguros para hilos y Tkinter)
# ============================================================================
def _fig(w: float = 10, h: float = 5) -> Figure:
    f = Figure(figsize=(w, h), layout="constrained")
    f._orig_size = (w, h)          # para restaurar el tamaño al exportar
    return f


def _msg(text: str, w: float = 10, h: float = 2.4) -> Figure:
    fig = _fig(w, h)
    ax = fig.add_subplot(111)
    ax.axis("off")
    ax.text(0.5, 0.5, text, ha="center", va="center", fontsize=11, color="#555", wrap=True)
    return fig


def _heat(fig, ax, M: pd.DataFrame, cmap="RdYlGn", vmin=-1.0, vmax=1.0, fmt="{:+.2f}", label=None, title=None):
    arr = M.values.astype(float)
    im = ax.imshow(np.ma.masked_invalid(arr), cmap=cmap, vmin=vmin, vmax=vmax, aspect="auto")
    ax.grid(False)
    ax.set_facecolor("#eeeeee")
    ax.set_xticks(range(M.shape[1]))
    ax.set_xticklabels([str(c) for c in M.columns], rotation=30, ha="right")
    ax.set_yticks(range(M.shape[0]))
    ax.set_yticklabels([str(i) for i in M.index])
    for i in range(arr.shape[0]):
        for j in range(arr.shape[1]):
            v = arr[i, j]
            if np.isfinite(v):
                r, g, b, _ = im.cmap(im.norm(v))
                ax.text(j, i, fmt.format(v), ha="center", va="center", fontsize=8,
                        color="white" if (0.299 * r + 0.587 * g + 0.114 * b) < 0.5 else "black")
    cb = fig.colorbar(im, ax=ax, shrink=0.85)
    if label:
        cb.set_label(label)
    if title:
        ax.set_title(title)
    for sp in ax.spines.values():
        sp.set_visible(False)


def _stacked_h(ax, table: pd.DataFrame, colors: Dict[str, str], min_label: float = 4.0):
    y = np.arange(len(table))
    left = np.zeros(len(table))
    for col in table.columns:
        vals = table[col].to_numpy(dtype=float)
        ax.barh(y, vals, left=left, color=colors.get(col, "#999"), label=str(col), edgecolor="white", linewidth=0.6)
        for yi, (l, v) in enumerate(zip(left, vals)):
            if v >= min_label:
                ax.text(l + v / 2, yi, f"{v:.2f}%", ha="center", va="center", fontsize=7,
                        color="white" if col in ("Negativo", "Enojo", "Alto", "Queja", "Tristeza", "Miedo") else "black")
        left += vals
    ax.set_yticks(y)
    ax.set_yticklabels(list(table.index))
    ax.set_xlim(0, 100)
    ax.invert_yaxis()
    ax.grid(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.06), ncol=min(len(table.columns), 4), frameon=False)


# ---------------------------------------------------------------- por red
def _draw_gauge(ax, value: float, t_pos: float, t_neg: float, title: str):
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-0.4, 1.2)
    deg = lambda s: 90 * (1 - s)                                                  # noqa: E731
    for a, b, c in [(-1, t_neg, "#e74c3c"), (t_neg, t_pos, "#b2bec3"), (t_pos, 1, "#2ecc71")]:
        ax.add_patch(Wedge((0, 0), 1.0, deg(b), deg(a), width=0.28, facecolor=c, edgecolor="white"))
    ang = math.radians(deg(max(-1, min(1, value))))
    ax.plot([0, 0.78 * math.cos(ang)], [0, 0.78 * math.sin(ang)], lw=3, color="#2c3e50", solid_capstyle="round")
    ax.add_patch(Circle((0, 0), 0.05, color="#2c3e50"))
    ax.text(0, -0.22, f"{value:+.3f}", ha="center", va="center", fontsize=22, fontweight="bold")
    ax.text(-1.0, -0.1, "−1", ha="center", fontsize=9, color="#666")
    ax.text(1.0, -0.1, "+1", ha="center", fontsize=9, color="#666")
    ax.set_title(title)


def fig_net_overview(df: pd.DataFrame, name: str, t_pos: float, t_neg: float) -> Figure:
    fig = _fig(10, 3.8)
    ax1, ax2 = fig.subplots(1, 2)
    _draw_gauge(ax1, float(df["score"].mean()), t_pos, t_neg, "Salud general del sentimiento")
    c = df["polaridad"].value_counts().reindex(POL_ORDER).fillna(0)
    ax2.pie(c.values, labels=[f"{k}\n{int(v)} ({v / c.sum() * 100:.2f}%)" for k, v in c.items()],
            colors=[POL_COLORS[k] for k in c.index], startangle=90, counterclock=False,
            wedgeprops=dict(width=0.45, edgecolor="white"), textprops=dict(fontsize=9))
    ax2.text(0, 0, f"{len(df):,}\nmensajes".replace(",", "."), ha="center", va="center", fontsize=11, fontweight="bold")
    ax2.set_title("Distribución de polaridad")
    return fig


def fig_net_aspects(asp: pd.DataFrame, min_m: int) -> Figure:
    a = asp[asp["aspecto"] != "General"]
    if a.empty:
        return _msg("No se detectaron aspectos configurados en los mensajes de esta red.")
    g = a.groupby("aspecto").agg(n=("row_id", "nunique"), score=("score_aspecto", "mean")).reset_index()
    ranked = g[g["n"] >= min_m]
    caveat = ""
    if ranked.empty:
        ranked, caveat = g, f" (pocas menciones, < {min_m})"
    worst = ranked.sort_values("score").head(5)
    fig = _fig(10, max(3.4, 0.5 * max(len(worst), len(g)) + 1.8))
    ax1, ax2 = fig.subplots(1, 2)
    cmap = matplotlib.colormaps["RdYlGn"]
    ax1.barh(worst["aspecto"], worst["score"], color=[cmap((v + 1) / 2) for v in worst["score"]])
    for yi, (v, n) in enumerate(zip(worst["score"], worst["n"])):
        ax1.text(v + (0.03 if v >= 0 else -0.03), yi, f"{v:+.2f} (n={n})", va="center",
                 ha="left" if v >= 0 else "right", fontsize=8)
    ax1.axvline(0, color="#444", lw=0.8)
    ax1.set_xlim(-1.1, 1.1)
    ax1.invert_yaxis()
    ax1.set_title("Top 5 aspectos más conflictivos" + caveat)
    ax1.set_xlabel("Sentimiento medio del aspecto")
    gg = g.sort_values("n")
    ax2.barh(gg["aspecto"], gg["n"], color="#5dade2")
    for yi, n in enumerate(gg["n"]):
        ax2.text(n, yi, f" {n}", va="center", fontsize=8)
    ax2.set_title("Mensajes que mencionan cada aspecto")
    return fig


def fig_net_heat(df: pd.DataFrame, asp: pd.DataFrame, has_group: bool) -> Figure:
    a = asp[asp["aspecto"] != "General"]
    if a.empty:
        return _msg("Sin aspectos detectados: no se puede construir el mapa de calor.")
    if has_group and a["grupo"].nunique() >= 2:
        piv = a.pivot_table(values="score_aspecto", index="grupo", columns="aspecto", aggfunc="mean")
        fig = _fig(10, max(3.5, 0.45 * len(piv) + 2.2))
        _heat(fig, fig.add_subplot(111), piv, label="Sentimiento", title="Mapa de calor: grupo/categoría × aspecto")
        return fig
    piv = pd.crosstab(a["aspecto"], a["emocion_principal"], normalize="index").reindex(columns=EMOTIONS).fillna(0) * 100
    fig = _fig(10, max(3.5, 0.45 * len(piv) + 2.2))
    _heat(fig, fig.add_subplot(111), piv, cmap="YlOrRd", vmin=0, vmax=max(1.0, float(piv.values.max())),
          fmt="{:.2f}%", label="% de menciones", title="Mapa de calor: aspecto × emoción principal")
    return fig


def fig_net_timeline(df: pd.DataFrame, t_pos: float, t_neg: float) -> Figure:
    d = df.dropna(subset=["fecha"])
    if d.empty:
        return _msg("Sin datos temporales: la red no tiene una columna de fecha válida.")
    freq, label = choose_freq(d["fecha"])
    d = add_period(d, freq)
    g = d.groupby("periodo").agg(score=("score", "mean"), n=("score", "size"))
    fig = _fig(10, 5)
    ax1, ax2 = fig.subplots(2, 1, sharex=True, gridspec_kw={"height_ratios": [3, 1]})
    ax1.axhspan(t_neg, t_pos, color="#b2bec3", alpha=0.25, lw=0)
    ax1.plot(g.index, g["score"], marker="o", ms=3, color="#2980b9", label=f"Score medio por {label}")
    if len(g) >= 5:
        ax1.plot(g.index, g["score"].rolling(3, center=True, min_periods=1).mean(), color="#e67e22", lw=2,
                 label="Media móvil (3)")
    ax1.axhline(0, color="#444", lw=0.8)
    ax1.set_ylim(-1, 1)
    ax1.set_ylabel("Sentimiento")
    ax1.set_title(f"Evolución temporal del sentimiento (por {label})")
    ax1.legend(loc="upper left")
    ax2.bar(g.index, g["n"], color="#aab7b8", width=0.8 if freq == "D" else (5 if freq == "W" else 25))
    ax2.set_ylabel("Mensajes")
    for tl in ax2.get_xticklabels():
        tl.set_rotation(30)
        tl.set_ha("right")
    return fig


def fig_net_dist(df: pd.DataFrame) -> Figure:
    fig = _fig(11, 4)
    a1, a2, a3 = fig.subplots(1, 3)
    e = df["emocion_principal"].value_counts(normalize=True).reindex(EMOTIONS).fillna(0) * 100
    a1.bar(range(len(e)), e.values, color=[EMO_COLORS[k] for k in e.index])
    a1.set_xticks(range(len(e)))
    a1.set_xticklabels(e.index, rotation=35, ha="right")
    a1.set_ylabel("% de mensajes")
    a1.set_title("Emoción principal")
    i = df["intencion"].value_counts(normalize=True).reindex(INTENTS).fillna(0) * 100
    a2.bar(range(len(i)), i.values, color=[INT_COLORS[k] for k in i.index])
    a2.set_xticks(range(len(i)))
    a2.set_xticklabels(i.index, rotation=35, ha="right")
    a2.set_title("Intención")
    u = df["urgencia"].value_counts(normalize=True).reindex(URG_ORDER).fillna(0) * 100
    a3.bar(range(len(u)), u.values, color=[URG_COLORS[k] for k in u.index])
    a3.set_xticks(range(len(u)))
    a3.set_xticklabels(u.index)
    a3.set_title(f"Urgencia  ·  sarcasmo: {int(df['posible_sarcasmo'].sum())} mensajes ({df['posible_sarcasmo'].mean() * 100:.2f}%)")
    return fig


def word_frequencies(df: pd.DataFrame, pol: str) -> Counter:
    c: Counter = Counter()
    for t in df.loc[df["polaridad"] == pol, "texto_tokens"]:
        c.update(t.split())
    return c


def fig_net_words(df: pd.DataFrame) -> Figure:
    pos, neg = word_frequencies(df, "Positivo"), word_frequencies(df, "Negativo")
    if not pos and not neg:
        return _msg("No hay palabras suficientes para generar nubes de palabras.")
    fig = _fig(10, 4.4)
    axs = fig.subplots(1, 2)
    for ax, freq, cmap, title in [(axs[0], pos, "Greens", "Palabras en mensajes positivos"),
                                  (axs[1], neg, "Reds", "Palabras en mensajes negativos")]:
        ax.set_title(title)
        if not freq:
            ax.axis("off")
            ax.text(0.5, 0.5, "Sin mensajes", ha="center", va="center")
            continue
        if WordCloud is not None:
            wc = WordCloud(width=700, height=420, background_color="white", colormap=cmap, max_words=80,
                           prefer_horizontal=0.9).generate_from_frequencies(dict(freq))
            ax.imshow(wc.to_array(), interpolation="bilinear")
            ax.axis("off")
        else:
            top = freq.most_common(15)[::-1]
            ax.barh([w for w, _ in top], [c for _, c in top], color="#27ae60" if cmap == "Greens" else "#c0392b")
    return fig


def top_words_table(df: pd.DataFrame, n: int = 25) -> pd.DataFrame:
    tmp = df[["texto_tokens", "score"]].copy()
    tmp["w"] = tmp["texto_tokens"].map(lambda t: list(set(t.split())))
    ex = tmp.explode("w").dropna(subset=["w"])
    g = ex.groupby("w").agg(frecuencia=("score", "size"), score_medio=("score", "mean")).reset_index()
    g["score_medio"] = g["score_medio"].round(3)
    return g.sort_values("frecuencia", ascending=False).head(n).rename(columns={"w": "palabra", "score_medio": "score medio"})


# ---------------------------------------------------------------- comparativos
def fig_cmp_polarity(kpi: pd.DataFrame, df_all: pd.DataFrame, names, colors) -> Figure:
    fig = _fig(12.5, max(3.8, 0.6 * len(names) + 2.8))
    axs = fig.subplots(1, 3, sharey=True, gridspec_kw={"width_ratios": [1.7, 1, 1]})
    ct = (pd.crosstab(df_all["red"], df_all["polaridad"], normalize="index")
          .reindex(index=names, columns=POL_ORDER).fillna(0) * 100)
    _stacked_h(axs[0], ct, POL_COLORS)
    axs[0].set_title("Distribución de polaridad (%)")
    k = kpi.set_index("Red").loc[names]
    y = np.arange(len(names))
    for yi, n in zip(y, names):
        m, lo, hi = k.loc[n, "Score medio"], k.loc[n, "IC95% inf"], k.loc[n, "IC95% sup"]
        axs[1].errorbar(m, yi, xerr=[[m - lo], [hi - m]], fmt="o", color=colors[n], capsize=4, ms=8)
        axs[1].text(m, yi - 0.22, f"{m:+.3f}", ha="center", fontsize=8)
    axs[1].axvline(0, color="#444", lw=0.8)
    axs[1].set_title("Score medio ± IC 95%")
    nss = k["NSS (pp)"].to_numpy()
    axs[2].barh(y, nss, color=[colors[n] for n in names])
    for yi, v in zip(y, nss):
        axs[2].text(v + (1 if v >= 0 else -1), yi, f"{v:+.2f}", va="center", ha="left" if v >= 0 else "right", fontsize=8)
    axs[2].axvline(0, color="#444", lw=0.8)
    axs[2].set_title("NSS = %pos − %neg (pp)")
    return fig


def fig_cmp_scores(df_all: pd.DataFrame, names, colors) -> Figure:
    fig = _fig(12, 4.8)
    a1, a2 = fig.subplots(1, 2)
    data = [df_all.loc[df_all["red"] == n, "score"].to_numpy() for n in names]
    bp = a1.boxplot(data, patch_artist=True, showmeans=True, widths=0.55,
                    meanprops=dict(marker="D", markerfacecolor="white", markeredgecolor="black"),
                    medianprops=dict(color="black"), flierprops=dict(markersize=2, alpha=0.3))
    rng = np.random.default_rng(0)
    for i, (n, d) in enumerate(zip(names, data), start=1):
        bp["boxes"][i - 1].set(facecolor=colors[n], alpha=0.55)
        s = d if len(d) <= 250 else rng.choice(d, 250, replace=False)
        a1.scatter(rng.normal(i, 0.07, len(s)), s, s=5, color=colors[n], alpha=0.35, zorder=3)
    a1.set_xticks(range(1, len(names) + 1))
    a1.set_xticklabels(names, rotation=20, ha="right")
    a1.axhline(0, color="#444", lw=0.8)
    a1.set_ylabel("Score de sentimiento")
    a1.set_title("Distribución del score por red (◇ = media)")
    bins = np.linspace(-1, 1, 21)
    centers = (bins[:-1] + bins[1:]) / 2
    for n, d in zip(names, data):
        h, _ = np.histogram(d, bins=bins)
        a2.plot(centers, h / max(1, len(d)) * 100, color=colors[n], lw=2, marker="o", ms=3, label=n)
    a2.axvline(0, color="#444", lw=0.8)
    a2.set_xlabel("Score")
    a2.set_ylabel("% de mensajes")
    a2.set_title("Perfil de scores (histograma normalizado)")
    a2.legend()
    return fig


def fig_cmp_emotions(df_all: pd.DataFrame, names) -> Figure:
    fig = _fig(12.5, max(3.8, 0.55 * len(names) + 3))
    a1, a2 = fig.subplots(1, 2, gridspec_kw={"width_ratios": [1.1, 1.2]})
    ct = pd.crosstab(df_all["red"], df_all["emocion_principal"], normalize="index").reindex(index=names, columns=EMOTIONS).fillna(0) * 100
    _heat(fig, a1, ct, cmap="YlOrRd", vmin=0, vmax=max(1.0, float(ct.values.max())), fmt="{:.2f}%", label="% de mensajes",
          title="Emoción principal por red (% de mensajes)")
    nn = ct.drop(columns="Neutral")
    share = nn.div(nn.sum(axis=1).replace(0, np.nan), axis=0).fillna(0) * 100
    _stacked_h(a2, share, EMO_COLORS)
    a2.set_title("Mezcla de emociones (solo mensajes con emoción)")
    return fig


def fig_cmp_aspects(sc, share) -> Figure:
    if sc is None:
        return _msg("No se detectaron aspectos en ninguna red.")
    fig = _fig(12.5, max(4, 0.5 * len(sc) + 2.6))
    a1, a2 = fig.subplots(1, 2)
    _heat(fig, a1, sc, label="Sentimiento medio", title="Sentimiento medio por aspecto y red")
    _heat(fig, a2, share, cmap="Blues", vmin=0, vmax=max(1.0, float(np.nanmax(share.values))), fmt="{:.2f}%",
          label="% de mensajes", title="Peso del aspecto (% de mensajes que lo mencionan)")
    return fig


def fig_cmp_timeline(df_all: pd.DataFrame, names, colors) -> Figure:
    d = df_all.dropna(subset=["fecha"])
    if d.empty:
        return _msg("Ninguna red tiene fechas válidas: no es posible la comparación temporal.")
    freq, label = choose_freq(d["fecha"])
    d = add_period(d, freq)
    fig = _fig(12, 6)
    a1, a2 = fig.subplots(2, 1, sharex=True, gridspec_kw={"height_ratios": [3, 1.4]})
    for n in names:
        g = d[d["red"] == n].groupby("periodo").agg(score=("score", "mean"), n=("score", "size"))
        if g.empty:
            continue
        a1.plot(g.index, g["score"], marker="o", ms=3, lw=1.8, color=colors[n], label=n)
        a2.plot(g.index, g["n"], lw=1.5, color=colors[n])
    a1.axhline(0, color="#444", lw=0.8)
    a1.set_ylim(-1, 1)
    a1.set_ylabel("Sentimiento medio")
    a1.set_title(f"Evolución comparada del sentimiento (por {label})")
    a1.legend(ncol=min(len(names), 5))
    a2.set_ylabel("Mensajes")
    a2.set_title("Volumen de mensajes", fontsize=9)
    for tl in a2.get_xticklabels():
        tl.set_rotation(30)
        tl.set_ha("right")
    return fig


def fig_cmp_daypart(df_all: pd.DataFrame, names) -> Figure:
    d = df_all.dropna(subset=["fecha"]).copy()
    if d.empty:
        return _msg("Sin fechas válidas: no es posible analizar día de la semana ni franja horaria.")
    d["dow"] = d["fecha"].dt.dayofweek
    wk = d.pivot_table(values="score", index="red", columns="dow", aggfunc="mean").reindex(index=names, columns=range(7))
    wk.columns = WEEKDAYS
    has_time = bool(((d["fecha"].dt.hour != 0) | (d["fecha"].dt.minute != 0)).any())
    if has_time:
        d["parte"] = pd.cut(d["fecha"].dt.hour, bins=[-1, 5, 11, 17, 23], labels=DAYPARTS)
        dp = d.pivot_table(values="score", index="red", columns="parte", aggfunc="mean", observed=False).reindex(index=names, columns=DAYPARTS)
    fig = _fig(12.5, max(3.6, 0.55 * len(names) + 2.6))
    axs = fig.subplots(1, 2 if has_time else 1, squeeze=False)[0]
    vmax = max(0.15, float(np.nanmax(np.abs(wk.values)))) if np.isfinite(wk.values).any() else 0.15
    _heat(fig, axs[0], wk, vmin=-vmax, vmax=vmax, label="Sentimiento medio", title="Sentimiento por día de la semana")
    if has_time:
        _heat(fig, axs[1], dp, vmin=-vmax, vmax=vmax, label="Sentimiento medio", title="Sentimiento por franja horaria")
    return fig


def _pct_table(df_all, col, order, names):
    return pd.crosstab(df_all["red"], df_all[col]).reindex(index=names, columns=order).fillna(0).pipe(
        lambda t: t.div(t.sum(axis=1).replace(0, np.nan), axis=0).fillna(0) * 100)


def fig_cmp_intent(df_all: pd.DataFrame, names, colors) -> Figure:
    fig = _fig(13, max(4, 0.6 * len(names) + 3))
    a1, a2, a3 = fig.subplots(1, 3, sharey=True, gridspec_kw={"width_ratios": [1.5, 1, 0.9]})
    _stacked_h(a1, _pct_table(df_all, "intencion", INTENTS, names), INT_COLORS, 5)
    a1.set_title("Intención del mensaje (%)")
    _stacked_h(a2, _pct_table(df_all, "urgencia", URG_ORDER, names), URG_COLORS, 5)
    a2.set_title("Nivel de urgencia (%)")
    y = np.arange(len(names))
    sarc = [df_all.loc[df_all["red"] == n, "posible_sarcasmo"].mean() * 100 for n in names]
    a3.barh(y, sarc, color=[colors[n] for n in names])
    for yi, v in zip(y, sarc):
        a3.text(v, yi, f" {v:.2f}%", va="center", fontsize=8)
    a3.set_title("Posible sarcasmo (%)")
    return fig


def fig_cmp_engagement(df_all: pd.DataFrame, names, colors) -> Optional[Figure]:
    d = df_all[df_all["engagement"].notna()]
    nets = [n for n in names if (d["red"] == n).sum() >= 5]
    if not nets:
        return None
    fig = _fig(12, 4.6)
    a1, a2 = fig.subplots(1, 2)
    w = 0.8 / len(POL_ORDER)
    for j, pol in enumerate(POL_ORDER):
        vals = [d[(d["red"] == n) & (d["polaridad"] == pol)]["engagement"].median() for n in nets]
        a1.bar(np.arange(len(nets)) + j * w - 0.4 + w / 2, np.nan_to_num(vals), w, color=POL_COLORS[pol], label=pol)
    a1.set_xticks(range(len(nets)))
    a1.set_xticklabels(nets, rotation=20, ha="right")
    a1.set_ylabel("Interacciones (mediana)")
    a1.set_title("Interacciones medianas según polaridad")
    a1.set_ylim(0, a1.get_ylim()[1] * 1.18)
    a1.legend(ncol=3, loc="upper center")
    rhos, ps = [], []
    for n in nets:
        x = d[d["red"] == n]
        if sps is not None and x["score"].nunique() > 1 and x["engagement"].nunique() > 1:
            r, p = sps.spearmanr(x["score"], x["engagement"])
        else:
            r, p = float("nan"), float("nan")
        rhos.append(r)
        ps.append(p)
    a2.bar(range(len(nets)), np.nan_to_num(rhos), color=[colors[n] for n in nets])
    for i, (r, p) in enumerate(zip(rhos, ps)):
        if np.isfinite(r):
            star = "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else "n.s."
            a2.text(i, r + (0.01 if r >= 0 else -0.01), f"{r:+.2f}\n{star}", ha="center", va="bottom" if r >= 0 else "top", fontsize=8)
    a2.axhline(0, color="#444", lw=0.8)
    lim = max(0.1, float(np.nanmax(np.abs(np.nan_to_num(rhos)))) * 1.6)
    a2.set_ylim(-lim, lim)
    a2.set_xticks(range(len(nets)))
    a2.set_xticklabels(nets, rotation=20, ha="right")
    a2.set_title("Correlación de Spearman: sentimiento ↔ interacciones")
    return fig


def fig_cmp_vocab(terms: Dict[str, pd.DataFrame], colors) -> Figure:
    names = list(terms)
    cols = 2 if len(names) <= 4 else 3
    rows = math.ceil(len(names) / cols)
    fig = _fig(12.5, 3.2 * rows + 0.6)
    axs = np.atleast_1d(fig.subplots(rows, cols, squeeze=False)).ravel()
    for ax, n in zip(axs, names):
        t = terms[n].iloc[::-1]
        if t.empty:
            ax.axis("off")
            ax.set_title(n)
            continue
        ax.barh(t["palabra"], t["z"], color=colors[n])
        for yi, (z, c) in enumerate(zip(t["z"], t["frecuencia"])):
            ax.text(z, yi, f" {c}", va="center", fontsize=7, color="#444")
        ax.set_title(f"Vocabulario distintivo · {n}")
    for ax in axs[len(names):]:
        ax.axis("off")
    return fig


def fig_cmp_corr(df_all: pd.DataFrame, names) -> Figure:
    d = df_all.dropna(subset=["fecha"])
    if d.empty:
        return _msg("Sin fechas válidas: no es posible correlacionar las series temporales.")
    freq, label = choose_freq(d["fecha"])
    d = add_period(d, freq)
    piv = d.pivot_table(values="score", index="periodo", columns="red", aggfunc="mean").reindex(columns=names)
    piv = piv.dropna(axis=1, how="all")
    if piv.shape[1] < 2 or len(piv) < 4:
        return _msg("Se necesitan al menos 2 redes y 4 periodos con datos para correlacionar las series.")
    corr = piv.corr(min_periods=4)
    fig = _fig(7.5, 5.5)
    _heat(fig, fig.add_subplot(111), corr, vmin=-1, vmax=1, label="Correlación de Pearson",
          title=f"Correlación del sentimiento entre redes (series por {label})")
    return fig


# ============================================================================
# 10. CONCLUSIONES AUTOMÁTICAS
# ============================================================================
def build_conclusions(kpi: pd.DataFrame, stats: Dict[str, Any], sc, gap_df: pd.DataFrame, df_all: pd.DataFrame,
                      trend: pd.DataFrame) -> List[str]:
    k = kpi.sort_values("Score medio", ascending=False).reset_index(drop=True)
    L = []
    L.append(f"Se analizaron {int(k['Mensajes'].sum())} mensajes de {len(k)} redes: {', '.join(k['Red'])}.")
    rank = " > ".join(f"{r['Red']} ({r['Score medio']:+.3f})" for _, r in k.iterrows())
    L.append(f"Ranking por sentimiento medio: {rank}.")
    top, bot = k.iloc[0], k.iloc[-1]
    L.append(f"La red más positiva es {top['Red']} (NSS {top['NSS (pp)']:+.2f} pp; {int(top['n Positivo'])} de {int(top['Mensajes'])} mensajes positivos, "
             f"{top['% Positivo']:.2f} %) y la de sentimiento medio más bajo es {bot['Red']} (NSS {bot['NSS (pp)']:+.2f} pp; "
             f"{int(bot['n Negativo'])} de {int(bot['Mensajes'])} mensajes negativos, {bot['% Negativo']:.2f} %). "
             f"La diferencia entre ambas es de {top['Score medio'] - bot['Score medio']:.3f} puntos de score.")
    g = stats.get("global")
    if g is not None and len(g):
        r = g.iloc[0]
        sig = "estadísticamente significativas" if r["p-valor"] < 0.05 else "no significativas"
        L.append(f"Las diferencias de score entre redes son {sig} (Kruskal-Wallis p={r['p-valor']:.2g}) con un efecto "
                 f"{r['Magnitud']} (ε²={r['Tamaño del efecto (ε²)']}). Con muestras grandes conviene mirar el tamaño del efecto, "
                 f"no solo el p-valor.")
    pw = stats.get("pairwise")
    if pw is not None and len(pw):
        s = pw[pw["Significativa (α=0.05)"] == "Sí"]
        if len(s):
            best = s.reindex(s["Cliff δ"].abs().sort_values(ascending=False).index).iloc[0]
            L.append(f"Par con mayor diferencia significativa: {best['Red A']} vs {best['Red B']} (Cliff δ={best['Cliff δ']:+.2f}, "
                     f"{best['Magnitud']}; p ajustado Holm={best['p ajustado (Holm)']:.2g}).")
        else:
            L.append("Ningún par de redes difiere significativamente tras la corrección de Holm.")
    emo = "; ".join(f"{r['Red']}: {r['Emoción dominante']} ({int(r['n emoción dom.'])} de {int(r['Mensajes'])}, {r['% emoción dom.']:.2f} %)" for _, r in k.iterrows())
    L.append(f"Emoción dominante (excluyendo neutral) por red → {emo}.")
    if sc is not None:
        flat = sc.stack().sort_values()
        if len(flat):
            (asp_n, red_n), v = flat.index[0], flat.iloc[0]
            L.append(f"El punto más crítico detectado es «{asp_n}» en {red_n} (sentimiento medio {v:+.2f}).")
        if len(gap_df):
            r = gap_df.iloc[0]
            L.append(f"Mayor brecha entre redes en «{r['Aspecto']}»: {r['Red más positiva']} ({r['Score (máx)']:+.2f}) frente a "
                     f"{r['Red más negativa']} ({r['Score (mín)']:+.2f}).")
    u = k.sort_values("% Urgencia alta", ascending=False).iloc[0]
    s = k.sort_values("% Sarcasmo", ascending=False).iloc[0]
    L.append(f"Mayor proporción de mensajes con urgencia alta: {u['Red']} ({int(u['n Urgencia alta'])} de {int(u['Mensajes'])}, {u['% Urgencia alta']:.2f} %). "
             f"Mayor proporción de posible sarcasmo: {s['Red']} ({int(s['n Sarcasmo'])} de {int(s['Mensajes'])}, {s['% Sarcasmo']:.2f} %).")
    if trend is not None and len(trend):
        tr = "; ".join(f"{r['Red']} {r['Tendencia']}" for _, r in trend.iterrows())
        L.append(f"Tendencia temporal del sentimiento → {tr}.")
    L.append("Advertencia metodológica: el análisis léxico y las heurísticas de sarcasmo/intención son aproximaciones; "
             "valide una muestra manual antes de tomar decisiones, y compare redes con periodos y tamaños de muestra similares.")
    return L


# ============================================================================
# 10b. MACHINE LEARNING (scikit-learn): profundiza el análisis de sentimientos
# ----------------------------------------------------------------------------
#  CLASIFICACIÓN   · 6 modelos comparados con validación cruzada (reg. logística, SVM, Naive Bayes,
#                    Random Forest, red neuronal MLP, ensamble) + multitarea (polaridad, emoción,
#                    intención, urgencia) + términos que empujan cada clase + discrepancias léxico↔ML.
#  REGRESIÓN       · predicción del score continuo (Ridge) y de la interacción/engagement
#                    (Gradient Boosting) con importancia de variables por permutación.
#  AGRUPAMIENTO    · TF-IDF → LSA → K-Means (k por silueta) y modelado de temas con NMF.
#  SERIES TEMP.    · pronóstico con selección de modelo por backtest (ingenuo, media móvil,
#                    tendencia lineal, Holt amortiguado) e intervalos de confianza.
#  ANOMALÍAS       · Isolation Forest sobre mensajes + z-score robusto (MAD) sobre periodos.
#  ENTRE REDES     · transferencia de modelos, similitud de vocabulario, «huella» lingüística,
#                    temas conjuntos y pronósticos comparados.
# NOTA: las etiquetas de entrenamiento provienen del motor híbrido (supervisión débil). Las métricas
# miden cuán aprendible y consistente es ese criterio, NO la exactitud frente a etiquetas humanas.
# ============================================================================
ML_COLS = ["pol_ml", "confianza_ml", "discrepancia_ml", "score_ml", "cluster", "cluster_tema",
           "tema_nmf", "score_anomalia", "anomalia_msg"]
_ML_KEEP = {strip_accents(w) for w in NEGATIONS} | {"no", "nunca", "sin", "ni", "nada", "muy", "mas", "poco", "pero",
                                                     "tan", "demasiado", "jamas", "tampoco"}
ML_STOP = sorted(STOPWORDS - _ML_KEEP)
ML_MODEL_KEYS = OrderedDict([("logreg", "Regresión logística"), ("svm", "SVM lineal"),
                             ("nb", "Naive Bayes (Complement)"), ("rf", "Random Forest"),
                             ("mlp", "Red neuronal (MLP sobre LSA)"), ("voting", "Ensamble (LR+NB+RF)")])
ML_FAMILY = {"Regresión logística": "Lineal", "SVM lineal": "Lineal (margen máximo)", "Ensamble (LR+NB)": "Ensamble (voto suave)",
             "Naive Bayes (Complement)": "Probabilístico", "Random Forest": "Ensamble de árboles",
             "Red neuronal (MLP sobre LSA)": "Red neuronal", "Ensamble (LR+NB+RF)": "Ensamble (voto suave)"}
ML_TARGETS = [("polaridad", "Polaridad"), ("emocion_principal", "Emoción principal"),
              ("intencion", "Intención"), ("urgencia", "Urgencia")]


def _ml_cfg(cfg: dict) -> dict:
    return deep_merge(DEFAULT_CONFIG["ml"], cfg.get("ml", {}) or {})


def ml_text(t: Any) -> str:
    """Texto para clasificación: sin tildes, minúsculas, emojis y signos ¡!/¿? convertidos en tokens."""
    s = strip_accents(to_text(t)).lower()
    s = EMOJI_RE.sub(lambda m: f" emx{ord(m.group(0))}x ", s)
    return s.replace("!", " exclamx ").replace("?", " preguntax ")


def _pretty_term(t: str) -> str:
    t = re.sub(r"emx(\d{4,6})x", lambda m: chr(int(m.group(1))) if int(m.group(1)) < 0x110000 else m.group(0), t)
    return t.replace("exclamx", "¡!").replace("preguntax", "¿?")


def _tfidf_clf(ml: dict) -> "TfidfVectorizer":
    return TfidfVectorizer(lowercase=False, ngram_range=(1, 2), min_df=2, sublinear_tf=True,
                           max_features=int(ml["max_features"]), stop_words=ML_STOP)


def _subsample(n: int, cap: int, seed: int) -> np.ndarray:
    if n <= cap:
        return np.arange(n)
    return np.sort(np.random.RandomState(seed).choice(n, cap, replace=False))


def _skf(y: np.ndarray, folds: int, seed: int) -> "StratifiedKFold":
    mc = int(pd.Series(y).value_counts().min())
    return StratifiedKFold(n_splits=max(2, min(int(folds), mc)), shuffle=True, random_state=seed)


def _keep_classes(y: np.ndarray, min_n: int = 5) -> np.ndarray:
    vc = pd.Series(y).value_counts()
    return np.isin(y, vc[vc >= min_n].index)


def _oof_predict(pipe, X: np.ndarray, y: np.ndarray, cv, want_proba: bool = False):
    """Predicción fuera de muestra (out-of-fold). Devuelve (pred, proba, F1 por fold, exactitud por fold)."""
    classes = np.unique(y)
    pred = np.empty(len(y), dtype=object)
    proba = np.zeros((len(y), len(classes))) if want_proba else None
    f1s, accs = [], []
    for tr, te in cv.split(X, y):
        m = clone(pipe).fit(X[tr], y[tr])
        p = m.predict(X[te])
        pred[te] = p
        f1s.append(f1_score(y[te], p, average="macro", zero_division=0))
        accs.append(accuracy_score(y[te], p))
        if want_proba:
            pr = m.predict_proba(X[te])
            for j, c in enumerate(m.classes_):
                proba[te, int(np.searchsorted(classes, c))] = pr[:, j]
    return pred, proba, f1s, accs


def _make_models(ml: dict, nfeat: int) -> "OrderedDict[str, Any]":
    """Modo «rapido»: LR, SVM, NB, MLP y ensamble LR+NB (segundos). Modo «completo»: añade Random Forest y lo incluye en el ensamble."""
    seed = int(ml["random_state"])
    full = str(ml.get("mode", "rapido")).lower().startswith("comp")
    nsvd = int(max(2, min(80, nfeat - 1)))
    lr = lambda: LogisticRegression(max_iter=2000, C=3.0, class_weight="balanced")             # noqa: E731
    rf = lambda n: RandomForestClassifier(n_estimators=n, min_samples_leaf=2, class_weight="balanced_subsample",   # noqa: E731
                                          n_jobs=-1, random_state=seed)
    vote = [("lr", lr()), ("nb", ComplementNB(alpha=0.3))] + ([("rf", rf(100))] if full else [])
    makers = {
        "logreg": lambda: Pipeline([("tf", _tfidf_clf(ml)), ("clf", lr())]),
        "svm": lambda: Pipeline([("tf", _tfidf_clf(ml)), ("clf", LinearSVC(C=0.7, class_weight="balanced"))]),
        "nb": lambda: Pipeline([("tf", _tfidf_clf(ml)), ("clf", ComplementNB(alpha=0.3))]),
        "rf": lambda: Pipeline([("tf", _tfidf_clf(ml)), ("clf", rf(150))]),
        "mlp": lambda: Pipeline([("tf", _tfidf_clf(ml)), ("svd", TruncatedSVD(nsvd, random_state=seed)),
                                 ("norm", Normalizer(copy=False)),
                                 ("clf", MLPClassifier(hidden_layer_sizes=(64,), early_stopping=True, n_iter_no_change=8,
                                                       max_iter=200, random_state=seed))]),
        "voting": lambda: Pipeline([("tf", _tfidf_clf(ml)), ("clf", VotingClassifier(vote, voting="soft"))]),
    }
    keys = list(ml.get("models", ["logreg", "svm", "nb", "mlp", "voting"]))
    if full and "rf" not in keys:
        keys.insert(3, "rf")
    out: "OrderedDict[str, Any]" = OrderedDict()
    for key in keys:
        if key in makers:
            name = ML_MODEL_KEYS[key] if (key != "voting" or full) else "Ensamble (LR+NB)"
            out[name] = makers[key]()
    return out


# ---------------------------------------------------------------- 1. clasificación
def ml_classify(df: pd.DataFrame, ml: dict, log: logging.Logger, progress=None, cancel=None) -> Dict[str, Any]:
    out: Dict[str, Any] = {"ok": False}
    seed, folds = int(ml["random_state"]), int(ml["cv_folds"])
    X_all = np.asarray(df["texto_limpio"].map(ml_text).tolist(), dtype=object)
    y_all = df["polaridad"].to_numpy(dtype=object)

    # --- (a) comparación de modelos sobre una muestra acotada ---
    idx = _subsample(len(df), int(ml["max_cv_samples"]), seed)
    X, y = X_all[idx], y_all[idx]
    keep = _keep_classes(y)
    X, y = X[keep], y[keep]
    if len(np.unique(y)) < 2:
        out["note"] = "Clasificación omitida: la polaridad tiene menos de dos clases con ≥5 mensajes."
        return out
    nfeat = len(_tfidf_clf(ml).fit(X).vocabulary_)
    if nfeat < 15:
        out["note"] = "Clasificación omitida: vocabulario demasiado pequeño para entrenar modelos."
        return out
    cv = _skf(y, folds, seed)
    models = _make_models(ml, nfeat)
    rows, preds = [], {}
    for k, (name, pipe) in enumerate(models.items()):
        if cancel is not None and cancel.is_set():
            raise InterruptedError("Cancelado por el usuario")
        if progress:
            progress(k / (len(models) + 3), f"Clasificación · {name}")
        t0 = time.perf_counter()
        try:
            pred, _, f1s, accs = _oof_predict(pipe, X, y, cv)
        except Exception as e:                                          # noqa: BLE001
            log.warning(f"   ML · modelo «{name}» omitido: {e}")
            continue
        preds[name] = pred
        rows.append({"Modelo": name, "Familia": ML_FAMILY.get(name, ""), "Exactitud": round(float(np.mean(accs)), 3),
                     "F1 macro": round(float(np.mean(f1s)), 3), "± F1": round(float(np.std(f1s)), 3),
                     "F1 ponderado": round(float(f1_score(y, pred, average="weighted", zero_division=0)), 3),
                     "Tiempo (s)": round(time.perf_counter() - t0, 1)})
    if not rows:
        out["note"] = "Ningún modelo de clasificación pudo entrenarse."
        return out
    maj = pd.Series(y).value_counts().idxmax()
    base_pred = np.array([maj] * len(y), dtype=object)
    rows.append({"Modelo": "Línea base (clase mayoritaria)", "Familia": "Referencia",
                 "Exactitud": round(float(accuracy_score(y, base_pred)), 3),
                 "F1 macro": round(float(f1_score(y, base_pred, average="macro", zero_division=0)), 3), "± F1": 0.0,
                 "F1 ponderado": round(float(f1_score(y, base_pred, average="weighted", zero_division=0)), 3),
                 "Tiempo (s)": 0.0})
    models_df = pd.DataFrame(rows)
    real = models_df[~models_df["Modelo"].str.startswith("Línea base")]
    best = str(real.loc[real["F1 macro"].idxmax(), "Modelo"])
    classes = [c for c in POL_ORDER if c in set(y)]
    cm = confusion_matrix(y, preds[best], labels=classes)
    cm_df = pd.DataFrame(cm / np.maximum(cm.sum(axis=1, keepdims=True), 1), index=classes, columns=classes)
    out.update({"models": models_df, "best": best, "classes": classes, "cm": cm_df,
                "n_cv": int(len(y)), "folds": int(cv.n_splits), "nfeat": nfeat})

    # --- (b) modelo de referencia (reg. logística) sobre TODOS los mensajes: OOF, términos y discrepancias ---
    if progress:
        progress(len(models) / (len(models) + 3), "Clasificación · predicciones fuera de muestra")
    keep_f = _keep_classes(y_all)
    Xf, yf = X_all[keep_f], y_all[keep_f]
    cvf = _skf(yf, folds, seed)
    ref = Pipeline([("tf", _tfidf_clf(ml)), ("clf", LogisticRegression(max_iter=2000, C=3.0, class_weight="balanced"))])
    pred_f, proba_f, f1f, accf = _oof_predict(ref, Xf, yf, cvf, want_proba=True)
    pol_ml = np.full(len(df), None, dtype=object)
    conf = np.full(len(df), np.nan)
    pol_ml[keep_f] = pred_f
    conf[keep_f] = proba_f.max(axis=1)
    disc = np.array([(p is not None and p != q and (not np.isnan(c)) and c >= 0.6)
                     for p, q, c in zip(pol_ml, y_all, conf)])
    out["oof"] = pd.DataFrame({"pol_ml": pol_ml, "confianza_ml": np.round(conf, 3), "discrepancia_ml": disc})
    out["lr_f1"] = float(np.mean(f1f))
    m_full = clone(ref).fit(Xf, yf)
    names = np.array([_pretty_term(t) for t in m_full.named_steps["tf"].get_feature_names_out()])
    coef, cls = m_full.named_steps["clf"].coef_, list(m_full.named_steps["clf"].classes_)
    if len(cls) == 2:
        coef = np.vstack([-coef[0], coef[0]])
    terms = {}
    for j, c in enumerate(cls):
        top = np.argsort(-coef[j])[:12]
        terms[c] = [(names[i], float(coef[j, i])) for i in top]
    out["terms"] = terms
    out["terms_df"] = pd.DataFrame([{"Clase": c, "Rango": r + 1, "Término": t, "Peso": round(w, 3)}
                                    for c, lst in terms.items() for r, (t, w) in enumerate(lst)])
    # términos del dominio con peso alto que el léxico NO conoce → candidatos para ampliarlo
    dfreq = np.asarray((m_full.named_steps["tf"].transform(Xf) > 0).sum(axis=0)).ravel()
    min_docs = max(5, int(0.003 * len(Xf)))
    cand = []
    for j, c in enumerate(cls):
        if c == "Neutral":
            continue
        for i in np.argsort(-coef[j])[:200]:
            t = names[i]
            if " " in t or not t.isalpha() or len(t) < 3 or coef[j, i] <= 0.3 or strip_accents(t) in STOPWORDS:
                continue
            if dfreq[i] >= min_docs and lookup_valence(t) == 0:
                cand.append({"Polaridad asociada": c, "Término": t, "Peso": round(float(coef[j, i]), 3),
                             "Mensajes con el término": int(dfreq[i])})
    out["lex_cand"] = (pd.DataFrame(cand).sort_values(["Polaridad asociada", "Peso"], ascending=[True, False])
                       .groupby("Polaridad asociada").head(15).reset_index(drop=True)) if cand else pd.DataFrame()

    # --- (c) multitarea ---
    mt = []
    for k, (col, label) in enumerate(ML_TARGETS):
        if cancel is not None and cancel.is_set():
            raise InterruptedError("Cancelado por el usuario")
        if progress:
            progress((len(models) + 1 + min(k, 1)) / (len(models) + 3), f"Clasificación · tarea «{label}»")
        try:
            yt = df[col].to_numpy(dtype=object)
            ix = _subsample(len(df), int(ml["max_cv_samples"]), seed)
            Xt, yt = X_all[ix], yt[ix]
            kp = _keep_classes(yt)
            Xt, yt = Xt[kp], yt[kp]
            if len(np.unique(yt)) < 2:
                continue
            p, _, f1t, acct = _oof_predict(ref, Xt, yt, _skf(yt, folds, seed))
            mj = pd.Series(yt).value_counts().idxmax()
            bp = np.array([mj] * len(yt), dtype=object)
            mt.append({"Tarea": label, "Clases": int(len(np.unique(yt))), "Mensajes": int(len(yt)),
                       "Exactitud": round(float(np.mean(acct)), 3), "F1 macro": round(float(np.mean(f1t)), 3),
                       "F1 línea base": round(float(f1_score(yt, bp, average="macro", zero_division=0)), 3),
                       "Mejora vs base": round(float(np.mean(f1t) - f1_score(yt, bp, average="macro", zero_division=0)), 3)})
        except InterruptedError:
            raise
        except Exception as e:                                          # noqa: BLE001
            log.warning(f"   ML · tarea «{label}» omitida: {e}")
    out["multitask"] = pd.DataFrame(mt)
    disc_idx = np.where(disc)[0]
    if len(disc_idx):
        d = df.iloc[disc_idx].copy()
        d["pol_ml"], d["confianza_ml"] = pol_ml[disc_idx], conf[disc_idx]
        d = d.sort_values("confianza_ml", ascending=False).head(25)
        out["disc_df"] = pd.DataFrame({"id_msg": d["id_msg"], "texto": d["texto_original"].str.slice(0, 170),
                                       "Léxico": d["polaridad"], "ML": d["pol_ml"], "Confianza ML": d["confianza_ml"].round(2),
                                       "posible_sarcasmo": d["posible_sarcasmo"]})
    else:
        out["disc_df"] = pd.DataFrame()
    out["n_disc"] = int(disc.sum())
    out["ok"] = True
    return out


# ---------------------------------------------------------------- 2. regresión del score
def ml_regress_score(df: pd.DataFrame, ml: dict) -> Dict[str, Any]:
    seed = int(ml["random_state"])
    X = np.asarray(df["texto_limpio"].map(ml_text).tolist(), dtype=object)
    y = df["score"].to_numpy(dtype=float)
    pipe = Pipeline([("tf", _tfidf_clf(ml)), ("reg", Ridge(alpha=0.8))])
    yhat = cross_val_predict(pipe, X, y, cv=KFold(n_splits=int(ml["cv_folds"]), shuffle=True, random_state=seed))
    yhat = np.clip(yhat, -1, 1)
    rho = float(pd.Series(y).corr(pd.Series(yhat), method="spearman"))
    return {"ok": True, "y": y, "yhat": yhat, "r2": float(r2_score(y, yhat)), "mae": float(mean_absolute_error(y, yhat)),
            "rho": rho, "mae_base": float(mean_absolute_error(y, np.full_like(y, y.mean())))}


# ---------------------------------------------------------------- 3. predicción de interacción
_ENG_ORD = {"Bajo": 0, "Medio": 1, "Alto": 2}


def ml_engagement(df: pd.DataFrame, ml: dict) -> Dict[str, Any]:
    d = df[df["engagement"].notna()].copy()
    if len(d) < 100 or d["engagement"].nunique() < 5:
        return {"ok": False, "note": "Predicción de interacción omitida: se necesitan ≥100 mensajes con interacciones variables."}
    seed = int(ml["random_state"])
    F = pd.DataFrame(index=d.index)
    F["Sentimiento (score)"] = d["score"]
    for e in EMOTIONS:
        F[f"Prob. {e}"] = d[emo_col(e)]
    F["Longitud (car.)"] = d["longitud"]
    F["N.º hashtags"], F["N.º menciones"], F["N.º URLs"] = d["n_hashtags"], d["n_menciones"], d["n_urls"]
    F["Posible sarcasmo"] = d["posible_sarcasmo"].astype(float)
    F["Urgencia (0-2)"] = d["urgencia"].map(_ENG_ORD).astype(float)
    for it in INTENTS:
        F[f"Intención: {it}"] = (d["intencion"] == it).astype(float)
    if d["fecha"].notna().sum() > 20 and d["fecha"].dt.hour.nunique() > 1:
        F["Hora del día"] = d["fecha"].dt.hour.astype(float)
    if d["fecha"].notna().sum() > 20:
        F["Día de la semana"] = d["fecha"].dt.dayofweek.astype(float)
    F = F.loc[:, F.nunique() > 1]
    y = np.log1p(d["engagement"].clip(lower=0).to_numpy(dtype=float))
    cv = KFold(n_splits=int(ml["cv_folds"]), shuffle=True, random_state=seed)
    cands = OrderedDict([
        ("Línea base (media)", None),
        ("Ridge (lineal)", make_pipeline(SimpleImputer(strategy="median"), StandardScaler(), Ridge(alpha=5.0))),
        ("Gradient Boosting", HistGradientBoostingRegressor(max_iter=200, learning_rate=0.06, max_depth=4,
                                                            l2_regularization=1.0, random_state=seed)),
    ])
    rows, preds = [], {}
    for name, mdl in cands.items():
        yh = np.full(len(y), y.mean()) if mdl is None else cross_val_predict(mdl, F, y, cv=cv)
        preds[name] = yh
        rows.append({"Modelo": name, "R²": round(float(r2_score(y, yh)), 3),
                     "MAE (log1p)": round(float(mean_absolute_error(y, yh)), 3),
                     "ρ Spearman": round(float(pd.Series(y).corr(pd.Series(yh), method="spearman")), 3)
                     if mdl is not None else 0.0})
    tab = pd.DataFrame(rows)
    best = str(tab[tab["Modelo"] != "Línea base (media)"].sort_values("R²", ascending=False).iloc[0]["Modelo"])
    Xtr, Xte, ytr, yte = train_test_split(F, y, test_size=0.25, random_state=seed)
    mfit = clone(cands[best]).fit(Xtr, ytr)
    pi = permutation_importance(mfit, Xte, yte, n_repeats=5, random_state=seed, scoring="r2")
    imp = pd.DataFrame({"Variable": F.columns, "Importancia (ΔR²)": pi.importances_mean.round(4),
                        "± desv.": pi.importances_std.round(4),
                        "Relación (ρ con la interacción)": [round(float(F[c].corr(pd.Series(y, index=F.index), method="spearman")), 3)
                                                              for c in F.columns]})
    imp = imp.sort_values("Importancia (ΔR²)", ascending=False).reset_index(drop=True)
    return {"ok": True, "models": tab, "best": best, "imp": imp, "y": y, "yhat": preds[best], "n": int(len(d))}


# ---------------------------------------------------------------- 4. agrupamiento (K-Means) y temas (NMF)
def _dedupe_terms(terms: List[str], n: int) -> List[str]:
    """Elige n términos evitando repetir palabras ('precio caro' + 'caro' + 'precio')."""
    used, out = set(), []
    for t in terms:
        ws = set(t.split())
        if ws & used:
            continue
        out.append(t)
        used |= ws
        if len(out) == n:
            break
    return out


def _topic_matrix(df: pd.DataFrame, ml: dict):
    toks = df["texto_tokens"].fillna("")
    valid = (toks.str.split().map(len) >= 2).to_numpy()
    n = int(valid.sum())
    if n < 30:
        return None
    vec = TfidfVectorizer(lowercase=False, ngram_range=(1, 2), min_df=max(2, int(round(0.003 * n))), max_df=0.5,
                          sublinear_tf=True, max_features=int(ml["max_features"]), token_pattern=r"(?u)\b[^\W\d_]{3,}\b")
    X = vec.fit_transform(toks[valid])
    if X.shape[1] < 10:
        return None
    return X, vec, valid


def ml_cluster(df: pd.DataFrame, ml: dict, prep=None) -> Dict[str, Any]:
    """TF-IDF → LSA (SVD) → K-Means. k se elige por coeficiente de silueta salvo que se fije en la configuración."""
    prep = prep or _topic_matrix(df, ml)
    if prep is None:
        return {"ok": False, "note": "Agrupamiento omitido: pocos mensajes con ≥2 palabras de contenido o vocabulario insuficiente."}
    X, vec, valid = prep
    seed = int(ml["random_state"])
    n, nf = X.shape
    nc = int(max(2, min(50, nf - 1, n - 1)))
    Z = Normalizer(copy=False).fit_transform(TruncatedSVD(nc, random_state=seed).fit_transform(X))
    forced = int(ml.get("n_clusters", 0) or 0)
    kmax = int(max(2, min(int(ml["k_max"]), n // 15)))
    ks = [forced] if forced >= 2 else list(range(2 if n < 150 else 3, kmax + 1)) or [2]
    sil: Dict[int, float] = {}
    for k in ks:
        km = KMeans(n_clusters=k, n_init=3, random_state=seed).fit(Z)
        sil[k] = float(silhouette_score(Z, km.labels_, sample_size=2000 if n > 2000 else None, random_state=seed)) \
            if len(set(km.labels_)) > 1 else -1.0
    if forced >= 2:
        k_best = forced
    else:                                   # regla de parsimonia: el menor k con silueta ≥ 92% de la máxima
        top = max(sil.values())
        k_best = min(k for k, v in sil.items() if v >= (0.92 * top if top > 0 else top))
    km = KMeans(n_clusters=k_best, n_init=5, random_state=seed).fit(Z)
    lab = km.labels_
    order = pd.Series(lab).value_counts().index.tolist()           # C1 = el más grande
    remap = {old: new + 1 for new, old in enumerate(order)}
    lab = np.array([remap[v] for v in lab])
    terms = vec.get_feature_names_out()
    glob = np.asarray(X.mean(axis=0)).ravel()
    cent = Normalizer().fit_transform(km.cluster_centers_)
    sub = df[valid].reset_index(drop=True)
    rows, names, labels_full = [], {}, np.zeros(len(df), dtype=int)
    for c in range(1, k_best + 1):
        ix = np.where(lab == c)[0]
        dist = np.asarray(X[ix].mean(axis=0)).ravel() - glob
        top_terms = [terms[i] for i in np.argsort(-dist)[:14]]
        key = _dedupe_terms(top_terms, 3) or top_terms[:3]
        names[c] = f"C{c} · " + " · ".join(key)
        old = [o for o, nw in remap.items() if nw == c][0]
        rep_i = ix[int(np.argmax(Z[ix] @ cent[old]))]
        s = sub.iloc[ix]
        emo = s["emocion_principal"].value_counts().drop("Neutral", errors="ignore")
        rows.append({"Clúster": names[c], "Mensajes": int(len(ix)), "% del total": round(len(ix) / n * 100, 1),
                     "Score medio": round(float(s["score"].mean()), 3),
                     "% negativo": round(float((s["polaridad"] == "Negativo").mean() * 100), 1),
                     "Emoción dominante": emo.idxmax() if len(emo) else "Neutral",
                     "Intención dominante": s["intencion"].value_counts().idxmax(),
                     "Términos distintivos": ", ".join(top_terms[:8]),
                     "Mensaje representativo": s.iloc[int(np.where(ix == rep_i)[0][0])]["texto_original"][:150]})
    labels_full[valid] = lab
    tema = np.array([names.get(v, "Sin tema (muy corto)") for v in labels_full], dtype=object)
    samp = _subsample(n, 3000, seed)
    proj = PCA(2, random_state=seed).fit_transform(Z[samp])
    return {"ok": True, "k": int(k_best), "sil": sil, "sil_best": float(sil.get(k_best, np.nan)), "forced": forced >= 2,
            "table": pd.DataFrame(rows), "labels": labels_full, "tema": tema, "names": names, "valid": valid,
            "proj": proj, "proj_lab": lab[samp], "Z": Z, "n": int(n)}


def ml_topics(df: pd.DataFrame, ml: dict, prep=None) -> Dict[str, Any]:
    """Modelado de temas con NMF sobre TF-IDF. Cada mensaje se asigna a su tema dominante."""
    prep = prep or _topic_matrix(df, ml)
    if prep is None:
        return {"ok": False, "note": "Modelado de temas omitido: datos insuficientes."}
    X, vec, valid = prep
    n, nf = X.shape
    k = int(ml.get("n_topics", 0) or 0) or int(np.clip(round(math.sqrt(n / 40)), 3, 8))
    k = int(max(2, min(k, nf - 1, n - 1)))
    nmf = NMF(n_components=k, init="nndsvda", random_state=int(ml["random_state"]), max_iter=400).fit(X)
    W = nmf.transform(X)
    dom = W.argmax(axis=1)
    terms = vec.get_feature_names_out()
    sub = df[valid].reset_index(drop=True)
    rows = []
    for t in range(k):
        ix = np.where(dom == t)[0]
        words = [terms[i] for i in np.argsort(-nmf.components_[t])[:10]]
        s = sub.iloc[ix] if len(ix) else sub.iloc[:0]
        rows.append({"Tema": f"T{t + 1} · " + " · ".join(_dedupe_terms(words, 3) or words[:3]), "Mensajes": int(len(ix)),
                     "% del total": round(len(ix) / n * 100, 1),
                     "Score medio": round(float(s["score"].mean()), 3) if len(ix) else np.nan,
                     "% negativo": round(float((s["polaridad"] == "Negativo").mean() * 100), 1) if len(ix) else np.nan,
                     "Palabras clave": ", ".join(words)})
    tab = pd.DataFrame(rows).sort_values("Mensajes", ascending=False).reset_index(drop=True)
    lab = np.full(len(df), "—", dtype=object)
    name_of = {t: rows[t]["Tema"] for t in range(k)}
    lab[np.where(valid)[0]] = [name_of[d] for d in dom]
    return {"ok": True, "k": k, "table": tab, "tema_nmf": lab, "err": float(nmf.reconstruction_err_)}


# ---------------------------------------------------------------- 5. pronóstico de series temporales
def _fc_naive(y, h):
    return np.repeat(y[-1], h)


def _fc_ma(y, h, w=3):
    return np.repeat(np.mean(y[-w:]), h)


def _fc_linear(y, h, w=12):
    yy = y[-w:]
    b, a = np.polyfit(np.arange(len(yy)), yy, 1)
    return a + b * np.arange(len(yy), len(yy) + h)


def _holt_fit(y):
    best = None
    for a in (0.1, 0.2, 0.3, 0.5, 0.7, 0.9):
        for b in (0.05, 0.1, 0.2, 0.4):
            for phi in (0.8, 0.9, 0.98):
                lv, tr, sse = y[0], y[1] - y[0], 0.0
                for t in range(1, len(y)):
                    e = y[t] - (lv + phi * tr)
                    sse += e * e
                    new = a * y[t] + (1 - a) * (lv + phi * tr)
                    tr = b * (new - lv) + (1 - b) * phi * tr
                    lv = new
                if best is None or sse < best[0]:
                    best = (sse, phi, lv, tr)
    return best


def _fc_holt(y, h):
    _, phi, lv, tr = _holt_fit(y)
    return lv + np.cumsum([phi ** i for i in range(1, h + 1)]) * tr


FC_MODELS: "OrderedDict[str, Callable]" = OrderedDict([
    ("Ingenuo (último valor)", _fc_naive), ("Media móvil (3)", _fc_ma),
    ("Tendencia lineal (12 últ.)", _fc_linear), ("Holt amortiguado", _fc_holt)])


def _backtest(y: np.ndarray) -> Dict[str, np.ndarray]:
    """Backtest a 1 paso con origen móvil sobre los últimos periodos."""
    n = len(y)
    m = int(np.clip(n // 4, 4, 12))
    errs: Dict[str, list] = {k: [] for k in FC_MODELS}
    for i in range(n - m, n):
        for k, f in FC_MODELS.items():
            errs[k].append(y[i] - f(y[:i], 1)[0])
    return {k: np.asarray(v) for k, v in errs.items()}


def _norm_cdf(z: float) -> float:
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def _period_series(df: pd.DataFrame, freq: str) -> Optional[pd.DataFrame]:
    d = df.dropna(subset=["fecha"])
    if d.empty:
        return None
    g = d.groupby(d["fecha"].dt.to_period(freq)).agg(
        score=("score", "mean"), n=("score", "size"), pct_neg=("polaridad", lambda s: float((s == "Negativo").mean() * 100)))
    g = g.reindex(pd.period_range(g.index.min(), g.index.max(), freq=freq))
    g["n"] = g["n"].fillna(0)
    g["score_raw"] = g["score"]
    g["score"] = g["score"].interpolate(limit_direction="both")
    g["pct_neg"] = g["pct_neg"].interpolate(limit_direction="both")
    return g


def ml_forecast(df: pd.DataFrame, ml: dict, t_neg: float) -> Dict[str, Any]:
    d = df.dropna(subset=["fecha"])
    if d.empty:
        return {"ok": False, "note": "Pronóstico omitido: la red no tiene fechas válidas."}
    freq, label = choose_freq(d["fecha"])
    g = _period_series(df, freq)
    lead = trail = 0
    if g is not None and (g["n"] > 0).any():                  # periodos de los extremos con muy poco volumen = probablemente incompletos
        low = (g["n"] < 0.25 * float(np.median(g["n"][g["n"] > 0]))).to_numpy()
        while lead < len(g) and low[lead]:
            lead += 1
        while trail < len(g) - lead and low[len(g) - 1 - trail]:
            trail += 1
        g = g.iloc[lead: len(g) - trail]
    if g is None or len(g) < 10:
        return {"ok": False, "note": f"Pronóstico omitido: la serie tiene solo {0 if g is None else len(g)} periodos ({label}) "
                                     f"utilizables; se necesitan ≥10."}
    h = int(max(1, ml["forecast_horizon"]))
    fut = pd.period_range(g.index[-1] + 1, periods=h, freq=freq)
    res: Dict[str, Any] = {"ok": True, "freq": freq, "label": label, "hist": g, "h": h, "trimmed": (lead, trail)}
    bt_rows = []
    series = {"score": g["score"].to_numpy(float), "volumen": g["n"].to_numpy(float)}
    fcs = {}
    for key, y in series.items():
        errs = _backtest(y)
        stats_ = {k: (float(np.mean(np.abs(e))), float(np.sqrt(np.mean(e ** 2)))) for k, e in errs.items()}
        best = min(stats_, key=lambda k: stats_[k][1])
        sig = max(stats_[best][1], 0.01 if key == "score" else 0.5)
        mean_fc = FC_MODELS[best](y, h)
        half = 1.96 * sig * np.sqrt(np.arange(1, h + 1))
        fcs[key] = {"model": best, "mean": mean_fc, "lo": mean_fc - half, "hi": mean_fc + half, "sigma": sig}
        for k, (mae, rmse) in stats_.items():
            bt_rows.append({"Serie": key, "Modelo": k, "MAE backtest": round(mae, 4), "RMSE backtest": round(rmse, 4),
                            "Elegido": "★" if k == best else ""})
    s, v = fcs["score"], fcs["volumen"]
    s["mean"], s["lo"], s["hi"] = (np.clip(a, -1, 1) for a in (s["mean"], s["lo"], s["hi"]))
    pneg = [_norm_cdf((t_neg - m) / (s["sigma"] * math.sqrt(i + 1))) for i, m in enumerate(s["mean"])]
    res["fc"] = pd.DataFrame({
        "Periodo": [str(p.start_time.date()) for p in fut], "Score pronosticado": s["mean"].round(3),
        "IC95% inf": s["lo"].round(3), "IC95% sup": s["hi"].round(3),
        "Volumen pronosticado": np.maximum(v["mean"], 0).round(1), "Vol. IC inf": np.maximum(v["lo"], 0).round(1),
        "Vol. IC sup": np.maximum(v["hi"], 0).round(1), "P(score ≤ umbral neg.)": np.round(pneg, 3)})
    res["fc_t"] = fut.to_timestamp()
    res["fcs"] = fcs
    res["bt"] = pd.DataFrame(bt_rows)
    res["width"] = 0.8 if freq == "D" else (5 if freq == "W" else 25)
    last = float(g["score"].iloc[-1])
    res["delta"] = float(s["mean"][-1] - np.mean(g["score"].to_numpy()[-min(len(g), 6):]))
    res["last_score"] = last
    return res


# ---------------------------------------------------------------- 6. anomalías
def _robust_z(x: np.ndarray) -> np.ndarray:
    x = np.asarray(x, float)
    med = np.nanmedian(x)
    mad = np.nanmedian(np.abs(x - med))
    if mad > 1e-9:
        return 0.6745 * (x - med) / mad
    sd = np.nanstd(x)
    return (x - med) / sd if sd > 1e-9 else np.zeros_like(x)


def ml_anomaly_periods(fc_or_g, ml: dict, label: str) -> pd.DataFrame:
    g = fc_or_g
    if g is None or len(g) < 8:
        return pd.DataFrame()
    z_thr = float(ml["anomaly_z"])
    sc = np.where(g["n"].to_numpy() >= 5, g["score_raw"].to_numpy(float), np.nan)      # score fiable solo con ≥5 mensajes
    zs, zv = _robust_z(sc), _robust_z(g["n"].to_numpy(float))
    rows = []
    for i, p in enumerate(g.index):
        kinds = []
        if np.isfinite(zs[i]) and zs[i] <= -z_thr:
            kinds.append("Caída brusca de sentimiento")
        if np.isfinite(zs[i]) and zs[i] >= z_thr:
            kinds.append("Pico de positividad")
        if zv[i] >= z_thr:
            kinds.append("Pico de volumen")
        if kinds:
            rows.append({"Periodo": str(p.start_time.date()), "Tipo": " + ".join(kinds), "Mensajes": int(g["n"].iloc[i]),
                         "Score medio": round(float(g["score_raw"].iloc[i]), 3) if np.isfinite(g["score_raw"].iloc[i]) else np.nan,
                         "% negativo": round(float(g["pct_neg"].iloc[i]), 1),
                         "z robusto (score)": round(float(zs[i]), 2) if np.isfinite(zs[i]) else np.nan,
                         "z robusto (volumen)": round(float(zv[i]), 2), "_t": p.start_time})
    return pd.DataFrame(rows)


def ml_anomaly_messages(df: pd.DataFrame, ml: dict, cl: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    seed = int(ml["random_state"])
    F = pd.DataFrame({"Sentimiento": df["score"], "Intensidad |score|": df["score"].abs()})
    for e in EMOTIONS:
        if e != "Neutral":
            F[f"Emoción {e}"] = df[emo_col(e)]
    F["Longitud (log)"] = np.log1p(df["longitud"])
    F["N.º hashtags"], F["N.º menciones"], F["N.º URLs"] = df["n_hashtags"], df["n_menciones"], df["n_urls"]
    F["Sarcasmo"] = df["posible_sarcasmo"].astype(float)
    if df["engagement"].notna().any():
        F["Interacción (log)"] = np.log1p(df["engagement"].fillna(df["engagement"].median()).clip(lower=0))
    F = F.loc[:, F.nunique() > 1]
    n_named = F.shape[1]
    A = F.to_numpy(float)
    if cl and cl.get("ok"):                                  # contenido temático (LSA) como señal adicional
        lsa = np.zeros((len(df), 8))
        lsa[cl["valid"]] = cl["Z"][:, :8]
        A = np.hstack([A, lsa])
    As = StandardScaler().fit_transform(A)
    cont = float(np.clip(ml["anomaly_contamination"], 0.005, 0.2))
    iso = IsolationForest(n_estimators=200, contamination=cont, random_state=seed).fit(As)
    raw = -iso.score_samples(As)
    flag = iso.predict(As) == -1
    zn = As[:, :n_named]
    j = np.abs(zn).argmax(axis=1)
    trait = [f"{F.columns[jj]} {'alto' if zn[i, jj] > 0 else 'bajo'}" for i, jj in enumerate(j)]
    top = np.argsort(-raw)[:20]
    d = df.iloc[top]
    tab = pd.DataFrame({"id_msg": d["id_msg"].to_numpy(), "texto": d["texto_original"].str.slice(0, 170).to_numpy(),
                        "score": d["score"].to_numpy(), "polaridad": d["polaridad"].to_numpy(),
                        "emoción": d["emocion_principal"].to_numpy(), "Rasgo más atípico": [trait[i] for i in top],
                        "Índice de anomalía": raw[top].round(3)})
    return {"ok": True, "score": raw, "flag": flag, "trait": np.array(trait, dtype=object), "table": tab,
            "n_flag": int(flag.sum()), "contamination": cont}


# ---------------------------------------------------------------- orquestación por red
def _guard(nd: "NetworkData", log, label: str, fn, *a, **k):
    try:
        return fn(*a, **k)
    except InterruptedError:
        raise
    except Exception as e:                                              # noqa: BLE001
        log.warning(f"⚠️ [{nd.name}] ML · {label} omitido: {e}")
        log.debug(traceback.format_exc())
        nd.ml["notes"].append(f"{label}: no se pudo ejecutar ({e})")
        return None


def run_ml_network(nd: "NetworkData", cfg: dict, log: logging.Logger,
                   progress: Optional[Callable[[float, str], None]] = None,
                   cancel: Optional[threading.Event] = None) -> None:
    """Ejecuta todas las técnicas de ML sobre una red y deja los resultados en nd.ml y columnas nuevas en nd.df."""
    ml = _ml_cfg(cfg)
    nd.ml = {"ok": False, "notes": [], "tables": OrderedDict()}
    if not ml.get("enabled", True):
        return
    if not SKLEARN_OK:
        nd.ml["notes"].append("scikit-learn no está instalado: instale «pip install scikit-learn» para activar el módulo de ML.")
        return
    df = nd.df
    if len(df) < int(ml["min_messages"]):
        nd.ml["notes"].append(f"Se necesitan al menos {ml['min_messages']} mensajes válidos para entrenar modelos "
                              f"(esta red tiene {len(df)}).")
        log.warning(f"⚠️ [{nd.name}] ML omitido: pocos mensajes ({len(df)} < {ml['min_messages']})")
        return
    t0 = time.perf_counter()
    t_neg = float(cfg["analysis"]["polarity_thresholds"]["negative"])
    steps = 6

    def stage(i: int, msg: str):
        if cancel is not None and cancel.is_set():
            raise InterruptedError("Cancelado por el usuario")
        log.info(f"🤖 [{nd.name}] ML {i}/{steps} · {msg}")
        if progress:
            progress(i / (steps + 1), f"ML · {msg}")

    stage(1, f"clasificación supervisada (modo {'completo' if str(ml.get('mode')).startswith('comp') else 'rápido'}, validación cruzada)")
    sub = (lambda f, t: progress((0 + f) / (steps + 1), t)) if progress else None
    clf = _guard(nd, log, "Clasificación", ml_classify, df, ml, log, sub, cancel) or {"ok": False}
    if clf.get("note"):
        nd.ml["notes"].append(clf["note"])
    if clf.get("ok"):
        for c in ("pol_ml", "confianza_ml", "discrepancia_ml"):
            df[c] = clf["oof"][c].to_numpy()
        nd.ml["tables"]["Modelos"] = clf["models"]
        nd.ml["tables"]["Multitarea"] = clf["multitask"]
        nd.ml["tables"]["Terminos"] = clf["terms_df"]
        if len(clf["disc_df"]):
            nd.ml["tables"]["Discrepancias"] = clf["disc_df"]
        if len(clf["lex_cand"]):
            nd.ml["tables"]["CandidatosLexico"] = clf["lex_cand"]
    nd.ml["clf"] = clf

    stage(2, "regresión del score e interacción")
    reg = _guard(nd, log, "Regresión del score", ml_regress_score, df, ml)
    if reg:
        df["score_ml"] = np.round(reg["yhat"], 3)
    nd.ml["reg"] = reg
    eng = {"ok": False}
    if nd.meta.get("has_eng"):
        eng = _guard(nd, log, "Predicción de interacción", ml_engagement, df, ml) or {"ok": False}
        if eng.get("note"):
            nd.ml["notes"].append(eng["note"])
        if eng.get("ok"):
            nd.ml["tables"]["Interaccion"] = eng["models"]
            nd.ml["tables"]["Interaccion_vars"] = eng["imp"]
    nd.ml["eng"] = eng

    stage(3, "agrupamiento K-Means y temas NMF")
    prep = _topic_matrix(df, ml)
    cl = _guard(nd, log, "Agrupamiento", ml_cluster, df, ml, prep) if prep else {"ok": False, "note": "Agrupamiento omitido: datos insuficientes."}
    if cl and cl.get("ok"):
        df["cluster"] = pd.array(np.where(cl["labels"] > 0, cl["labels"], pd.NA), dtype="Int64")
        df["cluster_tema"] = cl["tema"]
        nd.ml["tables"]["Clusters"] = cl["table"]
    elif cl and cl.get("note"):
        nd.ml["notes"].append(cl["note"])
    nd.ml["cl"] = cl
    tp = _guard(nd, log, "Temas NMF", ml_topics, df, ml, prep) if prep else None
    if tp and tp.get("ok"):
        df["tema_nmf"] = tp["tema_nmf"]
        nd.ml["tables"]["Temas"] = tp["table"]
    nd.ml["tp"] = tp

    stage(4, "detección de anomalías en mensajes")
    am = _guard(nd, log, "Anomalías de mensajes", ml_anomaly_messages, df, ml, cl)
    if am:
        df["score_anomalia"] = np.round(am["score"], 3)
        df["anomalia_msg"] = am["flag"]
        nd.ml["tables"]["AnomMensajes"] = am["table"]
    nd.ml["am"] = am
    if cl and cl.get("ok"):
        cl.pop("Z", None)                                    # liberar memoria

    stage(5, "pronóstico de series temporales")
    fc = _guard(nd, log, "Pronóstico", ml_forecast, df, ml, t_neg) or {"ok": False}
    if fc.get("note"):
        nd.ml["notes"].append(fc["note"])
    ap = pd.DataFrame()
    if fc.get("ok"):
        nd.ml["tables"]["Pronostico"] = fc["fc"]
        nd.ml["tables"]["Backtest"] = fc["bt"]
        ap = ml_anomaly_periods(fc["hist"], ml, fc["label"])
        if len(ap):
            nd.ml["tables"]["AnomPeriodos"] = ap.drop(columns="_t")
    nd.ml["fc"], nd.ml["ap"] = fc, ap

    stage(6, "síntesis de resultados")
    nd.ml["summary"], nd.ml["techniques"] = ml_summarize(nd, cfg)
    nd.ml["ok"] = True
    nd.ml["elapsed"] = time.perf_counter() - t0
    log.info(f"✅ [{nd.name}] ML completado en {nd.ml['elapsed']:.1f} s")
    if progress:
        progress(1.0, "ML completado")


def ml_summarize(nd: "NetworkData", cfg: dict) -> Tuple[List[str], pd.DataFrame]:
    """Texto interpretativo y tabla de técnicas aplicadas."""
    m = nd.ml
    lines, tech = [], []
    clf, reg, eng, cl, tp, am, fc = (m.get(k) or {} for k in ("clf", "reg", "eng", "cl", "tp", "am", "fc"))
    ap = m["ap"] if isinstance(m.get("ap"), pd.DataFrame) else pd.DataFrame()
    if clf.get("ok"):
        t = clf["models"]
        b = t[t["Modelo"] == clf["best"]].iloc[0]
        base = t[t["Modelo"].str.startswith("Línea base")].iloc[0]
        lines.append(f"CLASIFICACIÓN · El mejor modelo es «{clf['best']}» con F1 macro {b['F1 macro']:.2f} ± {b['± F1']:.2f} "
                     f"(línea base {base['F1 macro']:.2f}; {clf['folds']} folds sobre {clf['n_cv']} mensajes). "
                     f"Como las etiquetas provienen del motor léxico, esto mide cuán consistente y aprendible es su criterio. "
                     f"{clf['n_disc']} mensajes ({clf['n_disc'] / len(nd.df) * 100:.2f}%) reciben una polaridad distinta del modelo con confianza ≥60%: "
                     f"son candidatos a revisar (sarcasmo, jerga o vocabulario del dominio que el léxico no cubre)."
                     + (f" Además se identificaron {len(clf['lex_cand'])} términos del dominio sin valencia en el léxico pero con "
                        f"fuerte asociación a una polaridad (candidatos para ampliarlo)." if len(clf.get("lex_cand", [])) else ""))
        tech.append({"Técnica": f"Clasificación supervisada ({len(clf['models']) - 1} modelos + multitarea)", "Tipo": "Supervisado",
                     "Resultado clave": f"{clf['best']} · F1 macro {b['F1 macro']:.2f} (base {base['F1 macro']:.2f})"})
    if reg:
        lines.append(f"REGRESIÓN · Un modelo Ridge sobre TF-IDF predice el score continuo con R² = {reg['r2']:.2f}, MAE = {reg['mae']:.3f} "
                     f"(predecir siempre la media daría MAE = {reg['mae_base']:.3f}).")
        tech.append({"Técnica": "Regresión del score (Ridge + TF-IDF)", "Tipo": "Supervisado",
                     "Resultado clave": f"R² {reg['r2']:.2f} · MAE {reg['mae']:.3f}"})
    if eng.get("ok"):
        top = eng["imp"].iloc[0]
        r2 = float(eng["models"].set_index("Modelo").loc[eng["best"], "R²"])
        lines.append((f"INTERACCIÓN · Ningún modelo predice las interacciones mejor que la media (R² ≈ {max(r2, 0):.2f}): el alcance de un "
                      f"mensaje depende sobre todo de factores ajenos al texto (seguidores, exposición algorítmica, momento). "
                      f"La variable con mayor señal, aun débil, es «{top['Variable']}»." if r2 <= 0.02 else
                      f"INTERACCIÓN · {eng['best']} explica R² = {r2:.2f} de la variación (log) de las interacciones; "
                      f"la variable más influyente es «{top['Variable']}». "
                      + ("Un R² bajo es habitual: el alcance depende más de la exposición (seguidores, algoritmo) que del texto."
                         if r2 < 0.15 else "El contenido del mensaje aporta información relevante sobre su alcance.")))
        tech.append({"Técnica": "Predicción de interacción (Gradient Boosting + permutación)", "Tipo": "Supervisado",
                     "Resultado clave": f"R² {r2:.2f} · variable clave: {top['Variable']}"})
    if cl.get("ok"):
        tb = cl["table"].sort_values("Score medio")
        w = tb.iloc[0]
        lines.append(f"AGRUPAMIENTO · K-Means halló {cl['k']} grupos temáticos (silueta {cl['sil_best']:.2f}"
                     f"{', k fijado por el usuario' if cl['forced'] else ', k elegido automáticamente'}). El más negativo es «{w['Clúster']}» "
                     f"(score {w['Score medio']:+.2f}, {w['% negativo']:.2f}% negativos, {w['% del total']:.2f}% de los mensajes).")
        tech.append({"Técnica": "Agrupamiento K-Means sobre LSA", "Tipo": "No supervisado",
                     "Resultado clave": f"{cl['k']} grupos · silueta {cl['sil_best']:.2f}"})
    if tp and tp.get("ok"):
        tb = tp["table"].dropna(subset=["Score medio"]).sort_values("Score medio")
        if len(tb):
            lines.append(f"TEMAS · NMF extrajo {tp['k']} temas; el de peor sentimiento es «{tb.iloc[0]['Tema']}» "
                         f"(score {tb.iloc[0]['Score medio']:+.2f}) y el mejor «{tb.iloc[-1]['Tema']}» ({tb.iloc[-1]['Score medio']:+.2f}).")
        tech.append({"Técnica": "Modelado de temas (NMF)", "Tipo": "No supervisado", "Resultado clave": f"{tp['k']} temas"})
    if am:
        lines.append(f"ANOMALÍAS · Isolation Forest marcó {am['n_flag']} mensajes atípicos ({am['contamination'] * 100:.1f}% esperado) "
                     f"por combinación inusual de sentimiento, emoción, longitud, interacción o contenido.")
        tech.append({"Técnica": "Detección de anomalías (Isolation Forest)", "Tipo": "No supervisado",
                     "Resultado clave": f"{am['n_flag']} mensajes atípicos"})
    if fc.get("ok"):
        f1 = fc["fc"].iloc[0]
        lines.append(f"PRONÓSTICO · Modelo elegido por backtest: «{fc['fcs']['score']['model']}». Para el próximo periodo ({fc['label']}) "
                     f"se espera un score de {f1['Score pronosticado']:+.2f} (IC95% {f1['IC95% inf']:+.2f} a {f1['IC95% sup']:+.2f}) "
                     f"y ≈{f1['Volumen pronosticado']:.0f} mensajes; probabilidad de score medio negativo: {f1['P(score ≤ umbral neg.)'] * 100:.0f}%.")
        tech.append({"Técnica": "Pronóstico de series (selección por backtest)", "Tipo": "Series temporales",
                     "Resultado clave": f"{fc['fcs']['score']['model']} · próximo score {f1['Score pronosticado']:+.2f}"})
        n_ap = len(ap)
        lines.append(f"ANOMALÍAS TEMPORALES · {n_ap} periodo(s) con comportamiento inusual (z robusto ≥ {_ml_cfg(cfg)['anomaly_z']:.1f})"
                     + (": " + "; ".join(f"{r['Periodo']} ({r['Tipo']})" for _, r in ap.head(4).iterrows()) if n_ap else "."))
        tech.append({"Técnica": "Anomalías temporales (z-score robusto / MAD)", "Tipo": "Series temporales",
                     "Resultado clave": f"{n_ap} periodos atípicos"})
    return lines, pd.DataFrame(tech)


# ---------------------------------------------------------------- figuras ML (por red)
def fig_ml_models(c: Dict[str, Any]) -> Figure:
    fig = _fig(11.5, 4.3)
    ax1, ax2 = fig.subplots(1, 2, gridspec_kw={"width_ratios": [1.3, 1]})
    t = c["models"].sort_values("F1 macro").reset_index(drop=True)
    cols = ["#2980b9" if m == c["best"] else ("#b2bec3" if m.startswith("Línea base") else "#85c1e9") for m in t["Modelo"]]
    ax1.barh(np.arange(len(t)), t["F1 macro"], xerr=t["± F1"], color=cols, ecolor="#555", capsize=2)
    for i, (f, a, sd) in enumerate(zip(t["F1 macro"], t["Exactitud"], t["± F1"])):
        ax1.text(f + sd + 0.015, i, f"F1 {f:.2f} · acc {a:.2f}", va="center", fontsize=8)
    ax1.set_yticks(np.arange(len(t)))
    ax1.set_yticklabels(t["Modelo"])
    ax1.set_xlim(0, 1.3)
    ax1.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax1.set_xlabel("F1 macro (validación cruzada)")
    ax1.set_title("Comparación de modelos de clasificación de polaridad")
    _heat(fig, ax2, c["cm"], cmap="Blues", vmin=0, vmax=1, fmt="{:.0%}", label="% por fila",
          title=f"Matriz de confusión · {c['best']}")
    ax2.set_xlabel("Predicho por el modelo")
    ax2.set_ylabel("Etiqueta del motor léxico")
    return fig


def fig_ml_terms(c: Dict[str, Any]) -> Figure:
    cls = [k for k in POL_ORDER if k in c["terms"]]
    fig = _fig(11.5, 4.2)
    axs = np.atleast_1d(fig.subplots(1, len(cls)))
    for ax, k in zip(axs, cls):
        lst = c["terms"][k][:10][::-1]
        ax.barh(range(len(lst)), [w for _, w in lst], color=POL_COLORS[k])
        ax.set_yticks(range(len(lst)))
        ax.set_yticklabels([t for t, _ in lst])
        ax.set_title(f"Términos que empujan hacia «{k}»")
        ax.set_xlabel("Peso en la regresión logística")
    return fig


def fig_ml_multitask(mt: pd.DataFrame) -> Figure:
    fig = _fig(8.5, 3.2)
    ax = fig.subplots()
    y = np.arange(len(mt))
    ax.barh(y - 0.2, mt["F1 macro"], 0.4, color="#2980b9", label="Modelo (reg. logística)")
    ax.barh(y + 0.2, mt["F1 línea base"], 0.4, color="#b2bec3", label="Línea base")
    for i, (a, b) in enumerate(zip(mt["F1 macro"], mt["F1 línea base"])):
        ax.text(a + 0.01, i - 0.2, f"{a:.2f}", va="center", fontsize=8)
        ax.text(b + 0.01, i + 0.2, f"{b:.2f}", va="center", fontsize=8)
    ax.set_yticks(y)
    ax.set_yticklabels(mt["Tarea"])
    ax.invert_yaxis()
    ax.set_xlim(0, 1.1)
    ax.set_xlabel("F1 macro (validación cruzada)")
    ax.set_title("Clasificación multitarea: ¿qué tan predecible es cada dimensión?")
    ax.legend(loc="lower right")
    return fig


def fig_ml_regression(r: Dict[str, Any]) -> Figure:
    fig = _fig(10.5, 4.2)
    ax1, ax2 = fig.subplots(1, 2)
    ix = _subsample(len(r["y"]), 3000, 0)
    ax1.scatter(r["y"][ix], r["yhat"][ix], s=8, alpha=0.3, color="#2980b9")
    ax1.plot([-1, 1], [-1, 1], color="#c0392b", lw=1.2)
    ax1.set_xlabel("Score del motor híbrido")
    ax1.set_ylabel("Score predicho (fuera de muestra)")
    ax1.set_title(f"Regresión Ridge · R² = {r['r2']:.2f} · ρ = {r['rho']:.2f}")
    res = r["y"] - r["yhat"]
    ax2.hist(res, bins=40, color="#85c1e9", edgecolor="white")
    ax2.axvline(0, color="#c0392b")
    ax2.set_xlabel("Residuo (real − predicho)")
    ax2.set_ylabel("Mensajes")
    ax2.set_title(f"Distribución de residuos · MAE = {r['mae']:.3f}")
    return fig


def fig_ml_engagement(e: Dict[str, Any]) -> Figure:
    fig = _fig(11, 4.4)
    ax1, ax2 = fig.subplots(1, 2, gridspec_kw={"width_ratios": [1, 1.2]})
    ix = _subsample(len(e["y"]), 3000, 0)
    ax1.scatter(e["y"][ix], e["yhat"][ix], s=8, alpha=0.3, color="#8e44ad")
    lo, hi = float(min(e["y"].min(), e["yhat"].min())), float(max(e["y"].max(), e["yhat"].max()))
    ax1.plot([lo, hi], [lo, hi], color="#c0392b", lw=1.2)
    ax1.set_xlabel("log(1 + interacciones) real")
    ax1.set_ylabel("Predicho (fuera de muestra)")
    ax1.set_title(f"{e['best']}: real vs predicho")
    imp = e["imp"].head(10).iloc[::-1]
    ax2.barh(imp["Variable"], imp["Importancia (ΔR²)"], xerr=imp["± desv."], color="#8e44ad", ecolor="#555", capsize=2)
    ax2.axvline(0, color="#444", lw=0.8)
    ax2.set_xlabel("Caída de R² al permutar la variable")
    ax2.set_title("Importancia de variables (permutación, hold-out)")
    return fig


def fig_ml_clusters(cl: Dict[str, Any]) -> Figure:
    fig = _fig(12.5, 4.6)
    ax1, ax2, ax3 = fig.subplots(1, 3, gridspec_kw={"width_ratios": [1.5, 0.9, 1.3]})
    cmap = matplotlib.colormaps["tab10"]
    for c in range(1, cl["k"] + 1):
        m = cl["proj_lab"] == c
        ax1.scatter(cl["proj"][m, 0], cl["proj"][m, 1], s=9, alpha=0.55, color=cmap((c - 1) % 10), label=f"C{c}")
    ax1.set_title("Mapa de mensajes (LSA → PCA 2D)")
    ax1.set_xlabel("Componente 1")
    ax1.set_ylabel("Componente 2")
    ax1.legend(markerscale=2, ncol=2)
    ks = sorted(cl["sil"])
    ax2.plot(ks, [cl["sil"][k] for k in ks], marker="o", color="#2c3e50")
    ax2.axvline(cl["k"], color="#e67e22", ls="--", label=f"k = {cl['k']}")
    ax2.set_xlabel("Número de clústeres (k)")
    ax2.set_ylabel("Coeficiente de silueta")
    ax2.set_title("Selección de k")
    ax2.set_xticks(ks)
    ax2.legend()
    t = cl["table"]
    sc = t["Score medio"].to_numpy(float)
    norm = matplotlib.colors.Normalize(-0.6, 0.6)
    ax3.barh(range(len(t)), sc, color=[matplotlib.colormaps["RdYlGn"](norm(v)) for v in sc], edgecolor="#555", lw=0.5)
    for i, (v, n) in enumerate(zip(sc, t["Mensajes"])):
        ax3.text(v + (0.02 if v >= 0 else -0.02), i, f"n={n}", va="center", ha="left" if v >= 0 else "right", fontsize=8)
    ax3.set_yticks(range(len(t)))
    ax3.set_yticklabels([f"C{i + 1}" for i in range(len(t))])
    ax3.invert_yaxis()
    ax3.axvline(0, color="#444", lw=0.8)
    ax3.set_xlim(-1.1, 1.1)
    ax3.set_xlabel("Score medio")
    ax3.set_title("Sentimiento por clúster")
    return fig


def fig_ml_topics(tp: Dict[str, Any]) -> Figure:
    t = tp["table"].dropna(subset=["Score medio"])
    fig = _fig(10.5, max(3.0, 0.62 * len(t) + 1.4))
    ax = fig.subplots()
    norm = matplotlib.colors.Normalize(-0.6, 0.6)
    ax.barh(range(len(t)), t["% del total"], color=[matplotlib.colormaps["RdYlGn"](norm(v)) for v in t["Score medio"]],
            edgecolor="#555", lw=0.5)
    for i, (p, s_, w) in enumerate(zip(t["% del total"], t["Score medio"], t["Palabras clave"])):
        ax.text(p + 0.4, i, f"{s_:+.2f} · " + ", ".join(w.split(", ")[:5]), va="center", fontsize=8)
    ax.set_yticks(range(len(t)))
    ax.set_yticklabels([x.split(" · ")[0] for x in t["Tema"]])
    ax.invert_yaxis()
    ax.set_xlim(0, float(t["% del total"].max()) * 2.2 + 5)
    ax.set_xlabel("% de mensajes (color = score medio del tema)")
    ax.set_title("Temas (NMF): prevalencia, sentimiento y palabras clave")
    return fig


def fig_ml_forecast(fc: Dict[str, Any], t_pos: float, t_neg: float, ap: pd.DataFrame) -> Figure:
    g, s, v = fc["hist"], fc["fcs"]["score"], fc["fcs"]["volumen"]
    x, xf = g.index.to_timestamp(), fc["fc_t"]
    fig = _fig(10.5, 6.2)
    ax1, ax2 = fig.subplots(2, 1, sharex=True, gridspec_kw={"height_ratios": [3, 2]})
    ax1.axhspan(t_neg, t_pos, color="#b2bec3", alpha=0.25, lw=0)
    ax1.plot(x, g["score"], marker="o", ms=3, color="#2980b9", label=f"Score medio por {fc['label']}")
    ax1.plot([x[-1], *xf], [g["score"].iloc[-1], *s["mean"]], "--o", ms=4, color="#e67e22", label=f"Pronóstico ({s['model']})")
    ax1.fill_between(xf, s["lo"], s["hi"], color="#e67e22", alpha=0.22, label="IC 95%")
    if len(ap):
        a = ap.dropna(subset=["Score medio"])
        ax1.scatter(a["_t"], a["Score medio"], marker="X", s=90, color="#c0392b", zorder=5, label="Periodo anómalo")
    ax1.axhline(0, color="#444", lw=0.8)
    ax1.set_ylim(-1, 1)
    ax1.set_ylabel("Sentimiento")
    ax1.set_title("Pronóstico del sentimiento (modelo elegido por backtest)")
    ax1.legend(loc="lower left", ncol=2)
    ax2.bar(x, g["n"], width=fc["width"], color="#aab7b8", label="Mensajes")
    ax2.plot([x[-1], *xf], [g["n"].iloc[-1], *v["mean"]], "--o", ms=4, color="#8e44ad", label=f"Pronóstico ({v['model']})")
    ax2.fill_between(xf, np.maximum(v["lo"], 0), v["hi"], color="#8e44ad", alpha=0.2)
    ax2.set_ylabel("Volumen")
    ax2.legend(loc="upper left")
    for tl in ax2.get_xticklabels():
        tl.set_rotation(30)
        tl.set_ha("right")
    return fig


def fig_ml_anomalies(am: Dict[str, Any], df: pd.DataFrame) -> Figure:
    fig = _fig(11, 4.3)
    ax1, ax2 = fig.subplots(1, 2, gridspec_kw={"width_ratios": [1.3, 1]})
    f = am["flag"]
    ax1.scatter(df["score"][~f], am["score"][~f], s=8, alpha=0.3, color="#7f8c8d", label="Normales")
    ax1.scatter(df["score"][f], am["score"][f], s=22, color="#c0392b", label=f"Atípicos ({int(f.sum())})")
    ax1.set_xlabel("Score de sentimiento")
    ax1.set_ylabel("Índice de anomalía (Isolation Forest)")
    ax1.set_title("Mensajes atípicos")
    ax1.legend()
    tr = pd.Series(am["trait"][f]).value_counts().head(8)[::-1]
    ax2.barh(tr.index, tr.values, color="#c0392b")
    ax2.set_xlabel("Mensajes atípicos")
    ax2.set_title("Rasgo que más los distingue")
    return fig


# ---------------------------------------------------------------- secciones del informe por red
def ml_network_sections(nd: "NetworkData", cfg: dict) -> List[Section]:
    m = getattr(nd, "ml", None) or {}
    if not m:
        return []
    an = cfg["analysis"]
    t_pos, t_neg = an["polarity_thresholds"]["positive"], an["polarity_thresholds"]["negative"]
    secs: List[Section] = []
    s = Section("ML · Resumen")
    if not m.get("ok"):
        s.text("Módulo de Machine Learning", "\n".join(m.get("notes") or ["Módulo de ML desactivado."]))
        return [s]
    s.text("Hallazgos principales (Machine Learning)", "\n\n".join(f"• {x}" for x in m["summary"]))
    s.table("Técnicas aplicadas", m["techniques"])
    if m["notes"]:
        s.text("Avisos", "\n".join(m["notes"]))
    s.text("Cómo interpretar estos resultados",
           "Las etiquetas de entrenamiento las produce el motor híbrido (léxico + reglas [+ Transformers]); es «supervisión débil». "
           "Por eso las métricas de clasificación indican cuán consistente y generalizable es ese criterio a partir del texto, "
           "no su exactitud frente a anotadores humanos. Su mayor valor está en (1) detectar mensajes donde el modelo y el léxico "
           "discrepan, (2) descubrir temas y patrones no definidos de antemano y (3) anticipar la evolución del sentimiento. "
           "Todas las métricas son fuera de muestra (validación cruzada) para evitar sobreajuste.")
    secs.append(s)

    clf = m.get("clf") or {}
    if clf.get("ok"):
        s = Section("ML · Clasificación")
        s.fig("Comparación de modelos y matriz de confusión", fig_ml_models(clf))
        s.table("Métricas por modelo (validación cruzada estratificada)", clf["models"])
        if len(clf["multitask"]):
            s.fig("Multitarea: polaridad, emoción, intención y urgencia", fig_ml_multitask(clf["multitask"]))
            s.table("Métricas multitarea", clf["multitask"])
        s.fig("Términos más influyentes por clase", fig_ml_terms(clf))
        if len(clf["disc_df"]):
            s.table(f"Discrepancias léxico ↔ ML con confianza ≥ 60% ({clf['n_disc']} mensajes; se muestran los 25 más seguros)",
                    clf["disc_df"])
        if len(clf.get("lex_cand", [])):
            s.table("Vocabulario del dominio que el léxico no conoce pero el modelo asocia a una polaridad "
                    "(candidatos para ampliar el léxico)", clf["lex_cand"])
        reg = m.get("reg")
        if reg:
            s.fig("Regresión: predicción del score continuo", fig_ml_regression(reg))
        secs.append(s)

    eng = m.get("eng") or {}
    if eng.get("ok"):
        s = Section("ML · Interacción")
        s.fig("Predicción de interacciones y variables que las explican", fig_ml_engagement(eng))
        s.table("Comparación de modelos de regresión (validación cruzada)", eng["models"])
        s.table("Importancia de variables (permutación) y relación con la interacción", eng["imp"])
        secs.append(s)

    cl, tp = m.get("cl") or {}, m.get("tp") or {}
    if cl.get("ok") or tp.get("ok"):
        s = Section("ML · Agrupamiento y temas")
        if cl.get("ok"):
            s.fig(f"K-Means: {cl['k']} grupos temáticos", fig_ml_clusters(cl))
            s.table("Perfil de cada clúster", cl["table"])
        if tp.get("ok"):
            s.fig("Modelado de temas NMF", fig_ml_topics(tp))
            s.table("Temas y su sentimiento", tp["table"])
        secs.append(s)

    fc, am, ap = m.get("fc") or {}, m.get("am"), m.get("ap")
    if fc.get("ok") or am:
        s = Section("ML · Pronóstico y anomalías")
        if fc.get("ok"):
            if sum(fc.get("trimmed", (0, 0))):
                s.text("Nota sobre los datos", f"Se excluyeron {fc['trimmed'][0]} periodo(s) inicial(es) y {fc['trimmed'][1]} final(es) con "
                       f"volumen inferior al 25% de la mediana (probablemente incompletos), para no distorsionar el pronóstico.")
            s.fig("Pronóstico de sentimiento y volumen", fig_ml_forecast(fc, t_pos, t_neg, ap if ap is not None else pd.DataFrame()))
            s.table("Valores pronosticados (con intervalo de confianza 95%)", fc["fc"])
            s.table("Selección del modelo por backtest (★ = elegido)", fc["bt"])
            if ap is not None and len(ap):
                s.table("Periodos anómalos (z-score robusto con MAD)", ap.drop(columns="_t"))
        if am:
            s.fig("Detección de mensajes atípicos (Isolation Forest)", fig_ml_anomalies(am, nd.df))
            s.table("20 mensajes más atípicos", am["table"])
        secs.append(s)
    return secs


# ---------------------------------------------------------------- ML ENTRE REDES
def run_ml_comparative(result: "AnalysisResult", cfg: dict, log: logging.Logger,
                       progress: Optional[Callable[[float, str], None]] = None,
                       cancel: Optional[threading.Event] = None) -> None:
    ml = _ml_cfg(cfg)
    result.ml_cmp = {}
    if not ml.get("enabled", True) or not SKLEARN_OK:
        return
    nets = [nd for nd in result.networks.values() if len(nd.df) >= int(ml["min_messages"])]
    if len(nets) < 2:
        return
    seed = int(ml["random_state"])
    out: Dict[str, Any] = {"names": [n.name for n in nets], "notes": []}
    df_all = pd.concat([n.df for n in nets], ignore_index=True)

    def chk(msg: str, f: float):
        if cancel is not None and cancel.is_set():
            raise InterruptedError("Cancelado por el usuario")
        log.info(f"🤖 ML entre redes · {msg}")
        if progress:
            progress(f, f"ML entre redes · {msg}")

    # 1. transferencia de modelos: entrenar en A, evaluar en B
    try:
        chk("transferencia de modelos entre redes", 0.05)
        names = out["names"]
        M = pd.DataFrame(np.nan, index=names, columns=names)
        cap = min(int(ml["max_cv_samples"]), 3000)
        for a in nets:
            xa = np.asarray(a.df["texto_limpio"].map(ml_text).tolist(), dtype=object)
            ya = a.df["polaridad"].to_numpy(dtype=object)
            ia = _subsample(len(xa), cap, seed)
            xa, ya = xa[ia], ya[ia]
            kp = _keep_classes(ya)
            xa, ya = xa[kp], ya[kp]
            if len(np.unique(ya)) < 2:
                continue
            mdl = Pipeline([("tf", _tfidf_clf(ml)), ("clf", LogisticRegression(max_iter=2000, C=3.0, class_weight="balanced"))]).fit(xa, ya)
            for b in nets:
                if a.name == b.name:
                    lf = (a.ml.get("clf") or {}).get("lr_f1")
                    M.loc[a.name, b.name] = lf if lf is not None else np.nan
                    continue
                xb = np.asarray(b.df["texto_limpio"].map(ml_text).tolist(), dtype=object)
                yb = b.df["polaridad"].to_numpy(dtype=object)
                ib = _subsample(len(xb), cap, seed)
                M.loc[a.name, b.name] = f1_score(yb[ib], mdl.predict(xb[ib]), average="macro", zero_division=0)
        out["transfer"] = M
    except InterruptedError:
        raise
    except Exception as e:                                              # noqa: BLE001
        out["notes"].append(f"Transferencia entre redes omitida: {e}")
        log.warning(f"⚠️ ML entre redes · transferencia omitida: {e}")

    # 2. similitud de vocabulario (coseno entre centroides TF-IDF)
    try:
        chk("similitud de vocabulario", 0.3)
        vec = TfidfVectorizer(lowercase=False, min_df=2, sublinear_tf=True, max_features=int(ml["max_features"]),
                              token_pattern=r"(?u)\b[^\W\d_]{3,}\b")
        Xa = vec.fit_transform(df_all["texto_tokens"].fillna(""))
        cents = []
        for n in out["names"]:
            c = np.asarray(Xa[(df_all["red"] == n).to_numpy()].mean(axis=0)).ravel()
            cents.append(c / (np.linalg.norm(c) or 1.0))
        C = np.vstack(cents)
        out["similarity"] = pd.DataFrame(C @ C.T, index=out["names"], columns=out["names"])
    except Exception as e:                                              # noqa: BLE001
        out["notes"].append(f"Similitud de vocabulario omitida: {e}")

    # 3. «huella» lingüística: ¿se puede adivinar la red a partir del texto?
    try:
        chk("huella lingüística de cada red", 0.45)
        ix = _subsample(len(df_all), int(ml["max_cv_samples"]) * 2, seed)
        X = np.asarray(df_all["texto_limpio"].map(ml_text).to_numpy(), dtype=object)[ix]
        y = df_all["red"].to_numpy(dtype=object)[ix]
        pipe = Pipeline([("tf", _tfidf_clf(ml)), ("clf", LogisticRegression(max_iter=2000, C=3.0, class_weight="balanced"))])
        pred, _, f1s, accs = _oof_predict(pipe, X, y, _skf(y, int(ml["cv_folds"]), seed))
        bal = float(balanced_accuracy_score(y, pred))
        mf = clone(pipe).fit(X, y)
        nm = np.array([_pretty_term(t) for t in mf.named_steps["tf"].get_feature_names_out()])
        coef, cls = mf.named_steps["clf"].coef_, list(mf.named_steps["clf"].classes_)
        if len(cls) == 2:
            coef = np.vstack([-coef[0], coef[0]])
        rows = [{"Red": c, "Términos que la identifican": ", ".join(nm[np.argsort(-coef[j])[:10]])} for j, c in enumerate(cls)]
        out["fingerprint"] = {"acc": float(np.mean(accs)), "f1": float(np.mean(f1s)), "bal": bal,
                              "chance": 1.0 / len(cls), "table": pd.DataFrame(rows)}
    except Exception as e:                                              # noqa: BLE001
        out["notes"].append(f"Huella lingüística omitida: {e}")
        log.warning(f"⚠️ ML entre redes · huella omitida: {e}")

    # 4. temas conjuntos: K-Means sobre todos los mensajes
    try:
        chk("agrupamiento conjunto de todas las redes", 0.65)
        cl = ml_cluster(df_all, ml)
        if cl.get("ok"):
            lab = np.where(cl["labels"] > 0, cl["labels"], 0)
            d = df_all.assign(_c=lab)
            d = d[d["_c"] > 0]
            share = pd.crosstab(d["_c"], d["red"], normalize="columns").reindex(columns=out["names"]).fillna(0) * 100
            score = d.pivot_table(index="_c", columns="red", values="score", aggfunc="mean").reindex(columns=out["names"])
            labels = [cl["names"][c] for c in share.index]
            share.index = labels
            score.index = [cl["names"][c] for c in score.index]
            tab = share.round(1).add_prefix("% ").join(score.round(3).add_prefix("Score "))
            tab["Brecha de score"] = (score.max(axis=1) - score.min(axis=1)).round(3)
            out["joint"] = {"share": share, "score": score, "k": cl["k"], "sil": cl["sil_best"],
                            "table": tab.reset_index().rename(columns={"index": "Clúster", "_c": "Clúster"})}
        elif cl.get("note"):
            out["notes"].append(cl["note"])
    except InterruptedError:
        raise
    except Exception as e:                                              # noqa: BLE001
        out["notes"].append(f"Agrupamiento conjunto omitido: {e}")
        log.warning(f"⚠️ ML entre redes · agrupamiento conjunto omitido: {e}")

    # 5. pronósticos y anomalías agregados
    chk("pronósticos comparados", 0.9)
    rows, aps = [], []
    for n in nets:
        fc = (n.ml or {}).get("fc") or {}
        if fc.get("ok"):
            f1, fl = fc["fc"].iloc[0], fc["fc"].iloc[-1]
            rows.append({"Red": n.name, "Frecuencia": fc["label"], "Modelo": fc["fcs"]["score"]["model"],
                         "Score actual": round(fc["last_score"], 3), "Score próximo periodo": f1["Score pronosticado"],
                         f"Score a {fc['h']} periodos": fl["Score pronosticado"], "P(negativo) próximo": f1["P(score ≤ umbral neg.)"],
                         "Volumen próximo": f1["Volumen pronosticado"]})
        ap = (n.ml or {}).get("ap")
        if ap is not None and len(ap):
            aps.append(ap.drop(columns="_t").assign(Red=n.name))
    if rows:
        out["fc_table"] = pd.DataFrame(rows)
    if aps:
        out["anom_table"] = pd.concat(aps, ignore_index=True)[["Red", "Periodo", "Tipo", "Mensajes", "Score medio", "% negativo",
                                                                  "z robusto (score)", "z robusto (volumen)"]]
    result.ml_cmp = out


def fig_ml_transfer(tr: Optional[pd.DataFrame], sim: Optional[pd.DataFrame]) -> Figure:
    fig = _fig(11, 4.3)
    axs = np.atleast_1d(fig.subplots(1, 2))
    if tr is not None:
        _heat(fig, axs[0], tr, cmap="YlGnBu", vmin=0, vmax=1, fmt="{:.2f}", label="F1 macro",
              title="Transferencia: entrena en la FILA, evalúa en la COLUMNA")
        axs[0].set_xlabel("Red de prueba")
        axs[0].set_ylabel("Red de entrenamiento")
    else:
        axs[0].axis("off")
    if sim is not None:
        off = sim.values[~np.eye(len(sim), dtype=bool)]
        _heat(fig, axs[1], sim, cmap="PuBu", vmin=0, vmax=max(1.0, float(off.max()) if len(off) else 1.0), fmt="{:.2f}",
              label="Similitud coseno", title="Similitud de vocabulario entre redes")
    else:
        axs[1].axis("off")
    return fig


def fig_ml_joint(j: Dict[str, Any]) -> Figure:
    h = max(3.6, 0.5 * len(j["share"]) + 1.8)
    fig = _fig(12, h)
    ax1, ax2 = fig.subplots(1, 2)
    _heat(fig, ax1, j["share"], cmap="Blues", vmin=0, vmax=float(max(10, j["share"].values.max())), fmt="{:.2f}%",
          label="% de los mensajes de la red", title="Peso de cada tema en cada red")
    _heat(fig, ax2, j["score"], cmap="RdYlGn", vmin=-0.8, vmax=0.8, fmt="{:+.2f}", label="Score medio",
          title="Sentimiento de cada tema en cada red")
    ax2.set_yticklabels([])
    return fig


def fig_ml_fc_cmp(result: "AnalysisResult", names: List[str], colors: Dict[str, str]) -> Optional[Figure]:
    fig = _fig(10.5, 4.4)
    ax = fig.subplots()
    ok = False
    for n in names:
        fc = (result.networks[n].ml or {}).get("fc") or {}
        if not fc.get("ok"):
            continue
        ok = True
        g, s = fc["hist"], fc["fcs"]["score"]
        x, xf = g.index.to_timestamp(), fc["fc_t"]
        k = min(len(x), 20)
        ax.plot(x[-k:], g["score"].to_numpy()[-k:], color=colors[n], lw=1.6, label=n)
        ax.plot([x[-1], *xf], [g["score"].iloc[-1], *s["mean"]], "--", color=colors[n], lw=1.6)
        ax.fill_between(xf, s["lo"], s["hi"], color=colors[n], alpha=0.12)
    if not ok:
        return None
    ax.axhline(0, color="#444", lw=0.8)
    ax.set_ylim(-1, 1)
    ax.set_ylabel("Score medio")
    ax.set_title("Evolución reciente (línea continua) y pronóstico (discontinua, con IC 95%)")
    ax.legend(loc="lower left", ncol=3)
    for tl in ax.get_xticklabels():
        tl.set_rotation(30)
        tl.set_ha("right")
    return fig


def ml_comparative_sections(result: "AnalysisResult", cfg: dict, colors: Dict[str, str]) -> List[Section]:
    o = getattr(result, "ml_cmp", None) or {}
    if not o:
        return []
    secs: List[Section] = []
    if o.get("transfer") is not None or o.get("fingerprint"):
        s = Section("ML · Redes")
        if o.get("transfer") is not None or o.get("similarity") is not None:
            s.fig("Transferencia de modelos y similitud de vocabulario", fig_ml_transfer(o.get("transfer"), o.get("similarity")))
            if o.get("transfer") is not None:
                s.table("F1 macro al entrenar en una red y evaluar en otra (diagonal = validación cruzada dentro de la red)",
                        o["transfer"].round(3).reset_index().rename(columns={"index": "Entrena en ↓ / Evalúa en →"}))
        fp = o.get("fingerprint")
        if fp:
            dist = fp["bal"] > fp["chance"] + 0.08
            s.text("¿Cada red tiene un lenguaje propio?",
                   f"Un clasificador adivina la red de origen de un mensaje con exactitud balanceada {fp['bal']:.2f} (F1 macro {fp['f1']:.2f}); "
                   f"el azar daría {fp['chance']:.2f}. "
                   + ("El vocabulario y el estilo de cada red son claramente distinguibles. " if dist else
                      "Apenas se distinguen: las redes comparten vocabulario y estilo. ")
                   + "En la matriz de transferencia, un F1 fuera de la diagonal cercano al de la diagonal indica que el sentimiento "
                     "se expresa de forma similar en ambas redes y un modelo entrenado en una sirve para la otra.")
            s.table("Términos más característicos de cada red (coeficientes del clasificador)", fp["table"])
        secs.append(s)
    j = o.get("joint")
    if j:
        s = Section("ML · Temas conjuntos")
        s.fig(f"K-Means conjunto (k = {j['k']}, silueta {j['sil']:.2f}): peso y sentimiento de cada tema por red", fig_ml_joint(j))
        s.table("Temas conjuntos por red", j["table"])
        secs.append(s)
    if o.get("fc_table") is not None or o.get("anom_table") is not None:
        s = Section("ML · Pronóstico")
        f = fig_ml_fc_cmp(result, o["names"], colors)
        if f is not None:
            s.fig("Pronóstico comparado", f)
        if o.get("fc_table") is not None:
            s.table("Pronóstico por red", o["fc_table"])
        if o.get("anom_table") is not None:
            s.table("Periodos anómalos por red", o["anom_table"])
        secs.append(s)
    if o.get("notes"):
        secs.append(Section("ML · Avisos").text("Avisos del módulo de ML", "\n".join(o["notes"])))
    return secs


def ml_conclusions(result: "AnalysisResult") -> List[str]:
    out: List[str] = []
    o = getattr(result, "ml_cmp", None) or {}
    best = []
    for nd in result.networks.values():
        clf = (nd.ml or {}).get("clf") or {}
        if clf.get("ok"):
            t = clf["models"]
            best.append((nd.name, clf["best"], float(t.loc[t["Modelo"] == clf["best"], "F1 macro"].iloc[0])))
    if best:
        out.append("ML · Mejor modelo de polaridad por red: " + "; ".join(f"{n} → {b} (F1 {f:.2f})" for n, b, f in best) + ".")
    tr = o.get("transfer")
    if tr is not None and len(tr) >= 2:
        off = [(a, b, float(tr.loc[a, b]), float(tr.loc[b, b]) - float(tr.loc[a, b])) for a in tr.index for b in tr.columns
               if a != b and pd.notna(tr.loc[a, b]) and pd.notna(tr.loc[b, b])]
        if off:
            a, b, v, loss = max(off, key=lambda r: r[3])
            out.append(f"ML · Transferencia: el peor caso es entrenar en {a} y aplicar en {b} (F1 {v:.2f}, "
                       f"{loss * 100:+.1f} pp frente a entrenar en {b}). "
                       + ("Pérdida pequeña: el sentimiento se expresa de forma similar entre redes y un modelo sirve para todas."
                          if loss < 0.05 else "Pérdida apreciable: el sentimiento se expresa de forma distinta y conviene un modelo por red."))
    j = o.get("joint")
    if j and len(j["score"]):
        gap = (j["score"].max(axis=1) - j["score"].min(axis=1)).dropna()
        if len(gap):
            tm = gap.idxmax()
            lo, hi = j["score"].loc[tm].idxmin(), j["score"].loc[tm].idxmax()
            out.append(f"ML · El tema «{tm}» es donde más difiere el sentimiento entre redes: {hi} ({j['score'].loc[tm, hi]:+.2f}) "
                       f"frente a {lo} ({j['score'].loc[tm, lo]:+.2f}).")
    ft = o.get("fc_table")
    if ft is not None and len(ft):
        r = ft.sort_values("P(negativo) próximo", ascending=False).iloc[0]
        out.append(f"ML · Pronóstico: la red con mayor riesgo de sentimiento negativo el próximo periodo es {r['Red']} "
                   f"(score esperado {r['Score próximo periodo']:+.2f}, P(negativo) = {r['P(negativo) próximo'] * 100:.0f}%).")
    at = o.get("anom_table")
    if at is not None and len(at):
        c = at[at["Tipo"].str.contains("Caída")]
        if len(c):
            r = c.sort_values("z robusto (score)").iloc[0]
            out.append(f"ML · Anomalía más fuerte: caída brusca de sentimiento en {r['Red']} durante el periodo {r['Periodo']} "
                       f"(score {r['Score medio']:+.2f} con {r['Mensajes']} mensajes).")
    return out



# ============================================================================
# 10B. CONVERSACIÓN Y PARTICIPANTES (WhatsApp individual/grupal y cualquier
#      red con columna de autor) · v4.0
# ----------------------------------------------------------------------------
# Definiciones explícitas (reproducibles):
#  · Respuesta: primer mensaje de OTRO participante tras un mensaje, con
#    0 <= espera <= ventana (def. 60 min). No afirma intención de responder.
#  · Inicio de conversación: primer mensaje o el que sigue a un silencio
#    >= umbral (def. 6 h).
#  · Turno: racha de mensajes consecutivos del mismo participante.
#  · Los porcentajes son cocientes exactos n/N×100 con su conteo (v3.2).
# ============================================================================
def _conv_cfg(cfg: dict) -> dict:
    base = {"response_window_min": 60, "initiation_gap_hours": 6, "top_participants": 15}
    base.update((cfg or {}).get("conversation") or {})
    return base


def _pct(n: int, total: int) -> float:
    return round(n / total * 100.0, 2) if total else 0.0


def conversation_tables(nd: "NetworkData", cfg: dict) -> Dict[str, pd.DataFrame]:
    df = nd.df.copy()
    if "autor" not in df.columns or df["autor"].dropna().nunique() < 1:
        return {}
    df = df[df["autor"].notna() & (df["autor"].astype(str).str.strip() != "")]
    if df.empty:
        return {}
    cc = _conv_cfg(cfg)
    win = float(cc["response_window_min"])
    gap_h = float(cc["initiation_gap_hours"])
    d = df.sort_values(["fecha", "id_msg"], na_position="last").reset_index(drop=True)
    raw_counts = (nd.meta or {}).get("autor_conteos") or {}
    total = len(d)

    # --- transiciones, respuestas, inicios, turnos ---
    # La dinámica se calcula sobre la secuencia conversacional COMPLETA (incluye
    # multimedia/eliminados como actos de conversación, aunque no se puntúen);
    # el sentimiento de cada respuesta se toma de los mensajes de texto analizados.
    seq_records = (nd.meta or {}).get("secuencia_conversacional") or []
    if seq_records:
        seq = pd.DataFrame(seq_records)
        seq["fecha"] = pd.to_datetime(seq["fecha"], errors="coerce")
        seq = seq.merge(d[["id_msg", "score", "polaridad"]], on="id_msg", how="left")
    else:
        seq = d[["id_msg", "autor", "fecha", "score", "polaridad"]].copy()
    seq = seq.sort_values(["fecha", "id_msg"], na_position="last").reset_index(drop=True)
    seq["_prev_autor"] = seq["autor"].shift(1)
    seq["_gap_min"] = seq["fecha"].diff().dt.total_seconds() / 60.0
    seq["_es_respuesta"] = (seq["autor"] != seq["_prev_autor"]) & seq["_gap_min"].between(0, win)
    seq["_es_inicio"] = (seq["_gap_min"].isna()) | (seq["_gap_min"] >= gap_h * 60)
    seq["_turno_nuevo"] = seq["autor"] != seq["_prev_autor"]
    d = d.merge(seq[["id_msg", "_prev_autor", "_gap_min", "_es_respuesta", "_es_inicio", "_turno_nuevo"]],
                on="id_msg", how="left")

    rows = []
    for autor, g in d.groupby("autor", sort=False):
        n = len(g)
        cnt = g["polaridad"].value_counts()
        emo = g["emocion_principal"].value_counts().drop("Neutral", errors="ignore")
        fechas = g["fecha"].dropna()
        resp = seq[(seq["autor"] == autor) & seq["_es_respuesta"]]
        seq_g = seq[seq["autor"] == autor]
        rc = raw_counts.get(str(autor), {})
        rows.append({
            "Participante / Participant": autor,
            "Mensajes analizados / Analysed": n, "% mensajes": _pct(n, total),
            "Palabras / Words": int(g["texto_limpio"].map(lambda t: len(str(t).split())).sum()),
            "Palabras/mensaje": round(float(g["texto_limpio"].map(lambda t: len(str(t).split())).mean()), 2),
            "Score medio": round(float(g["score"].mean()), 3),
            "Score mediano": round(float(g["score"].median()), 3),
            "n Positivo": int(cnt.get("Positivo", 0)), "% Positivo": _pct(int(cnt.get("Positivo", 0)), n),
            "n Neutral": int(cnt.get("Neutral", 0)), "% Neutral": _pct(int(cnt.get("Neutral", 0)), n),
            "n Negativo": int(cnt.get("Negativo", 0)), "% Negativo": _pct(int(cnt.get("Negativo", 0)), n),
            "Emoción dominante": emo.idxmax() if len(emo) else "Neutral",
            "n Sarcasmo": int(g["posible_sarcasmo"].sum()),
            "% Sarcasmo": _pct(int(g["posible_sarcasmo"].sum()), n),
            "n Urgencia alta": int((g["urgencia"] == "Alto").sum()),
            "Días activos": int(fechas.dt.date.nunique()) if len(fechas) else 0,
            "Primera actividad": fechas.min().strftime("%Y-%m-%d %H:%M") if len(fechas) else "—",
            "Última actividad": fechas.max().strftime("%Y-%m-%d %H:%M") if len(fechas) else "—",
            "Multimedia (no analizado)": int(rc.get("multimedia", 0)),
            "Eliminados": int(rc.get("eliminados", 0)),
            "Con enlace": int(rc.get("enlaces", int(g.get("tiene_enlace", pd.Series(dtype=bool)).sum())
                                          if "tiene_enlace" in g else 0)),
            "Inicios de conversación": int(seq_g["_es_inicio"].sum()),
            "Respuestas (≤ ventana)": int(len(resp)),
            "Latencia mediana respuesta (min)": (round(float(resp["_gap_min"].median()), 1)
                                                 if len(resp) else np.nan),
            "Turnos": int(seq_g["_turno_nuevo"].sum()),
        })
    part = (pd.DataFrame(rows)
            .sort_values(["Mensajes analizados / Analysed", "Participante / Participant"],
                         ascending=[False, True]).reset_index(drop=True))

    inter_rows = []
    tr = seq[seq["_es_respuesta"]]
    for (de, a), g in tr.groupby(["_prev_autor", "autor"], sort=False):
        inter_rows.append({"Responde a / Responds to": de, "Quien responde / Responder": a,
                           "Respuestas": len(g),
                           "Latencia mediana (min)": round(float(g["_gap_min"].median()), 1),
                           "Score medio de la respuesta": round(float(g["score"].mean()), 3),
                           "% Positivo": _pct(int((g["polaridad"] == "Positivo").sum()),
                                              int(g["polaridad"].notna().sum())),
                           "% Negativo": _pct(int((g["polaridad"] == "Negativo").sum()),
                                              int(g["polaridad"].notna().sum()))})
    inter = (pd.DataFrame(inter_rows).sort_values("Respuestas", ascending=False).reset_index(drop=True)
             if inter_rows else pd.DataFrame(columns=["Responde a / Responds to", "Quien responde / Responder",
                                                      "Respuestas"]))

    gaps = seq[seq["_gap_min"].notna()].nlargest(10, "_gap_min")
    silencios = pd.DataFrame({
        "Silencio hasta / Silence until": gaps["fecha"].dt.strftime("%Y-%m-%d %H:%M"),
        "Duración (horas)": (gaps["_gap_min"] / 60.0).round(2).values,
        "Reanuda / Resumed by": gaps["autor"].values}) if len(gaps) else pd.DataFrame()

    return {"participantes": part, "interacciones": inter, "silencios": silencios,
            "_orden": d[["autor", "fecha", "score", "polaridad"]]}


def fig_participants(part: pd.DataFrame, top: int = 15) -> Figure:
    g = part.head(top).iloc[::-1]
    fig = _fig(11, max(3.6, 0.42 * len(g) + 1.8))
    ax = fig.add_subplot(111)
    left = np.zeros(len(g))
    for pol in POL_ORDER:
        vals = g[f"% {pol}"].to_numpy(dtype=float)
        ax.barh(g["Participante / Participant"].astype(str), vals, left=left,
                color=POL_COLORS[pol], label=pol)
        for y, (v, l) in enumerate(zip(vals, left)):
            if v >= 6:
                ax.text(l + v / 2, y, f"{v:.1f}%", ha="center", va="center", fontsize=7.5, color="#222")
        left += vals
    ax.set_xlim(0, 100)
    ax.set_xlabel("% de mensajes analizados de cada participante / % of each participant's analysed messages")
    ax.set_title("Polaridad por participante / Polarity by participant")
    ax.legend(ncol=3, loc="lower center", bbox_to_anchor=(0.5, -0.22))
    return fig


def fig_participant_timeline(orden: pd.DataFrame, part: pd.DataFrame, top: int = 6) -> Figure:
    d = orden.dropna(subset=["fecha"]).copy()
    if d.empty:
        return _msg("Sin fechas válidas para la evolución por participante. / No valid dates.")
    names = list(part.head(top)["Participante / Participant"])
    d = d[d["autor"].isin(names)]
    freq, label = choose_freq(d["fecha"])
    d = add_period(d, freq)
    fig = _fig(11, 4.6)
    ax = fig.add_subplot(111)
    for i, nm in enumerate(names):
        g = d[d["autor"] == nm].groupby("periodo")["score"].mean()
        if len(g):
            ax.plot(g.index, g.values, marker="o", ms=3, lw=1.8,
                    color=NET_PALETTE[i % len(NET_PALETTE)], label=str(nm)[:28])
    ax.axhline(0, color="#444", lw=0.8)
    ax.set_ylim(-1, 1)
    ax.set_ylabel("Score medio / Mean score")
    ax.set_title(f"Evolución del sentimiento por participante (por {label}) / Sentiment by participant")
    ax.legend(ncol=3, fontsize=8)
    for tl in ax.get_xticklabels():
        tl.set_rotation(30)
        tl.set_ha("right")
    return fig


def fig_interaction_heatmap(inter: pd.DataFrame, part: pd.DataFrame, top: int = 12) -> Figure:
    if inter.empty:
        return _msg("Sin respuestas dentro de la ventana definida. / No responses within the defined window.")
    names = list(part.head(top)["Participante / Participant"])
    sub = inter[inter["Responde a / Responds to"].isin(names) & inter["Quien responde / Responder"].isin(names)]
    if sub.empty:
        return _msg("Sin interacciones entre los participantes principales. / No interactions among top participants.")
    piv = sub.pivot_table(index="Quien responde / Responder", columns="Responde a / Responds to",
                          values="Respuestas", aggfunc="sum").reindex(index=names, columns=names).fillna(0)
    fig = _fig(10, max(3.8, 0.5 * len(piv) + 2.2))
    _heat(fig, fig.add_subplot(111), piv, cmap="Blues", vmin=0,
          vmax=max(1.0, float(piv.values.max())), fmt="{:.0f}",
          label="Respuestas / Responses",
          title="Quién responde a quién / Who responds to whom (filas responden a columnas)")
    return fig


def fig_participant_hour(orden: pd.DataFrame, part: pd.DataFrame, top: int = 10) -> Figure:
    d = orden.dropna(subset=["fecha"]).copy()
    if d.empty:
        return _msg("Sin fechas válidas para el mapa horario. / No valid dates for the hourly map.")
    names = list(part.head(top)["Participante / Participant"])
    d = d[d["autor"].isin(names)]
    d["hora"] = d["fecha"].dt.hour
    piv = (pd.crosstab(d["autor"], d["hora"], normalize="index") * 100).reindex(index=names).fillna(0)
    for h in range(24):
        if h not in piv.columns:
            piv[h] = 0.0
    piv = piv[sorted(piv.columns)]
    piv.columns = [f"{h:02d}" for h in piv.columns]
    fig = _fig(11, max(3.6, 0.45 * len(piv) + 2.0))
    _heat(fig, fig.add_subplot(111), piv, cmap="YlOrRd", vmin=0,
          vmax=max(1.0, float(piv.values.max())), fmt="{:.1f}%",
          label="% de sus mensajes / % of their messages",
          title="Actividad por hora y participante / Activity by hour and participant")
    return fig


def conversation_sections(nd: "NetworkData", cfg: dict) -> List[Section]:
    tabs = conversation_tables(nd, cfg)
    if not tabs:
        return []
    nd.conversation = {k: v for k, v in tabs.items() if not k.startswith("_")}
    part, inter, silencios, orden = tabs["participantes"], tabs["interacciones"], tabs["silencios"], tabs["_orden"]
    cc = _conv_cfg(cfg)
    m = nd.meta or {}
    total = int(part["Mensajes analizados / Analysed"].sum())
    top_share = float(part.iloc[0]["% mensajes"]) if len(part) else 0.0
    shares = part["% mensajes"].to_numpy(dtype=float) / 100.0
    entropy = float(-(shares[shares > 0] * np.log(shares[shares > 0])).sum() / math.log(len(shares))) \
        if len(shares) > 1 else 0.0
    eligible = part[part["Mensajes analizados / Analysed"] >= 10]
    lines = [
        f"Tipo de conversación / Conversation type: {m.get('tipo_conversacion', 'con autores / with authors')} · "
        f"{len(part)} participante(s) con mensajes analizados · {total} mensajes de texto analizados.",
        f"Concentración de la palabra: el participante más activo aporta el {top_share:.2f}% de los mensajes; "
        f"equilibrio (entropía normalizada de participaciones) = {entropy:.3f} "
        f"(1 = reparto perfectamente igualitario, 0 = una sola voz).",
        f"Definiciones: respuesta = primer mensaje de otro participante en ≤ {cc['response_window_min']} min; "
        f"inicio = tras un silencio ≥ {cc['initiation_gap_hours']} h. Son reglas operativas, no prueba de "
        f"intención de responder ni de quién «lleva» la conversación.",
    ]
    if m.get("es_whatsapp"):
        lines.append(
            f"Registros excluidos del sentimiento (contados, no puntuados como neutrales): "
            f"{m.get('n_sistema', 0)} de sistema, {m.get('n_multimedia', 0)} multimedia omitido y "
            f"{m.get('n_eliminados', 0)} eliminados; {m.get('n_editados', 0)} editados y "
            f"{m.get('n_con_enlace', 0)} con enlace.")
        if m.get("anonimizado"):
            lines.append("Participantes anonimizados como P01, P02… (también se sustituyeron sus nombres "
                         "dentro del texto exportado). / Participants anonymised as P01, P02…")
        else:
            lines.append("⚠️ Los nombres de los participantes aparecerán en los informes exportados; "
                         "active «Anonimizar participantes» si va a compartirlos. / Participant names will "
                         "appear in exported reports unless anonymisation is enabled.")
    if len(eligible) >= 2:
        pos = eligible.loc[eligible["Score medio"].idxmax()]
        neg = eligible.loc[eligible["Score medio"].idxmin()]
        lines.append(
            f"Entre participantes con ≥10 mensajes, el score medio mayor es de "
            f"«{pos['Participante / Participant']}» ({pos['Score medio']:+.3f}, n={int(pos['Mensajes analizados / Analysed'])}) "
            f"y el menor de «{neg['Participante / Participant']}» ({neg['Score medio']:+.3f}, "
            f"n={int(neg['Mensajes analizados / Analysed'])}). Comparaciones con n pequeño son inestables.")
    s = Section("Conversación / Conversation")
    s.text("Lectura de la conversación / Reading the conversation", "\n\n".join(lines))
    s.table("Participantes: volumen, sentimiento y dinámica / Participants", part)
    s.fig("Polaridad por participante / Polarity by participant",
          fig_participants(part, int(cc["top_participants"])))
    if len(part) >= 2:
        s.table("Interacciones: quién responde a quién / Interactions", inter)
        s.fig("Mapa de respuestas / Response map", fig_interaction_heatmap(inter, part))
    s.fig("Evolución por participante / Timeline by participant", fig_participant_timeline(orden, part))
    s.fig("Actividad horaria por participante / Hourly activity", fig_participant_hour(orden, part))
    if len(silencios):
        s.table("Silencios más largos / Longest silences", silencios)
    return [s]


# ============================================================================
# 11. CONSTRUCCIÓN DE INFORMES
# ============================================================================
def _kv_table(kpi: Dict[str, Any]) -> pd.DataFrame:
    return pd.DataFrame({"Métrica": list(kpi.keys()), "Valor": [("—" if (isinstance(v, float) and np.isnan(v)) else v) for v in kpi.values()]})


def build_network_report(nd: NetworkData, cfg: dict) -> Report:
    df, asp, m = nd.df, nd.aspects, nd.meta
    an = cfg["analysis"]
    t_pos, t_neg = an["polarity_thresholds"]["positive"], an["polarity_thresholds"]["negative"]
    rep = Report(f"{nd.name}")
    s = Section("Resumen")
    info = (f"Archivo: {Path(nd.path).name} · formato: {m.get('formato', '—')} · "
            f"plataforma detectada: {m.get('plataforma_detectada') or 'no detectada (nombre libre)'}\n"
            f"Columna de texto: «{m['text_col']}» · fecha: «{m['date_col'] or '—'}» · "
            f"autor: «{m.get('author_col') or '—'}» · grupo: «{m['group_col'] or '—'}» · "
            f"interacciones: {', '.join(m['eng_cols']) or '—'}\n"
            + (f"WhatsApp {m.get('tipo_conversacion')}: {m.get('n_participantes')} participante(s) · "
               f"{m.get('n_sistema', 0)} de sistema · {m.get('n_multimedia', 0)} multimedia · "
               f"{m.get('n_eliminados', 0)} eliminados (excluidos del sentimiento)\n"
               if m.get("es_whatsapp") else "")
            + 
            f"Filas leídas: {m['n_raw']} · válidas: {m['n_valid']} · descartadas: {m['n_rejected']}"
            + (f" · duplicados eliminados: {m['n_dup']}" if m['n_dup'] else "")
            + f"\nMotor: léxico híbrido" + (" + Transformers" if m["transformers"] else "") + (" + VADER (inglés)" if SentimentIntensityAnalyzer else ""))
    s.text("Origen de los datos", info)
    s.fig("Salud general y polaridad", fig_net_overview(df, nd.name, t_pos, t_neg))
    s.table("Indicadores clave", _kv_table(nd.kpi))
    cols = ["id_msg", "fecha", "autor", "texto_original", "score", "polaridad", "emocion_principal", "intencion"]
    s.table("Los 5 mensajes más negativos", df.nsmallest(5, "score")[cols].assign(texto_original=lambda x: x["texto_original"].str.slice(0, 160)))
    s.table("Los 5 mensajes más positivos", df.nlargest(5, "score")[cols].assign(texto_original=lambda x: x["texto_original"].str.slice(0, 160)))
    rep.sections.append(s)

    s = Section("Aspectos")
    s.fig("Aspectos conflictivos y frecuencia", fig_net_aspects(asp, an.get("min_aspect_mentions", 3)))
    s.fig("Mapa de calor", fig_net_heat(df, asp, m["has_group"]))
    a = asp[asp["aspecto"] != "General"]
    if len(a):
        tab = a.groupby("aspecto").agg(mensajes=("row_id", "nunique"), score_medio=("score_aspecto", "mean"),
                                       pct_negativo=("score_aspecto", lambda x: (x <= t_neg).mean() * 100)).round(3).reset_index()
        s.table("Resumen por aspecto", tab.sort_values("score_medio").rename(columns={"score_medio": "score medio", "pct_negativo": "% negativo"}))
    rep.sections.append(s)

    s = Section("Temporal")
    s.fig("Serie temporal", fig_net_timeline(df, t_pos, t_neg))
    rep.sections.append(s)

    s = Section("Emociones")
    s.fig("Emociones, intención y urgencia", fig_net_dist(df))
    rep.sections.append(s)

    s = Section("Palabras")
    s.fig("Nubes de palabras por sentimiento", fig_net_words(df))
    s.table("Palabras más frecuentes (con sentimiento medio de los mensajes que las contienen)", top_words_table(df))
    rep.sections.append(s)

    rep.sections.extend(conversation_sections(nd, cfg))
    rep.sections.extend(ml_network_sections(nd, cfg))

    s = Section("Mensajes")
    base_cols = ["id_msg", "fecha", "autor", "tipo_mensaje", "texto_original", "polaridad", "score",
                 "emocion_principal", "intencion", "urgencia", "posible_sarcasmo", "aspectos_detectados",
                 "engagement"]
    s.table("Detalle de mensajes analizados", df[base_cols + [c for c in ML_COLS if c in df.columns]])
    rep.sections.append(s)
    return rep


def build_comparative(result: AnalysisResult, cfg: dict) -> Report:
    names = list(result.networks)
    colors = net_colors(names)
    df_all = pd.concat([nd.df for nd in result.networks.values()], ignore_index=True)
    asp_all = pd.concat([nd.aspects for nd in result.networks.values()], ignore_index=True)
    kpi = pd.DataFrame([nd.kpi for nd in result.networks.values()])
    result.kpi = kpi
    min_m = int(cfg["analysis"].get("min_aspect_mentions", 3))
    stats = statistical_tests(df_all, names)
    sc, share, gap = aspect_tables(asp_all, df_all, names, min_m)
    trend = trend_table(df_all, names)
    terms = distinctive_terms(df_all, names)
    result.conclusions = build_conclusions(kpi, stats, sc, gap, df_all, trend) + ml_conclusions(result)
    result.tables.update({
        "Fuentes y formatos": pd.DataFrame([{
            "Fuente": nd.name, "Plataforma detectada": nd.meta.get("plataforma_detectada") or "—",
            "Formato": nd.meta.get("formato", "—"),
            "Tipo de conversación": nd.meta.get("tipo_conversacion", "—"),
            "Participantes/autores": (nd.meta.get("n_participantes")
                                      if nd.meta.get("es_whatsapp")
                                      else int(nd.df["autor"].nunique()) if "autor" in nd.df else 0),
            "Registros leídos": nd.meta.get("n_raw"), "Mensajes analizados": len(nd.df),
            "No textuales excluidos": nd.meta.get("n_no_texto", 0),
            "Anonimizado": bool(nd.meta.get("anonimizado"))} for nd in result.networks.values()]),
        "KPI comparativo": kpi,
        "Emociones por red (%)": _pct_table(df_all, "emocion_principal", EMOTIONS, names).round(1).reset_index().rename(columns={"red": "Red"}),
        "Intención por red (%)": _pct_table(df_all, "intencion", INTENTS, names).round(1).reset_index().rename(columns={"red": "Red"}),
        "Urgencia por red (%)": _pct_table(df_all, "urgencia", URG_ORDER, names).round(1).reset_index().rename(columns={"red": "Red"}),
    })
    if sc is not None:
        result.tables["Aspecto score por red"] = sc.round(3).reset_index().rename(columns={"aspecto": "Aspecto"})
        result.tables["Aspecto peso por red (%)"] = share.round(2).reset_index().rename(columns={"aspecto": "Aspecto"})
    if len(gap):
        result.tables["Brecha de aspectos"] = gap
    if len(stats["global"]):
        result.tables["Prueba global"] = stats["global"]
    if len(stats["pairwise"]):
        result.tables["Comparaciones por pares"] = stats["pairwise"]
    if len(stats["chi"]):
        result.tables["Chi-cuadrado"] = stats["chi"]
    if len(trend):
        result.tables["Tendencias"] = trend

    rep = Report("Comparativa entre redes")
    s = Section("Resumen")
    s.text("Conclusiones automáticas", "\n\n".join(f"• {x}" for x in result.conclusions))
    s.table("Fuentes, plataformas y formatos comparados", result.tables["Fuentes y formatos"])
    s.table("Indicadores clave por red", kpi)
    rep.sections.append(s)
    s = Section("Polaridad")
    s.fig("Polaridad, score medio con IC 95% y NSS", fig_cmp_polarity(kpi, df_all, names, colors))
    rep.sections.append(s)
    s = Section("Scores")
    s.fig("Cajas y perfil de scores", fig_cmp_scores(df_all, names, colors))
    rep.sections.append(s)
    s = Section("Emociones")
    s.fig("Emociones por red", fig_cmp_emotions(df_all, names))
    s.table("Emoción principal por red (%)", result.tables["Emociones por red (%)"])
    rep.sections.append(s)
    s = Section("Aspectos")
    s.fig("Aspectos por red", fig_cmp_aspects(sc, share))
    if len(gap):
        s.table("Brecha entre redes por aspecto (solo aspectos con ≥ %d menciones en cada red)" % min_m, gap)
    rep.sections.append(s)
    s = Section("Temporal")
    s.fig("Series temporales comparadas", fig_cmp_timeline(df_all, names, colors))
    if len(trend):
        s.table("Tendencia del sentimiento", trend)
    s.fig("Correlación entre series", fig_cmp_corr(df_all, names))
    rep.sections.append(s)
    s = Section("Día y hora")
    s.fig("Sentimiento por día de la semana y franja horaria", fig_cmp_daypart(df_all, names))
    rep.sections.append(s)
    s = Section("Intención")
    s.fig("Intención, urgencia y sarcasmo", fig_cmp_intent(df_all, names, colors))
    rep.sections.append(s)
    s = Section("Engagement")
    fe = fig_cmp_engagement(df_all, names, colors)
    if fe is None:
        s.text("Sin datos", "Ninguna red incluye columnas numéricas de interacción (likes, compartidos, comentarios, reacciones…).")
    else:
        s.fig("Sentimiento vs interacciones", fe)
    rep.sections.append(s)
    s = Section("Vocabulario")
    s.fig("Palabras distintivas de cada red", fig_cmp_vocab(terms, colors))
    rep.sections.append(s)
    s = Section("Estadística")
    if stats["notes"]:
        s.text("Notas", "\n".join(stats["notes"]))
    if len(stats["global"]):
        s.table("Prueba global (¿difiere el score entre redes?)", stats["global"])
    if len(stats["pairwise"]):
        s.table("Comparaciones por pares (Mann-Whitney U, corrección de Holm)", stats["pairwise"])
    if len(stats["chi"]):
        s.table("Asociación red × categoría (chi-cuadrado, V de Cramér)", stats["chi"])
    s.text("Cómo leer estas pruebas",
           "p-valor < 0,05 indica que la diferencia difícilmente se debe al azar, pero con miles de mensajes casi cualquier diferencia "
           "resulta significativa: fíjese en el tamaño del efecto (ε², Cliff δ, V de Cramér). Cliff δ > 0 significa que la Red A "
           "tiende a tener scores mayores que la Red B.")
    rep.sections.append(s)
    rep.sections.extend(ml_comparative_sections(result, cfg, colors))
    for k, tab in (("Transferencia (F1)", (result.ml_cmp or {}).get("transfer")),
                   ("Temas conjuntos", ((result.ml_cmp or {}).get("joint") or {}).get("table")),
                   ("Pronóstico por red", (result.ml_cmp or {}).get("fc_table")),
                   ("Anomalías por red", (result.ml_cmp or {}).get("anom_table"))):
        if tab is not None and len(tab):
            result.tables["ML " + k] = tab.reset_index() if k.startswith("Transf") else tab
    return rep


# ============================================================================
# 12. ORQUESTADOR
# ============================================================================
def run_analysis(specs: List[dict], cfg: dict, log: logging.Logger,
                 progress: Optional[Callable[[float, str], None]] = None,
                 on_network: Optional[Callable[[NetworkData, Report], None]] = None,
                 on_compare: Optional[Callable[[Report], None]] = None,
                 cancel: Optional[threading.Event] = None) -> AnalysisResult:
    t0 = datetime.now()
    result = AnalysisResult(config=copy.deepcopy(cfg))
    log.info("=" * 60)
    log.info(f"🚀 {APP_NAME} v{APP_VERSION} · {len(specs)} red(es)")
    log.info("=" * 60)
    engine = SentimentEngine(cfg, log, use_transformers=bool(cfg.get("use_transformers")))
    if _ml_cfg(cfg).get("enabled", True) and not SKLEARN_OK:
        log.warning("⚠️ scikit-learn no está instalado: se omite el módulo de Machine Learning (pip install scikit-learn).")
    total = len(specs) + 1
    for k, spec in enumerate(specs):
        if cancel is not None and cancel.is_set():
            raise InterruptedError("Cancelado por el usuario")
        use_ml = bool(_ml_cfg(cfg).get("enabled", True))
        sc_an = 0.55 if use_ml else 1.0                       # reparto del avance entre análisis léxico y ML
        sub = (lambda f, t, k=k, nm=spec["name"]: progress((k + f * sc_an) / total, f"[{nm}] {t}")) if progress else None
        try:
            nd = analyze_network(spec, engine, cfg, log, sub, cancel)
        except InterruptedError:
            raise
        except Exception as e:  # una fuente ilegible no pierde las demás
            log.error(f"❌ [{spec['name']}] {e}")
            log.error(traceback.format_exc())
            clave = "Fuentes con error / Failed sources"
            fila = pd.DataFrame([{"fuente": spec["name"],
                                  "archivo": spec["path"],
                                  "error": str(e)}])
            result.tables[clave] = (pd.concat([result.tables[clave], fila],
                                              ignore_index=True)
                                    if clave in result.tables else fila)
            continue
        if use_ml:
            sub_ml = (lambda f, t, k=k, nm=spec["name"]: progress((k + sc_an + f * (1 - sc_an)) / total, f"[{nm}] {t}")) if progress else None
            run_ml_network(nd, cfg, log, sub_ml, cancel)
        log.info(f"🎨 [{nd.name}] Generando informe y gráficos…")
        rep = build_network_report(nd, cfg)
        result.networks[nd.name] = nd
        result.net_reports[nd.name] = rep
        try:
            precache_report(rep, cancel)
        except InterruptedError:
            raise
        except Exception as e:  # renderizar PNG no debe perder el análisis
            log.warning(f"⚠️ [{nd.name}] No se pudieron precargar gráficos: {e}")
        if on_network:
            on_network(nd, rep)
    if len(result.networks) >= 2:
        if progress:
            progress(len(specs) / total, "Generando análisis comparativo…")
        log.info("📊 Generando análisis comparativo entre redes…")
        sub_c = (lambda f, t: progress((len(specs) + f * 0.9) / total, t)) if progress else None
        run_ml_comparative(result, cfg, log, sub_c, cancel)
        result.cmp_report = build_comparative(result, cfg)
        try:
            precache_report(result.cmp_report, cancel)
        except InterruptedError:
            raise
        except Exception as e:
            log.warning(f"⚠️ No se pudieron precargar gráficos comparativos: {e}")
        if on_compare:
            on_compare(result.cmp_report)
    else:
        log.warning("⚠️ Solo hay una red: el análisis comparativo requiere al menos dos.")
    if not result.networks:
        raise ValueError("Ninguna fuente pudo analizarse; revise los errores "
                         "anteriores en el registro. / No source could be "
                         "analysed; check the errors above in the log.")
    result.elapsed = (datetime.now() - t0).total_seconds()
    if progress:
        progress(1.0, "Análisis completado")
    log.info(f"✅ ANÁLISIS COMPLETADO en {result.elapsed:.1f} s")
    return result


# ============================================================================
# 13. EXPORTACIÓN (HTML autocontenido, Excel, PNG)
# ============================================================================
EXPORT_DPI = 110


def fig_png_bytes(fig: Figure, dpi: int = EXPORT_DPI) -> bytes:
    """PNG de una figura, renderizado UNA sola vez y reutilizado por HTML, Word y PNG (caché en la figura)."""
    cache = fig.__dict__.setdefault("_png_cache", {})
    if dpi not in cache:
        orig = getattr(fig, "_orig_size", None)
        if orig:
            fig.set_size_inches(*orig, forward=False)       # la GUI puede haberla redimensionado
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=dpi)
        cache[dpi] = buf.getvalue()
    return cache[dpi]


def fig_to_b64(fig: Figure, dpi: int = EXPORT_DPI) -> str:
    return base64.b64encode(fig_png_bytes(fig, dpi)).decode()


def report_figs(rep: Optional[Report]) -> List[Figure]:
    return [pl for sec in (rep.sections if rep else []) for kind, cap, pl in sec.items if kind == "fig"]


def precache_report(rep: Optional[Report], cancel: Optional[threading.Event] = None) -> None:
    """Renderiza las figuras del informe en segundo plano (antes de entregarlo a la GUI) para que exportar sea instantáneo."""
    for f in report_figs(rep):
        if cancel is not None and cancel.is_set():
            raise InterruptedError("Cancelado por el usuario")
        fig_png_bytes(f)


def _num_fmt(x: float) -> str:
    """v3.2: formato numérico exacto — 2 decimales cuando bastan (p. ej. porcentajes ya
    redondeados a 2), 3 cuando el valor exige más precisión (p. ej. scores 0,335)."""
    if x != 0 and abs(x) < 0.001:
        return f"{x:.2e}"
    s2 = f"{x:.2f}"
    return s2 if abs(float(s2) - x) < 1e-9 else f"{x:.3f}"


def _df_html(df: pd.DataFrame, limit: int = 300) -> str:
    d = df.head(limit).copy()
    for c in d.columns:
        if pd.api.types.is_datetime64_any_dtype(d[c]):
            d[c] = d[c].dt.strftime("%Y-%m-%d %H:%M").fillna("")
    note = f"<p class='note'>Se muestran {limit} de {len(df)} filas; el detalle completo está en el Excel.</p>" if len(df) > limit else ""
    return d.to_html(index=False, escape=True, na_rep="", classes="tbl", border=0, float_format=_num_fmt) + note


_HTML_CSS = """body{font-family:'Segoe UI',Arial,sans-serif;margin:0;background:#f4f6f8;color:#2c3e50}
header{background:#2c3e50;color:#fff;padding:18px 30px}header h1{margin:0;font-size:22px}header p{margin:4px 0 0;opacity:.8;font-size:13px}
nav{background:#fff;padding:10px 30px;border-bottom:1px solid #dde;position:sticky;top:0;z-index:5}nav a{margin-right:16px;color:#2980b9;text-decoration:none;font-weight:600}
main{padding:20px 30px;max-width:1500px;margin:auto}h2{border-bottom:3px solid #2980b9;padding-bottom:6px;margin-top:46px}
h3{margin-top:28px;color:#1f618d}h4{margin:18px 0 6px;color:#566573}img{max-width:100%;background:#fff;border-radius:8px;box-shadow:0 2px 8px rgba(0,0,0,.1)}
pre{background:#fff;padding:14px;border-radius:8px;white-space:pre-wrap;box-shadow:0 2px 8px rgba(0,0,0,.08);font-family:inherit;line-height:1.5}
.tbl{border-collapse:collapse;background:#fff;font-size:12.5px;box-shadow:0 2px 8px rgba(0,0,0,.08)}.tbl th{background:#2c3e50;color:#fff;padding:6px 10px;text-align:left}
.tbl td{padding:5px 10px;border-bottom:1px solid #eef}.tbl tr:hover td{background:#f0f6fb}.note{font-size:12px;color:#888}div.scroll{overflow-x:auto}"""


def export_html(result: AnalysisResult, path: str) -> str:
    esc = htmllib.escape
    body, toc = [], []

    def render(rep: Report, anchor: str):
        toc.append(f"<a href='#{anchor}'>{esc(rep.title)}</a>")
        body.append(f"<h2 id='{anchor}'>{esc(rep.title)}</h2>")
        for sec in rep.sections:
            body.append(f"<h3>{esc(sec.title)}</h3>")
            for kind, cap, pl in sec.items:
                body.append(f"<h4>{esc(cap)}</h4>")
                if kind == "fig":
                    body.append(f"<img alt='{esc(cap)}' src='data:image/png;base64,{fig_to_b64(pl)}'>")
                elif kind == "table":
                    body.append(f"<div class='scroll'>{_df_html(pl)}</div>")
                else:
                    body.append(f"<pre>{esc(str(pl))}</pre>")

    if result.cmp_report:
        render(result.cmp_report, "comparativa")
    for i, (name, rep) in enumerate(result.net_reports.items()):
        render(rep, f"red{i}")
    html = (f"<!DOCTYPE html><html lang='es'><head><meta charset='utf-8'><title>{APP_NAME}</title>"
            f"<style>{_HTML_CSS}</style></head><body><header><h1>📊 {APP_NAME}</h1>"
            f"<p>Generado el {datetime.now():%d/%m/%Y %H:%M} · {len(result.networks)} redes · "
            f"{sum(len(n.df) for n in result.networks.values())} mensajes</p></header>"
            f"<nav>{''.join(toc)}</nav><main>{''.join(body)}</main></body></html>")
    Path(path).write_text(html, encoding="utf-8")
    return path


def export_excel(result: AnalysisResult, path: str) -> str:
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter
    used: set = set()

    def sname(base: str) -> str:
        nm = re.sub(r"[\[\]:*?/\\]", "_", base)[:31]
        cand, i = nm, 2
        while cand.lower() in used:
            suf = f"_{i}"
            cand, i = nm[:31 - len(suf)] + suf, i + 1
        used.add(cand.lower())
        return cand

    def scrub(df: pd.DataFrame) -> pd.DataFrame:
        d = df.copy()
        for c in d.columns:
            if d[c].dtype == object or str(d[c].dtype).startswith("str"):
                d[c] = d[c].map(lambda v: ("'" + CTRL_RE.sub("", v))
                                if isinstance(v, str) and v[:1] in ("=", "+", "-", "@", "\t", "\r")
                                else CTRL_RE.sub("", v) if isinstance(v, str) else v)
        return d

    cols = ["red", "id_msg", "fecha", "autor", "tipo_mensaje", "grupo", "texto_original", "texto_limpio",
            "idioma", "polaridad", "score",
            "score_lexico", "score_transformer", "posible_sarcasmo", "emocion_principal"] + [emo_col(e) for e in EMOTIONS] + \
           ["intencion", "urgencia", "aspectos_detectados", "engagement", "n_hashtags", "n_menciones", "n_urls", "longitud"] + ML_COLS
    with pd.ExcelWriter(path, engine="openpyxl") as w:
        kpi = result.kpi if result.kpi is not None else pd.DataFrame([n.kpi for n in result.networks.values()])
        kpi.to_excel(w, sheet_name=sname("KPI_comparativo"), index=False)
        if result.conclusions:
            pd.DataFrame({"Conclusiones automáticas": result.conclusions}).to_excel(w, sheet_name=sname("Conclusiones"), index=False)
        for key, tab in result.tables.items():
            if key != "KPI comparativo":
                tab.to_excel(w, sheet_name=sname(key), index=False)
        for nd in result.networks.values():
            scrub(nd.df[[c for c in cols if c in nd.df.columns]]).to_excel(w, sheet_name=sname("Datos_" + nd.name), index=False)
        asp = pd.concat([n.aspects for n in result.networks.values()], ignore_index=True)
        scrub(asp).to_excel(w, sheet_name=sname("Aspectos_detalle"), index=False)
        for nd in result.networks.values():                              # conversación / participantes (v4.0)
            for key, tab in (nd.conversation or {}).items():
                if tab is not None and len(tab):
                    scrub(tab).to_excel(w, sheet_name=sname(f"{key.capitalize()}_{nd.name}"), index=False)
        for nd in result.networks.values():                              # tablas del módulo de Machine Learning
            for key, tab in ((nd.ml or {}).get("tables") or {}).items():
                scrub(tab).to_excel(w, sheet_name=sname(f"ML_{key}_{nd.name}"), index=False)
        cfg = result.config
        pd.DataFrame({"Parámetro": ["Umbral positivo", "Umbral negativo", "Transformers", "Corrección de sarcasmo",
                                    "Eliminar duplicados", "Longitud mínima", "Aspectos", "Palabras de urgencia", "ML activado",
                                    "ML · k clústeres (0=auto)", "ML · horizonte pronóstico"],
                      "Valor": [cfg["analysis"]["polarity_thresholds"]["positive"], cfg["analysis"]["polarity_thresholds"]["negative"],
                                cfg.get("use_transformers"), cfg["analysis"].get("adjust_sarcasm"), cfg["analysis"].get("drop_duplicates"),
                                cfg["analysis"].get("min_chars"), aspects_to_text(cfg.get("aspects", {})).replace("\n", " | "),
                                ", ".join(cfg.get("urgency_keywords", [])), _ml_cfg(cfg).get("enabled") and SKLEARN_OK,
                                _ml_cfg(cfg).get("n_clusters"), _ml_cfg(cfg).get("forecast_horizon")]}).to_excel(
            w, sheet_name=sname("Configuración"), index=False)
        for ws in w.book.worksheets:
            for cell in ws[1]:
                cell.font = Font(bold=True, color="FFFFFF")
                cell.fill = PatternFill("solid", fgColor="2C3E50")
                cell.alignment = Alignment(vertical="center", wrap_text=True)
            ws.freeze_panes = "A2"
            if ws.max_row > 1:
                ws.auto_filter.ref = ws.dimensions
            for i, col in enumerate(ws.iter_cols(min_row=1, max_row=min(ws.max_row, 80)), start=1):
                width = max((len(str(c.value)) for c in col if c.value is not None), default=8)
                ws.column_dimensions[get_column_letter(i)].width = max(9, min(60, width + 2))
    return path


def export_pngs(result: AnalysisResult, folder: str) -> int:
    out = Path(folder)
    out.mkdir(parents=True, exist_ok=True)
    n = 0
    reports = ([("comparativa", result.cmp_report)] if result.cmp_report else []) + list(result.net_reports.items())
    for name, rep in reports:
        for sec in rep.sections:
            for kind, cap, fig in sec.items:
                if kind != "fig":
                    continue
                n += 1
                safe = re.sub(r"[^\w\-]+", "_", f"{name}_{sec.title}_{cap}")[:90]
                (out / f"{n:02d}_{safe}.png").write_bytes(fig_png_bytes(fig))
    return n


_XML_BAD = re.compile("[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff]")


def _ensure_docx():
    """Devuelve el módulo python-docx; si falta intenta instalarlo (pip) una vez."""
    global _docx
    if _docx is None:
        if any(k in os.environ for k in ("ANDROID_ARGUMENT", "ANDROID_PRIVATE")) \
                or "android" in sys.platform.lower():
            raise RuntimeError(
                "Informe Word omitido: esta variante (básica) no incluye "
                "python-docx; HTML, Excel y PNG sí se generan. / Word report "
                "skipped: this (basic) variant does not include python-docx; "
                "HTML, Excel and PNG are still generated.")
        import importlib
        import subprocess
        try:
            subprocess.run([sys.executable, "-m", "pip", "install", "--quiet", "python-docx"], check=True, timeout=300,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            _docx = importlib.import_module("docx")
        except Exception as e:                                          # noqa: BLE001
            raise RuntimeError("Para exportar a Word instale python-docx:  pip install python-docx") from e
    return _docx


def _cell_text(v: Any) -> str:
    if v is None or (isinstance(v, float) and math.isnan(v)) or v is pd.NaT:
        return ""
    if isinstance(v, (pd.Timestamp, datetime)):
        return v.strftime("%Y-%m-%d %H:%M")
    if isinstance(v, (float, np.floating)):
        return _num_fmt(float(v))
    return _XML_BAD.sub("", str(v).replace("\n", " "))[:160]


def export_docx(result: AnalysisResult, path: str, max_rows: int = 30, max_cols: int = 12) -> str:
    """Informe completo en Word (.docx, horizontal): conclusiones, KPIs, y por informe cada sección con gráficos y tablas."""
    docx = _ensure_docx()
    from docx.enum.section import WD_ORIENT
    from docx.shared import Inches, Pt
    clean = lambda s: _XML_BAD.sub("", str(s))                                   # noqa: E731
    doc = docx.Document()
    sec0 = doc.sections[0]
    sec0.orientation = WD_ORIENT.LANDSCAPE
    sec0.page_width, sec0.page_height = Inches(11), Inches(8.5)
    for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec0, m, Inches(0.7))
    max_w, max_h = 9.6, 6.0
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(10)

    def add_table(df: pd.DataFrame):
        d = df.reset_index(drop=True)
        extra = []
        if d.shape[1] > max_cols:
            extra.append(f"se muestran las {max_cols} primeras de {d.shape[1]} columnas")
            d = d.iloc[:, :max_cols]
        if len(d) > max_rows:
            extra.append(f"se muestran {max_rows} de {len(df)} filas")
            d = d.head(max_rows)
        t = doc.add_table(rows=1, cols=len(d.columns))
        t.style = "Light Grid Accent 1"
        for j, c in enumerate(d.columns):
            t.rows[0].cells[j].text = clean(c)
        for row in d.itertuples(index=False):
            cells = t.add_row().cells
            for j, v in enumerate(row):
                cells[j].text = _cell_text(v)
        for r in t.rows:
            for c in r.cells:
                for p in c.paragraphs:
                    for run in p.runs:
                        run.font.size = Pt(7)
        for r in t.rows[:1]:
            for c in r.cells:
                for p in c.paragraphs:
                    for run in p.runs:
                        run.bold = True
        if extra:
            p = doc.add_paragraph("(" + "; ".join(extra) + ". Los datos completos están en el archivo Excel.)")
            p.runs[0].italic = True
            p.runs[0].font.size = Pt(8)

    doc.add_heading(clean(APP_NAME), 0)
    doc.add_paragraph(f"Generado el {datetime.now():%d/%m/%Y %H:%M} · {len(result.networks)} red(es) · "
                      f"{sum(len(n.df) for n in result.networks.values())} mensajes · versión {APP_VERSION}")
    if result.conclusions:
        doc.add_heading("Conclusiones automáticas", 1)
        for c in result.conclusions:
            doc.add_paragraph(clean(c), style="List Bullet")
    kpi = getattr(result, "kpi", None)
    if isinstance(kpi, pd.DataFrame) and len(kpi):
        doc.add_heading("Indicadores clave por red", 1)
        add_table(kpi.reset_index() if kpi.index.name or not isinstance(kpi.index, pd.RangeIndex) else kpi)
    reports = ([result.cmp_report] if result.cmp_report else []) + list(result.net_reports.values())
    for rep in reports:
        doc.add_page_break()
        doc.add_heading(clean(rep.title), 1)
        for sec in rep.sections:
            doc.add_heading(clean(sec.title), 2)
            for kind, cap, pl in sec.items:
                doc.add_heading(clean(cap), 3)
                if kind == "fig":
                    w, h = getattr(pl, "_orig_size", None) or tuple(pl.get_size_inches())
                    width = min(max_w, max_h * w / h)
                    doc.add_picture(io.BytesIO(fig_png_bytes(pl)), width=Inches(width))
                elif kind == "table":
                    add_table(pl)
                else:
                    for line in str(pl).split("\n"):
                        if line.strip():
                            doc.add_paragraph(clean(line))
    doc.save(path)
    return path


def open_folder(path: Any) -> None:
    """Abre una carpeta en el explorador del sistema."""
    import subprocess
    p = str(path)
    try:
        if sys.platform.startswith("win"):
            os.startfile(p)                                              # type: ignore[attr-defined]
        elif sys.platform == "darwin":
            subprocess.Popen(["open", p])
        else:
            subprocess.Popen(["xdg-open", p])
    except Exception:                                                    # noqa: BLE001
        pass


def export_all(result: AnalysisResult, out_dir: Any, cfg: Optional[dict] = None, log: Optional[logging.Logger] = None,
               word: bool = True, png: bool = True) -> Dict[str, Any]:
    """Crea la carpeta de resultados con: informe Word, informe HTML, Excel, gráficos PNG y la configuración usada."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    info: Dict[str, Any] = {"folder": out, "files": [], "errors": []}

    def step(label: str, fn: Callable, *a):
        t0 = time.perf_counter()
        try:
            r = fn(*a)
            info["files"].append((label, str(r)))
            if log:
                log.info(f"   ✔ {label} ({time.perf_counter() - t0:.1f} s)")
        except Exception as e:                                          # noqa: BLE001
            info["errors"].append(f"{label}: {e}")
            if log:
                log.warning(f"⚠️ No se pudo generar «{label}»: {e}")

    step("Informe HTML", export_html, result, str(out / "informe_sentimientos.html"))
    step("Excel", export_excel, result, str(out / "resultados_sentimientos.xlsx"))
    if word:
        step("Informe Word", export_docx, result, str(out / "informe_sentimientos.docx"))
    if png:
        step("Gráficos PNG", lambda: (export_pngs(result, str(out / "graficos")), out / "graficos")[1])
    try:
        (out / "configuracion_utilizada.json").write_text(
            json.dumps(cfg if cfg is not None else result.config, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    except Exception:                                                    # noqa: BLE001
        pass
    if log:
        log.info(f"📦 Resultados guardados en: {out.resolve()}")
    return info


# ============================================================================
# 14. INTERFAZ GRÁFICA (Tkinter + gráficos matplotlib incrustados)
# ============================================================================
try:
    import tkinter as tk
    from tkinter import ttk, filedialog, messagebox
    from tkinter.scrolledtext import ScrolledText
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
except Exception:                                                       # pragma: no cover
    tk = None

_TkBase = tk.Tk if tk else object
_FrameBase = ttk.Frame if tk else object
_NbBase = ttk.Notebook if tk else object
_TopBase = tk.Toplevel if tk else object
COMMON_NETWORKS = list(PLATFORM_CATALOG)          # cualquier red; el nombre también es libre (v4.0)


class ScrollFrame(_FrameBase):
    """Contenedor desplazable verticalmente (la rueda del ratón se gestiona en App._on_wheel)."""

    def __init__(self, parent):
        super().__init__(parent)
        self.canvas = tk.Canvas(self, highlightthickness=0, bg="white")
        vsb = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.inner = ttk.Frame(self.canvas, padding=8)
        self._win = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")
        self.inner.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(self._win, width=e.width))


class DataFrameView(_FrameBase):
    """Tabla ordenable (clic en cabecera) y filtrable de un DataFrame."""
    MAX_ROWS = 3000

    def __init__(self, parent, df: pd.DataFrame, height: Optional[int] = None, filterable: bool = True):
        super().__init__(parent)
        self.df = df.reset_index(drop=True)
        self._view = self.df
        self._asc = True
        cols = [str(c) for c in self.df.columns]
        h = height or max(3, min(len(self.df), 12))
        if filterable and len(self.df) > 12:
            top = ttk.Frame(self)
            top.pack(fill="x", pady=(0, 3))
            ttk.Label(top, text="🔎 Filtrar:").pack(side="left")
            self.q = tk.StringVar()
            self.q.trace_add("write", lambda *a: self._filter())
            ttk.Entry(top, textvariable=self.q, width=40).pack(side="left", padx=4)
            self.info = ttk.Label(top, text="")
            self.info.pack(side="left", padx=8)
        else:
            self.q, self.info = None, None
        wrap = ttk.Frame(self)
        wrap.pack(fill="both", expand=True)
        self.tree = ttk.Treeview(wrap, columns=cols, show="headings", height=h)
        vsb = ttk.Scrollbar(wrap, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(wrap, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        wrap.rowconfigure(0, weight=1)
        wrap.columnconfigure(0, weight=1)
        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        sample = self.df.head(60)
        for c in cols:
            self.tree.heading(c, text=c, command=lambda c=c: self._sort(c))
            lens = [len(self._fmt(v)) for v in sample[c]] if len(sample) else [8]
            w = int(min(460, max(70, 8 * max(len(c), float(np.median(lens)) if lens else 8) + 16)))
            self.tree.column(c, width=w, minwidth=50, anchor="w", stretch=False)
        self._fill()

    @staticmethod
    def _fmt(v: Any) -> str:
        if v is None or (isinstance(v, float) and math.isnan(v)) or v is pd.NaT:
            return ""
        if isinstance(v, (pd.Timestamp, datetime)):
            return v.strftime("%Y-%m-%d %H:%M")
        if isinstance(v, (float, np.floating)):
            return _num_fmt(float(v)) if v != int(v) or abs(v) < 1e15 else str(v)
        return str(v).replace("\n", " ")[:220]

    def _fill(self):
        self.tree.delete(*self.tree.get_children())
        for row in self._view.head(self.MAX_ROWS).itertuples(index=False):
            self.tree.insert("", "end", values=[self._fmt(v) for v in row])
        if self.info is not None:
            extra = f" (se muestran {self.MAX_ROWS})" if len(self._view) > self.MAX_ROWS else ""
            self.info.configure(text=f"{len(self._view)} de {len(self.df)} filas{extra}")

    def _sort(self, col: str):
        self._asc = not self._asc
        try:
            self._view = self._view.sort_values(self.df.columns[list(map(str, self.df.columns)).index(col)],
                                                ascending=self._asc, na_position="last")
        except TypeError:
            self._view = self._view.sort_values(self.df.columns[list(map(str, self.df.columns)).index(col)],
                                                key=lambda s: s.astype(str), ascending=self._asc)
        self._fill()

    def _filter(self):
        q = (self.q.get() if self.q else "").strip().lower()
        if not q:
            self._view = self.df
        else:
            mask = self.df.astype(str).apply(lambda s: s.str.lower().str.contains(q, regex=False)).any(axis=1)
            self._view = self.df[mask]
        self._fill()


class ReportView(_NbBase):
    """Un Report -> un Notebook con una pestaña por sección. Cada pestaña se construye al abrirla (carga mucho más rápida)."""

    def __init__(self, parent, report: Report):
        super().__init__(parent)
        self._pending: Dict[str, Section] = {}
        for sec in report.sections:
            f = ttk.Frame(self)
            self.add(f, text=sec.title)
            self._pending[str(f)] = sec
        self.bind("<<NotebookTabChanged>>", self._on_tab)
        self.after(30, self._on_tab)

    def _on_tab(self, event=None):
        try:
            cur = self.select()
        except tk.TclError:
            return
        sec = self._pending.pop(cur, None)
        if sec is not None:
            self._build_tab(self.nametowidget(cur), sec)

    def _build_tab(self, parent, sec: Section):
        only = sec.items[0] if len(sec.items) == 1 else None
        if only and only[0] == "table" and len(only[2]) > 30:                  # tabla grande: ocupa toda la pestaña
            f = ttk.Frame(parent, padding=8)
            f.pack(fill="both", expand=True)
            ttk.Label(f, text=only[1], font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(0, 4))
            DataFrameView(f, only[2], height=26).pack(fill="both", expand=True)
            return
        sf = ScrollFrame(parent)
        sf.pack(fill="both", expand=True)
        for kind, cap, pl in sec.items:
            ttk.Label(sf.inner, text=cap, font=("Segoe UI", 10, "bold"), foreground="#1f618d").pack(anchor="w", pady=(10, 3))
            if kind == "fig":
                box = ttk.Frame(sf.inner)
                box.pack(fill="x")
                canvas = FigureCanvasTkAgg(pl, master=box)
                tb = NavigationToolbar2Tk(canvas, box, pack_toolbar=False)
                tb.update()
                tb.pack(side="top", fill="x")
                w, h = pl.get_size_inches()
                canvas.get_tk_widget().configure(height=int(h * pl.dpi))
                canvas.get_tk_widget().pack(side="top", fill="x")
                canvas.draw_idle()
            elif kind == "table":
                DataFrameView(sf.inner, pl).pack(fill="x")
            else:
                txt = str(pl)
                t = tk.Text(sf.inner, wrap="word", height=min(24, txt.count("\n") + 2 + len(txt) // 150), relief="flat",
                            bg="#f8f9fa", padx=10, pady=8, font=("Segoe UI", 10))
                t.insert("1.0", txt)
                t.configure(state="disabled")
                t.pack(fill="x")


class NetworkDialog(_TopBase):
    """Diálogo universal: cualquier red social o chat de WhatsApp, en cualquier formato soportado.

    Bilingüe en las superficies nuevas y responsive: ventana redimensionable con
    desplazamiento, vista previa de lo detectado antes de aceptar y controles
    de privacidad (anonimización) visibles sin buscarlos.
    """

    FORMATOS = [("Automático / Automatic", "auto"), ("Chat de WhatsApp (.txt/.zip)", "whatsapp"),
                ("Tabla / Table (Excel, CSV, JSON…)", "tabla"), ("Texto libre / Plain text", "texto")]
    ORDENES = [("Automático / Automatic", "auto"), ("Día/Mes/Año", "dmy"), ("Mes/Día/Año", "mdy")]

    def __init__(self, parent, existing: List[str], initial: Optional[dict] = None, path: Optional[str] = None):
        super().__init__(parent)
        self.title("Red social, chat y archivo / Social network, chat & file")
        self.transient(parent)
        self.resizable(True, True)
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        self.geometry(f"{min(760, sw - 40)}x{min(640, sh - 80)}")
        self.minsize(min(520, sw - 40), min(460, sh - 80))
        self.result: Optional[dict] = None
        self.existing = [e for e in existing if not initial or e != initial["name"]]
        self.v_name, self.v_path = tk.StringVar(), tk.StringVar()
        self.v_sheet = tk.StringVar()
        self.v_text = tk.StringVar(value="(automática)")
        self.v_date = tk.StringVar(value="(automática)")
        self.v_author = tk.StringVar(value="(automática)")
        self.v_formato = tk.StringVar(value=self.FORMATOS[0][0])
        self.v_orden = tk.StringVar(value=self.ORDENES[0][0])
        self.v_anon = tk.BooleanVar(value=False)
        sf = ScrollFrame(self)
        sf.pack(fill="both", expand=True)
        f = sf.inner
        f.columnconfigure(1, weight=1)
        rows = [("Red / plataforma / Network:", ttk.Combobox(
                    f, textvariable=self.v_name, values=list(PLATFORM_CATALOG), width=42)),
                ("Archivo / File:", ttk.Entry(f, textvariable=self.v_path, width=44)),
                ("Formato / Format:", ttk.Combobox(
                    f, textvariable=self.v_formato, values=[x[0] for x in self.FORMATOS],
                    state="readonly", width=42)),
                ("Hoja (Excel) / Sheet:", None), ("Columna de texto / Text column:", None),
                ("Columna de fecha / Date column:", None), ("Columna de autor / Author column:", None),
                ("Orden de fecha WhatsApp / Date order:", ttk.Combobox(
                    f, textvariable=self.v_orden, values=[x[0] for x in self.ORDENES],
                    state="readonly", width=42))]
        self.cb_sheet = ttk.Combobox(f, textvariable=self.v_sheet, state="readonly", width=42)
        self.cb_text = ttk.Combobox(f, textvariable=self.v_text, state="readonly", width=42)
        self.cb_date = ttk.Combobox(f, textvariable=self.v_date, state="readonly", width=42)
        self.cb_author = ttk.Combobox(f, textvariable=self.v_author, state="readonly", width=42)
        rows[3] = (rows[3][0], self.cb_sheet)
        rows[4] = (rows[4][0], self.cb_text)
        rows[5] = (rows[5][0], self.cb_date)
        rows[6] = (rows[6][0], self.cb_author)
        for r, (lbl, widget) in enumerate(rows):
            ttk.Label(f, text=lbl).grid(row=r, column=0, sticky="w", pady=4, padx=(0, 8))
            widget.grid(row=r, column=1, sticky="we", pady=4)
        ttk.Button(f, text="Examinar… / Browse…", command=self._browse).grid(row=1, column=2, padx=(8, 0))
        self.cb_sheet.bind("<<ComboboxSelected>>", lambda e: self._inspect(keep_sheet=True))
        ttk.Checkbutton(f, text="Anonimizar participantes (P01, P02…) / Anonymise participants",
                        variable=self.v_anon).grid(row=len(rows), column=0, columnspan=3, sticky="w", pady=(8, 2))
        self.hint = ttk.Label(f, text=("Cualquier red: exporte o descargue sus datos (Excel, CSV, JSON, TXT…) "
                                       "y selecciónelos aquí. WhatsApp: exporte el chat individual o grupal "
                                       "(.txt o .zip, con o sin multimedia) desde la propia aplicación."),
                              foreground="#1a5276", wraplength=640, justify="left")
        self.hint.grid(row=len(rows) + 1, column=0, columnspan=3, sticky="w", pady=(8, 2))
        self.preview = ttk.Label(f, text="", foreground="#145a32", wraplength=640, justify="left")
        self.preview.grid(row=len(rows) + 2, column=0, columnspan=3, sticky="w", pady=(2, 2))
        bt = ttk.Frame(f)
        bt.grid(row=len(rows) + 3, column=0, columnspan=3, sticky="e", pady=(12, 0))
        ttk.Button(bt, text="Aceptar / Accept", command=self._ok).pack(side="right")
        ttk.Button(bt, text="Cancelar / Cancel", command=self.destroy).pack(side="right", padx=6)
        if initial:
            self.v_name.set(initial["name"])
            self.v_path.set(initial["path"])
            self.v_anon.set(bool(initial.get("anonimizar")))
            self._set_combo(self.v_formato, self.FORMATOS, initial.get("formato") or "auto")
            self._set_combo(self.v_orden, self.ORDENES, initial.get("orden_fecha") or "auto")
            self._inspect(keep_sheet=True)
            if initial.get("sheet"):
                self.v_sheet.set(str(initial["sheet"]))
            self.v_text.set(initial.get("text_col") or "(automática)")
            self.v_date.set(initial.get("date_col") or "(automática)")
            self.v_author.set(initial.get("author_col") or "(automática)")
        elif path:
            self.v_path.set(path)
            self._inspect()
        self.grab_set()
        self.wait_visibility()
        self.focus_set()

    @staticmethod
    def _set_combo(var, options, value):
        for label, code in options:
            if code == value:
                var.set(label)
                return

    @staticmethod
    def _combo_code(var, options):
        for label, code in options:
            if var.get() == label:
                return code
        return options[0][1]

    def _browse(self):
        p = filedialog.askopenfilename(parent=self, title="Seleccione el archivo de la red o el chat / Select file",
                                       filetypes=FILE_TYPES_GUI)
        if p:
            self.v_path.set(p)
            self._inspect()

    def _inspect(self, keep_sheet: bool = False):
        path = self.v_path.get().strip()
        if not path or not Path(path).exists():
            return
        spec = {"name": self.v_name.get().strip(), "path": path,
                "formato": self._combo_code(self.v_formato, self.FORMATOS),
                "orden_fecha": self._combo_code(self.v_orden, self.ORDENES),
                "anonimizar": bool(self.v_anon.get()),
                "sheet": self.v_sheet.get() or None}
        try:
            info = peek_source(path, spec)
        except Exception as e:                                          # noqa: BLE001
            self.preview.configure(text=f"⚠️ No se pudo inspeccionar / Could not inspect: {e}",
                                   foreground="#922b21")
            return
        self.preview.configure(text="🔎 " + info["summary"], foreground="#145a32")
        if info["sheets"]:
            self.cb_sheet.configure(values=info["sheets"])
            if not keep_sheet or self.v_sheet.get() not in info["sheets"]:
                self.v_sheet.set(info["sheets"][0])
        else:
            self.cb_sheet.configure(values=[])
            self.v_sheet.set("")
        cols = info["columns"]
        self.cb_text.configure(values=["(automática)"] + cols)
        self.cb_date.configure(values=["(automática)", "(sin fecha)"] + cols)
        self.cb_author.configure(values=["(automática)", "(sin autor)"] + cols)
        if self.v_text.get() not in ["(automática)"] + cols:
            self.v_text.set("(automática)")
        if self.v_date.get() not in ["(automática)", "(sin fecha)"] + cols:
            self.v_date.set("(automática)")
        if self.v_author.get() not in ["(automática)", "(sin autor)"] + cols:
            self.v_author.set("(automática)")
        plat = info.get("platform")
        if plat and (not self.v_name.get().strip() or self.v_name.get().strip() in PLATFORM_CATALOG):
            base = plat
            name, i = base, 2
            while name in self.existing:
                name, i = f"{base} {i}", i + 1
            self.v_name.set(name)
        elif not self.v_name.get().strip():
            self.v_name.set(Path(path).stem.replace("_", " ").replace("-", " ").strip().title()[:60])

    def _ok(self):
        name, path = self.v_name.get().strip(), self.v_path.get().strip()
        if not name or not path:
            messagebox.showwarning("Datos incompletos / Incomplete",
                                   "Indique la red o chat y el archivo. / Enter the network/chat and file.",
                                   parent=self)
            return
        if not Path(path).exists():
            messagebox.showwarning("Archivo no encontrado / File not found", path, parent=self)
            return
        if name in self.existing:
            messagebox.showwarning("Nombre repetido / Duplicate name",
                                   f"Ya existe una fuente llamada «{name}».", parent=self)
            return
        t, d, a = self.v_text.get(), self.v_date.get(), self.v_author.get()
        self.result = {"name": name, "path": path, "sheet": self.v_sheet.get() or 0,
                       "formato": self._combo_code(self.v_formato, self.FORMATOS),
                       "orden_fecha": self._combo_code(self.v_orden, self.ORDENES),
                       "anonimizar": bool(self.v_anon.get()),
                       "text_col": None if t == "(automática)" else t,
                       "date_col": None if d == "(automática)" else ("__none__" if d == "(sin fecha)" else d),
                       "author_col": None if a == "(automática)" else ("__none__" if a == "(sin autor)" else a)}
        self.destroy()



class ConfigDialog(_TopBase):
    def __init__(self, parent, cfg: dict):
        super().__init__(parent)
        self.title("Aspectos y palabras de urgencia")
        self.transient(parent)
        self.cfg, self.saved = cfg, False
        f = ttk.Frame(self, padding=12)
        f.pack(fill="both", expand=True)
        ttk.Label(f, text="Aspectos (uno por línea):  Nombre: palabra1, palabra2, prefijo*   (el * = cualquier terminación)").pack(anchor="w")
        self.t_asp = ScrolledText(f, width=95, height=16, wrap="word")
        self.t_asp.pack(fill="both", expand=True, pady=(2, 8))
        self.t_asp.insert("1.0", aspects_to_text(cfg.get("aspects", {})))
        ttk.Label(f, text="Palabras o frases de urgencia (separadas por comas):").pack(anchor="w")
        self.t_urg = ScrolledText(f, width=95, height=4, wrap="word")
        self.t_urg.pack(fill="x", pady=(2, 8))
        self.t_urg.insert("1.0", ", ".join(cfg.get("urgency_keywords", [])))
        bt = ttk.Frame(f)
        bt.pack(fill="x")
        ttk.Button(bt, text="Restaurar valores por defecto", command=self._reset).pack(side="left")
        ttk.Button(bt, text="Guardar", command=self._save).pack(side="right")
        ttk.Button(bt, text="Cancelar", command=self.destroy).pack(side="right", padx=6)
        self.grab_set()

    def _reset(self):
        self.t_asp.delete("1.0", "end")
        self.t_asp.insert("1.0", aspects_to_text(DEFAULT_CONFIG["aspects"]))
        self.t_urg.delete("1.0", "end")
        self.t_urg.insert("1.0", ", ".join(DEFAULT_CONFIG["urgency_keywords"]))

    def _save(self):
        asp = parse_aspects_text(self.t_asp.get("1.0", "end"))
        if not asp:
            messagebox.showwarning("Sin aspectos", "Defina al menos un aspecto con el formato  Nombre: palabra1, palabra2", parent=self)
            return
        self.cfg["aspects"] = asp
        self.cfg["urgency_keywords"] = [w.strip() for w in self.t_urg.get("1.0", "end").replace("\n", ",").split(",") if w.strip()]
        self.saved = True
        self.destroy()


class App(_TkBase):
    def __init__(self):
        super().__init__()
        self.title(f"{APP_NAME} · v{APP_VERSION}")
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        self.geometry(f"{min(1540, sw - 30)}x{min(920, sh - 90)}+10+10")      # nunca más grande que la pantalla
        self.minsize(min(720, sw - 30), min(520, sh - 90))   # responsive: cabe en pantallas pequeñas (v4.0)
        try:
            ttk.Style(self).theme_use("clam")
        except tk.TclError:
            pass
        st = ttk.Style(self)
        st.configure("Accent.TButton", font=("Segoe UI", 10, "bold"), padding=6)
        self.cfg = copy.deepcopy(DEFAULT_CONFIG)
        self.specs: List[dict] = []
        self.result: Optional[AnalysisResult] = None
        self.q: "queue.Queue" = queue.Queue()
        self.cancel = threading.Event()
        self.worker: Optional[threading.Thread] = None
        self.result_tabs: List[Any] = []
        self._build()
        self.bind("<Configure>", self._on_resize)
        self.bind_all("<MouseWheel>", self._on_wheel)
        self.bind_all("<Button-4>", self._on_wheel)
        self.bind_all("<Button-5>", self._on_wheel)
        self.protocol("WM_DELETE_WINDOW", self._close)
        self.after(100, self._poll)
        self._log_msg("Bienvenido. 1) Añada una fuente por archivo: cualquier red social (Excel, CSV, JSON, TXT…) "
                      "o un chat de WhatsApp individual/grupal (.txt o .zip)  2) Ajuste las opciones  "
                      "3) Pulse «Ejecutar análisis».\n"
                      "Los informes de cada red aparecerán en pestañas a medida que se generan, seguidos de la comparativa.\n"
                      "Al terminar se guardará una carpeta con Word, HTML, Excel y gráficos (opciones en «4 · Carpeta de salida»).\n"
                      + ("" if sps else "ℹ️ scipy no está instalado: se omitirán las pruebas estadísticas.\n")
                      + ("" if WordCloud else "ℹ️ wordcloud no está instalado: se usarán barras de frecuencia en lugar de nubes.\n")
                      + ("" if SentimentIntensityAnalyzer else "ℹ️ vaderSentiment no está instalado: los textos en inglés usarán el léxico básico.\n")
                      + ("" if _docx else "ℹ️ python-docx no está instalado: se intentará instalar automáticamente al exportar a Word.\n")
                      + ("" if SKLEARN_OK else "ℹ️ scikit-learn no está instalado: el módulo de Machine Learning estará desactivado (pip install scikit-learn).\n"))

    # ---------------------------------------------------------------- construcción
    def _build(self):
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)
        lsf = ScrollFrame(self)                                  # panel de opciones desplazable (cabe en cualquier pantalla)
        self._lsf = lsf
        lsf.canvas.configure(width=470, bg=ttk.Style(self).lookup("TFrame", "background") or "#ececec")
        lsf.grid(row=0, column=0, sticky="ns")
        left = lsf.inner
        right = ttk.Frame(self, padding=(0, 10, 10, 10))
        right.grid(row=0, column=1, sticky="nsew")
        right.rowconfigure(1, weight=1)
        right.columnconfigure(0, weight=1)

        bar = ttk.Frame(right)                                   # barra de exportación (siempre a la vista)
        bar.grid(row=0, column=0, sticky="ew", pady=(0, 6))
        ttk.Label(bar, text="Exportar:", font=("Segoe UI", 10, "bold")).pack(side="left", padx=(0, 6))
        self.b_exp = []
        for text, cmd in [("💾 Guardar todo", self._exp_all), ("📝 Word", self._exp_docx), ("📊 Excel", self._exp_xlsx),
                          ("📄 HTML", self._exp_html), ("🖼 PNG", self._exp_png)]:
            b = ttk.Button(bar, text=text, command=cmd, state="disabled")
            b.pack(side="left", padx=(0, 4))
            self.b_exp.append(b)
        self.b_open = ttk.Button(bar, text="📂 Abrir carpeta", command=self._open_out, state="disabled")
        self.b_open.pack(side="left", padx=(8, 4))
        self.lbl_saved = ttk.Label(bar, text="", foreground="#1e8449")
        self.lbl_saved.pack(side="left", padx=8)
        self.last_folder: Optional[Path] = None
        self.out_opts: Dict[str, Any] = {}

        g1 = ttk.LabelFrame(left, text=" 1 · Redes, chats y archivos / Networks, chats & files ", padding=8)
        g1.pack(fill="x")
        self.tv = ttk.Treeview(g1, columns=("red", "archivo", "hoja"), show="headings", height=8, selectmode="browse")
        for c, t, w in [("red", "Red/chat", 110), ("archivo", "Archivo", 150), ("hoja", "Formato", 70)]:
            self.tv.heading(c, text=t)
            self.tv.column(c, width=w, stretch=(c == "archivo"))
        self.tv.pack(fill="x")
        self.tv.bind("<Double-1>", lambda e: self._edit())
        bf = ttk.Frame(g1)
        bf.pack(fill="x", pady=(6, 0))
        for text, cmd in [("➕ Añadir red/chat…", self._add), ("📂 Varios archivos…", self._add_many), ("✏️ Editar", self._edit),
                          ("🗑 Quitar", self._remove)]:
            ttk.Button(bf, text=text, command=cmd).pack(side="left", padx=(0, 4))

        g2 = ttk.LabelFrame(left, text=" 2 · Opciones de análisis ", padding=8)
        g2.pack(fill="x", pady=8)
        an = self.cfg["analysis"]
        self.v_tr = tk.BooleanVar(value=False)
        self.v_sarc = tk.BooleanVar(value=an["adjust_sarcasm"])
        self.v_dup = tk.BooleanVar(value=an["drop_duplicates"])
        self.v_pos = tk.DoubleVar(value=an["polarity_thresholds"]["positive"])
        self.v_neg = tk.DoubleVar(value=an["polarity_thresholds"]["negative"])
        self.v_minc = tk.IntVar(value=an["min_chars"])
        self.v_mina = tk.IntVar(value=an["min_aspect_mentions"])
        ml = self.cfg["ml"]
        self.v_ml = tk.BooleanVar(value=bool(ml["enabled"]) and SKLEARN_OK)
        self.v_k = tk.IntVar(value=int(ml["n_clusters"]))
        self.v_h = tk.IntVar(value=int(ml["forecast_horizon"]))
        ttk.Checkbutton(g2, text="🤖 Machine Learning (clasificación, clústeres, pronóstico…)",
                        variable=self.v_ml, state="normal" if SKLEARN_OK else "disabled").pack(anchor="w")
        fm = ttk.Frame(g2)
        fm.pack(anchor="w", pady=(0, 4))
        ttk.Label(fm, text="     Velocidad del ML:").pack(side="left")
        self.v_mode = tk.StringVar(value="Completo (+Random Forest)" if str(ml["mode"]).startswith("comp") else "Rápido")
        ttk.Combobox(fm, textvariable=self.v_mode, values=["Rápido", "Completo (+Random Forest)"], state="readonly",
                     width=24).pack(side="left", padx=4)
        ttk.Checkbutton(g2, text="Usar modelos Transformers (más precisos; requiere\ntransformers+torch y descarga la primera vez)",
                        variable=self.v_tr).pack(anchor="w")
        ttk.Checkbutton(g2, text="Corregir polaridad si se detecta sarcasmo (experimental)", variable=self.v_sarc).pack(anchor="w", pady=2)
        ttk.Checkbutton(g2, text="Eliminar mensajes duplicados dentro de cada red", variable=self.v_dup).pack(anchor="w")
        grid = ttk.Frame(g2)
        grid.pack(fill="x", pady=(6, 0))
        for r, (lbl, var, lo, hi, inc) in enumerate([("Umbral positivo (≥)", self.v_pos, 0.0, 0.9, 0.01),
                                                      ("Umbral negativo (≤)", self.v_neg, -0.9, 0.0, 0.01),
                                                      ("Longitud mínima (car.)", self.v_minc, 1, 50, 1),
                                                      ("Mín. menciones por aspecto", self.v_mina, 1, 100, 1),
                                                      ("ML · nº de clústeres (0 = auto)", self.v_k, 0, 20, 1),
                                                      ("ML · horizonte de pronóstico", self.v_h, 1, 24, 1)]):
            ttk.Label(grid, text=lbl).grid(row=r, column=0, sticky="w", pady=1)
            ttk.Spinbox(grid, textvariable=var, from_=lo, to=hi, increment=inc, width=7).grid(row=r, column=1, padx=6)
        bf2 = ttk.Frame(g2)
        bf2.pack(fill="x", pady=(8, 0))
        ttk.Button(bf2, text="⚙ Aspectos y urgencia…", command=self._edit_cfg).pack(side="left")
        ttk.Button(bf2, text="📄 Cargar config.yaml…", command=self._load_yaml).pack(side="left", padx=4)

        g3 = ttk.LabelFrame(left, text=" 3 · Ejecución ", padding=8)
        g3.pack(fill="x")
        row = ttk.Frame(g3)
        row.pack(fill="x")
        self.b_run = ttk.Button(row, text="▶  Ejecutar análisis", style="Accent.TButton", command=self._run)
        self.b_run.pack(side="left", fill="x", expand=True)
        self.b_cancel = ttk.Button(row, text="⏹", width=4, command=lambda: self.cancel.set(), state="disabled")
        self.b_cancel.pack(side="left", padx=(4, 0))
        self.pb = ttk.Progressbar(g3, maximum=100)
        self.pb.pack(fill="x", pady=(8, 2))
        self.lbl_status = ttk.Label(g3, text="Listo.", wraplength=360)
        self.lbl_status.pack(anchor="w")

        g4 = ttk.LabelFrame(left, text=" 4 · Carpeta de salida ", padding=8)
        g4.pack(fill="x", pady=8)
        out = self.cfg["output"]
        self.v_autosave = tk.BooleanVar(value=bool(out["auto_save"]))
        self.v_word = tk.BooleanVar(value=bool(out["word"]))
        self.v_png = tk.BooleanVar(value=bool(out["png"]))
        self.v_out = tk.StringVar(value=str(out["folder"]))
        ttk.Checkbutton(g4, text="Guardar automáticamente al terminar (crea una carpeta nueva)", variable=self.v_autosave).pack(anchor="w")
        ttk.Checkbutton(g4, text="Incluir informe Word (.docx)", variable=self.v_word).pack(anchor="w")
        ttk.Checkbutton(g4, text="Incluir gráficos PNG", variable=self.v_png).pack(anchor="w")
        fr = ttk.Frame(g4)
        fr.pack(fill="x", pady=(4, 0))
        ttk.Label(fr, text="Guardar en:").pack(side="left")
        ttk.Entry(fr, textvariable=self.v_out, width=26).pack(side="left", padx=4, fill="x", expand=True)
        ttk.Button(fr, text="Examinar…", command=self._browse_out).pack(side="left")
        ttk.Label(g4, text="Vacío = carpeta del primer archivo. Siempre incluye HTML y Excel.",
                  foreground="#7f8c8d", wraplength=400).pack(anchor="w")

        self.nb = ttk.Notebook(right)
        self.nb.grid(row=1, column=0, sticky="nsew")
        logf = ttk.Frame(self.nb)
        self.log_box = ScrolledText(logf, wrap="word", state="disabled", font=("Consolas", 9), bg="#fbfcfc")
        self.log_box.pack(fill="both", expand=True)
        self.log_box.tag_configure("warn", foreground="#b9770e")
        self.log_box.tag_configure("err", foreground="#c0392b")
        self.nb.add(logf, text="📝 Registro")

    # ---------------------------------------------------------------- utilidades
    def _on_resize(self, event=None):
        # Panel de opciones proporcional: nunca se come la zona de resultados en pantallas pequeñas.
        if event is not None and event.widget is not self:
            return
        try:
            w = self.winfo_width()
            if w > 200:
                self._lsf.canvas.configure(width=int(min(470, max(300, w * 0.42))))
        except Exception:                                               # noqa: BLE001
            pass

    def _log_msg(self, msg: str):
        tag = "err" if ("ERROR" in msg or "❌" in msg) else "warn" if ("WARNING" in msg or "⚠️" in msg) else ""
        self.log_box.configure(state="normal")
        self.log_box.insert("end", msg.rstrip() + "\n", tag)
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    def _on_wheel(self, e):
        w = self.winfo_containing(e.x_root, e.y_root)
        while w is not None:
            if isinstance(w, ttk.Treeview):
                return
            if isinstance(w, ScrollFrame):
                d = -1 if (e.num == 4 or getattr(e, "delta", 0) > 0) else 1
                w.canvas.yview_scroll(d * 3, "units")
                return
            w = getattr(w, "master", None)

    def _refresh_specs(self):
        self.tv.delete(*self.tv.get_children())
        for s in self.specs:
            fmt = s.get("formato") or "auto"
            self.tv.insert("", "end", values=(s["name"], Path(s["path"]).name,
                                              fmt if fmt != "auto" else Path(s["path"]).suffix.lstrip(".").upper()))

    def _add(self):
        dlg = NetworkDialog(self, [s["name"] for s in self.specs])
        self.wait_window(dlg)
        if dlg.result:
            self.specs.append(dlg.result)
            self._refresh_specs()

    def _add_many(self):
        paths = filedialog.askopenfilenames(
            parent=self, title="Seleccione archivos de redes o chats (uno por fuente) / Select files",
            filetypes=FILE_TYPES_GUI)
        for p in paths:
            dlg = NetworkDialog(self, [s["name"] for s in self.specs], path=p)
            self.wait_window(dlg)
            if dlg.result:
                self.specs.append(dlg.result)
                self._refresh_specs()

    def _selected(self) -> Optional[int]:
        sel = self.tv.selection()
        return self.tv.index(sel[0]) if sel else None

    def _edit(self):
        i = self._selected()
        if i is None:
            return
        dlg = NetworkDialog(self, [s["name"] for s in self.specs], initial=self.specs[i])
        self.wait_window(dlg)
        if dlg.result:
            self.specs[i] = dlg.result
            self._refresh_specs()

    def _remove(self):
        i = self._selected()
        if i is not None:
            del self.specs[i]
            self._refresh_specs()

    def _edit_cfg(self):
        dlg = ConfigDialog(self, self.cfg)
        self.wait_window(dlg)

    def _load_yaml(self):
        p = filedialog.askopenfilename(parent=self, filetypes=[("YAML", "*.yaml *.yml")])
        if not p:
            return
        try:
            self.cfg = load_config(p)
        except Exception as e:                                          # noqa: BLE001
            messagebox.showerror("Error", str(e), parent=self)
            return
        an = self.cfg["analysis"]
        self.v_pos.set(an["polarity_thresholds"]["positive"])
        self.v_neg.set(an["polarity_thresholds"]["negative"])
        self.v_minc.set(an["min_chars"])
        self.v_mina.set(an["min_aspect_mentions"])
        self.v_sarc.set(an["adjust_sarcasm"])
        self.v_dup.set(an["drop_duplicates"])
        self.v_tr.set(bool(self.cfg.get("use_transformers")))
        ml = self.cfg["ml"]
        self.v_ml.set(bool(ml["enabled"]) and SKLEARN_OK)
        self.v_k.set(int(ml["n_clusters"]))
        self.v_h.set(int(ml["forecast_horizon"]))
        self.v_mode.set("Completo (+Random Forest)" if str(ml["mode"]).startswith("comp") else "Rápido")
        out = self.cfg["output"]
        self.v_autosave.set(bool(out["auto_save"]))
        self.v_word.set(bool(out["word"]))
        self.v_png.set(bool(out["png"]))
        self.v_out.set(str(out["folder"]))
        self._log_msg(f"Configuración cargada desde {p}")

    # ---------------------------------------------------------------- ejecución
    def _build_cfg(self) -> Optional[dict]:
        cfg = copy.deepcopy(self.cfg)
        try:
            pos, neg = float(self.v_pos.get()), float(self.v_neg.get())
            minc, mina = int(self.v_minc.get()), int(self.v_mina.get())
            kcl, hor = int(self.v_k.get()), int(self.v_h.get())
        except (tk.TclError, ValueError):
            messagebox.showerror("Opciones no válidas", "Revise los valores numéricos de las opciones.", parent=self)
            return None
        if neg >= pos:
            messagebox.showerror("Umbrales no válidos", "El umbral negativo debe ser menor que el positivo.", parent=self)
            return None
        an = cfg["analysis"]
        an.update({"adjust_sarcasm": bool(self.v_sarc.get()), "drop_duplicates": bool(self.v_dup.get()),
                   "min_chars": minc, "min_aspect_mentions": mina})
        an["polarity_thresholds"] = {"positive": pos, "negative": neg}
        cfg["use_transformers"] = bool(self.v_tr.get())
        cfg["ml"].update({"enabled": bool(self.v_ml.get()) and SKLEARN_OK, "n_clusters": max(0, kcl),
                          "forecast_horizon": max(1, hor),
                          "mode": "completo" if str(self.v_mode.get()).startswith("Comp") else "rapido"})
        cfg["output"].update({"auto_save": bool(self.v_autosave.get()), "word": bool(self.v_word.get()),
                              "png": bool(self.v_png.get()), "folder": self.v_out.get().strip()})
        return cfg

    def _clear_results(self):
        for t in self.result_tabs:
            self.nb.forget(t)
            t.destroy()
        self.result_tabs = []
        self.result = None
        for b in self.b_exp:
            b.configure(state="disabled")
        self.b_open.configure(state="disabled")
        self.lbl_saved.configure(text="")

    def _default_dir(self) -> Path:
        d = self.v_out.get().strip()
        if d:
            return Path(d).expanduser()
        return Path(self.specs[0]["path"]).parent if self.specs else Path.home()

    def _browse_out(self):
        d = filedialog.askdirectory(parent=self, title="Carpeta donde guardar los resultados")
        if d:
            self.v_out.set(d)

    def _open_out(self):
        open_folder(self.last_folder or self._default_dir())

    def _run(self):
        if self.worker and self.worker.is_alive():
            return
        if not self.specs:
            messagebox.showinfo("Faltan archivos / No files",
                                "Añada al menos una red social o chat con su archivo. / Add at least one source.",
                                parent=self)
            return
        if len(self.specs) == 1 and not messagebox.askyesno(
                "Una sola red", "Con una única red no habrá análisis comparativo. ¿Continuar?", parent=self):
            return
        cfg = self._build_cfg()
        if cfg is None:
            return
        specs = []
        for s in self.specs:
            s = dict(s)
            if s.get("date_col") == "__none__":
                s["date_col"] = None
                s["no_date"] = True
            if s.get("formato") == "tabla":
                s["formato"] = "auto"
            specs.append(s)
        self.out_opts = {"auto": bool(cfg["output"]["auto_save"]), "word": bool(cfg["output"]["word"]),
                         "png": bool(cfg["output"]["png"]),
                         "folder": self._default_dir() / f"Resultados_Sentimientos_{datetime.now():%Y%m%d_%H%M%S}"}
        self._clear_results()
        self.cancel.clear()
        self.b_run.configure(state="disabled")
        self.b_cancel.configure(state="normal")
        self.pb["value"] = 0
        self.nb.select(0)
        self.worker = threading.Thread(target=self._worker, args=(specs, cfg), daemon=True)
        self.worker.start()

    def _worker(self, specs, cfg):
        q = self.q
        log = setup_logging(lambda m: q.put(("log", m)))
        try:
            res = run_analysis(specs, cfg, log, progress=lambda f, t: q.put(("progress", f, t)),
                               on_network=lambda nd, rep: q.put(("network", nd.name, rep)),
                               on_compare=lambda rep: q.put(("compare", rep)), cancel=self.cancel)
            q.put(("done", res))
            o = self.out_opts
            if o.get("auto"):                                   # guarda automáticamente en una carpeta nueva
                log.info("💾 Guardando resultados automáticamente…")
                q.put(("saved", export_all(res, o["folder"], cfg, log, word=o["word"], png=o["png"])))
        except InterruptedError:
            q.put(("cancelled",))
        except Exception:                                               # noqa: BLE001
            log.error("❌ ERROR: " + traceback.format_exc())
            q.put(("error", traceback.format_exc().splitlines()[-1]))

    def _add_tab(self, title: str, rep: Report, select: bool = True):
        frame = ttk.Frame(self.nb)
        ReportView(frame, rep).pack(fill="both", expand=True)
        self.nb.add(frame, text=title)
        self.result_tabs.append(frame)
        if select:
            self.nb.select(frame)

    def _poll(self):
        try:
            for _ in range(4):
                ev = self.q.get_nowait()
                k = ev[0]
                if k == "log":
                    self._log_msg(ev[1])
                elif k == "progress":
                    self.pb["value"] = ev[1] * 100
                    self.lbl_status.configure(text=ev[2])
                elif k == "network":
                    self._add_tab(f"📱 {ev[1]}", ev[2])
                elif k == "compare":
                    self._add_tab("📊 Comparativa", ev[1])
                elif k == "done":
                    self.result = ev[1]
                    self._finish("Análisis completado.")
                    for b in self.b_exp:
                        b.configure(state="normal")
                elif k == "saved":
                    info = ev[1]
                    self.last_folder = info["folder"]
                    self.b_open.configure(state="normal")
                    self.lbl_saved.configure(text=f"✅ Guardado en: {info['folder']}")
                    self.lbl_status.configure(text="Análisis completado y resultados guardados.")
                    if info["errors"]:
                        messagebox.showwarning("Guardado con avisos", "\n".join(info["errors"]), parent=self)
                elif k == "call":
                    ev[1]()
                elif k == "cancelled":
                    self._finish("Análisis cancelado.")
                elif k == "error":
                    self._finish("Error: " + ev[1])
                    messagebox.showerror("Error en el análisis", f"{ev[1]}\n\nConsulte la pestaña «Registro».", parent=self)
        except queue.Empty:
            pass
        self.after(80, self._poll)

    def _finish(self, msg: str):
        self.b_run.configure(state="normal")
        self.b_cancel.configure(state="disabled")
        self.lbl_status.configure(text=msg)
        if msg.startswith("Análisis completado"):
            self.pb["value"] = 100

    # ---------------------------------------------------------------- exportar
    def _bg(self, label: str, fn: Callable, then: Optional[Callable] = None):
        """Ejecuta una exportación en un hilo para no congelar la ventana."""
        self.lbl_status.configure(text=f"⏳ {label}…")
        self.configure(cursor="watch")

        def run():
            try:
                r = fn()
            except Exception as e:                                      # noqa: BLE001
                msg = f"{label}: {e}"
                self.q.put(("call", lambda: self._bg_fail(msg)))
                return
            self.q.put(("call", lambda: self._bg_done(label, r, then)))
        threading.Thread(target=run, daemon=True).start()

    def _bg_done(self, label, r, then):
        self.configure(cursor="")
        self.lbl_status.configure(text=f"✅ {label}: listo")
        if then:
            then(r)

    def _bg_fail(self, msg: str):
        self.configure(cursor="")
        self.lbl_status.configure(text="Error al exportar")
        self._log_msg("❌ " + msg)
        messagebox.showerror("Error al exportar", msg, parent=self)

    def _exp_all(self):
        d = filedialog.askdirectory(parent=self, title="Carpeta donde crear «Resultados_Sentimientos_…»",
                                    initialdir=str(self._default_dir()))
        if not d:
            return
        folder = Path(d) / f"Resultados_Sentimientos_{datetime.now():%Y%m%d_%H%M%S}"
        log = setup_logging(lambda m: self.q.put(("log", m)))

        def done(info):
            self.last_folder = info["folder"]
            self.b_open.configure(state="normal")
            self.lbl_saved.configure(text=f"✅ Guardado en: {info['folder']}")
            if info["errors"]:
                messagebox.showwarning("Guardado con avisos", "\n".join(info["errors"]), parent=self)
            elif messagebox.askyesno("Resultados guardados", f"Carpeta creada:\n{info['folder']}\n\n¿Abrirla ahora?", parent=self):
                open_folder(info["folder"])
        self._bg("Guardando todo", lambda: export_all(self.result, folder, self.result.config, log,
                                                     word=bool(self.v_word.get()), png=bool(self.v_png.get())), done)

    def _exp_docx(self):
        p = filedialog.asksaveasfilename(parent=self, defaultextension=".docx", initialfile="informe_sentimientos.docx",
                                         initialdir=str(self._default_dir()), filetypes=[("Word", "*.docx")])
        if p:
            def done(_):
                self._log_msg(f"📝 Informe Word guardado: {p}")
                if messagebox.askyesno("Informe Word generado", f"Guardado en:\n{p}\n\n¿Abrirlo ahora?", parent=self):
                    open_folder(p)
            self._bg("Exportando Word", lambda: export_docx(self.result, p), done)

    def _exp_html(self):
        p = filedialog.asksaveasfilename(parent=self, defaultextension=".html", initialfile="informe_sentimientos.html",
                                         initialdir=str(self._default_dir()), filetypes=[("HTML", "*.html")])
        if p:
            def done(_):
                self._log_msg(f"📄 Informe HTML guardado: {p}")
                if messagebox.askyesno("Informe generado", "¿Abrirlo en el navegador?", parent=self):
                    import webbrowser
                    webbrowser.open(Path(p).resolve().as_uri())
            self._bg("Exportando HTML", lambda: export_html(self.result, p), done)

    def _exp_xlsx(self):
        p = filedialog.asksaveasfilename(parent=self, defaultextension=".xlsx", initialfile="resultados_sentimientos.xlsx",
                                         initialdir=str(self._default_dir()), filetypes=[("Excel", "*.xlsx")])
        if p:
            def done(_):
                self._log_msg(f"📊 Excel guardado: {p}")
                messagebox.showinfo("Excel generado", f"Guardado en:\n{p}", parent=self)
            self._bg("Exportando Excel", lambda: export_excel(self.result, p), done)

    def _exp_png(self):
        d = filedialog.askdirectory(parent=self, title="Carpeta donde guardar los gráficos", initialdir=str(self._default_dir()))
        if d:
            def done(n):
                self._log_msg(f"🖼 {n} gráficos guardados en {d}")
                messagebox.showinfo("Gráficos exportados", f"{n} imágenes guardadas en:\n{d}", parent=self)
            self._bg("Exportando PNG", lambda: export_pngs(self.result, d), done)

    def _close(self):
        self.cancel.set()
        self.destroy()


# ============================================================================
# 15. PUNTO DE ENTRADA
# ============================================================================
def _parse_red(arg: str, formato: str = "auto") -> dict:
    if "=" not in arg:
        raise SystemExit(f"--red/--whatsapp debe tener el formato NOMBRE=archivo[|hoja]  (recibido: {arg})")
    name, rest = arg.split("=", 1)
    if Path(rest.strip()).is_file():
        return {"name": name.strip(), "path": rest.strip(), "sheet": 0, "formato": formato}
    path, _, sheet = rest.partition("|")
    return {"name": name.strip(), "path": path.strip(), "sheet": sheet.strip() or 0, "formato": formato}


def run_selftest() -> int:
    """Pruebas sintéticas (sin datos reales) de WhatsApp y formatos universales."""
    checks = []

    def ck(name, cond):
        checks.append((name, bool(cond)))
        print(("OK  " if cond else "FAIL") + " " + name)

    grupo = ("12/05/24, 10:00 - Los mensajes y las llamadas están cifrados de extremo a extremo.\n"
             "12/05/24, 10:01 - Ana: ¡Hola! Me encanta este grupo 😊\n"
             "12/05/24, 10:02 - Luis: A mí también,\nesto funciona muy bien\n"
             "12/05/24, 10:03 - Marta: <Multimedia omitido>\n"
             "12/05/24, 10:04 - Luis: Este mensaje fue eliminado\n"
             "13/05/24, 09:00 - Ana: Estoy triste y preocupada\n")
    df, meta = parse_whatsapp_text(grupo)
    ck("whatsapp grupo: 3 participantes", meta["n_participantes"] == 3 and "grupal" in meta["tipo_conversacion"])
    ck("whatsapp grupo: sistema/multimedia/eliminado clasificados",
       meta["n_sistema"] == 1 and meta["n_multimedia"] == 1 and meta["n_eliminados"] == 1)
    ck("whatsapp multilínea unido", "esto funciona" in df.loc[df["autor"] == "Luis", "texto"].iloc[0])
    ios = ("[5/12/24, 10:32:45 AM] Ana: Great, I love it!\n"
           "[5/12/24, 10:33:10 AM] Bob: Me too, thanks\n")
    df2, meta2 = parse_whatsapp_text(ios, date_order="mdy")
    ck("whatsapp iOS individual + AM", meta2["n_participantes"] == 2 and df2["fecha"].iloc[0].hour == 10)
    df3, _ = parse_whatsapp_text(grupo, anonymize=True)
    ck("anonimización P01 y texto limpio", set(df3["autor"].dropna()) <= {"P01", "P02", "P03"}
       and not df3["texto"].str.contains("Ana|Luis|Marta").any())
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        (p / "ig.csv").write_text("username,comment,created_at,likes\nana,Me encanta,2024-05-12,3\n"
                                  "luis,No me gusta nada,2024-05-13,0\n", encoding="utf-8")
        raw, m = load_source({"name": "Instagram", "path": str(p / "ig.csv")})
        d = detect_columns(raw)
        ck("csv cualquier red: texto/autor/fecha", d["text"] == "comment" and d["author"] == "username")
        (p / "tg.json").write_text(json.dumps({"name": "Grupo", "messages": [
            {"from": "Ana", "date": "2024-05-12T10:00:00", "text": "Hola, excelente"},
            {"from": "Luis", "date": "2024-05-12T10:01:00",
             "text": [{"type": "plain", "text": "Muy "}, {"type": "bold", "text": "bien"}]}]}),
            encoding="utf-8")
        raw, m = load_source({"name": "Telegram", "path": str(p / "tg.json")})
        ck("json Telegram: autor y texto por entidades",
           "autor" in raw.columns and raw["texto"].iloc[1] == "Muy bien")
        with zipfile.ZipFile(p / "chat.zip", "w") as z:
            z.writestr("WhatsApp Chat with Ana/_chat.txt", grupo)
            z.writestr("WhatsApp Chat with Ana/IMG-1.jpg", b"xx")
        raw, m = load_source({"name": "WhatsApp", "path": str(p / "chat.zip")})
        ck("zip WhatsApp: chat localizado y multimedia contado",
           m["es_whatsapp"] and m["multimedia_en_zip"] == 1)
    ok = all(c for _, c in checks)
    print(f"SELFTEST {'PASS' if ok else 'FAIL'}: {sum(c for _, c in checks)}/{len(checks)}")
    return 0 if ok else 1


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description=f"{APP_NAME} v{APP_VERSION}")
    ap.add_argument("--headless", action="store_true", help="Ejecuta sin interfaz gráfica y exporta los resultados")
    ap.add_argument("--red", action="append", default=[], metavar="NOMBRE=archivo[|hoja]",
                    help="Cualquier red social y su archivo exportado: Excel, CSV/TSV, JSON/JSONL, TXT, "
                         "HTML o Parquet (repetible)")
    ap.add_argument("--whatsapp", action="append", default=[], metavar="NOMBRE=chat.txt|chat.zip",
                    help="Chat de WhatsApp individual o grupal exportado (.txt Android/iOS o .zip; repetible)")
    ap.add_argument("--anonimizar", action="store_true",
                    help="Anonimizar participantes como P01, P02… (también dentro del texto)")
    ap.add_argument("--orden-fecha", choices=["auto", "dmy", "mdy"], default="auto",
                    help="Orden de fecha de WhatsApp: auto, dmy (día/mes) o mdy (mes/día)")
    ap.add_argument("--ventana-respuesta", type=float, default=None,
                    help="Minutos máximos para contar una respuesta entre participantes (def. 60)")
    ap.add_argument("--selftest", action="store_true",
                    help="Ejecuta pruebas sintéticas de WhatsApp y formatos y termina")
    ap.add_argument("--salida", default="resultados", help="Carpeta de salida (modo headless)")
    ap.add_argument("--config", help="Archivo config.yaml (opcional, compatible con la v1.0)")
    ap.add_argument("--transformers", action="store_true", help="Usar modelos Transformers")
    ap.add_argument("--sin-duplicados", action="store_true", help="Eliminar mensajes duplicados")
    ap.add_argument("--sin-ml", action="store_true", help="Desactivar el módulo de Machine Learning")
    ap.add_argument("--ml-completo", action="store_true", help="ML en modo completo (añade Random Forest; más lento)")
    ap.add_argument("--sin-word", action="store_true", help="No generar el informe Word (.docx)")
    ap.add_argument("--sin-png", action="store_true", help="No guardar los gráficos PNG")
    ap.add_argument("--clusters", type=int, default=None, help="Nº de clústeres K-Means (0 = automático)")
    ap.add_argument("--horizonte", type=int, default=None, help="Periodos a pronosticar (por defecto 4)")
    args = ap.parse_args(argv)
    if args.selftest:
        return run_selftest()

    if args.headless:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        if not args.red and not args.whatsapp:
            ap.error("--headless requiere al menos un --red NOMBRE=archivo o --whatsapp NOMBRE=chat.txt")
        cfg = load_config(args.config)
        cfg["use_transformers"] = cfg.get("use_transformers", False) or args.transformers
        cfg["analysis"]["drop_duplicates"] = cfg["analysis"].get("drop_duplicates", False) or args.sin_duplicados
        if args.sin_ml:
            cfg["ml"]["enabled"] = False
        if args.ml_completo:
            cfg["ml"]["mode"] = "completo"
        if args.clusters is not None:
            cfg["ml"]["n_clusters"] = max(0, args.clusters)
        if args.horizonte is not None:
            cfg["ml"]["forecast_horizon"] = max(1, args.horizonte)
        if args.ventana_respuesta is not None:
            cfg.setdefault("conversation", {})["response_window_min"] = max(1.0, args.ventana_respuesta)
        out = Path(args.salida)
        out.mkdir(parents=True, exist_ok=True)
        log = setup_logging(console=True, logfile=str(out / "analisis.log"))
        try:
            specs = [_parse_red(r) for r in args.red] + [_parse_red(r, "whatsapp") for r in args.whatsapp]
            for s in specs:
                s["anonimizar"] = bool(args.anonimizar)
                s["orden_fecha"] = args.orden_fecha
            res = run_analysis(specs, cfg, log)
        except Exception as e:                                          # noqa: BLE001
            log.error(f"❌ {e}")
            log.error(traceback.format_exc())
            return 1
        info = export_all(res, out, cfg, log, word=not args.sin_word, png=not args.sin_png)
        log.info("📦 Archivos generados: " + ", ".join(lbl for lbl, _ in info["files"]))
        if info.get("errors"):
            log.warning("⚠️ Exportaciones omitidas / Skipped exports: "
                        + "; ".join(info["errors"]))
        return 0 if info["files"] else 1

    if tk is None:
        print("Tkinter no está disponible. Instálelo (Linux: sudo apt install python3-tk) o use --headless.")
        return 1
    App().mainloop()
    return 0


if __name__ == "__main__":
    sys.exit(main())
