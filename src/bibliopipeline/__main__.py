# -*- coding: utf-8 -*-
"""Lanzador iOS del pipeline bibliométrico v3.39.3 (Toga, ES/EN/bilingüe).
iOS launcher for the bibliometric pipeline v3.39.3 (Toga, ES/EN/bilingual).

Ejecuta pipeline.py (copia exacta de la v3.39.3) en un hilo con los mismos
argumentos CLI que en escritorio. Las claves API van por entorno, no se guardan.
Sin scikit-learn/scipy/PyMuPDF/reportlab/wordcloud/plotly ni python-docx/lxml
en iOS: clustering/KMeans/MDS y Word se omiten con fallback declarado (.md).
"""
import contextlib
import os
import runpy
import sys
import threading
import traceback
from collections import deque
from datetime import datetime

os.environ.setdefault("MPLBACKEND", "Agg")
os.environ.setdefault("BIBLIO_NO_PROMPT", "1")

import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW

APP_DIR = os.path.dirname(os.path.abspath(__file__))
PIPELINE = os.path.join(APP_DIR, "pipeline.py")

TEXTOS = {
    "titulo": ("Biblio Pipeline · Analizador bibliométrico v3.39.3",
               "Biblio Pipeline · Bibliometric analyser v3.39.3"),
    "idioma": ("Idioma", "Language"),
    "url": ("URL de búsqueda (OpenAlex u otro buscador):",
            "Search URL (OpenAlex or another search engine):"),
    "archivo": ("Archivo CSV/XLSX/TXT (ruta en el dispositivo, opcional):",
                "CSV/XLSX/TXT file (path on device, optional):"),
    "correo": ("Correo para OpenAlex/Unpaywall/Crossref (opcional):",
               "Email for OpenAlex/Unpaywall/Crossref (optional):"),
    "clave_openalex": ("Clave API de OpenAlex (opcional, no se guarda):",
                       "OpenAlex API key (optional, not saved):"),
    "clave_altmetric": ("Clave API de Altmetric (opcional, no se guarda):",
                        "Altmetric API key (optional, not saved):"),
    "descargar": ("Descargar PDF de acceso abierto",
                  "Download open-access PDFs"),
    "ejecutar": ("Ejecutar análisis", "Run analysis"),
    "selftest": ("Autoprueba", "Self-test"),
    "listo": ("Listo. Los resultados quedan en la carpeta de documentos de la app (Archivos).",
              "Ready. Results are saved in the app documents folder (Files)."),
    "ejecutando": ("Ejecutando… no cierres la app.", "Running… do not close the app."),
    "falta_entrada": ("Escribe una URL o la ruta de un archivo.",
                      "Enter a URL or a file path."),
    "terminado": ("Terminado correctamente. Resultados en:",
                  "Finished successfully. Results in:"),
    "errores": ("Terminó con errores; revisa el registro.",
                "Finished with errors; check the log."),
    "extra": ("Opciones avanzadas (argumentos CLI del pipeline, opcional; ej.: --cluster-k 5):",
              "Advanced options (pipeline CLI arguments, optional; e.g. --cluster-k 5):"),
    "nota": ("Nota iOS: sin scikit-learn/scipy se omiten clustering/KMeans/MDS y sin python-docx el Word se sustituye por .md; el pipeline lo declara.",
             "iOS note: without scikit-learn/scipy, clustering/KMeans/MDS are skipped and without python-docx the Word file is replaced by .md; the pipeline states this."),
}


def texto(clave, idioma="bilingue"):
    es, en = TEXTOS[clave]
    if idioma == "es":
        return es
    if idioma == "en":
        return en
    return f"{es} / {en}"


def construir_argumentos(url="", archivo="", idioma="bilingue",
                         descargar_pdfs=True, correo="", salida="", extra=""):
    args = []
    if (archivo or "").strip():
        args.append(archivo.strip())
    url = (url or "").replace("\r", "").replace("\n", "").strip()
    if url:
        args += ["--url", url]
    args += ["--idioma", idioma if idioma in ("es", "en", "bilingue") else "bilingue"]
    args.append("--descargar-pdfs" if descargar_pdfs else "--no-descargar-pdfs")
    args.append("--no-pedir-clave")
    if (correo or "").strip():
        args += ["--pdf-email", correo.strip()]
    if salida:
        args += ["--output", salida]
    if (extra or "").strip():
        import shlex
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
            partes = (self._parcial + str(datos)).split("\n")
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


