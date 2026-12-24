# -*- coding: utf-8 -*-
"""
Lanzador Android de Sentimientos v4.0 (análisis de sentimientos de
cualquier red social + WhatsApp individual/grupal).
Android launcher for Sentimientos v4.0 (sentiment analysis for any
social network + one-to-one/group WhatsApp).

Interfaz Kivy responsive, bilingüe ES / EN / bilingüe en vivo, con
selector de archivos navegable por todo el almacenamiento
(/storage/emulated/0, accesos directos a Descargas/Documentos/
WhatsApp, subir nivel, selección múltiple). El análisis se ejecuta
en un hilo llamando a sentimientos.py (copia exacta de
Sentiments4.py v4.0, sin modificar) con los mismos argumentos CLI
que en escritorio (--headless --red/--whatsapp …). En móvil no hay
Tkinter ni scikit-learn/scipy/wordcloud/PyYAML: el ML y las pruebas
estadísticas se omiten y las nubes de palabras se sustituyen por
barras; sentimientos.py lo declara en el registro/informe.
Kivy responsive UI, live ES / EN / bilingual, with a browsable file
picker over the whole storage. The analysis runs in a thread calling
sentimientos.py (exact copy of Sentiments4.py v4.0, unmodified) with
the same CLI arguments as on desktop.
"""
import os
import sys

# Antes de importar Kivy / matplotlib.
os.environ.setdefault("KIVY_NO_ARGS", "1")
os.environ.setdefault("MPLBACKEND", "Agg")

import contextlib
import json
import re
import runpy
import shlex
import shutil
import threading
import traceback
from collections import deque
from datetime import datetime

ES_ANDROID = (
    "ANDROID_ARGUMENT" in os.environ
    or "ANDROID_PRIVATE" in os.environ
    or "android" in sys.platform.lower()
)
APP_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(APP_DIR, "sentimientos.py")
RAIZ_ALMACENAMIENTO = "/storage/emulated/0"
DESCARGA_PUBLICA = RAIZ_ALMACENAMIENTO + "/Download"
EXTENSIONES = (".xlsx", ".xlsm", ".xls", ".ods", ".csv", ".tsv", ".psv",
               ".json", ".jsonl", ".ndjson", ".txt", ".zip", ".html", ".htm")

TEXTOS = {
    "titulo": ("Análisis de Sentimientos en Redes Sociales y Conversaciones · v4.0",
               "Análisis de Sentimientos en Redes Sociales y Conversaciones · v4.0"),
    "subtitulo": ("1) Añada una fuente por archivo  2) Ajuste las opciones  3) Pulse «Ejecutar análisis»",
                  "1) Add one source per file  2) Adjust the options  3) Press “Run analysis”"),
    "idioma": ("Idioma", "Language"),
    "sec_fuentes": ("1 · Redes, chats y archivos", "1 · Networks, chats & files"),
    "fuentes": ("Fuentes elegidas (una por archivo; se comparan entre sí):",
                "Chosen sources (one per file; they are compared):"),
    "sin_fuentes": ("Sin fuentes todavía. Pulse «Añadir red/chat…» o «Varios archivos…».",
                    "No sources yet. Press “Add network/chat…” or “Several files…”."),
    "elegir": ("Elegir archivos…", "Choose files…"),
    "ruta": ("…o escribe una ruta completa (opcional):",
             "…or type a full path (optional):"),
    "anadir": ("Añadir ruta", "Add path"),
    "limpiar": ("Quitar todas", "Remove all"),
    "quitar": ("Quitar", "Remove"),
    "nombre_fuente": ("Nombre de la fuente (editable)",
                      "Source name (editable)"),
    "es_whatsapp": ("WhatsApp", "WhatsApp"),
    "es_red": ("Red social", "Social network"),
    "sec_opciones": ("2 · Opciones de análisis", "2 · Analysis options"),
    "anonimizar": ("Anonimizar participantes (P01, P02…)",
                   "Anonymise participants (P01, P02…)"),
    "orden": ("Orden de fecha en WhatsApp:", "WhatsApp date order:"),
    "extra": ("Opciones avanzadas (argumentos CLI, opcional; ej.: --sin-png --ventana-respuesta 30):",
              "Advanced options (CLI arguments, optional; e.g. --sin-png --ventana-respuesta 30):"),
    "sec_ejecucion": ("3 · Ejecución", "3 · Execution"),
    "ejecutar": ("Ejecutar análisis", "Run analysis"),
    "selftest": ("Autoprueba", "Self-test"),
    "acceso": ("Dar acceso a todos los archivos",
               "Grant all-files access"),
    "sin_permiso": ("⚠ Sin permiso de acceso amplio solo se ven algunas carpetas. Toca el botón y activa «Permitir acceso a todos los archivos» para Sentimientos; luego vuelve aquí.",
                    "⚠ Without broad file access only some folders are visible. Tap the button and enable “Allow access to all files” for Sentimientos, then come back."),
    "listo": ("Listo.", "Ready."),
    "ejecutando": ("Ejecutando… no cierres la app.",
                   "Running… do not close the app."),
    "falta_entrada": ("Añade al menos un archivo (red social o chat de WhatsApp).",
                      "Add at least one file (social network or WhatsApp chat)."),
    "no_existe": ("No se encontró ese archivo. Revisa la ruta o usa «Elegir archivos».",
                  "That file was not found. Check the path or use “Choose files”."),
    "terminado": ("Terminado correctamente.", "Finished successfully."),
    "errores": ("Terminó con errores; revisa el registro.",
                "Finished with errors; check the log."),
    "resultados": ("Resultados en:", "Results in:"),
    "sin_descargas": ("No se pudo copiar a Descargas; los resultados quedan en la carpeta privada de la app. Concede «Todos los archivos» y repite.",
                      "Could not copy to Downloads; results remain in the app private folder. Grant “All files access” and run again."),
    "registro": ("Registro", "Log"),
    "nota": ("Nota móvil: sin ML (scikit-learn) ni pruebas estadísticas (scipy); nubes de palabras como barras; sin config YAML. El resto (cualquier red, WhatsApp, conversación, HTML/Excel/Word/PNG) sí se ejecuta.",
             "Mobile note: no ML (scikit-learn) or statistical tests (scipy); word clouds as bar charts; no YAML config. Everything else (any network, WhatsApp, conversation, HTML/Excel/Word/PNG) does run."),
    # Selector de archivos / file picker
    "sel_titulo": ("Elige archivos (toca para marcar varios)",
                   "Choose files (tap to mark several)"),
    "inicio": ("Inicio", "Home"),
    "descargas": ("Descargas", "Downloads"),
    "documentos": ("Documentos", "Documents"),
    "whatsapp_dir": ("WhatsApp", "WhatsApp"),
    "subir": ("Subir nivel", "Up one level"),
    "carpeta_vacia": ("Esta carpeta no tiene subcarpetas ni archivos compatibles (.xlsx .csv .json .txt .zip .html…).",
                      "This folder has no subfolders or supported files (.xlsx .csv .json .txt .zip .html…)."),
    "sin_acceso_carpeta": ("No se puede leer esta carpeta (falta el permiso de acceso amplio).",
                           "This folder cannot be read (broad file access is missing)."),
    "seleccionados": ("seleccionado(s)", "selected"),
    "anadir_sel": ("Añadir seleccionados", "Add selected"),
    "cancelar": ("Cancelar", "Cancel"),

    "col_red": ("Red/chat", "Network/chat"),
    "col_archivo": ("Archivo", "File"),
    "col_formato": ("Formato", "Format"),
    "anadir_red": ("Añadir red/chat…", "Add network/chat…"),
    "varios": ("Varios archivos…", "Several files…"),
    "editar": ("Editar", "Edit"),
    "examinar": ("Examinar…", "Browse…"),
    "aceptar": ("Aceptar", "Accept"),
    "dlg_titulo": ("Red social, chat y archivo", "Social network, chat & file"),
    "dlg_red": ("Red / plataforma:", "Network / platform:"),
    "dlg_archivo": ("Archivo:", "File:"),
    "dlg_formato": ("Formato:", "Format:"),
    "dlg_fmt_auto": ("Automático", "Automatic"),
    "dlg_fmt_whatsapp": ("Chat de WhatsApp (.txt/.zip)", "WhatsApp chat (.txt/.zip)"),
    "dlg_fmt_tabla": ("Tabla (Excel, CSV, JSON…)", "Table (Excel, CSV, JSON…)"),
    "dlg_fmt_texto": ("Texto libre", "Plain text"),
    "dlg_hoja": ("Hoja (Excel):", "Sheet (Excel):"),
    "dlg_col_texto": ("Columna de texto:", "Text column:"),
    "dlg_col_fecha": ("Columna de fecha:", "Date column:"),
    "dlg_col_autor": ("Columna de autor:", "Author column:"),
    "dlg_automatica": ("(automática)", "(automática)"),
    "dlg_orden": ("Orden de fecha WhatsApp:", "WhatsApp date order:"),
    "dlg_pista": ("Cualquier red: exporte o descargue sus datos (Excel, CSV, JSON, TXT…) y selecciónelos aquí. WhatsApp: exporte el chat individual o grupal (.txt o .zip, con o sin multimedia) desde la propia aplicación.",
                  "Any network: export or download your data (Excel, CSV, JSON, TXT…) and select it here. WhatsApp: export the one-to-one or group chat (.txt or .zip, with or without media) from the app itself."),
    "op_ml": ("Machine Learning (clasificación, clústeres, pronóstico…) — no disponible en Android",
              "Machine Learning (classification, clusters, forecasting…) — not available on Android"),
    "op_velocidad_ml": ("Velocidad del ML: — (sin ML en Android)", "ML speed: — (no ML on Android)"),
    "op_transformers": ("Usar modelos Transformers — no disponible en Android",
                        "Use Transformer models — not available on Android"),
    "op_sarcasmo": ("Corregir polaridad si se detecta sarcasmo (experimental) — valor de Windows, no editable en Android",
                    "Adjust polarity if sarcasm is detected (experimental) — Windows value, not editable on Android"),
    "op_duplicados": ("Eliminar mensajes duplicados dentro de cada red",
                      "Remove duplicate messages within each network"),
    "op_umbral_pos": ("Umbral positivo (≥)", "Positive threshold (≥)"),
    "op_umbral_neg": ("Umbral negativo (≤)", "Negative threshold (≤)"),
    "op_min_chars": ("Longitud mínima (car.)", "Minimum length (chars)"),
    "op_min_menciones": ("Mín. menciones por aspecto", "Min. mentions per aspect"),
    "op_clusters": ("ML · nº de clústeres (0 = auto)", "ML · number of clusters (0 = auto)"),
    "op_horizonte": ("ML · horizonte de pronóstico", "ML · forecast horizon"),
    "op_aspectos": ("Aspectos y urgencia…", "Aspects & urgency…"),
    "op_yaml": ("Cargar config.yaml…", "Load config.yaml…"),
    "nota_opciones_movil": ("En Android se usan los valores de Windows mostrados; solo «Eliminar duplicados» y las opciones avanzadas CLI son editables aquí (sin ML, Transformers ni YAML en el móvil).",
                            "Android uses the Windows values shown; only “Remove duplicates” and the advanced CLI options are editable here (no ML, Transformers or YAML on mobile)."),
    "sec_salida": ("4 · Carpeta de salida", "4 · Output folder"),
    "op_autosave": ("Guardar automáticamente al terminar (crea una carpeta nueva)",
                    "Save automatically when finished (creates a new folder)"),
    "op_word": ("Incluir informe Word (.docx)", "Include Word report (.docx)"),
    "op_png": ("Incluir gráficos PNG", "Include PNG charts"),
    "guardar_en": ("Guardar en:", "Save to:"),
    "nota_salida": ("Siempre incluye HTML y Excel. En Android la carpeta nueva se crea dentro de la elegida (por defecto Descargas).",
                    "HTML and Excel are always included. On Android the new folder is created inside the chosen one (Downloads by default)."),
    "sel_carpeta_titulo": ("Elige la carpeta de salida", "Choose the output folder"),
    "usar_carpeta": ("Usar esta carpeta", "Use this folder"),
    "bienvenida": ("Bienvenido. 1) Añada una fuente por archivo: cualquier red social (Excel, CSV, JSON, TXT…) o un chat de WhatsApp individual/grupal (.txt o .zip)  2) Ajuste las opciones  3) Pulse «Ejecutar análisis». Al terminar se guardará una carpeta con Word, HTML, Excel y gráficos (opciones en «4 · Carpeta de salida»).",
                   "Welcome. 1) Add one source per file: any social network (Excel, CSV, JSON, TXT…) or a one-to-one/group WhatsApp chat (.txt or .zip)  2) Adjust the options  3) Press “Run analysis”. When finished, a folder with Word, HTML, Excel and charts will be saved (options in “4 · Output folder”)."),
    "ya_anadido": ("ya añadido", "already added"),
    "error_real": ("Error:", "Error:"),
    "registro_completo": ("Registro completo en log_consola.txt dentro de la carpeta de resultados.",
                          "Full log in log_consola.txt inside the results folder."),
    "preflight_falta": ("No se puede leer o está vacío:", "Cannot read or empty:"),
    "preflight_word": ("Esta variante no incluye Word (python-docx): se generarán HTML, Excel y PNG.",
                       "This variant has no Word (python-docx): HTML, Excel and PNG will be generated."),
    "preflight_formato": ("Esta variante no puede leer ese formato; use la APK completa o convierta a .xlsx/.csv:",
                          "This variant cannot read that format; use the full APK or convert to .xlsx/.csv:"),
}


