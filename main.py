# -*- coding: utf-8 -*-
"""
Lanzador Android del pipeline bibliométrico v3.39.6.
Android launcher for the bibliometric pipeline v3.39.6.

La interfaz es Kivy, responsive y con selector ES / EN / bilingüe en vivo.
El análisis se ejecuta en un hilo llamando a pipeline.py con los mismos
argumentos CLI que en escritorio; no se modifica el código del pipeline.
Las claves API se pasan por variables de entorno, nunca por argv ni se
guardan en disco.
"""
import os
import sys

# Antes de importar Kivy / matplotlib.
os.environ.setdefault("KIVY_NO_ARGS", "1")
os.environ.setdefault("MPLBACKEND", "Agg")
os.environ.setdefault("BIBLIO_NO_PROMPT", "1")

import contextlib
import json
import runpy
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
PIPELINE = os.path.join(APP_DIR, "pipeline.py")
DESCARGA_PUBLICA = "/storage/emulated/0/Download"

TEXTOS = {
    "titulo": ("Biblio Pipeline · Analizador bibliométrico",
               "Biblio Pipeline · Bibliometric analyser"),
    "idioma": ("Idioma", "Language"),
    "url": ("URL de búsqueda (OpenAlex u otro buscador académico):",
            "Search URL (OpenAlex or another academic search engine):"),
    "archivo": ("Archivo CSV/XLSX/TXT en Descargas (nombre o ruta, opcional):",
                "CSV/XLSX/TXT file in Downloads (name or path, optional):"),
    "buscar": ("Buscar en Descargas", "Search Downloads"),
    "correo": ("Correo para OpenAlex/Unpaywall/Crossref (opcional):",
               "Email for OpenAlex/Unpaywall/Crossref (optional):"),
    "clave_openalex": ("Clave API de OpenAlex (opcional, no se guarda):",
                       "OpenAlex API key (optional, not saved):"),
    "clave_altmetric": ("Clave API de Altmetric (opcional, no se guarda):",
                        "Altmetric API key (optional, not saved):"),
    "modo": ("Análisis con:", "Analysis based on:"),
    "modo_csv": ("Metadatos + comparativa PDF", "Metadata + PDF comparison"),
    "modo_ambos": ("Ambos (completo)", "Both (full)"),
    "modo_pdf": ("Solo PDF", "PDF only"),
    "descargar": ("Descargar PDF de acceso abierto",
                  "Download open-access PDFs"),
    "ejecutar": ("Ejecutar análisis", "Run analysis"),
    "selftest": ("Autoprueba", "Self-test"),
    "acceso": ("Dar acceso a archivos (Descargas)",
               "Grant file access (Downloads)"),
    "listo": ("Listo. Los resultados se copiarán a Descargas/Biblio_…",
              "Ready. Results will be copied to Download/Biblio_…"),
    "ejecutando": ("Ejecutando… no cierres la app.",
                   "Running… do not close the app."),
    "falta_entrada": ("Escribe una URL o el nombre de un archivo de Descargas.",
                      "Enter a URL or the name of a file in Downloads."),
    "no_existe": ("No se encontró el archivo indicado en Descargas.",
                  "The specified file was not found in Downloads."),
    "terminado": ("Terminado correctamente.", "Finished successfully."),
    "errores": ("Terminó con errores; revisa el registro.",
                "Finished with errors; check the log."),
    "resultados": ("Resultados en:", "Results in:"),
    "sin_descargas": ("No se pudo copiar a Descargas; los resultados quedan en la carpeta privada de la app. Concede «Todos los archivos» y repite la copia ejecutando de nuevo.",
                      "Could not copy to Downloads; results remain in the app private folder. Grant “All files access” and run again to copy them."),
    "registro": ("Registro:", "Log:"),
    "sin_archivos": ("No se encontraron CSV/XLSX/TXT en Descargas (o falta el permiso).",
                     "No CSV/XLSX/TXT files were found in Downloads (or permission is missing)."),
    "elegir_archivo": ("Elige un archivo", "Choose a file"),
    "cerrar": ("Cerrar", "Close"),
    "extra": ("Opciones avanzadas (argumentos CLI del pipeline, opcional; ej.: --cluster-k 5):",
              "Advanced options (pipeline CLI arguments, optional; e.g. --cluster-k 5):"),
    "definiciones": ("Definiciones del concepto (opcional, una por línea; [es]/[en] al inicio):",
                      "Concept definitions (optional, one per line; [es]/[en] prefix):"),
    "emb_proveedor": ("Embeddings · proveedor (auto = defecto del pipeline):",
                      "Embeddings · provider (auto = pipeline default):"),
    "emb_modelo": ("Embeddings · modelo (opcional; vacío = modelo del proveedor):",
                   "Embeddings · model (optional; empty = provider model):"),
    "emb_pais": ("Embeddings · país ISO de 2 letras (opcional; ej. CU):",
                 "Embeddings · 2-letter ISO country (optional; e.g. CU):"),
    "emb_clave": ("Clave API de embeddings (opcional, enmascarada, no se guarda):",
                  "Embeddings API key (optional, masked, not saved):"),
    "nota_emb": ("Nota embeddings: selector simple (sin ventana por país ni prueba de conexión de escritorio). Ollama/LM Studio apuntan a localhost = este dispositivo; para un servidor en tu red usa Opciones avanzadas (--embeddings-ollama-url). Sin vía disponible, el pipeline degrada a TF-IDF y lo declara.",
                 "Embeddings note: simple selector (no desktop country window or connection test). Ollama/LM Studio point to localhost = this device; for a server on your network use Advanced options (--embeddings-ollama-url). With no route available, the pipeline falls back to TF-IDF and states it."),
    "nota_clustering": ("Nota móvil: sin scikit-learn se omiten clustering/KMeans/MDS; el pipeline lo declara en el informe.",
                        "Mobile note: without scikit-learn, clustering/KMeans/MDS are skipped; the pipeline states this in the report."),
}