class BiblioPipeline(toga.App):
    def startup(self):
        self.idioma = "bilingue"
        self._ejecutando = False
        self._registro = RegistroSeguro()
        self._etiquetas = {}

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

        etiqueta("url")
        self.in_url = toga.TextInput(style=Pack(padding_bottom=8))
        caja.add(self.in_url)
        etiqueta("archivo")
        self.in_archivo = toga.TextInput(style=Pack(padding_bottom=8))
        caja.add(self.in_archivo)
        etiqueta("correo")
        self.in_correo = toga.TextInput(style=Pack(padding_bottom=8))
        caja.add(self.in_correo)
        etiqueta("clave_openalex")
        self.in_clave_oa = toga.PasswordInput(style=Pack(padding_bottom=8))
        caja.add(self.in_clave_oa)
        etiqueta("clave_altmetric")
        self.in_clave_alt = toga.PasswordInput(style=Pack(padding_bottom=8))
        caja.add(self.in_clave_alt)

        self.sw_pdf = toga.Switch(texto("descargar", self.idioma), value=True,
                                  style=Pack(padding_bottom=8))
        caja.add(self.sw_pdf)

        etiqueta("extra")
        self.in_extra = toga.MultilineTextInput(style=Pack(height=56, padding_bottom=8))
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

        self.main_window = toga.MainWindow(title="Biblio Pipeline")
        self.main_window.content = scroll
        self.main_window.show()

    def _cambiar_idioma(self, widget):
        self.idioma = widget.value or "bilingue"
        for clave, lab in self._etiquetas.items():
            lab.text = texto(clave, self.idioma)
        self.sw_pdf.text = texto("descargar", self.idioma)
        self.btn_ejecutar.text = texto("ejecutar", self.idioma)
        self.btn_selftest.text = texto("selftest", self.idioma)

    def _salida(self):
        base = str(self.paths.data)
        os.makedirs(base, exist_ok=True)
        marca = datetime.now().strftime("%Y%m%d_%H%M%S")
        return os.path.join(base, f"Biblio_{marca}")

    def _lanzar(self, args):
        if self._ejecutando:
            return
        self._ejecutando = True
        self.estado.text = texto("ejecutando", self.idioma)
        env = {}
        if self.in_clave_oa.value:
            env["OPENALEX_API_KEY"] = self.in_clave_oa.value.strip()
        if self.in_clave_alt.value:
            env["ALTMETRIC_KEY"] = self.in_clave_alt.value.strip()

        def trabajo():
            codigo = 1
            viejos = {k: os.environ.get(k) for k in env}
            os.environ.update(env)
            argv_viejo = sys.argv
            try:
                sys.argv = [PIPELINE] + args
                with contextlib.redirect_stdout(self._registro), \
                        contextlib.redirect_stderr(self._registro):
                    try:
                        runpy.run_path(PIPELINE, run_name="__main__")
                        codigo = 0
                    except SystemExit as e:
                        codigo = int(e.code or 0)
            except Exception:
                self._registro.write(traceback.format_exc())
            finally:
                sys.argv = argv_viejo
                for k, v in viejos.items():
                    if v is None:
                        os.environ.pop(k, None)
                    else:
                        os.environ[k] = v
                self._ejecutando = False
                self.loop.call_soon_threadsafe(self._terminar, codigo, args)

        threading.Thread(target=trabajo, daemon=True).start()
        self.loop.call_later(1.0, self._refrescar_log)

    def _refrescar_log(self):
        self.log.value = self._registro.cola()
        if self._ejecutando:
            self.loop.call_later(1.0, self._refrescar_log)

    def _terminar(self, codigo, args):
        self.log.value = self._registro.cola()
        if codigo == 0:
            salida = args[args.index("--output") + 1] if "--output" in args else ""
            self.estado.text = f"{texto('terminado', self.idioma)} {salida}"
        else:
            self.estado.text = texto("errores", self.idioma)

    def _ejecutar(self, widget):
        if not self.in_url.value.strip() and not self.in_archivo.value.strip():
            self.estado.text = texto("falta_entrada", self.idioma)
            return
        args = construir_argumentos(
            url=self.in_url.value, archivo=self.in_archivo.value,
            idioma=self.idioma, descargar_pdfs=bool(self.sw_pdf.value),
            correo=self.in_correo.value, salida=self._salida(),
            extra=self.in_extra.value)
        self._lanzar(args)

    def _selftest(self, widget):
        self._lanzar(["--selftest", "--idioma", self.idioma])


def main():
    return BiblioPipeline("Biblio Pipeline", "org.biblio.bibliopipeline")


if __name__ == "__main__":
    main().main_loop()
