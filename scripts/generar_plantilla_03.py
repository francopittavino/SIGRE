"""Genera la plantilla 03 (Modelos de Datos y de Diseño) completa.

Lee la plantilla oficial de la cátedra y la llena con el contenido de
docs/02-diseno/01-modelos.md y los PNG de docs/02-diseno/diagramas.
La plantilla original no se modifica: se escribe una copia nueva.

Uso (desde la raíz del repo):
    python scripts/generar_plantilla_03.py

Antes, renderizar los diagramas con PlantUML (ver docs/02-diseno/01-modelos.md).
El .md es la fuente de verdad: si algo cambia, se corrige el .md y se vuelve
a generar el .docx; no se edita el .docx a mano.

Reutiliza las funciones de armado de WordprocessingML de generar_plantilla_02.
"""

from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generar_plantilla_02 import (  # noqa: E402
    ANCHO_CELDA, INTEGRANTES, dimensiones_png, filas_de, imagen, inline, leer,
    md_a_word, parrafo, parrafo_como, reemplazar_contenido_celda, sin_partir,
    SALTO_DE_PAGINA, tabla_con_filas, tablas_de, texto_de,
)

RAIZ = Path(__file__).resolve().parent.parent
PLANTILLA = RAIZ / "docs/00-gestion/03_Modelos de Datos y de Diseño.docx"
SALIDA = RAIZ / "docs/00-gestion/03_Modelos de Datos y de Diseño - SIGRE.docx"
DISENO = RAIZ / "docs/02-diseno"
DIAG_DIR = DISENO / "diagramas"

TITULO_PROYECTO = "SIGRE – Sistema Integral de Gestión de Reclamos Edilicios"

# Fecha de presentación de la portada (día/mes; el año ya está en la plantilla).
# Se usa la fecha límite de la entrega; actualizarla si se entrega otro día.
FECHA_PRESENTACION = "11/12"

# (número de sección en la plantilla, nombre del modelo, [(png, subtítulo)])
MODELOS = [
    (2, "Diagrama de clases del dominio", [
        ("1-clases-dominio.png", None),
        ("1b-enumeraciones.png", "Enumeraciones usadas en el diagrama de clases"),
    ]),
    (3, "Diagrama entidad-relación", [("2-der.png", None)]),
    (4, "Diagrama de estados del reclamo", [("3-estados-reclamo.png", None)]),
]

# Alto máximo de un diagrama: casi una hoja entera (A4 vertical, en twips).
ALTO_MAX_DIAGRAMA = 11600


def secciones_md(md):
    """Divide el .md por títulos "## " y "### ": {título: cuerpo}."""
    out = {}
    partes = re.split(r"^(#{2,3} .*)$", md, flags=re.M)
    for titulo, cuerpo in zip(partes[1::2], partes[2::2]):
        out[titulo.lstrip("#").strip()] = cuerpo
    return out


def buscar(secciones, prefijo):
    for titulo, cuerpo in secciones.items():
        if titulo.startswith(prefijo):
            return cuerpo
    sys.exit(f"No encontré en 01-modelos.md la sección '{prefijo}'")