# Proveedores de embeddings (v3.39.6): selector simple móvil. La ventana
# completa por país de escritorio degrada aquí a proveedor/modelo/país/
# clave enmascarada; la clave va por EMBEDDINGS_API_KEY, nunca por argv
# ni se guarda. "auto" = defecto del pipeline; "ninguno" = sin densos.
# Embeddings providers (v3.39.6): simple mobile selector. The full
# desktop country window degrades here to provider/model/country/masked
# key; the key travels via EMBEDDINGS_API_KEY, never argv, never saved.
PROVEEDORES_EMB = ["auto", "ninguno", "ollama", "lmstudio", "openai",
                   "gemini", "mistral", "cohere", "voyage", "jina",
                   "together", "openrouter", "huggingface", "personalizado"]


def texto(clave, idioma="bilingue"):
    """Devuelve un texto de interfaz en es, en o bilingüe."""
    es, en = TEXTOS[clave]
    if idioma == "es":
        return es
    if idioma == "en":
        return en
    return f"{es} / {en}"


def construir_argumentos(url="", archivo="", idioma="bilingue", modo="csv",
                         descargar_pdfs=True, correo="", salida="", extra="",
                         emb_proveedor="auto", emb_modelo="", emb_pais="",
                         definiciones=""):
    """Argumentos CLI del pipeline. Las claves API no van aquí."""
    args = []
    archivo = (archivo or "").strip()
    url = (url or "").replace("\r", "").replace("\n", "").strip()
    if archivo:
        args.append(archivo)
    if url:
        args += ["--url", url]
    args += ["--idioma", idioma if idioma in ("es", "en", "bilingue") else "bilingue"]
    args += ["--analisis-con", modo if modo in ("csv", "ambos", "pdf") else "csv"]
    args.append("--descargar-pdfs" if descargar_pdfs else "--no-descargar-pdfs")
    args.append("--no-pedir-clave")
    if (correo or "").strip():
        args += ["--pdf-email", correo.strip()]
    if salida:
        args += ["--output", salida]
    prov = (emb_proveedor or "auto").strip().lower()
    if prov == "ninguno":
        args += ["--embeddings", "ninguno"]
    elif prov in PROVEEDORES_EMB and prov != "auto":
        args += ["--embeddings-proveedor", prov]
    if (emb_modelo or "").strip():
        args += ["--embeddings-modelo", emb_modelo.strip()]
    pais = (emb_pais or "").strip().upper()
    if len(pais) == 2 and pais.isalpha():
        args += ["--embeddings-pais", pais]
    for linea in (definiciones or "").splitlines():
        if linea.strip():
            args += ["--definicion", linea.strip()]
    if (extra or "").strip():
        import shlex
        args += shlex.split(extra.strip())
    return args


