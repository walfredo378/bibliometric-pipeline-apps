# -*- coding: utf-8 -*-
"""
Lanzador Android de Sentimientos v4.0 (análisis de sentimientos de
cualquier red social + WhatsApp individual/grupal).
Android launcher for Sentimientos v4.0 (sentiment analysis for any
social network + one-to-one/group WhatsApp).

Interfaz Kivy responsive, bilingüe ES / EN / bilingüe en vivo. El
análisis se ejecuta en un hilo llamando a sentimientos.py (copia exacta
de Sentiments4.py v4.0, sin modificar) con los mismos argumentos CLI
que en escritorio (--headless --red/--whatsapp …). En móvil no hay
Tkinter ni scikit-learn/scipy/wordcloud/PyYAML: el ML y las pruebas
estadísticas se omiten y las nubes de palabras se sustituyen por
barras; sentimientos.py lo declara en el registro/informe.
Kivy responsive UI, live ES / EN / bilingual. The analysis runs in a
thread calling sentimientos.py (exact copy of Sentiments4.py v4.0,
unmodified) with the same CLI arguments as on desktop. No Tkinter or
scikit-learn/scipy/wordcloud/PyYAML on mobile: ML and statistical
tests are skipped and word clouds become bar charts; sentimientos.py
states this in the log/report.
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
DESCARGA_PUBLICA = "/storage/emulated/0/Download"
EXTENSIONES = (".xlsx", ".xlsm", ".xls", ".ods", ".csv", ".tsv", ".psv",
               ".json", ".jsonl", ".ndjson", ".txt", ".zip", ".html", ".htm")

TEXTOS = {
    "titulo": ("Sentimientos · Redes sociales y WhatsApp v4.0",
               "Sentimientos · Social networks & WhatsApp v4.0"),
    "idioma": ("Idioma", "Language"),
    "fuentes": ("Fuentes elegidas (una por archivo; se comparan entre sí):",
                "Chosen sources (one per file; they are compared):"),
    "sin_fuentes": ("(ninguna todavía)", "(none yet)"),
    "buscar": ("Buscar en Descargas y añadir", "Browse Downloads and add"),
    "ruta": ("…o escribe el nombre/ruta del archivo en Descargas:",
             "…or type the file name/path in Downloads:"),
    "nombre": ("Nombre de la fuente (opcional; vacío = automático):",
               "Source name (optional; empty = automatic):"),
    "anadir": ("Añadir archivo", "Add file"),
    "quitar": ("Quitar última", "Remove last"),
    "limpiar": ("Limpiar", "Clear"),
    "anonimizar": ("Anonimizar participantes (P01, P02…)",
                   "Anonymise participants (P01, P02…)"),
    "orden": ("Orden de fecha WhatsApp:", "WhatsApp date order:"),
    "extra": ("Opciones avanzadas (argumentos CLI, opcional; ej.: --sin-png --ventana-respuesta 30):",
              "Advanced options (CLI arguments, optional; e.g. --sin-png --ventana-respuesta 30):"),
    "ejecutar": ("Ejecutar análisis", "Run analysis"),
    "selftest": ("Autoprueba", "Self-test"),
    "acceso": ("Dar acceso a archivos (Descargas)",
               "Grant file access (Downloads)"),
    "listo": ("Listo. Los resultados se copiarán a Descargas/Sentimientos_<fecha>.",
              "Ready. Results will be copied to Download/Sentimientos_<date>."),
    "ejecutando": ("Ejecutando… no cierres la app.",
                   "Running… do not close the app."),
    "falta_entrada": ("Añade al menos un archivo (red social o chat de WhatsApp).",
                      "Add at least one file (social network or WhatsApp chat)."),
    "no_existe": ("No se encontró el archivo indicado en Descargas.",
                  "The specified file was not found in Downloads."),
    "terminado": ("Terminado correctamente.", "Finished successfully."),
    "errores": ("Terminó con errores; revisa el registro.",
                "Finished with errors; check the log."),
    "resultados": ("Resultados en:", "Results in:"),
    "sin_descargas": ("No se pudo copiar a Descargas; los resultados quedan en la carpeta privada de la app. Concede «Todos los archivos» y repite.",
                      "Could not copy to Downloads; results remain in the app private folder. Grant “All files access” and run again."),
    "registro": ("Registro:", "Log:"),
    "sin_archivos": ("No se encontraron archivos compatibles en Descargas (o falta el permiso).",
                     "No supported files were found in Downloads (or permission is missing)."),
    "elegir_archivo": ("Elige un archivo para añadirlo", "Choose a file to add"),
    "cerrar": ("Cerrar", "Close"),
    "nota": ("Nota móvil: sin ML (scikit-learn) ni pruebas estadísticas (scipy); nubes de palabras como barras; sin config YAML. El resto (cualquier red, WhatsApp, conversación, HTML/Excel/Word/PNG) sí se ejecuta.",
             "Mobile note: no ML (scikit-learn) or statistical tests (scipy); word clouds as bar charts; no YAML config. Everything else (any network, WhatsApp, conversation, HTML/Excel/Word/PNG) does run."),
}


def texto(clave, idioma="bilingue"):
    """Devuelve un texto de interfaz en es, en o bilingüe."""
    es, en = TEXTOS[clave]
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
    En móvil se añade --sin-ml (no hay scikit-learn) salvo que el usuario
    lo quite… no puede: --sin-ml es un interruptor; el ML móvil no existe
    y se declara en la nota de paridad.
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
    from kivy.metrics import dp, sp
    from kivy.uix.boxlayout import BoxLayout
    from kivy.uix.button import Button
    from kivy.uix.checkbox import CheckBox
    from kivy.uix.label import Label
    from kivy.uix.popup import Popup
    from kivy.uix.scrollview import ScrollView
    from kivy.uix.textinput import TextInput
    KIVY_OK = True
except Exception:  # permite importar las funciones puras en pruebas
    KIVY_OK = False


if KIVY_OK:

    class SentimientosApp(App):
        title = "Sentimientos"

        def build(self):
            Window.clearcolor = (1, 1, 1, 1)
            self.work_dir = self.user_data_dir
            os.makedirs(self.work_dir, exist_ok=True)
            self.idioma = "bilingue"
            self.orden = "auto"
            self.fuentes = []  # [(nombre, ruta, es_whatsapp)]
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

            self._etiqueta(caja, "titulo", alto=34, negrita=True)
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

            self._etiqueta(caja, "fuentes", alto=40)
            self.lista_fuentes = Label(size_hint_y=None, height=dp(88),
                                       halign="left", valign="top",
                                       color=(0, 0, 0, 1), font_size=sp(14))
            self.lista_fuentes.bind(
                size=lambda i, s: setattr(i, "text_size", s))
            caja.add_widget(self.lista_fuentes)
            self.boton_buscar = Button(size_hint_y=None, height=dp(50),
                                       font_size=sp(15),
                                       on_press=self._buscar_archivo)
            caja.add_widget(self.boton_buscar)

            self._etiqueta(caja, "ruta", alto=40)
            self.ruta_input = TextInput(multiline=False, size_hint_y=None,
                                        height=dp(46), font_size=sp(15))
            caja.add_widget(self.ruta_input)
            self._etiqueta(caja, "nombre", alto=40)
            self.nombre_input = TextInput(multiline=False, size_hint_y=None,
                                          height=dp(46), font_size=sp(15))
            caja.add_widget(self.nombre_input)
            fila_fuentes = BoxLayout(orientation="horizontal", size_hint_y=None,
                                     height=dp(50), spacing=dp(6))
            self.boton_anadir = Button(font_size=sp(15),
                                       on_press=self._anadir_manual)
            self.boton_quitar = Button(font_size=sp(15),
                                       on_press=self._quitar_ultima)
            self.boton_limpiar = Button(font_size=sp(15),
                                        on_press=self._limpiar)
            for boton in (self.boton_anadir, self.boton_quitar,
                          self.boton_limpiar):
                fila_fuentes.add_widget(boton)
            caja.add_widget(fila_fuentes)

            fila_anon = BoxLayout(orientation="horizontal", size_hint_y=None,
                                  height=dp(46), spacing=dp(6))
            self.anon_check = CheckBox(active=False, size_hint_x=None,
                                       width=dp(46))
            fila_anon.add_widget(self.anon_check)
            self._etiqueta(fila_anon, "anonimizar", alto=46)
            caja.add_widget(fila_anon)

            self._etiqueta(caja, "orden", alto=24)
            fila_orden = BoxLayout(orientation="horizontal", size_hint_y=None,
                                   height=dp(46), spacing=dp(6))
            self._botones_orden = {}
            for codigo, nombre in (("auto", "Auto"), ("dmy", "Día/Mes"),
                                   ("mdy", "Mes/Día")):
                boton = Button(text=nombre, font_size=sp(14),
                               on_press=lambda _b, c=codigo: self._cambiar_orden(c))
                self._botones_orden[codigo] = boton
                fila_orden.add_widget(boton)
            caja.add_widget(fila_orden)

            self._etiqueta(caja, "extra", alto=52)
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

            self._etiqueta(caja, "nota", alto=76)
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

        # ---------- widgets ----------
        def _etiqueta(self, padre, clave, alto=24, negrita=False):
            etiqueta = Label(size_hint_y=None, height=dp(alto), halign="left",
                             valign="middle", color=(0, 0, 0, 1),
                             bold=negrita, font_size=sp(16 if negrita else 15))
            etiqueta.bind(size=lambda i, s: setattr(i, "text_size", s))
            padre.add_widget(etiqueta)
            self._etiquetas.setdefault(clave, []).append(etiqueta)
            return etiqueta

        def _refrescar_textos(self):
            for clave, etiquetas in self._etiquetas.items():
                for etiqueta in etiquetas:
                    etiqueta.text = texto(clave, self.idioma)
            self.boton_buscar.text = texto("buscar", self.idioma)
            self.boton_anadir.text = texto("anadir", self.idioma)
            self.boton_quitar.text = texto("quitar", self.idioma)
            self.boton_limpiar.text = texto("limpiar", self.idioma)
            self.boton_run.text = texto("ejecutar", self.idioma)
            self.boton_test.text = texto("selftest", self.idioma)
            if self.boton_perm is not None:
                self.boton_perm.text = texto("acceso", self.idioma)
            for codigo, boton in self._botones_idioma.items():
                boton.background_color = ((0.15, 0.45, 0.85, 1)
                                          if codigo == self.idioma
                                          else (0.65, 0.65, 0.65, 1))
            for codigo, boton in self._botones_orden.items():
                boton.background_color = ((0.15, 0.45, 0.85, 1)
                                          if codigo == self.orden
                                          else (0.65, 0.65, 0.65, 1))
            self._refrescar_fuentes()
            if not self._ejecutando:
                self.estado.text = texto("listo", self.idioma)

        def _refrescar_fuentes(self):
            if not self.fuentes:
                self.lista_fuentes.text = texto("sin_fuentes", self.idioma)
                return
            self.lista_fuentes.text = "\n".join(
                f"{i + 1}. {nombre} — {os.path.basename(ruta)}"
                f"{' (WhatsApp)' if es_wa else ''}"
                for i, (nombre, ruta, es_wa) in enumerate(self.fuentes))

        def _cambiar_idioma(self, idioma):
            self.idioma = idioma
            self._refrescar_textos()
            self._guardar_ajustes()

        def _cambiar_orden(self, orden):
            self.orden = orden
            self._refrescar_textos()
            self._guardar_ajustes()

        # ---------- fuentes ----------
        def _anadir_fuente(self, ruta, nombre=""):
            nombre = _nombre_seguro(nombre, ruta)
            self.fuentes.append((nombre, ruta, es_whatsapp_probable(ruta)))
            self._refrescar_fuentes()
            self._guardar_ajustes()

        def _anadir_manual(self, *_args):
            ruta = resolver_archivo(self.ruta_input.text,
                                    _carpeta_descargas())
            if not ruta:
                self.estado.text = texto("no_existe", self.idioma)
                return
            self._anadir_fuente(ruta, self.nombre_input.text)
            self.ruta_input.text = ""
            self.nombre_input.text = ""

        def _quitar_ultima(self, *_args):
            if self.fuentes:
                self.fuentes.pop()
                self._refrescar_fuentes()
                self._guardar_ajustes()

        def _limpiar(self, *_args):
            self.fuentes = []
            self._refrescar_fuentes()
            self._guardar_ajustes()

        def _buscar_archivo(self, *_args):
            carpeta = _carpeta_descargas()
            archivos = []
            if carpeta:
                try:
                    for nombre in sorted(os.listdir(carpeta)):
                        if nombre.lower().endswith(EXTENSIONES):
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
                for nombre in archivos[:80]:
                    boton = Button(text=nombre, size_hint_y=None, height=dp(48))

                    def elegir(_boton, n=nombre, c=carpeta):
                        self._anadir_fuente(os.path.join(c, n),
                                            self.nombre_input.text)
                        self.nombre_input.text = ""
                        popup.dismiss()

                    boton.bind(on_press=elegir)
                    lista.add_widget(boton)
                scroll.add_widget(lista)
                contenido.add_widget(scroll)
            cerrar = Button(text=texto("cerrar", self.idioma),
                            size_hint_y=None, height=dp(48),
                            on_press=popup.dismiss)
            contenido.add_widget(cerrar)
            popup.open()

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
            self.anon_check.active = bool(self._ajustes.get("anonimizar"))
            self.extra_input.text = str(self._ajustes.get("extra", ""))

        def _guardar_ajustes(self):
            if not hasattr(self, "extra_input"):
                return
            datos = {"idioma": self.idioma, "orden": self.orden,
                     "anonimizar": bool(self.anon_check.active),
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
            sello = datetime.now().strftime("%Y%m%d_%H%M%S")
            salida = os.path.join(self.work_dir, "resultados",
                                  "Sentimientos_" + sello)
            os.makedirs(salida, exist_ok=True)
            args = construir_argumentos(
                fuentes=self.fuentes,
                anonimizar=bool(self.anon_check.active),
                orden_fecha=self.orden, salida=salida,
                extra=self.extra_input.text)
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

        def _trabajo(self, args_script, salida):
            rc = 0
            argv_anterior = sys.argv[:]
            cwd_anterior = os.getcwd()
            try:
                os.chdir(self.work_dir)
                sys.argv = ["sentimientos.py"] + list(args_script)
                with contextlib.redirect_stdout(self._registro), \
                        contextlib.redirect_stderr(self._registro):
                    try:
                        runpy.run_path(SCRIPT, run_name="__main__")
                    except SystemExit as exc:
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
            self.boton_run.disabled = False
            self.boton_test.disabled = False
            try:
                with open(os.path.join(salida, "log_consola.txt"), "w",
                          encoding="utf-8") as f:
                    f.write(self._registro.completo())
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
    SentimientosApp().run()