def texto(clave, idioma="bilingue"):
    """Devuelve un texto de interfaz en es, en o bilingüe."""
    es, en = TEXTOS[clave]
    if es == en:
        return es
    if idioma == "es":
        return es
    if idioma == "en":
        return en
    return f"{es} / {en}"


def nombre_fuente_automatico(ruta):
    """Nombre de fuente a partir del archivo (sin extensión, legible)."""
    base = os.path.splitext(os.path.basename(str(ruta)))[0]
    base = re.sub(r"[_\-]+", " ", base).strip()
    base = re.sub(r"\s+", " ", base)
    if not base or base.lower() in ("chat", "_chat", "whatsapp chat"):
        return "WhatsApp"
    return base[:60].title() if base.islower() else base[:60]


def es_whatsapp_probable(ruta):
    """Heurística de nombre: .zip de chat o .txt con 'whatsapp/chat'."""
    nombre = os.path.basename(str(ruta)).lower()
    if nombre.endswith(".zip"):
        return True
    return nombre.endswith(".txt") and ("whatsapp" in nombre or "chat" in nombre)


def _nombre_seguro(nombre, ruta):
    nombre = (nombre or "").strip().replace("=", " ").replace("|", " ")
    return nombre or nombre_fuente_automatico(ruta)


def construir_argumentos(fuentes=(), anonimizar=False, orden_fecha="auto",
                         salida="", extra="", sin_word=False):
    """Argumentos CLI de sentimientos.py. Función pura (probable sin GUI).

    fuentes: iterable de (nombre, ruta) o (nombre, ruta, es_whatsapp).
    En móvil se añade --sin-ml (no hay scikit-learn): el ML móvil no
    existe y se declara en la nota de paridad.
    """
    args = ["--headless"]
    usados = {}
    for fuente in fuentes:
        nombre, ruta = fuente[0], fuente[1]
        es_wa = bool(fuente[2]) if len(fuente) > 2 else es_whatsapp_probable(ruta)
        nombre = _nombre_seguro(nombre, ruta)
        if nombre in usados:  # nombres únicos: la comparativa los usa como clave
            usados[nombre] += 1
            nombre = f"{nombre} {usados[nombre]}"
        else:
            usados[nombre] = 1
        args += ["--whatsapp" if es_wa else "--red", f"{nombre}={ruta}"]
    if anonimizar:
        args.append("--anonimizar")
    if orden_fecha in ("dmy", "mdy"):
        args += ["--orden-fecha", orden_fecha]
    args.append("--sin-ml")
    if sin_word:
        args.append("--sin-word")
    if salida:
        args += ["--salida", salida]
    if (extra or "").strip():
        args += shlex.split(extra.strip())
    return args


def ultimo_error(registro_texto):
    """Última línea de error legible del registro (para el estado)."""
    for linea in reversed((registro_texto or "").splitlines()):
        limpia = linea.strip()
        if "❌" in limpia or "| ERROR" in limpia:
            return limpia.split("❌", 1)[-1].strip()[:300]
    return ""


def preflight_fuentes(fuentes, capacidades=None):
    """Avisos previos (clave_texto, detalle) sin lanzar el análisis.

    capacidades: dict con docx/xlrd/odf/lxml presentes (True/False).
    """
    import importlib.util
    if capacidades is None:
        capacidades = {m: importlib.util.find_spec(m) is not None
                       for m in ("docx", "xlrd", "odf", "lxml")}
    avisos = []
    for fuente in fuentes:
        ruta = fuente[1] if len(fuente) > 1 else ""
        try:
            legible = os.path.isfile(ruta) and os.path.getsize(ruta) > 0
            with open(ruta, "rb") as f:
                f.read(1)
        except Exception:
            legible = False
        if not legible:
            avisos.append(("preflight_falta", ruta))
            continue
        ext = os.path.splitext(ruta)[1].lower()
        if ext == ".xls" and not capacidades.get("xlrd"):
            avisos.append(("preflight_formato", ruta))
        elif ext == ".ods" and not capacidades.get("odf"):
            avisos.append(("preflight_formato", ruta))
    return avisos


def resolver_archivo(nombre, carpeta_descargas=None):
    """Resuelve un nombre de archivo contra Descargas; '' si no existe."""
    nombre = (nombre or "").strip().strip('"').strip("'")
    if not nombre:
        return ""
    if os.path.isfile(nombre):
        return os.path.abspath(nombre)
    if carpeta_descargas:
        for candidato in (os.path.join(carpeta_descargas, nombre),
                          os.path.join(carpeta_descargas,
                                       os.path.basename(nombre))):
            if os.path.isfile(candidato):
                return candidato
    return ""


# ----------------------------------------------------------------------
# Navegación de archivos (funciones puras, probables sin GUI)
# ----------------------------------------------------------------------