def main():
    with zipfile.ZipFile(PLANTILLA) as z:
        partes = {n: z.read(n) for n in z.namelist()}
    doc = partes["word/document.xml"].decode("utf-8")
    rels = partes["word/_rels/document.xml.rels"].decode("utf-8")
    tipos = partes["[Content_Types].xml"].decode("utf-8")

    # Fecha de presentación: la plantilla trae "/     /" + "   " + "2026".
    fecha = re.search(r"<w:t>/     /</w:t>(</w:r><w:r[^>]*><w:rPr>.*?</w:rPr><w:t xml:space=\"preserve\">)   (</w:t>)", doc, re.S)
    if not fecha:
        sys.exit("No encontré la fecha de presentación en la plantilla")
    doc = (doc[:fecha.start()] + f"<w:t>{FECHA_PRESENTACION}/</w:t>" + fecha.group(1)
           + fecha.group(2) + doc[fecha.end():])
    md = secciones_md(leer(DISENO / "01-modelos.md"))

    por_titulo = {}
    for m in tablas_de(doc):
        por_titulo[texto_de(filas_de(m.group(0))[0]).strip()] = m

    def tabla_que_empieza(prefijo):
        for titulo, m in por_titulo.items():
            if titulo.startswith(prefijo):
                return m
        sys.exit(f"No encontré en la plantilla la tabla '{prefijo}'")

    reemplazos = []  # (match, filas nuevas o xml)

    # Integrantes
    m = tabla_que_empieza("Integrantes")
    filas = filas_de(m.group(0))
    reemplazos.append((m, [filas[0]] + [
        reemplazar_contenido_celda(filas[1], parrafo_como(filas[1], n)) for n in INTEGRANTES]))

    # 1. Listado de modelos: lista propia (sin rutas de archivos) + párrafo del .md
    m = tabla_que_empieza("1.")
    filas = filas_de(m.group(0))
    cont = "".join(
        parrafo(inline(f"– **MODELO {i}:** {nombre}"), despues=40)
        for i, (_, nombre, _) in enumerate(MODELOS, start=1))
    intro = buscar(md, "1.")
    intro = intro[intro.index("Los tres modelos"):]
    cont += parrafo("", despues=40) + md_a_word(intro)
    reemplazos.append((m, [filas[0], reemplazar_contenido_celda(filas[1], cont)]))

    # Imágenes: relación en document.xml.rels por cada PNG.
    prox = max(int(x) for x in re.findall(r'Id="rId(\d+)"', rels)) + 1
    id_doc = 2000

    def insertar_png(archivo):
        nonlocal prox, rels, id_doc
        ruta = DIAG_DIR / archivo
        if not ruta.exists():
            sys.exit(f"Falta {ruta}: renderizá los diagramas con PlantUML primero")
        rid = f"rId{prox}"
        prox += 1
        id_doc += 1
        destino = f"media/{archivo}"
        partes[f"word/{destino}"] = ruta.read_bytes()
        rels = rels.replace(
            "</Relationships>",
            f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/'
            f'officeDocument/2006/relationships/image" Target="{destino}"/></Relationships>')
        w, h = dimensiones_png(ruta)
        return imagen(rid, id_doc, archivo, w, h,
                      ancho_max=ANCHO_CELDA - 200, alto_max=ALTO_MAX_DIAGRAMA)

    for n, nombre, pngs in MODELOS:
        # Título del modelo: "N. Modelo X: <nombre>"
        prefijo = f"{n}. Modelo {n - 1}:"
        if prefijo in "".join(por_titulo):
            m = tabla_que_empieza(prefijo)
            fila = filas_de(m.group(0))[0]
            # Cada modelo empieza en hoja nueva, con su título y su gráfico juntos.
            reemplazos.append((m, SALTO_DE_PAGINA + tabla_con_filas(m.group(0), [
                reemplazar_contenido_celda(fila, parrafo_como(fila, f"{prefijo} {nombre}"))])))
        else:
            # En la plantilla, "4. Modelo 3:" es un párrafo suelto y no una tabla.
            p = re.search(r"<w:p [^>]*>(?:(?!</w:p>).)*" + re.escape(prefijo) + r".*?</w:p>",
                          doc, re.S)
            nuevo = re.sub(r"(<w:t[^>]*>)" + re.escape(prefijo) + r"\s*(</w:t>)",
                           rf"\g<1>{prefijo} {nombre}\g<2>", p.group(0))
            nuevo = nuevo.replace("<w:pPr>", "<w:pPr><w:pageBreakBefore/><w:keepNext/>", 1)
            reemplazos.append((p, nuevo))

        # N.1 Gráfico / N.2 Descripción
        m = tabla_que_empieza(f"{n}.1 Modelo")
        f_tit1, f_graf, f_tit2, f_desc = filas_de(m.group(0))
        # Un gráfico por fila, sin partir entre páginas; los adicionales
        # (enumeraciones) van en una fila propia, en la hoja siguiente.
        f_graficos = []
        for archivo, subtitulo in pngs:
            graf = ""
            if subtitulo:
                graf += parrafo(inline(subtitulo, bold=True), antes=120, keep_next=True)
            graf += parrafo(insertar_png(archivo), jc="center", despues=120)
            f_graficos.append(sin_partir(reemplazar_contenido_celda(f_graf, graf)))
        desc = md_a_word(buscar(md, f"{n}.2"), keep_next=False)
        # El título del gráfico se mantiene en la misma hoja que el gráfico.
        f_tit1 = f_tit1.replace("<w:pPr>", "<w:pPr><w:keepNext/>", 1)
        reemplazos.append((m, [f_tit1] + f_graficos +
                               [f_tit2, reemplazar_contenido_celda(f_desc, desc)]))

    # 5. Trazabilidad: no está en la plantilla; se agrega una tabla con el
    # mismo formato que "1. Listado de modelos", después del modelo 3.
    m1 = tabla_que_empieza("1.")
    f_tit, f_cont = filas_de(m1.group(0))
    traz = buscar(md, "5.")
    tabla5 = tabla_con_filas(m1.group(0), [
        reemplazar_contenido_celda(f_tit, parrafo_como(
            f_tit, "5. Trazabilidad de los modelos con los requerimientos")),
        reemplazar_contenido_celda(f_cont, md_a_word(traz, keep_next=False)),
    ])
    m4 = tabla_que_empieza("4.1 Modelo")
    reemplazos.append((_Pos(m4.end()), "<w:p/>" + tabla5))

    # Título del proyecto
    p = re.search(r"(<w:t>TÍTULO DE LA IDEA/PROYECTO</w:t></w:r>.*?<w:t xml:space=\"preserve\">: )(</w:t>)",
                  doc, re.S)
    reemplazos.append((_Pos(p.end(1), p.end(1)), TITULO_PROYECTO))

    for m, nuevo in sorted(reemplazos, key=lambda r: r[0].start(), reverse=True):
        xml = nuevo if isinstance(nuevo, str) else tabla_con_filas(m.group(0), nuevo)
        doc = doc[:m.start()] + xml + doc[m.end():]

    if 'Extension="png"' not in tipos:
        tipos = tipos.replace('<Default Extension="rels"',
                              '<Default Extension="png" ContentType="image/png"/><Default Extension="rels"')

    partes["word/document.xml"] = doc.encode("utf-8")
    partes["word/_rels/document.xml.rels"] = rels.encode("utf-8")
    partes["[Content_Types].xml"] = tipos.encode("utf-8")
    with zipfile.ZipFile(SALIDA, "w", zipfile.ZIP_DEFLATED) as z:
        for nombre in ["[Content_Types].xml"] + [n for n in partes if n != "[Content_Types].xml"]:
            z.writestr(nombre, partes[nombre])
    print(f"Generado: {SALIDA.relative_to(RAIZ)}")


class _Pos:
    """Posición de inserción con la misma interfaz que un re.Match."""

    def __init__(self, inicio, fin=None):
        self._i, self._f = inicio, inicio if fin is None else fin

    def start(self):
        return self._i

    def end(self):
        return self._f

    def group(self, _=0):
        return ""


if __name__ == "__main__":
    main()
