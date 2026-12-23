# -*- coding: utf-8 -*-
"""Lanzador iOS de Sentimientos v4.0 (Toga, ES/EN/bilingüe).
iOS launcher for Sentimientos v4.0 (Toga, ES/EN/bilingual).

Ejecuta sentimientos.py (copia exacta de Sentiments4.py v4.0) en un hilo
con los mismos argumentos CLI que en escritorio. Sin Tkinter ni
scikit-learn/scipy/wordcloud/PyYAML/python-docx/lxml en iOS: ML, pruebas
estadísticas y Word se omiten (se pasa --sin-ml --sin-word) y las nubes
de palabras se sustituyen por barras; se declara en la nota de paridad.
Los archivos de entrada se copian a la carpeta de documentos de la app
(visible en Archivos gracias a UIFileSharingEnabled) y los resultados
quedan en esa misma carpeta compartida.
Runs sentimientos.py (exact copy of Sentiments4.py v4.0) in a thread
with the same CLI arguments as on desktop. No Tkinter or
scikit-learn/scipy/wordcloud/PyYAML/python-docx/lxml on iOS: ML,
statistical tests and Word are skipped (--sin-ml --sin-word) and word
clouds become bar charts; stated in the parity note. Input files are
copied into the app documents folder (visible in Files thanks to
UIFileSharingEnabled) and results stay in that shared folder.
"""
import contextlib
import os
import re
import runpy
import shlex
import sys
import threading
import traceback
from collections import deque
from datetime import datetime

os.environ.setdefault("MPLBACKEND", "Agg")

APP_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(APP_DIR, "sentimientos.py")
EXTENSIONES = (".xlsx", ".xlsm", ".xls", ".ods", ".csv", ".tsv", ".psv",
               ".json", ".jsonl", ".ndjson", ".txt", ".zip")

TEXTOS = {
    "titulo": ("Sentimientos · Redes sociales y WhatsApp v4.0",
               "Sentimientos · Social networks & WhatsApp v4.0"),
    "idioma": ("Idioma", "Language"),
    "fuentes": ("Fuentes elegidas (una por archivo; se comparan entre sí):",
                "Chosen sources (one per file; they are compared):"),
    "sin_fuentes": ("(ninguna todavía)", "(none yet)"),
    "en_documentos": ("Archivos en documentos de la app:",
                      "Files in the app documents folder:"),
    "anadir": ("Añadir el elegido", "Add selected"),
    "refrescar": ("Refrescar lista", "Refresh list"),
    "ruta": ("…o escribe el nombre del archivo en documentos:",
             "…or type the file name in documents:"),
    "nombre": ("Nombre de la fuente (opcional; vacío = automático):",
               "Source name (optional; empty = automatic):"),
    "anadir_manual": ("Añadir por nombre", "Add by name"),
    "quitar": ("Quitar última", "Remove last"),
    "limpiar": ("Limpiar", "Clear"),
    "anonimizar": ("Anonimizar participantes (P01, P02…)",
                   "Anonymise participants (P01, P02…)"),
    "orden": ("Orden de fecha WhatsApp (auto/dmy/mdy):",
              "WhatsApp date order (auto/dmy/mdy):"),
    "extra": ("Opciones avanzadas (argumentos CLI, opcional; ej.: --sin-png):",
              "Advanced options (CLI arguments, optional; e.g. --sin-png):"),
    "ejecutar": ("Ejecutar análisis", "Run analysis"),
    "selftest": ("Autoprueba", "Self-test"),
    "listo": ("Listo. Copia tus archivos a la carpeta de la app en Archivos; los resultados quedan allí (Sentimientos_<fecha>).",
              "Ready. Copy your files into the app folder in Files; results stay there (Sentimientos_<date>)."),
    "ejecutando": ("Ejecutando… no cierres la app.",
                   "Running… do not close the app."),
    "falta_entrada": ("Añade al menos un archivo (red social o chat de WhatsApp).",
                      "Add at least one file (social network or WhatsApp chat)."),
    "no_existe": ("No se encontró ese archivo en documentos de la app.",
                  "That file was not found in the app documents folder."),
    "terminado": ("Terminado correctamente. Resultados en:",
                  "Finished successfully. Results in:"),
    "errores": ("Terminó con errores; revisa el registro.",
                "Finished with errors; check the log."),
    "nota": ("Nota iOS: sin ML (scikit-learn), sin pruebas estadísticas (scipy), sin Word (python-docx) ni HTML de entrada (lxml); nubes como barras. HTML/Excel/PNG de salida y conversación sí se generan.",
             "iOS note: no ML (scikit-learn), statistical tests (scipy), Word (python-docx) or HTML input (lxml); clouds as bars. HTML/Excel/PNG output and conversation analysis do run."),
}