def accesos_directos(raiz=None):
    raiz = raiz or RAIZ_ALMACENAMIENTO
    """[(clave_texto, ruta)] de accesos directos que existen."""
    candidatos = [
        ("inicio", raiz),
        ("descargas", os.path.join(raiz, "Download")),
        ("documentos", os.path.join(raiz, "Documents")),
        ("whatsapp_dir", os.path.join(raiz, "Android", "media",
                                      "com.whatsapp", "WhatsApp", "Media")),
        ("whatsapp_dir", os.path.join(raiz, "WhatsApp", "Media")),
        ("whatsapp_dir", os.path.join(raiz, "WhatsApp")),
    ]
    vistos, salida = set(), []
    for clave, ruta in candidatos:
        if clave in vistos:
            continue
        if clave == "inicio" or os.path.isdir(ruta):
            vistos.add(clave)
            salida.append((clave, ruta))
    return salida


def listar_carpeta(ruta):
    """Contenido navegable de una carpeta.

    Devuelve {"carpetas": [nombres], "archivos": [(nombre, bytes)],
    "error": "" | "sin_acceso" | "no_existe"}. Solo archivos con
    extensión soportada; carpetas ocultas (.) se omiten. Nunca lanza.
    """
    resultado = {"carpetas": [], "archivos": [], "error": ""}
    if not os.path.isdir(ruta):
        resultado["error"] = "no_existe"
        return resultado
    try:
        nombres = os.listdir(ruta)
    except (PermissionError, OSError):
        resultado["error"] = "sin_acceso"
        return resultado
    for nombre in nombres:
        if nombre.startswith("."):
            continue
        completa = os.path.join(ruta, nombre)
        try:
            if os.path.isdir(completa):
                resultado["carpetas"].append(nombre)
            elif nombre.lower().endswith(EXTENSIONES) and os.path.isfile(completa):
                try:
                    tamano = os.path.getsize(completa)
                except OSError:
                    tamano = 0
                resultado["archivos"].append((nombre, tamano))
        except OSError:
            continue
    resultado["carpetas"].sort(key=str.casefold)
    resultado["archivos"].sort(key=lambda par: par[0].casefold())
    return resultado


def carpeta_padre(ruta, raiz=None):
    raiz = raiz or RAIZ_ALMACENAMIENTO
    """Carpeta superior sin salir de la raíz de almacenamiento."""
    ruta = os.path.normpath(ruta)
    raiz = os.path.normpath(raiz)
    if ruta == raiz or not ruta.startswith(raiz):
        return raiz
    padre = os.path.dirname(ruta)
    return padre if padre.startswith(raiz) else raiz


def tamano_legible(bytes_):
    valor = float(bytes_ or 0)
    for unidad in ("B", "KB", "MB", "GB"):
        if valor < 1024 or unidad == "GB":
            return f"{valor:.0f} {unidad}" if unidad == "B" else f"{valor:.1f} {unidad}"
        valor /= 1024.0
    return f"{valor:.1f} GB"


def tiene_acceso_amplio():
    """True/False en Android (MANAGE_EXTERNAL_STORAGE); None fuera."""
    if not ES_ANDROID:
        return None
    try:
        from jnius import autoclass
        entorno = autoclass("android.os.Environment")
        return bool(entorno.isExternalStorageManager())
    except Exception:
        return None


def abrir_ajuste_todos_archivos():
    """Abre el ajuste «Acceso a todos los archivos» de la app.

    Devuelve True si se abrió alguna pantalla de ajustes.
    """
    if not ES_ANDROID:
        return False
    try:
        from jnius import autoclass
        intent_cls = autoclass("android.content.Intent")
        uri_cls = autoclass("android.net.Uri")
        settings = autoclass("android.provider.Settings")
        actividad = autoclass("org.kivy.android.PythonActivity").mActivity
        intent = intent_cls(
            settings.ACTION_MANAGE_APP_ALL_FILES_ACCESS_PERMISSION)
        intent.setData(uri_cls.fromParts(
            "package", actividad.getPackageName(), None))
        actividad.startActivity(intent)
        return True
    except Exception:
        pass
    try:
        from jnius import autoclass
        intent_cls = autoclass("android.content.Intent")
        settings = autoclass("android.provider.Settings")
        actividad = autoclass("org.kivy.android.PythonActivity").mActivity
        actividad.startActivity(intent_cls(
            settings.ACTION_MANAGE_ALL_FILES_ACCESS_PERMISSION))
        return True
    except Exception:
        return False


class RegistroSeguro:
    """Buffer de log acotado y seguro entre hilos para redirigir stdout."""

    def __init__(self, max_lineas=1200):
        self._lineas = deque(maxlen=max_lineas)
        self._parcial = ""
        self._lock = threading.Lock()

    def write(self, datos):
        if not datos:
            return 0
        with self._lock:
            total = self._parcial + str(datos)
            partes = total.split("\n")
            self._parcial = partes.pop()
            for parte in partes:
                self._lineas.append(parte.rstrip("\r"))
        return len(datos)

    def flush(self):
        pass

    def isatty(self):
        return False

    def cola(self, max_caracteres=5000):
        with self._lock:
            lineas = list(self._lineas)
            if self._parcial:
                lineas.append(self._parcial)
        return "\n".join(lineas)[-max_caracteres:]

    def completo(self):
        with self._lock:
            lineas = list(self._lineas)
            if self._parcial:
                lineas.append(self._parcial)
        return "\n".join(lineas)


def _carpeta_descargas():
    """Carpeta Descargas escribible, o la externa propia de la app."""
    candidatas = []
    if ES_ANDROID:
        try:
            from android.storage import primary_external_storage_path
            candidatas.append(os.path.join(primary_external_storage_path(),
                                           "Download"))
        except Exception:
            pass
    candidatas.append(DESCARGA_PUBLICA)
    for carpeta in candidatas:
        try:
            os.makedirs(carpeta, exist_ok=True)
            prueba = os.path.join(carpeta, ".prueba_sentimientos")
            with open(prueba, "w", encoding="utf-8") as f:
                f.write("ok")
            os.remove(prueba)
            return carpeta
        except Exception:
            continue
    if ES_ANDROID:
        try:
            from jnius import autoclass
            actividad = autoclass("org.kivy.android.PythonActivity").mActivity
            externo = actividad.getExternalFilesDir(None)
            if externo is not None:
                carpeta = os.path.join(externo.getAbsolutePath(), "Resultados")
                os.makedirs(carpeta, exist_ok=True)
                return carpeta
        except Exception:
            pass
    return None


try:
    from kivy.app import App
    from kivy.clock import Clock
    from kivy.core.window import Window
    from kivy.graphics import Color, RoundedRectangle
    from kivy.metrics import dp, sp
    from kivy.uix.boxlayout import BoxLayout
    from kivy.uix.button import Button
    from kivy.uix.checkbox import CheckBox
    from kivy.uix.label import Label
    from kivy.uix.popup import Popup
    from kivy.uix.progressbar import ProgressBar
    from kivy.uix.scrollview import ScrollView
    from kivy.uix.textinput import TextInput
    KIVY_OK = True
except Exception:  # permite importar las funciones puras en pruebas
    KIVY_OK = False