def resolver_archivo(nombre, carpeta_descargas=None):
    """Resuelve un nombre de archivo contra Descargas; '' si no existe."""
    nombre = (nombre or "").strip().strip('"').strip("'")
    if not nombre:
        return ""
    if os.path.isfile(nombre):
        return os.path.abspath(nombre)
    if carpeta_descargas:
        candidato = os.path.join(carpeta_descargas, nombre)
        if os.path.isfile(candidato):
            return candidato
        # Solo el nombre base, por si el usuario pegó una ruta de otro equipo.
        candidato = os.path.join(carpeta_descargas, os.path.basename(nombre))
        if os.path.isfile(candidato):
            return candidato
    return ""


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
            texto_total = self._parcial + str(datos)
            partes = texto_total.split("\n")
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
            candidatas.append(os.path.join(primary_external_storage_path(), "Download"))
        except Exception:
            pass
    candidatas.append(DESCARGA_PUBLICA)
    for carpeta in candidatas:
        try:
            os.makedirs(carpeta, exist_ok=True)
            prueba = os.path.join(carpeta, ".prueba_biblio")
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
    from kivy.metrics import dp, sp
    from kivy.uix.boxlayout import BoxLayout
    from kivy.uix.button import Button
    from kivy.uix.checkbox import CheckBox
    from kivy.uix.label import Label
    from kivy.uix.popup import Popup
    from kivy.uix.scrollview import ScrollView
    from kivy.uix.spinner import Spinner
    from kivy.uix.textinput import TextInput
    KIVY_OK = True
except Exception:  # permite importar las funciones puras en pruebas de escritorio
    KIVY_OK = False