def texto(clave, idioma="bilingue"):
    es, en = TEXTOS[clave]
    if idioma == "es":
        return es
    if idioma == "en":
        return en
    return f"{es} / {en}"


def nombre_fuente_automatico(ruta):
    base = os.path.splitext(os.path.basename(str(ruta)))[0]
    base = re.sub(r"\s+", " ", re.sub(r"[_\-]+", " ", base)).strip()
    if not base or base.lower() in ("chat", "_chat", "whatsapp chat"):
        return "WhatsApp"
    return base[:60].title() if base.islower() else base[:60]


def es_whatsapp_probable(ruta):
    nombre = os.path.basename(str(ruta)).lower()
    if nombre.endswith(".zip"):
        return True
    return nombre.endswith(".txt") and ("whatsapp" in nombre or "chat" in nombre)


def _nombre_seguro(nombre, ruta):
    nombre = (nombre or "").strip().replace("=", " ").replace("|", " ")
    return nombre or nombre_fuente_automatico(ruta)


def construir_argumentos(fuentes=(), anonimizar=False, orden_fecha="auto",
                         salida="", extra=""):
    """Argumentos CLI de sentimientos.py en iOS. Función pura.

    Siempre --sin-ml y --sin-word: en iOS no hay scikit-learn ni
    python-docx (paridad declarada).
    """
    args = ["--headless"]
    usados = {}
    for fuente in fuentes:
        nombre, ruta = fuente[0], fuente[1]
        es_wa = bool(fuente[2]) if len(fuente) > 2 else es_whatsapp_probable(ruta)
        nombre = _nombre_seguro(nombre, ruta)
        if nombre in usados:
            usados[nombre] += 1
            nombre = f"{nombre} {usados[nombre]}"
        else:
            usados[nombre] = 1
        args += ["--whatsapp" if es_wa else "--red", f"{nombre}={ruta}"]
    if anonimizar:
        args.append("--anonimizar")
    if orden_fecha in ("dmy", "mdy"):
        args += ["--orden-fecha", orden_fecha]
    args += ["--sin-ml", "--sin-word"]
    if salida:
        args += ["--salida", salida]
    if (extra or "").strip():
        args += shlex.split(extra.strip())
    return args


class RegistroSeguro:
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
            self._lineas.extend(p.rstrip("\r") for p in partes)
        return len(datos)

    def flush(self):
        pass

    def isatty(self):
        return False

    def cola(self, max_caracteres=6000):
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


try:
    import toga
    from toga.style import Pack
    from toga.style.pack import COLUMN, ROW
    TOGA_OK = True
except Exception:  # permite importar las funciones puras en pruebas
    TOGA_OK = False