if KIVY_OK:

    # Paleta con contraste AA sobre fondo claro.
    FONDO = (0.96, 0.97, 0.98, 1)
    TARJETA = (1, 1, 1, 1)
    TINTA = (0.07, 0.10, 0.14, 1)
    TINTA_SUAVE = (0.30, 0.36, 0.42, 1)
    AZUL = (0.05, 0.36, 0.72, 1)
    AZUL_OSCURO = (0.04, 0.26, 0.55, 1)
    VERDE = (0.05, 0.48, 0.32, 1)
    GRIS_BOTON = (0.88, 0.90, 0.93, 1)
    AMBAR_FONDO = (1.0, 0.95, 0.82, 1)
    AMBAR_TINTA = (0.42, 0.28, 0.0, 1)
    ROJO = (0.72, 0.12, 0.12, 1)

    def _fondo(widget, color, radio=10):
        with widget.canvas.before:
            Color(*color)
            rect = RoundedRectangle(pos=widget.pos, size=widget.size,
                                    radius=[dp(radio)])
        widget.bind(pos=lambda w, v: setattr(rect, "pos", v),
                    size=lambda w, v: setattr(rect, "size", v))
        return widget

    def _etiqueta_auto(texto_inicial="", tamano=15, color=TINTA,
                       negrita=False, alto_min=24):
        """Label que crece en alto según su texto (sin recortes)."""
        etiqueta = Label(text=texto_inicial, halign="left", valign="top",
                         color=color, bold=negrita, font_size=sp(tamano),
                         size_hint_y=None, height=dp(alto_min))
        etiqueta.bind(width=lambda i, w: setattr(i, "text_size", (w, None)))
        etiqueta.bind(texture_size=lambda i, t: setattr(
            i, "height", max(dp(alto_min), t[1] + dp(4))))
        return etiqueta

    def _boton(texto_inicial="", fondo=AZUL, tinta=(1, 1, 1, 1),
               alto=56, tamano=16, negrita=True):
        boton = Button(text=texto_inicial, font_size=sp(tamano), bold=negrita,
                      size_hint_y=None, height=dp(alto),
                      background_normal="", background_down="",
                      background_color=fondo, color=tinta,
                      halign="center", valign="middle")
        boton.bind(width=lambda i, w: setattr(
            i, "text_size", (max(dp(40), w - dp(16)), None)))
        return boton

    class SentimientosApp(App):
        title = "Análisis de Sentimientos en Redes Sociales y Conversaciones"

        def build(self):
            Window.clearcolor = FONDO
            self.work_dir = self.user_data_dir
            os.makedirs(self.work_dir, exist_ok=True)
            self.idioma = "bilingue"
            self.orden = "auto"
            self.fuentes = []  # [{nombre, ruta, es_wa, anonimizar, formato}]
            self._seleccionada = None
            self._ejecutando = False
            self._wl = None
            self._evento_poll = None
            self._registro = RegistroSeguro()
            self._etiquetas = {}
            self._carpeta_salida = ""
            self._cargar_ajustes()

            raiz = ScrollView(do_scroll_x=False, do_scroll_y=True,
                              bar_width=dp(6))
            caja = BoxLayout(orientation="vertical", padding=dp(14),
                             spacing=dp(14), size_hint_y=None)
            caja.bind(minimum_height=caja.setter("height"))
            raiz.add_widget(caja)

            # Encabezado: mismo título que la ventana de Windows.
            encabezado = BoxLayout(orientation="vertical", padding=dp(16),
                                   spacing=dp(4), size_hint_y=None)
            encabezado.bind(minimum_height=encabezado.setter("height"))
            _fondo(encabezado, AZUL_OSCURO, radio=14)
            titulo = _etiqueta_auto(tamano=21, color=(1, 1, 1, 1),
                                    negrita=True, alto_min=34)
            self._registrar(titulo, "titulo")
            encabezado.add_widget(titulo)
            subtitulo = _etiqueta_auto(tamano=14, color=(0.85, 0.92, 1, 1),
                                       alto_min=24)
            self._registrar(subtitulo, "subtitulo")
            encabezado.add_widget(subtitulo)
            caja.add_widget(encabezado)

            # Idioma (extra móvil: en Windows los rótulos ya van es/en).
            tarjeta = self._tarjeta(caja)
            self._titulo_seccion(tarjeta, "idioma")
            fila_idioma = BoxLayout(orientation="horizontal", size_hint_y=None,
                                    height=dp(52), spacing=dp(8))
            self._botones_idioma = {}
            for codigo, nombre in (("es", "Español"), ("en", "English"),
                                   ("bilingue", "ES + EN")):
                boton = _boton(nombre, alto=52, tamano=16)
                boton.bind(on_press=lambda _b, c=codigo: self._cambiar_idioma(c))
                self._botones_idioma[codigo] = boton
                fila_idioma.add_widget(boton)
            tarjeta.add_widget(fila_idioma)

            # 1 · Redes, chats y archivos (igual que Windows)
            tarjeta = self._tarjeta(caja)
            self._titulo_seccion(tarjeta, "sec_fuentes")
            if ES_ANDROID:
                self.aviso_permiso = _etiqueta_auto(
                    tamano=14, color=AMBAR_TINTA, alto_min=10)
                _fondo(self.aviso_permiso, AMBAR_FONDO, radio=8)
                self._registrar(self.aviso_permiso, "sin_permiso")
                tarjeta.add_widget(self.aviso_permiso)
                self.boton_perm = _boton(fondo=VERDE, alto=56)
                self.boton_perm.bind(
                    on_press=lambda *_: abrir_ajuste_todos_archivos())
                tarjeta.add_widget(self.boton_perm)
            else:
                self.aviso_permiso = None
                self.boton_perm = None
            cabecera = BoxLayout(orientation="horizontal", size_hint_y=None,
                                 height=dp(30), spacing=dp(8))
            for clave, peso in (("col_red", 0.34), ("col_archivo", 0.44),
                                ("col_formato", 0.22)):
                etiqueta = _etiqueta_auto(tamano=14, color=TINTA_SUAVE,
                                          negrita=True, alto_min=26)
                etiqueta.size_hint_x = peso
                self._registrar(etiqueta, clave)
                cabecera.add_widget(etiqueta)
            tarjeta.add_widget(cabecera)
            self.caja_fuentes = BoxLayout(orientation="vertical",
                                          spacing=dp(8), size_hint_y=None)
            self.caja_fuentes.bind(
                minimum_height=self.caja_fuentes.setter("height"))
            tarjeta.add_widget(self.caja_fuentes)
            fila_botones = BoxLayout(orientation="horizontal",
                                     size_hint_y=None, height=dp(88),
                                     spacing=dp(6))
            self.boton_anadir_una = _boton(alto=88, tamano=13)
            self.boton_anadir_una.bind(
                on_press=lambda *_: self._dialogo_fuente())
            self.boton_varios = _boton(alto=88, tamano=13)
            self.boton_varios.bind(on_press=self._abrir_selector)
            self.boton_editar = _boton(fondo=GRIS_BOTON, tinta=TINTA,
                                       alto=88, tamano=13)
            self.boton_editar.bind(on_press=self._editar_seleccionada)
            self.boton_quitar = _boton(fondo=GRIS_BOTON, tinta=ROJO,
                                       alto=88, tamano=13)
            self.boton_quitar.bind(on_press=self._quitar_seleccionada)
            for boton in (self.boton_anadir_una, self.boton_varios,
                          self.boton_editar, self.boton_quitar):
                fila_botones.add_widget(boton)
            tarjeta.add_widget(fila_botones)

            # 2 · Opciones de análisis (mismo orden que Windows)
            tarjeta = self._tarjeta(caja)
            self._titulo_seccion(tarjeta, "sec_opciones")
            self._opcion_deshabilitada(tarjeta, "op_ml", False)
            etiqueta = _etiqueta_auto(tamano=15, color=TINTA_SUAVE)
            self._registrar(etiqueta, "op_velocidad_ml")
            tarjeta.add_widget(etiqueta)
            self._opcion_deshabilitada(tarjeta, "op_transformers", False)
            self._opcion_deshabilitada(tarjeta, "op_sarcasmo", False)
            fila_dup = BoxLayout(orientation="horizontal", size_hint_y=None,
                                 height=dp(56), spacing=dp(4))
            self.dup_check = CheckBox(active=False, size_hint_x=None,
                                      width=dp(56), color=AZUL)
            fila_dup.add_widget(self.dup_check)
            etiqueta = _etiqueta_auto(tamano=16, alto_min=52)
            self._registrar(etiqueta, "op_duplicados")
            fila_dup.add_widget(etiqueta)
            tarjeta.add_widget(fila_dup)
            for clave, valor in (("op_umbral_pos", "0.05"),
                                 ("op_umbral_neg", "-0.05"),
                                 ("op_min_chars", "3"),
                                 ("op_min_menciones", "3"),
                                 ("op_clusters", "0"),
                                 ("op_horizonte", "4")):
                fila = BoxLayout(orientation="horizontal", size_hint_y=None,
                                 height=dp(44), spacing=dp(8))
                etiqueta = _etiqueta_auto(tamano=15, color=TINTA_SUAVE,
                                          alto_min=40)
                etiqueta.size_hint_x = 0.78
                self._registrar(etiqueta, clave)
                fila.add_widget(etiqueta)
                valor_label = _etiqueta_auto(valor, tamano=16, alto_min=40)
                valor_label.size_hint_x = 0.22
                fila.add_widget(valor_label)
                tarjeta.add_widget(fila)
            fila_cfg = BoxLayout(orientation="horizontal", size_hint_y=None,
                                 height=dp(54), spacing=dp(8))
            self.boton_aspectos = _boton(fondo=GRIS_BOTON, tinta=TINTA,
                                         alto=54, tamano=14)
            self.boton_aspectos.disabled = True
            self.boton_yaml = _boton(fondo=GRIS_BOTON, tinta=TINTA,
                                     alto=54, tamano=14)
            self.boton_yaml.disabled = True
            fila_cfg.add_widget(self.boton_aspectos)
            fila_cfg.add_widget(self.boton_yaml)
            tarjeta.add_widget(fila_cfg)
            etiqueta = _etiqueta_auto(tamano=13, color=TINTA_SUAVE)
            self._registrar(etiqueta, "nota_opciones_movil")
            tarjeta.add_widget(etiqueta)
            etiqueta = _etiqueta_auto(tamano=14, color=TINTA_SUAVE)
            self._registrar(etiqueta, "extra")
            tarjeta.add_widget(etiqueta)
            self.extra_input = TextInput(multiline=True, size_hint_y=None,
                                         height=dp(64), font_size=sp(14))
            tarjeta.add_widget(self.extra_input)

            # 3 · Ejecución (igual que Windows)
            tarjeta = self._tarjeta(caja)
            self._titulo_seccion(tarjeta, "sec_ejecucion")
            self.boton_run = _boton(fondo=VERDE, alto=68, tamano=19)
            self.boton_run.bind(on_press=self._lanzar)
            tarjeta.add_widget(self.boton_run)
            self.progreso = ProgressBar(max=100, value=0, size_hint_y=None,
                                        height=dp(18))
            tarjeta.add_widget(self.progreso)
            self.estado = _etiqueta_auto(tamano=15, alto_min=30)
            tarjeta.add_widget(self.estado)
            self.boton_test = _boton(fondo=GRIS_BOTON, tinta=TINTA, alto=54)
            self.boton_test.bind(on_press=self._lanzar_selftest)
            tarjeta.add_widget(self.boton_test)

            # 4 · Carpeta de salida (igual que Windows)
            tarjeta = self._tarjeta(caja)
            self._titulo_seccion(tarjeta, "sec_salida")
            self.autosave_check = self._opcion(tarjeta, "op_autosave", True)
            self.word_check = self._opcion(tarjeta, "op_word", True)
            self.png_check = self._opcion(tarjeta, "op_png", True)
            etiqueta = _etiqueta_auto(tamano=15, color=TINTA_SUAVE)
            self._registrar(etiqueta, "guardar_en")
            tarjeta.add_widget(etiqueta)
            self.salida_label = _etiqueta_auto(tamano=14, alto_min=30)
            tarjeta.add_widget(self.salida_label)
            self.boton_examinar_salida = _boton(fondo=GRIS_BOTON,
                                                tinta=TINTA, alto=54)
            self.boton_examinar_salida.bind(
                on_press=self._abrir_selector_carpeta)
            tarjeta.add_widget(self.boton_examinar_salida)
            etiqueta = _etiqueta_auto(tamano=13, color=TINTA_SUAVE)
            self._registrar(etiqueta, "nota_salida")
            tarjeta.add_widget(etiqueta)
            etiqueta = _etiqueta_auto(tamano=13, color=TINTA_SUAVE)
            self._registrar(etiqueta, "nota")
            tarjeta.add_widget(etiqueta)

            # Registro (pestaña «Registro» de Windows, aquí sección)
            tarjeta = self._tarjeta(caja)
            etiqueta = _etiqueta_auto(tamano=17, color=AZUL_OSCURO,
                                      negrita=True, alto_min=30)
            self._registrar(etiqueta, "registro")
            tarjeta.add_widget(etiqueta)
            scroll_log = ScrollView(do_scroll_x=False, size_hint_y=None,
                                    height=dp(300), bar_width=dp(6))
            _fondo(scroll_log, (0.08, 0.10, 0.13, 1), radio=10)
            self.registro_label = Label(
                text="", halign="left", valign="top",
                color=(0.90, 0.95, 0.90, 1), font_size=sp(12),
                size_hint_y=None, padding=(dp(10), dp(10)))
            self.registro_label.bind(
                width=lambda i, w: setattr(i, "text_size", (w - dp(20), None)))
            self.registro_label.bind(texture_size=lambda i, t: setattr(
                i, "height", max(dp(290), t[1] + dp(20))))
            scroll_log.add_widget(self.registro_label)
            tarjeta.add_widget(scroll_log)

            self._aplicar_ajustes()
            self._refrescar_textos()
            self.registro_label.text = texto("bienvenida", self.idioma)
            return raiz

        # ---------- construcción de widgets ----------
        def _tarjeta(self, padre):
            tarjeta = BoxLayout(orientation="vertical", padding=dp(14),
                                spacing=dp(10), size_hint_y=None)
            tarjeta.bind(minimum_height=tarjeta.setter("height"))
            _fondo(tarjeta, TARJETA, radio=14)
            padre.add_widget(tarjeta)
            return tarjeta

        def _titulo_seccion(self, padre, clave):
            etiqueta = _etiqueta_auto(tamano=18, color=AZUL_OSCURO,
                                      negrita=True, alto_min=30)
            self._registrar(etiqueta, clave)
            padre.add_widget(etiqueta)
            return etiqueta

        def _opcion(self, padre, clave, activa):
            fila = BoxLayout(orientation="horizontal", size_hint_y=None,
                             height=dp(56), spacing=dp(4))
            check = CheckBox(active=activa, size_hint_x=None, width=dp(56),
                             color=AZUL)
            fila.add_widget(check)
            etiqueta = _etiqueta_auto(tamano=16, alto_min=52)
            self._registrar(etiqueta, clave)
            fila.add_widget(etiqueta)
            etiqueta.bind(height=lambda _i, h, f=fila: setattr(
                f, "height", max(dp(56), h + dp(8))))
            padre.add_widget(fila)
            return check

        def _opcion_deshabilitada(self, padre, clave, activa):
            fila = BoxLayout(orientation="horizontal", size_hint_y=None,
                             height=dp(56), spacing=dp(4))
            check = CheckBox(active=activa, size_hint_x=None, width=dp(56),
                             color=AZUL, disabled=True)
            fila.add_widget(check)
            etiqueta = _etiqueta_auto(tamano=16, color=TINTA_SUAVE,
                                      alto_min=52)
            self._registrar(etiqueta, clave)
            fila.add_widget(etiqueta)
            etiqueta.bind(height=lambda _i, h, f=fila: setattr(
                f, "height", max(dp(56), h + dp(8))))
            padre.add_widget(fila)
            return check

        def _registrar(self, etiqueta, clave):
            self._etiquetas.setdefault(clave, []).append(etiqueta)

        def _refrescar_textos(self):
            for clave, etiquetas in self._etiquetas.items():
                for etiqueta in etiquetas:
                    etiqueta.text = texto(clave, self.idioma)
            self.boton_anadir_una.text = texto("anadir_red", self.idioma)
            self.boton_varios.text = texto("varios", self.idioma)
            self.boton_editar.text = texto("editar", self.idioma)
            self.boton_quitar.text = texto("quitar", self.idioma)
            self.boton_aspectos.text = texto("op_aspectos", self.idioma)
            self.boton_yaml.text = texto("op_yaml", self.idioma)
            self.boton_run.text = texto("ejecutar", self.idioma)
            self.boton_test.text = texto("selftest", self.idioma)
            self.boton_examinar_salida.text = texto("examinar", self.idioma)
            if self.boton_perm is not None:
                self.boton_perm.text = texto("acceso", self.idioma)
            for codigo, boton in self._botones_idioma.items():
                activo = codigo == self.idioma
                boton.background_color = AZUL if activo else GRIS_BOTON
                boton.color = (1, 1, 1, 1) if activo else TINTA
            self._refrescar_permiso()
            self._refrescar_fuentes()
            self._refrescar_salida()
            if not self._ejecutando:
                self.estado.text = texto("listo", self.idioma)

        def _refrescar_salida(self):
            destino = self._carpeta_salida or DESCARGA_PUBLICA
            self.salida_label.text = os.path.join(
                destino, "Sentimientos_<fecha>")

        def _refrescar_permiso(self):
            if not ES_ANDROID:
                return
            visible = tiene_acceso_amplio() is False
            if self.aviso_permiso is not None:
                self.aviso_permiso.opacity = 1 if visible else 0
                if not visible:
                    self.aviso_permiso.height = 0
            if self.boton_perm is not None:
                self.boton_perm.opacity = 1 if visible else 0
                self.boton_perm.height = dp(56) if visible else 0
                self.boton_perm.disabled = not visible

        def _cambiar_idioma(self, idioma):
            self.idioma = idioma
            self._refrescar_textos()
            self._guardar_ajustes()

        # ---------- fuentes (tabla Red/chat · Archivo · Formato) ----------
        def _refrescar_fuentes(self):
            self.caja_fuentes.clear_widgets()
            if not self.fuentes:
                etiqueta = _etiqueta_auto(tamano=15, color=TINTA_SUAVE,
                                          alto_min=44)
                etiqueta.text = texto("sin_fuentes", self.idioma)
                self.caja_fuentes.add_widget(etiqueta)
            for indice, fuente in enumerate(self.fuentes):
                seleccionada = indice == self._seleccionada
                fila = BoxLayout(orientation="horizontal", padding=dp(10),
                                 spacing=dp(8), size_hint_y=None,
                                 height=dp(64))
                _fondo(fila, (0.82, 0.90, 1.0, 1) if seleccionada
                       else (0.93, 0.96, 1.0, 1), radio=10)
                formato = (os.path.splitext(fuente["ruta"])[1]
                           .lstrip(".").upper() or "—")
                for valor, peso in ((fuente["nombre"], 0.34),
                                    (os.path.basename(fuente["ruta"]), 0.44),
                                    (formato, 0.22)):
                    etiqueta = _etiqueta_auto(valor, tamano=15,
                                              alto_min=44)
                    etiqueta.size_hint_x = peso
                    fila.add_widget(etiqueta)
                boton = Button(background_normal="", background_down="",
                               background_color=(0, 0, 0, 0),
                               size_hint=(1, 1), pos_hint={"x": 0, "y": 0})
                boton.bind(on_press=lambda _b, idx=indice:
                           self._seleccionar(idx))
                # Botón transparente sobre la fila para tocarla entera.
                from kivy.uix.relativelayout import RelativeLayout
                envoltorio = RelativeLayout(size_hint_y=None, height=dp(64))
                fila.size_hint = (1, 1)
                fila.pos_hint = {"x": 0, "y": 0}
                envoltorio.add_widget(fila)
                envoltorio.add_widget(boton)
                self.caja_fuentes.add_widget(envoltorio)
            hay = bool(self.fuentes) and self._seleccionada is not None
            self.boton_editar.disabled = not hay
            self.boton_quitar.disabled = not hay
            self.boton_editar.opacity = 1 if hay else 0.45
            self.boton_quitar.opacity = 1 if hay else 0.45

        def _seleccionar(self, indice):
            self._seleccionada = indice
            self._refrescar_fuentes()

        def _anadir_fuente(self, ruta, nombre="", anonimizar=False,
                           formato="auto"):
            if any(os.path.abspath(f["ruta"]) == os.path.abspath(ruta)
                   for f in self.fuentes):
                return False
            self.fuentes.append({
                "nombre": _nombre_seguro(nombre, ruta), "ruta": ruta,
                "es_wa": es_whatsapp_probable(ruta) or formato == "whatsapp",
                "anonimizar": bool(anonimizar), "formato": formato})
            self._seleccionada = len(self.fuentes) - 1
            return True

        def _quitar_seleccionada(self, *_args):
            if self._seleccionada is not None and self.fuentes:
                self.fuentes.pop(self._seleccionada)
                self._seleccionada = (len(self.fuentes) - 1
                                      if self.fuentes else None)
                self._refrescar_fuentes()

        def _editar_seleccionada(self, *_args):
            if self._seleccionada is not None:
                self._dialogo_fuente(indice=self._seleccionada)

        # ---------- diálogo de fuente (como el de Windows) ----------
        def _dialogo_fuente(self, indice=None, ruta_inicial=""):
            actual = self.fuentes[indice] if indice is not None else None
            estado = {
                "ruta": ruta_inicial or (actual["ruta"] if actual else ""),
                "formato": actual["formato"] if actual else "auto",
                "orden": self.orden,
            }
            contenido = BoxLayout(orientation="vertical", padding=dp(14),
                                  spacing=dp(10))
            _fondo(contenido, FONDO, radio=0)
            popup = Popup(title=texto("dlg_titulo", self.idioma),
                          content=contenido, size_hint=(1, 1),
                          auto_dismiss=False, title_size=sp(17),
                          separator_color=AZUL)
            scroll = ScrollView(do_scroll_x=False, bar_width=dp(6))
            caja = BoxLayout(orientation="vertical", spacing=dp(10),
                             size_hint_y=None)
            caja.bind(minimum_height=caja.setter("height"))
            scroll.add_widget(caja)
            contenido.add_widget(scroll)

            def campo(clave):
                etiqueta = _etiqueta_auto(tamano=15, color=TINTA_SUAVE)
                etiqueta.text = texto(clave, self.idioma)
                caja.add_widget(etiqueta)
                return etiqueta

            campo("dlg_red")
            entrada_nombre = TextInput(
                text=actual["nombre"] if actual else "", multiline=False,
                size_hint_y=None, height=dp(56), font_size=sp(16),
                hint_text="WhatsApp, Instagram, TikTok…")
            caja.add_widget(entrada_nombre)
            campo("dlg_archivo")
            fila_archivo = BoxLayout(orientation="horizontal",
                                     size_hint_y=None, height=dp(56),
                                     spacing=dp(8))
            entrada_ruta = TextInput(text=estado["ruta"], multiline=False,
                                     font_size=sp(14), size_hint_x=0.62)
            boton_examinar = _boton(texto("examinar", self.idioma),
                                    alto=56, tamano=15)
            boton_examinar.size_hint_x = 0.38
            fila_archivo.add_widget(entrada_ruta)
            fila_archivo.add_widget(boton_examinar)
            caja.add_widget(fila_archivo)
            campo("dlg_formato")
            boton_formato = _boton(fondo=GRIS_BOTON, tinta=TINTA, alto=56,
                                   tamano=15)
            caja.add_widget(boton_formato)
            for clave in ("dlg_hoja", "dlg_col_texto", "dlg_col_fecha",
                          "dlg_col_autor"):
                campo(clave)
                auto = _etiqueta_auto(tamano=15, color=TINTA_SUAVE,
                                      alto_min=30)
                auto.text = texto("dlg_automatica", self.idioma)
                caja.add_widget(auto)
            campo("dlg_orden")
            fila_orden = BoxLayout(orientation="horizontal",
                                   size_hint_y=None, height=dp(66),
                                   spacing=dp(8))
            botones_orden = {}
            for codigo, nombre in (("auto", "Automático / Automatic"),
                                   ("dmy", "Día/Mes/Año"),
                                   ("mdy", "Mes/Día/Año")):
                boton = _boton(nombre, alto=66, tamano=13)
                botones_orden[codigo] = boton
                fila_orden.add_widget(boton)
            caja.add_widget(fila_orden)
            fila_anon = BoxLayout(orientation="horizontal", size_hint_y=None,
                                  height=dp(56), spacing=dp(4))
            anon_check = CheckBox(
                active=bool(actual and actual["anonimizar"]),
                size_hint_x=None, width=dp(56), color=AZUL)
            fila_anon.add_widget(anon_check)
            etiqueta = _etiqueta_auto(tamano=16, alto_min=52)
            etiqueta.text = texto("anonimizar", self.idioma)
            fila_anon.add_widget(etiqueta)
            caja.add_widget(fila_anon)
            pista = _etiqueta_auto(tamano=14, color=AZUL_OSCURO)
            pista.text = texto("dlg_pista", self.idioma)
            caja.add_widget(pista)
            vista_previa = _etiqueta_auto(tamano=15, color=VERDE,
                                          alto_min=30)
            caja.add_widget(vista_previa)

            formatos = [("auto", "dlg_fmt_auto"),
                        ("whatsapp", "dlg_fmt_whatsapp"),
                        ("tabla", "dlg_fmt_tabla"),
                        ("texto", "dlg_fmt_texto")]

            def pintar():
                boton_formato.text = texto(
                    dict(formatos)[estado["formato"]], self.idioma)
                for codigo, boton in botones_orden.items():
                    activo = codigo == estado["orden"]
                    boton.background_color = AZUL if activo else GRIS_BOTON
                    boton.color = (1, 1, 1, 1) if activo else TINTA
                ruta = entrada_ruta.text.strip()
                if ruta and os.path.isfile(ruta):
                    vista_previa.text = (
                        f"{os.path.basename(ruta)} · "
                        f"{tamano_legible(os.path.getsize(ruta))} · "
                        f"{'WhatsApp' if es_whatsapp_probable(ruta) else texto('es_red', self.idioma)}")
                elif ruta:
                    vista_previa.text = texto("no_existe", self.idioma)
                else:
                    vista_previa.text = ""

            def alternar_formato(*_a):
                codigos = [c for c, _k in formatos]
                estado["formato"] = codigos[
                    (codigos.index(estado["formato"]) + 1) % len(codigos)]
                pintar()

            boton_formato.bind(on_press=alternar_formato)
            for codigo, boton in botones_orden.items():
                boton.bind(on_press=lambda _b, c=codigo: (
                    estado.update(orden=c), pintar()))
            entrada_ruta.bind(text=lambda *_a: pintar())

            def examinar(*_a):
                def elegido(ruta):
                    entrada_ruta.text = ruta
                    if not entrada_nombre.text.strip():
                        entrada_nombre.text = nombre_fuente_automatico(ruta)
                    pintar()
                self._abrir_selector(al_elegir=elegido)

            boton_examinar.bind(on_press=examinar)

            fila_pie = BoxLayout(orientation="horizontal", size_hint_y=None,
                                 height=dp(64), spacing=dp(8))
            boton_cancelar = _boton(texto("cancelar", self.idioma),
                                    fondo=GRIS_BOTON, tinta=TINTA, alto=64)
            boton_cancelar.bind(on_press=popup.dismiss)
            boton_aceptar = _boton(texto("aceptar", self.idioma),
                                   fondo=VERDE, alto=64, tamano=17)
            fila_pie.add_widget(boton_cancelar)
            fila_pie.add_widget(boton_aceptar)
            contenido.add_widget(fila_pie)

            def aceptar(*_a):
                ruta = resolver_archivo(entrada_ruta.text,
                                        _carpeta_descargas())
                if not ruta:
                    vista_previa.text = texto("no_existe", self.idioma)
                    return
                self.orden = estado["orden"]
                datos = {
                    "nombre": _nombre_seguro(entrada_nombre.text, ruta),
                    "ruta": ruta,
                    "es_wa": (es_whatsapp_probable(ruta)
                              or estado["formato"] == "whatsapp"),
                    "anonimizar": bool(anon_check.active),
                    "formato": estado["formato"]}
                if indice is not None:
                    self.fuentes[indice] = datos
                    self._seleccionada = indice
                else:
                    self.fuentes.append(datos)
                    self._seleccionada = len(self.fuentes) - 1
                popup.dismiss()
                self._refrescar_fuentes()
                self._guardar_ajustes()

            boton_aceptar.bind(on_press=aceptar)
            pintar()
            popup.open()

        # ---------- selector de archivos navegable ----------
        def _abrir_selector(self, *_args, al_elegir=None):
            self._sel_al_elegir = al_elegir
            self._sel_modo_carpeta = False
            self._sel_carpeta = (DESCARGA_PUBLICA
                                 if os.path.isdir(DESCARGA_PUBLICA)
                                 else RAIZ_ALMACENAMIENTO)
            self._sel_marcados = set()
            self._crear_selector()

        def _abrir_selector_carpeta(self, *_args):
            self._sel_al_elegir = None
            self._sel_modo_carpeta = True
            self._sel_carpeta = (self._carpeta_salida or DESCARGA_PUBLICA)
            if not os.path.isdir(self._sel_carpeta):
                self._sel_carpeta = RAIZ_ALMACENAMIENTO
            self._sel_marcados = set()
            self._crear_selector()

        def _crear_selector(self):
            contenido = BoxLayout(orientation="vertical", padding=dp(12),
                                  spacing=dp(10))
            _fondo(contenido, FONDO, radio=0)
            titulo = texto("sel_carpeta_titulo" if self._sel_modo_carpeta
                           else "sel_titulo", self.idioma)
            self._sel_popup = Popup(
                title=titulo, content=contenido,
                size_hint=(1, 1), auto_dismiss=False,
                title_size=sp(17), separator_color=AZUL)

            fila_accesos = BoxLayout(orientation="horizontal",
                                     size_hint_y=None, height=dp(66),
                                     spacing=dp(6))
            for clave, ruta in accesos_directos():
                boton = _boton(texto(clave, self.idioma), fondo=GRIS_BOTON,
                               tinta=TINTA, alto=66, tamano=13)
                boton.bind(on_press=lambda _b, r=ruta: self._sel_ir(r))
                fila_accesos.add_widget(boton)
            contenido.add_widget(fila_accesos)

            if ES_ANDROID:
                self._sel_aviso = _etiqueta_auto(
                    tamano=14, color=AMBAR_TINTA, alto_min=10)
                _fondo(self._sel_aviso, AMBAR_FONDO, radio=8)
                contenido.add_widget(self._sel_aviso)
                self._sel_boton_perm = _boton(
                    texto("acceso", self.idioma), fondo=VERDE, alto=56)
                self._sel_boton_perm.bind(
                    on_press=lambda *_: abrir_ajuste_todos_archivos())
                contenido.add_widget(self._sel_boton_perm)
            else:
                self._sel_aviso = None
                self._sel_boton_perm = None

            fila_ruta = BoxLayout(orientation="horizontal", size_hint_y=None,
                                  height=dp(54), spacing=dp(8))
            self._sel_boton_subir = _boton(
                texto("subir", self.idioma), fondo=AZUL, alto=54, tamano=15)
            self._sel_boton_subir.size_hint_x = 0.38
            self._sel_boton_subir.bind(on_press=lambda *_: self._sel_ir(
                carpeta_padre(self._sel_carpeta)))
            fila_ruta.add_widget(self._sel_boton_subir)
            self._sel_ruta_label = _etiqueta_auto(tamano=14,
                                                  color=TINTA_SUAVE,
                                                  alto_min=54)
            fila_ruta.add_widget(self._sel_ruta_label)
            contenido.add_widget(fila_ruta)

            scroll = ScrollView(do_scroll_x=False, bar_width=dp(6))
            self._sel_lista = BoxLayout(orientation="vertical",
                                        spacing=dp(8), size_hint_y=None)
            self._sel_lista.bind(
                minimum_height=self._sel_lista.setter("height"))
            scroll.add_widget(self._sel_lista)
            contenido.add_widget(scroll)

            fila_pie = BoxLayout(orientation="horizontal", size_hint_y=None,
                                 height=dp(64), spacing=dp(8))
            boton_cancelar = _boton(texto("cancelar", self.idioma),
                                    fondo=GRIS_BOTON, tinta=TINTA, alto=64)
            boton_cancelar.size_hint_x = 0.36
            boton_cancelar.bind(on_press=self._sel_popup.dismiss)
            self._sel_boton_anadir = _boton(fondo=VERDE, alto=64, tamano=16)
            self._sel_boton_anadir.bind(on_press=self._sel_confirmar)
            fila_pie.add_widget(boton_cancelar)
            fila_pie.add_widget(self._sel_boton_anadir)
            contenido.add_widget(fila_pie)

            self._sel_pintar()
            self._sel_popup.open()

        def _sel_ir(self, ruta):
            self._sel_carpeta = ruta
            self._sel_pintar()

        def _sel_pintar(self):
            sin_permiso = tiene_acceso_amplio() is False
            if self._sel_aviso is not None:
                self._sel_aviso.text = (texto("sin_permiso", self.idioma)
                                        if sin_permiso else "")
                self._sel_aviso.opacity = 1 if sin_permiso else 0
                if not sin_permiso:
                    self._sel_aviso.height = 0
            if self._sel_boton_perm is not None:
                self._sel_boton_perm.opacity = 1 if sin_permiso else 0
                self._sel_boton_perm.height = dp(56) if sin_permiso else 0
                self._sel_boton_perm.disabled = not sin_permiso
            self._sel_ruta_label.text = self._sel_carpeta
            en_raiz = (os.path.normpath(self._sel_carpeta)
                       == os.path.normpath(RAIZ_ALMACENAMIENTO))
            self._sel_boton_subir.disabled = en_raiz
            self._sel_boton_subir.opacity = 0.45 if en_raiz else 1
            self._sel_lista.clear_widgets()
            listado = listar_carpeta(self._sel_carpeta)
            if listado["error"]:
                etiqueta = _etiqueta_auto(tamano=16, color=ROJO,
                                          alto_min=60)
                etiqueta.text = texto("sin_acceso_carpeta", self.idioma)
                self._sel_lista.add_widget(etiqueta)
            elif not listado["carpetas"] and (
                    self._sel_modo_carpeta or not listado["archivos"]):
                etiqueta = _etiqueta_auto(tamano=16, color=TINTA_SUAVE,
                                          alto_min=60)
                etiqueta.text = texto("carpeta_vacia", self.idioma)
                self._sel_lista.add_widget(etiqueta)
            for nombre in listado["carpetas"]:
                boton = _boton(f"[carpeta]  {nombre}   ›", fondo=TARJETA,
                               tinta=TINTA, alto=60, tamano=17,
                               negrita=False)
                boton.halign = "left"
                ruta = os.path.join(self._sel_carpeta, nombre)
                boton.bind(on_press=lambda _b, r=ruta: self._sel_ir(r))
                self._sel_lista.add_widget(boton)
            if not self._sel_modo_carpeta:
                ya = {os.path.abspath(f["ruta"]) for f in self.fuentes}
                for nombre, tamano in listado["archivos"]:
                    ruta = os.path.join(self._sel_carpeta, nombre)
                    marcado = ruta in self._sel_marcados
                    anadido = os.path.abspath(ruta) in ya
                    marca = "[x]" if marcado else ("[ok]" if anadido
                                                   else "[ ]")
                    sufijo = (f"  ({texto('ya_anadido', self.idioma)})"
                              if anadido and not marcado else "")
                    boton = _boton(
                        f"{marca}  {nombre}\n      "
                        f"{tamano_legible(tamano)}{sufijo}",
                        fondo=(0.85, 0.94, 0.88, 1) if marcado else TARJETA,
                        tinta=TINTA, alto=64, tamano=16, negrita=False)
                    boton.halign = "left"
                    boton.bind(on_press=lambda _b, r=ruta:
                               self._sel_alternar(r))
                    self._sel_lista.add_widget(boton)
            self._sel_actualizar_pie()

        def _sel_alternar(self, ruta):
            if self._sel_al_elegir is not None:
                self._sel_popup.dismiss()
                self._sel_al_elegir(ruta)
                return
            if ruta in self._sel_marcados:
                self._sel_marcados.discard(ruta)
            else:
                self._sel_marcados.add(ruta)
            self._sel_pintar()

        def _sel_actualizar_pie(self):
            if self._sel_modo_carpeta:
                self._sel_boton_anadir.text = texto("usar_carpeta",
                                                    self.idioma)
                self._sel_boton_anadir.disabled = False
                self._sel_boton_anadir.opacity = 1
                return
            n = len(self._sel_marcados)
            self._sel_boton_anadir.text = (
                f"{texto('anadir_sel', self.idioma)} ({n})")
            self._sel_boton_anadir.disabled = n == 0
            self._sel_boton_anadir.opacity = 1 if n else 0.45

        def _sel_confirmar(self, *_args):
            if self._sel_modo_carpeta:
                self._carpeta_salida = self._sel_carpeta
                self._sel_popup.dismiss()
                self._refrescar_salida()
                self._guardar_ajustes()
                return
            for ruta in sorted(self._sel_marcados):
                self._anadir_fuente(ruta)
            self._sel_marcados = set()
            self._sel_popup.dismiss()
            self._refrescar_fuentes()


        # ---------- ajustes (sin contenidos de archivos) ----------
        def _ruta_ajustes(self):
            return os.path.join(self.work_dir, "ajustes_android.json")

        def _cargar_ajustes(self):
            self._ajustes = {}
            try:
                with open(self._ruta_ajustes(), encoding="utf-8") as f:
                    datos = json.load(f)
                if isinstance(datos, dict):
                    self._ajustes = datos
            except Exception:
                self._ajustes = {}
            if self._ajustes.get("idioma") in ("es", "en", "bilingue"):
                self.idioma = self._ajustes["idioma"]
            if self._ajustes.get("orden") in ("auto", "dmy", "mdy"):
                self.orden = self._ajustes["orden"]

        def _aplicar_ajustes(self):
            self.dup_check.active = bool(self._ajustes.get("duplicados"))
            self.autosave_check.active = bool(
                self._ajustes.get("autosave", True))
            self.word_check.active = bool(self._ajustes.get("word", True))
            self.png_check.active = bool(self._ajustes.get("png", True))
            self._carpeta_salida = str(self._ajustes.get("salida", ""))
            self.extra_input.text = str(self._ajustes.get("extra", ""))

        def _guardar_ajustes(self):
            if not hasattr(self, "extra_input"):
                return
            datos = {"idioma": self.idioma, "orden": self.orden,
                     "duplicados": bool(self.dup_check.active),
                     "autosave": bool(self.autosave_check.active),
                     "word": bool(self.word_check.active),
                     "png": bool(self.png_check.active),
                     "salida": self._carpeta_salida,
                     "extra": self.extra_input.text.strip()}
            try:
                with open(self._ruta_ajustes(), "w", encoding="utf-8") as f:
                    json.dump(datos, f, ensure_ascii=False, indent=2)
            except Exception:
                pass

        # ---------- ciclo de vida / permisos ----------
        def on_start(self):
            if not ES_ANDROID:
                return
            # READ/WRITE_EXTERNAL_STORAGE solo existen hasta API 32; en
            # API 33+ el acceso amplio es MANAGE_EXTERNAL_STORAGE y se
            # concede en Ajustes (botón en la interfaz).
            try:
                from jnius import autoclass
                sdk = autoclass("android.os.Build$VERSION").SDK_INT
            except Exception:
                sdk = 34
            if sdk <= 32:
                try:
                    from android.permissions import (Permission,
                                                     request_permissions)
                    request_permissions(
                        [Permission.READ_EXTERNAL_STORAGE,
                         Permission.WRITE_EXTERNAL_STORAGE],
                        lambda *_: Clock.schedule_once(
                            lambda _dt: self._refrescar_permiso(), 0))
                except Exception:
                    pass
            self._refrescar_permiso()

        def on_pause(self):
            return True

        def on_resume(self):
            # Al volver de Ajustes puede haberse concedido el acceso.
            self._refrescar_permiso()
            if hasattr(self, "_sel_popup") and self._sel_popup.parent:
                self._sel_pintar()

        def _wake_lock(self, activar):
            if not ES_ANDROID:
                return
            try:
                from jnius import autoclass
                actividad = autoclass("org.kivy.android.PythonActivity").mActivity
                contexto = autoclass("android.content.Context")
                gestor = actividad.getSystemService(contexto.POWER_SERVICE)
                if activar:
                    if self._wl is None:
                        power = autoclass("android.os.PowerManager")
                        self._wl = gestor.newWakeLock(
                            power.PARTIAL_WAKE_LOCK, "sentimientos:analisis")
                        self._wl.acquire()
                elif self._wl is not None:
                    self._wl.release()
                    self._wl = None
            except Exception:
                pass

        # ---------- ejecución ----------
        def _lanzar(self, *_args):
            if self._ejecutando:
                return
            if not self.fuentes:
                self.estado.text = texto("falta_entrada", self.idioma)
                return
            self._guardar_ajustes()
            avisos = preflight_fuentes(
                [(f["nombre"], f["ruta"]) for f in self.fuentes])
            import importlib.util
            sin_word = not self.word_check.active
            if self.word_check.active and \
                    importlib.util.find_spec("docx") is None:
                sin_word = True
                avisos.append(("preflight_word", ""))
            if avisos:
                self._registro = RegistroSeguro()
                for clave, detalle in avisos:
                    self._registro.write(
                        "⚠️ " + texto(clave, self.idioma) + " " + detalle + "\n")
                self.registro_label.text = self._registro.cola()
                if any(c == "preflight_falta" for c, _d in avisos):
                    self.estado.text = texto("errores", self.idioma)
                    return
            sello = datetime.now().strftime("%Y%m%d_%H%M%S")
            salida = os.path.join(self.work_dir, "resultados",
                                  "Sentimientos_" + sello)
            os.makedirs(salida, exist_ok=True)
            extra = self.extra_input.text.strip()
            if self.dup_check.active:
                extra = (extra + " --sin-duplicados").strip()
            if not self.png_check.active:
                extra = (extra + " --sin-png").strip()
            args = construir_argumentos(
                fuentes=[(f["nombre"], f["ruta"], f["es_wa"])
                         for f in self.fuentes],
                anonimizar=any(f["anonimizar"] for f in self.fuentes),
                orden_fecha=self.orden, salida=salida,
                extra=extra, sin_word=sin_word)
            self._ejecutar(args, salida)

        def _lanzar_selftest(self, *_args):
            if self._ejecutando:
                return
            self._guardar_ajustes()
            sello = datetime.now().strftime("%Y%m%d_%H%M%S")
            salida = os.path.join(self.work_dir, "resultados",
                                  "Sentimientos_selftest_" + sello)
            os.makedirs(salida, exist_ok=True)
            self._ejecutar(["--selftest"], salida)

        def _ejecutar(self, args_script, salida):
            self._ejecutando = True
            self.boton_run.disabled = True
            self.boton_test.disabled = True
            if not self._registro.completo().strip():
                self._registro = RegistroSeguro()
            self.estado.text = texto("ejecutando", self.idioma)
            self.registro_label.text = ""
            self._wake_lock(True)
            self._evento_poll = Clock.schedule_interval(
                self._pintar_progreso, 1.0)
            hilo = threading.Thread(target=self._trabajo,
                                    args=(args_script, salida), daemon=True)
            hilo.start()

        def _pintar_progreso(self, *_args):
            self.registro_label.text = self._registro.cola()
            self.progreso.value = (self.progreso.value + 4) % 100

        def _trabajo(self, args_script, salida):
            rc = 0
            argv_anterior = sys.argv[:]
            cwd_anterior = os.getcwd()
            try:
                os.chdir(self.work_dir)
                for var, sub in (("MPLCONFIGDIR", ".mplconfig"),
                                 ("TMPDIR", "tmp"), ("HOME", "")):
                    destino = os.path.join(self.work_dir, sub) if sub \
                        else self.work_dir
                    os.makedirs(destino, exist_ok=True)
                    os.environ[var] = destino
                sys.argv = ["sentimientos.py"] + list(args_script)
                with contextlib.redirect_stdout(self._registro), \
                        contextlib.redirect_stderr(self._registro):
                    try:
                        runpy.run_path(SCRIPT, run_name="__main__")
                    except SystemExit as exc:
                        if isinstance(exc.code, str) and exc.code:
                            self._registro.write("❌ " + exc.code + "\n")
                        rc = exc.code if isinstance(exc.code, int) else (
                            0 if exc.code is None else 1)
            except Exception:
                traceback.print_exc(file=self._registro)
                rc = rc or 1
            finally:
                sys.argv = argv_anterior
                try:
                    os.chdir(cwd_anterior)
                except Exception:
                    pass
                self._wake_lock(False)
                Clock.schedule_once(
                    lambda _dt: self._terminado(rc, salida), 0)

        def _terminado(self, rc, salida):
            if self._evento_poll is not None:
                self._evento_poll.cancel()
                self._evento_poll = None
            self._ejecutando = False
            self.progreso.value = 100 if rc == 0 else 0
            self.boton_run.disabled = False
            self.boton_test.disabled = False
            try:
                with open(os.path.join(salida, "log_consola.txt"), "w",
                          encoding="utf-8") as f:
                    f.write(self._registro.completo())
            except Exception:
                pass
            destino = (self._copiar_a_descargas(salida)
                       if self.autosave_check.active else None)
            estado = texto("terminado" if rc == 0 else "errores", self.idioma)
            estado += f" (rc={rc})"
            if rc != 0:
                detalle = ultimo_error(self._registro.completo())
                if detalle:
                    estado += "\n" + texto("error_real", self.idioma) \
                        + " " + detalle
                estado += "\n" + texto("registro_completo", self.idioma)
            if destino:
                estado += "\n" + texto("resultados", self.idioma) + "\n" + destino
            else:
                estado += "\n" + texto("sin_descargas", self.idioma)
                estado += "\n" + salida
            self.estado.text = estado
            self.registro_label.text = self._registro.cola(20000)

        def _copiar_a_descargas(self, salida):
            base = self._carpeta_salida or _carpeta_descargas()
            if not base:
                return None
            destino = os.path.join(base, os.path.basename(salida))
            if os.path.abspath(destino) == os.path.abspath(salida):
                return destino
            try:
                if os.path.exists(destino):
                    destino += "_" + datetime.now().strftime("%H%M%S")
                shutil.copytree(salida, destino)
                return destino
            except Exception:
                return None


if __name__ == "__main__":
    if not KIVY_OK:
        raise SystemExit("Kivy no está instalado / Kivy is not installed")
    SentimientosApp().run()