if KIVY_OK:

    class BiblioApp(App):
        title = "Biblio Pipeline"

        def build(self):
            Window.clearcolor = (1, 1, 1, 1)
            self.work_dir = self.user_data_dir
            os.makedirs(self.work_dir, exist_ok=True)
            self.idioma = "bilingue"
            self.modo = "csv"
            self._ejecutando = False
            self._wl = None
            self._evento_poll = None
            self._registro = RegistroSeguro()
            self._etiquetas = {}
            self._cargar_ajustes()

            raiz = ScrollView(do_scroll_x=False, do_scroll_y=True)
            caja = BoxLayout(orientation="vertical", padding=dp(14),
                             spacing=dp(9), size_hint_y=None)
            caja.bind(minimum_height=caja.setter("height"))
            raiz.add_widget(caja)

            self._titulo = self._etiqueta(caja, "titulo", alto=34, negrita=True)
            self._etiqueta(caja, "idioma", alto=24)
            fila_idioma = BoxLayout(orientation="horizontal", size_hint_y=None,
                                    height=dp(46), spacing=dp(6))
            self._botones_idioma = {}
            for codigo, nombre in (("es", "Español"), ("en", "English"),
                                   ("bilingue", "ES + EN")):
                boton = Button(text=nombre, font_size=sp(15),
                               on_press=lambda _b, c=codigo: self._cambiar_idioma(c))
                self._botones_idioma[codigo] = boton
                fila_idioma.add_widget(boton)
            caja.add_widget(fila_idioma)

            self._etiqueta(caja, "url", alto=40)
            self.url_input = TextInput(multiline=True, size_hint_y=None,
                                       height=dp(92), font_size=sp(15))
            caja.add_widget(self.url_input)

            self._etiqueta(caja, "archivo", alto=40)
            self.archivo_input = TextInput(multiline=False, size_hint_y=None,
                                           height=dp(46), font_size=sp(15))
            caja.add_widget(self.archivo_input)
            self.boton_buscar = Button(size_hint_y=None, height=dp(46),
                                       font_size=sp(15),
                                       on_press=self._buscar_archivo)
            caja.add_widget(self.boton_buscar)

            self._etiqueta(caja, "correo", alto=40)
            self.correo_input = TextInput(multiline=False, size_hint_y=None,
                                          height=dp(46), font_size=sp(15))
            caja.add_widget(self.correo_input)
            self._etiqueta(caja, "clave_openalex", alto=40)
            self.clave_openalex_input = TextInput(
                multiline=False, password=True, size_hint_y=None,
                height=dp(46), font_size=sp(15))
            caja.add_widget(self.clave_openalex_input)
            self._etiqueta(caja, "clave_altmetric", alto=40)
            self.clave_altmetric_input = TextInput(
                multiline=False, password=True, size_hint_y=None,
                height=dp(46), font_size=sp(15))
            caja.add_widget(self.clave_altmetric_input)

            self._etiqueta(caja, "modo", alto=24)
            fila_modo = BoxLayout(orientation="horizontal", size_hint_y=None,
                                  height=dp(58), spacing=dp(6))
            self._botones_modo = {}
            for codigo in ("csv", "ambos", "pdf"):
                boton = Button(font_size=sp(13),
                               on_press=lambda _b, c=codigo: self._cambiar_modo(c))
                self._botones_modo[codigo] = boton
                fila_modo.add_widget(boton)
            caja.add_widget(fila_modo)

            fila_pdf = BoxLayout(orientation="horizontal", size_hint_y=None,
                                 height=dp(46), spacing=dp(6))
            self.pdf_check = CheckBox(active=True, size_hint_x=None, width=dp(46))
            fila_pdf.add_widget(self.pdf_check)
            self._etiqueta_en(fila_pdf, "descargar", alto=46)
            caja.add_widget(fila_pdf)

            self._etiqueta(caja, "definiciones", alto=40)
            self.definiciones_input = TextInput(multiline=True, size_hint_y=None,
                                                height=dp(72), font_size=sp(14))
            caja.add_widget(self.definiciones_input)
            self._etiqueta(caja, "emb_proveedor", alto=40)
            self.emb_proveedor_spinner = Spinner(
                text="auto", values=PROVEEDORES_EMB, size_hint_y=None,
                height=dp(46), font_size=sp(15))
            caja.add_widget(self.emb_proveedor_spinner)
            self._etiqueta(caja, "emb_modelo", alto=40)
            self.emb_modelo_input = TextInput(multiline=False, size_hint_y=None,
                                              height=dp(46), font_size=sp(15))
            caja.add_widget(self.emb_modelo_input)
            self._etiqueta(caja, "emb_pais", alto=40)
            self.emb_pais_input = TextInput(multiline=False, size_hint_y=None,
                                            height=dp(46), font_size=sp(15))
            caja.add_widget(self.emb_pais_input)
            self._etiqueta(caja, "emb_clave", alto=40)
            self.emb_clave_input = TextInput(
                multiline=False, password=True, size_hint_y=None,
                height=dp(46), font_size=sp(15))
            caja.add_widget(self.emb_clave_input)
            self._etiqueta(caja, "nota_emb", alto=76)
            self._etiqueta(caja, "extra", alto=40)
            self.extra_input = TextInput(multiline=True, size_hint_y=None,
                                         height=dp(64), font_size=sp(14))
            caja.add_widget(self.extra_input)

            fila_run = BoxLayout(orientation="horizontal", size_hint_y=None,
                                 height=dp(64), spacing=dp(8))
            self.boton_run = Button(font_size=sp(16), on_press=self._lanzar)
            self.boton_test = Button(font_size=sp(16),
                                     on_press=self._lanzar_selftest)
            fila_run.add_widget(self.boton_run)
            fila_run.add_widget(self.boton_test)
            caja.add_widget(fila_run)

            if ES_ANDROID:
                self.boton_perm = Button(size_hint_y=None, height=dp(50),
                                         font_size=sp(15),
                                         on_press=self._pedir_acceso_archivos)
                caja.add_widget(self.boton_perm)
            else:
                self.boton_perm = None

            self._etiqueta(caja, "nota_clustering", alto=52)
            self.estado = Label(size_hint_y=None, height=dp(92), halign="left",
                                valign="top", color=(0, 0, 0, 1),
                                font_size=sp(15))
            self.estado.bind(size=lambda i, s: setattr(i, "text_size", s))
            caja.add_widget(self.estado)
            self._etiqueta(caja, "registro", alto=24)
            self.registro_label = Label(size_hint_y=None, height=dp(360),
                                        halign="left", valign="top",
                                        color=(0, 0, 0, 1), font_size=sp(12))
            self.registro_label.bind(
                size=lambda i, s: setattr(i, "text_size", s))
            caja.add_widget(self.registro_label)

            self._aplicar_ajustes()
            self._refrescar_textos()
            return raiz

        # ---------- construcción de widgets ----------
        def _etiqueta(self, padre, clave, alto=24, negrita=False):
            etiqueta = Label(size_hint_y=None, height=dp(alto), halign="left",
                             valign="middle", color=(0, 0, 0, 1),
                             bold=negrita, font_size=sp(16 if negrita else 15))
            etiqueta.bind(size=lambda i, s: setattr(i, "text_size", s))
            padre.add_widget(etiqueta)
            self._etiquetas.setdefault(clave, []).append(etiqueta)
            return etiqueta

        def _etiqueta_en(self, padre, clave, alto=24):
            return self._etiqueta(padre, clave, alto=alto)

        def _refrescar_textos(self):
            for clave, etiquetas in self._etiquetas.items():
                for etiqueta in etiquetas:
                    etiqueta.text = texto(clave, self.idioma)
            self.boton_buscar.text = texto("buscar", self.idioma)
            self.boton_run.text = texto("ejecutar", self.idioma)
            self.boton_test.text = texto("selftest", self.idioma)
            if self.boton_perm is not None:
                self.boton_perm.text = texto("acceso", self.idioma)
            for codigo, boton in self._botones_modo.items():
                marca = "● " if codigo == self.modo else "○ "
                boton.text = marca + texto("modo_" + codigo, self.idioma)
            for codigo, boton in self._botones_idioma.items():
                boton.background_color = ((0.15, 0.45, 0.85, 1)
                                          if codigo == self.idioma
                                          else (0.65, 0.65, 0.65, 1))
            if not self._ejecutando:
                self.estado.text = texto("listo", self.idioma)

        def _cambiar_idioma(self, idioma):
            self.idioma = idioma
            self._refrescar_textos()
            self._guardar_ajustes()

        def _cambiar_modo(self, modo):
            self.modo = modo
            self._refrescar_textos()
            self._guardar_ajustes()

        # ---------- ajustes sin claves ----------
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
            if self._ajustes.get("modo") in ("csv", "ambos", "pdf"):
                self.modo = self._ajustes["modo"]

        def _aplicar_ajustes(self):
            self.url_input.text = str(self._ajustes.get("url", ""))
            self.archivo_input.text = str(self._ajustes.get("archivo", ""))
            self.correo_input.text = str(self._ajustes.get("correo", ""))
            self.pdf_check.active = bool(self._ajustes.get("descargar_pdfs", True))
            if self._ajustes.get("emb_proveedor") in PROVEEDORES_EMB:
                self.emb_proveedor_spinner.text = self._ajustes["emb_proveedor"]
            self.emb_modelo_input.text = str(self._ajustes.get("emb_modelo", ""))
            self.emb_pais_input.text = str(self._ajustes.get("emb_pais", ""))

        def _guardar_ajustes(self):
            if not hasattr(self, "url_input"):
                return
            datos = {
                "idioma": self.idioma,
                "modo": self.modo,
                "url": self.url_input.text.strip(),
                "archivo": self.archivo_input.text.strip(),
                "correo": self.correo_input.text.strip(),
                "descargar_pdfs": bool(self.pdf_check.active),
                # Embeddings sin la clave / embeddings without the key
                "emb_proveedor": self.emb_proveedor_spinner.text,
                "emb_modelo": self.emb_modelo_input.text.strip(),
                "emb_pais": self.emb_pais_input.text.strip(),
            }
            try:
                with open(self._ruta_ajustes(), "w", encoding="utf-8") as f:
                    json.dump(datos, f, ensure_ascii=False, indent=2)
            except Exception:
                pass

        # ---------- ciclo de vida / permisos ----------
        def on_start(self):
            if not ES_ANDROID:
                return
            try:
                from android.permissions import Permission, request_permissions
                request_permissions([Permission.READ_EXTERNAL_STORAGE,
                                     Permission.WRITE_EXTERNAL_STORAGE])
            except Exception:
                pass

        def on_pause(self):
            return True

        def on_resume(self):
            pass

        def _pedir_acceso_archivos(self, *_args):
            if not ES_ANDROID:
                return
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
            except Exception:
                try:
                    from jnius import autoclass
                    intent_cls = autoclass("android.content.Intent")
                    settings = autoclass("android.provider.Settings")
                    actividad = autoclass(
                        "org.kivy.android.PythonActivity").mActivity
                    actividad.startActivity(intent_cls(
                        settings.ACTION_MANAGE_ALL_FILES_ACCESS_PERMISSION))
                except Exception:
                    pass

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
                            power.PARTIAL_WAKE_LOCK, "biblio:pipeline")
                        self._wl.acquire()
                elif self._wl is not None:
                    self._wl.release()
                    self._wl = None
            except Exception:
                pass

        # ---------- selector de archivo en Descargas ----------
        def _buscar_archivo(self, *_args):
            carpeta = _carpeta_descargas()
            archivos = []
            if carpeta:
                try:
                    for nombre in sorted(os.listdir(carpeta)):
                        if nombre.lower().endswith((".csv", ".xlsx", ".txt")):
                            ruta = os.path.join(carpeta, nombre)
                            if os.path.isfile(ruta):
                                archivos.append(nombre)
                except Exception:
                    archivos = []
            contenido = BoxLayout(orientation="vertical", spacing=dp(6),
                                  padding=dp(10))
            popup = Popup(title=texto("elegir_archivo", self.idioma),
                          content=contenido, size_hint=(0.92, 0.82))
            if not archivos:
                contenido.add_widget(Label(
                    text=texto("sin_archivos", self.idioma),
                    color=(1, 1, 1, 1)))
            else:
                scroll = ScrollView(do_scroll_x=False)
                lista = BoxLayout(orientation="vertical", size_hint_y=None,
                                  spacing=dp(6))
                lista.bind(minimum_height=lista.setter("height"))
                for nombre in archivos[:60]:
                    boton = Button(text=nombre, size_hint_y=None, height=dp(48))

                    def elegir(_boton, n=nombre):
                        self.archivo_input.text = n
                        popup.dismiss()
                        self._guardar_ajustes()

                    boton.bind(on_press=elegir)
                    lista.add_widget(boton)
                scroll.add_widget(lista)
                contenido.add_widget(scroll)
            cerrar = Button(text=texto("cerrar", self.idioma),
                            size_hint_y=None, height=dp(48),
                            on_press=popup.dismiss)
            contenido.add_widget(cerrar)
            popup.open()

        # ---------- ejecución ----------
        def _lanzar(self, *_args):
            if self._ejecutando:
                return
            url = self.url_input.text.strip()
            nombre_archivo = self.archivo_input.text.strip()
            if not url and not nombre_archivo:
                self.estado.text = texto("falta_entrada", self.idioma)
                return
            archivo = ""
            if nombre_archivo:
                archivo = resolver_archivo(nombre_archivo, _carpeta_descargas())
                if not archivo:
                    self.estado.text = texto("no_existe", self.idioma)
                    return
            self._guardar_ajustes()
            sello = datetime.now().strftime("%Y%m%d_%H%M%S")
            salida = os.path.join(self.work_dir, "resultados", "Biblio_" + sello)
            os.makedirs(salida, exist_ok=True)
            args = construir_argumentos(
                url=url, archivo=archivo, idioma=self.idioma, modo=self.modo,
                descargar_pdfs=bool(self.pdf_check.active),
                correo=self.correo_input.text, salida=salida,
                extra=self.extra_input.text,
                emb_proveedor=self.emb_proveedor_spinner.text,
                emb_modelo=self.emb_modelo_input.text,
                emb_pais=self.emb_pais_input.text,
                definiciones=self.definiciones_input.text)
            self._ejecutar(args, salida)

        def _lanzar_selftest(self, *_args):
            if self._ejecutando:
                return
            self._guardar_ajustes()
            sello = datetime.now().strftime("%Y%m%d_%H%M%S")
            salida = os.path.join(self.work_dir, "resultados",
                                  "Biblio_selftest_" + sello)
            os.makedirs(salida, exist_ok=True)
            self._ejecutar(["--idioma", self.idioma, "--selftest"], salida)

        def _ejecutar(self, args_pipeline, salida):
            self._ejecutando = True
            self.boton_run.disabled = True
            self.boton_test.disabled = True
            self._registro = RegistroSeguro()
            self.estado.text = texto("ejecutando", self.idioma)
            self.registro_label.text = ""
            self._wake_lock(True)
            self._evento_poll = Clock.schedule_interval(self._pintar_progreso, 1.0)
            hilo = threading.Thread(
                target=self._trabajo, args=(args_pipeline, salida), daemon=True)
            hilo.start()

        def _pintar_progreso(self, *_args):
            self.registro_label.text = self._registro.cola()

        def _trabajo(self, args_pipeline, salida):
            rc = 0
            argv_anterior = sys.argv[:]
            cwd_anterior = os.getcwd()
            entorno_anterior = {
                clave: os.environ.get(clave)
                for clave in ("OPENALEX_API_KEY", "ALTMETRIC_KEY", "BIBLIO_MAILTO",
                              "EMBEDDINGS_API_KEY")
            }
            try:
                clave_oa = self.clave_openalex_input.text.strip()
                clave_alt = self.clave_altmetric_input.text.strip()
                correo = self.correo_input.text.strip()
                if clave_oa:
                    os.environ["OPENALEX_API_KEY"] = clave_oa
                if clave_alt:
                    os.environ["ALTMETRIC_KEY"] = clave_alt
                clave_emb = self.emb_clave_input.text.strip()
                if clave_emb:
                    os.environ["EMBEDDINGS_API_KEY"] = clave_emb
                if correo:
                    os.environ["BIBLIO_MAILTO"] = correo
                os.chdir(self.work_dir)
                sys.argv = ["pipeline.py"] + list(args_pipeline)
                with contextlib.redirect_stdout(self._registro), \
                        contextlib.redirect_stderr(self._registro):
                    try:
                        runpy.run_path(PIPELINE, run_name="__main__")
                    except SystemExit as exc:
                        if isinstance(exc.code, int):
                            rc = exc.code
                        else:
                            rc = 0 if exc.code is None else 1
            except Exception:
                traceback.print_exc(file=self._registro)
                rc = rc or 1
            finally:
                sys.argv = argv_anterior
                try:
                    os.chdir(cwd_anterior)
                except Exception:
                    pass
                for clave, valor in entorno_anterior.items():
                    if valor is None:
                        os.environ.pop(clave, None)
                    else:
                        os.environ[clave] = valor
                self._wake_lock(False)
                Clock.schedule_once(lambda _dt: self._terminado(rc, salida), 0)

        def _terminado(self, rc, salida):
            if self._evento_poll is not None:
                self._evento_poll.cancel()
                self._evento_poll = None
            self._ejecutando = False
            self.boton_run.disabled = False
            self.boton_test.disabled = False
            log = self._registro.completo()
            try:
                with open(os.path.join(salida, "log_consola.txt"), "w",
                          encoding="utf-8") as f:
                    f.write(log)
            except Exception:
                pass
            destino = self._copiar_a_descargas(salida)
            estado = texto("terminado" if rc == 0 else "errores", self.idioma)
            estado += f" (rc={rc})"
            if destino:
                estado += "\n" + texto("resultados", self.idioma) + "\n" + destino
            else:
                estado += "\n" + texto("sin_descargas", self.idioma)
                estado += "\n" + salida
            self.estado.text = estado
            self.registro_label.text = self._registro.cola()

        def _copiar_a_descargas(self, salida):
            base = _carpeta_descargas()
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
    BiblioApp().run()