if TOGA_OK:

    class Sentimientos(toga.App):
        def startup(self):
            self.idioma = "bilingue"
            self.fuentes = []
            self._ejecutando = False
            self._registro = RegistroSeguro()
            self._etiquetas = {}
            self._salida_actual = ""

            caja = toga.Box(style=Pack(direction=COLUMN, padding=14))
            scroll = toga.ScrollContainer(content=caja)

            def etiqueta(clave):
                lab = toga.Label(texto(clave, self.idioma),
                                 style=Pack(padding_bottom=4))
                self._etiquetas[clave] = lab
                caja.add(lab)
                return lab

            etiqueta("titulo")
            etiqueta("idioma")
            self.sel_idioma = toga.Selection(
                items=["bilingue", "es", "en"], value="bilingue",
                on_change=self._cambiar_idioma, style=Pack(padding_bottom=8))
            caja.add(self.sel_idioma)

            etiqueta("fuentes")
            self.lista_fuentes = toga.MultilineTextInput(
                readonly=True, style=Pack(height=72, padding_bottom=8))
            caja.add(self.lista_fuentes)

            etiqueta("en_documentos")
            self.sel_archivo = toga.Selection(
                items=self._archivos_en_documentos(),
                style=Pack(padding_bottom=6))
            caja.add(self.sel_archivo)
            fila_sel = toga.Box(style=Pack(direction=ROW, padding_bottom=8))
            self.btn_anadir = toga.Button(texto("anadir", self.idioma),
                                          on_press=self._anadir_elegido,
                                          style=Pack(flex=1, padding_right=6))
            self.btn_refrescar = toga.Button(texto("refrescar", self.idioma),
                                             on_press=self._refrescar,
                                             style=Pack(flex=1))
            fila_sel.add(self.btn_anadir)
            fila_sel.add(self.btn_refrescar)
            caja.add(fila_sel)

            etiqueta("ruta")
            self.in_ruta = toga.TextInput(style=Pack(padding_bottom=8))
            caja.add(self.in_ruta)
            etiqueta("nombre")
            self.in_nombre = toga.TextInput(style=Pack(padding_bottom=8))
            caja.add(self.in_nombre)
            fila_man = toga.Box(style=Pack(direction=ROW, padding_bottom=8))
            self.btn_manual = toga.Button(texto("anadir_manual", self.idioma),
                                          on_press=self._anadir_manual,
                                          style=Pack(flex=1, padding_right=6))
            self.btn_quitar = toga.Button(texto("quitar", self.idioma),
                                          on_press=self._quitar,
                                          style=Pack(flex=1, padding_right=6))
            self.btn_limpiar = toga.Button(texto("limpiar", self.idioma),
                                           on_press=self._limpiar,
                                           style=Pack(flex=1))
            fila_man.add(self.btn_manual)
            fila_man.add(self.btn_quitar)
            fila_man.add(self.btn_limpiar)
            caja.add(fila_man)

            self.sw_anon = toga.Switch(texto("anonimizar", self.idioma),
                                       value=False,
                                       style=Pack(padding_bottom=8))
            caja.add(self.sw_anon)

            etiqueta("orden")
            self.sel_orden = toga.Selection(
                items=["auto", "dmy", "mdy"], value="auto",
                style=Pack(padding_bottom=8))
            caja.add(self.sel_orden)

            etiqueta("extra")
            self.in_extra = toga.MultilineTextInput(
                style=Pack(height=56, padding_bottom=8))
            caja.add(self.in_extra)

            fila = toga.Box(style=Pack(direction=ROW, padding_bottom=8))
            self.btn_ejecutar = toga.Button(texto("ejecutar", self.idioma),
                                            on_press=self._ejecutar,
                                            style=Pack(flex=1, padding_right=6))
            self.btn_selftest = toga.Button(texto("selftest", self.idioma),
                                            on_press=self._selftest,
                                            style=Pack(flex=1))
            fila.add(self.btn_ejecutar)
            fila.add(self.btn_selftest)
            caja.add(fila)

            etiqueta("nota")
            self.estado = toga.Label(texto("listo", self.idioma),
                                     style=Pack(padding_bottom=6))
            caja.add(self.estado)
            self.log = toga.MultilineTextInput(readonly=True,
                                               style=Pack(height=320))
            caja.add(self.log)

            self._refrescar_fuentes()
            self.main_window = toga.MainWindow(title="Sentimientos")
            self.main_window.content = scroll
            self.main_window.show()

        # ---------- documentos ----------
        def _carpeta_documentos(self):
            base = str(self.paths.data)
            os.makedirs(base, exist_ok=True)
            return base

        def _archivos_en_documentos(self):
            try:
                carpeta = self._carpeta_documentos()
                return sorted(
                    n for n in os.listdir(carpeta)
                    if n.lower().endswith(EXTENSIONES)
                    and os.path.isfile(os.path.join(carpeta, n))) or ["—"]
            except Exception:
                return ["—"]

        def _refrescar(self, widget=None):
            self.sel_archivo.items = self._archivos_en_documentos()

        def _refrescar_fuentes(self):
            if not self.fuentes:
                self.lista_fuentes.value = texto("sin_fuentes", self.idioma)
                return
            self.lista_fuentes.value = "\n".join(
                f"{i + 1}. {nombre} — {os.path.basename(ruta)}"
                f"{' (WhatsApp)' if es_wa else ''}"
                for i, (nombre, ruta, es_wa) in enumerate(self.fuentes))

        def _anadir_fuente(self, ruta, nombre=""):
            self.fuentes.append((_nombre_seguro(nombre, ruta), ruta,
                                 es_whatsapp_probable(ruta)))
            self._refrescar_fuentes()

        def _anadir_elegido(self, widget):
            elegido = self.sel_archivo.value
            if not elegido or elegido == "—":
                self.estado.text = texto("no_existe", self.idioma)
                return
            ruta = os.path.join(self._carpeta_documentos(), elegido)
            if not os.path.isfile(ruta):
                self.estado.text = texto("no_existe", self.idioma)
                return
            self._anadir_fuente(ruta, self.in_nombre.value)
            self.in_nombre.value = ""

        def _anadir_manual(self, widget):
            nombre_archivo = (self.in_ruta.value or "").strip()
            ruta = nombre_archivo if os.path.isfile(nombre_archivo) else \
                os.path.join(self._carpeta_documentos(),
                             os.path.basename(nombre_archivo))
            if not nombre_archivo or not os.path.isfile(ruta):
                self.estado.text = texto("no_existe", self.idioma)
                return
            self._anadir_fuente(ruta, self.in_nombre.value)
            self.in_ruta.value = ""
            self.in_nombre.value = ""

        def _quitar(self, widget):
            if self.fuentes:
                self.fuentes.pop()
                self._refrescar_fuentes()

        def _limpiar(self, widget):
            self.fuentes = []
            self._refrescar_fuentes()

        def _cambiar_idioma(self, widget):
            self.idioma = widget.value or "bilingue"
            for clave, lab in self._etiquetas.items():
                lab.text = texto(clave, self.idioma)
            self.sw_anon.text = texto("anonimizar", self.idioma)
            for boton, clave in (
                    (self.btn_anadir, "anadir"), (self.btn_refrescar, "refrescar"),
                    (self.btn_manual, "anadir_manual"), (self.btn_quitar, "quitar"),
                    (self.btn_limpiar, "limpiar"), (self.btn_ejecutar, "ejecutar"),
                    (self.btn_selftest, "selftest")):
                boton.text = texto(clave, self.idioma)
            self._refrescar_fuentes()

        # ---------- ejecución ----------
        def _nueva_salida(self, prefijo="Sentimientos"):
            marca = datetime.now().strftime("%Y%m%d_%H%M%S")
            salida = os.path.join(self._carpeta_documentos(),
                                  f"{prefijo}_{marca}")
            os.makedirs(salida, exist_ok=True)
            return salida

        def _lanzar(self, args, salida):
            if self._ejecutando:
                return
            self._ejecutando = True
            self._salida_actual = salida
            self._registro = RegistroSeguro()
            self.estado.text = texto("ejecutando", self.idioma)
            self.log.value = ""

            def trabajo():
                codigo = 1
                argv_viejo = sys.argv
                try:
                    sys.argv = [SCRIPT] + list(args)
                    with contextlib.redirect_stdout(self._registro), \
                            contextlib.redirect_stderr(self._registro):
                        try:
                            runpy.run_path(SCRIPT, run_name="__main__")
                            codigo = 0
                        except SystemExit as e:
                            codigo = int(e.code or 0) if isinstance(
                                e.code, int) or e.code is None else 1
                except Exception:
                    self._registro.write(traceback.format_exc())
                finally:
                    sys.argv = argv_viejo
                    try:
                        with open(os.path.join(salida, "log_consola.txt"),
                                  "w", encoding="utf-8") as f:
                            f.write(self._registro.completo())
                    except Exception:
                        pass
                    self._ejecutando = False
                    self.loop.call_soon_threadsafe(self._terminar, codigo)

            threading.Thread(target=trabajo, daemon=True).start()
            self.loop.call_later(1.0, self._refrescar_log)

        def _refrescar_log(self):
            self.log.value = self._registro.cola()
            if self._ejecutando:
                self.loop.call_later(1.0, self._refrescar_log)

        def _terminar(self, codigo):
            self.log.value = self._registro.cola()
            if codigo == 0:
                self.estado.text = (f"{texto('terminado', self.idioma)} "
                                    f"{self._salida_actual}")
            else:
                self.estado.text = texto("errores", self.idioma)
            self._refrescar()

        def _ejecutar(self, widget):
            if not self.fuentes:
                self.estado.text = texto("falta_entrada", self.idioma)
                return
            salida = self._nueva_salida()
            args = construir_argumentos(
                fuentes=self.fuentes, anonimizar=bool(self.sw_anon.value),
                orden_fecha=self.sel_orden.value or "auto", salida=salida,
                extra=self.in_extra.value)
            self._lanzar(args, salida)

        def _selftest(self, widget):
            salida = self._nueva_salida("Sentimientos_selftest")
            self._lanzar(["--selftest"], salida)


def main():
    if not TOGA_OK:
        raise SystemExit("Toga no está instalado / Toga is not installed")
    return Sentimientos("Sentimientos", "org.sentimientos.sentimientos")


if __name__ == "__main__":
    main().main_loop()
