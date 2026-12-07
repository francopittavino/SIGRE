"""Genera la plantilla 02 (Especificación de Requerimientos) completa.

Lee la plantilla oficial de la cátedra y la llena con el contenido de los
.md de docs/01-requerimientos y los PNG de los diagramas de casos de uso.
La plantilla original no se modifica: se escribe una copia nueva.

Uso (desde la raíz del repo):
    python scripts/generar_plantilla_02.py

Los .md son la fuente de verdad: si algo cambia, se corrige el .md y se
vuelve a generar el .docx; no se edita el .docx a mano.
"""

from __future__ import annotations


import re
import struct
import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

RAIZ = Path(__file__).resolve().parent.parent
PLANTILLA = RAIZ / "docs/00-gestion/02_Especificación de Requerimientos.docx"
SALIDA = RAIZ / "docs/00-gestion/02_Especificación de Requerimientos - SIGRE.docx"
REQ = RAIZ / "docs/01-requerimientos"
CU_DIR = REQ / "casos-de-uso"
DIAG_DIR = CU_DIR / "diagramas"

INTEGRANTES = ["Fumis, Santiago", "Pittavino, Franco", "Valente, Thiago"]

DIAGRAMAS = [
    ("cu-1-acceso-y-usuarios.png", "Acceso, cuenta y usuarios"),
    ("cu-2-configuracion-del-espacio.png", "Configuración del espacio"),
    ("cu-3-reclamos-del-residente.png", "Reclamos del residente"),
    ("cu-4-gestion-historial-y-reportes.png", "Gestión de reclamos, historial y reportes"),
]

# Ancho útil de las celdas de la plantilla, en twips (dxa).
ANCHO_CELDA = 8950
EMU_POR_TWIP = 635
ALTO_MAX_IMAGEN_TWIPS = 12400  # ~22 cm, para que entre en una página

# --------------------------------------------------------------------------
# Construcción de XML
# --------------------------------------------------------------------------

RPR_BASE = (
    '<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/>'
    '{extra}<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/><w:lang w:val="es-AR"/>'
)


def rpr(bold=False, italic=False, mono=False, sz=20):
    extra = ""
    if bold:
        extra += "<w:b/><w:bCs/>"
    if italic:
        extra += "<w:i/><w:iCs/>"
    base = RPR_BASE.format(extra=extra, sz=sz)
    if mono:
        base = base.replace('w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"',
                            'w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"')
    return f"<w:rPr>{base}</w:rPr>"


def run(texto, **kw):
    partes = texto.split("\n")
    out = []
    for i, parte in enumerate(partes):
        if i:
            out.append(f"<w:r>{rpr(**kw)}<w:br/></w:r>")
        if parte:
            out.append(f'<w:r>{rpr(**kw)}<w:t xml:space="preserve">{escape(parte)}</w:t></w:r>')
    return "".join(out)


INLINE = re.compile(
    r"\*\*(?P<b>.+?)\*\*|(?<![\w*])\*(?P<i>[^*]+?)\*(?![\w*])|`(?P<c>[^`]+)`"
    r"|\[(?P<lt>[^\]]+)\]\((?P<lu>[^)]+)\)|(?P<br><br>)"
)


def inline(texto, bold=False, sz=20):
    """Convierte el markdown en línea (negrita, cursiva, código, enlaces)."""
    texto = re.sub(r"\s*<br>\s*", "<br>", texto)
    out, pos = [], 0
    for m in INLINE.finditer(texto):
        out.append(run(texto[pos:m.start()], bold=bold, sz=sz))
        if m.group("b") is not None:
            out.append(inline(m.group("b"), bold=True, sz=sz))
        elif m.group("i") is not None:
            out.append(run(m.group("i"), bold=bold, italic=True, sz=sz))
        elif m.group("c") is not None:
            out.append(run(m.group("c"), bold=bold, mono=True, sz=sz - 2))
        elif m.group("lt") is not None:
            out.append(run(m.group("lt"), bold=bold, sz=sz))
        else:
            out.append(run("\n", bold=bold, sz=sz))
        pos = m.end()
    out.append(run(texto[pos:], bold=bold, sz=sz))
    return "".join(out)


def parrafo(contenido_runs, nivel=0, colgante=0, antes=0, despues=80,
            jc=None, keep_next=False, page_break=False):
    izq = 360 * nivel + colgante
    ind = f'<w:ind w:left="{izq}" w:hanging="{colgante}"/>' if colgante else (
        f'<w:ind w:left="{izq}"/>' if izq else "")
    tabs = f'<w:tabs><w:tab w:val="left" w:pos="{izq}"/></w:tabs>' if colgante else ""
    extra = ""
    if keep_next:
        extra += "<w:keepNext/>"
    if page_break:
        extra += "<w:pageBreakBefore/>"
    jc_xml = f'<w:jc w:val="{jc}"/>' if jc else ""
    return (f"<w:p><w:pPr>{extra}{tabs}<w:spacing w:before=\"{antes}\" w:after=\"{despues}\"/>"
            f"{ind}{jc_xml}</w:pPr>{contenido_runs}</w:p>")


def tabla(filas, nivel=0):
    """filas: lista de listas de textos (markdown en línea). La primera es encabezado."""
    ncols = max(len(f) for f in filas)
    ancho = ANCHO_CELDA - 360 * nivel - 100
    if ncols == 2:
        anchos = [int(ancho * 0.28), ancho - int(ancho * 0.28)]
    else:
        anchos = [ancho // ncols] * ncols
    borde = '<w:{0} w:val="single" w:sz="4" w:space="0" w:color="8A9BB0"/>'
    bordes = "".join(borde.format(b) for b in
                     ("top", "left", "bottom", "right", "insideH", "insideV"))
    xml = [f'<w:tbl><w:tblPr><w:tblW w:w="{ancho}" w:type="dxa"/>'
           f'<w:tblInd w:w="{360 * nivel + 60}" w:type="dxa"/>'
           f"<w:tblBorders>{bordes}</w:tblBorders>"
           '<w:tblLayout w:type="fixed"/>'
           '<w:tblCellMar><w:left w:w="80" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar>'
           "</w:tblPr><w:tblGrid>"]
    xml += [f'<w:gridCol w:w="{a}"/>' for a in anchos]
    xml.append("</w:tblGrid>")
    for i, fila in enumerate(filas):
        fila = fila + [""] * (ncols - len(fila))
        trpr = "<w:trPr><w:tblHeader/></w:trPr>" if i == 0 else ""
        xml.append(f"<w:tr>{trpr}")
        for a, celda in zip(anchos, fila):
            sombra = '<w:shd w:val="clear" w:color="auto" w:fill="E8EDF3"/>' if i == 0 else ""
            xml.append(f'<w:tc><w:tcPr><w:tcW w:w="{a}" w:type="dxa"/>{sombra}</w:tcPr>')
            xml.append(parrafo(inline(celda.strip(), bold=(i == 0), sz=18), despues=40))
            xml.append("</w:tc>")
        xml.append("</w:tr>")
    xml.append("</w:tbl>")
    # Un párrafo vacío después de la tabla evita que se pegue al texto siguiente.
    xml.append(parrafo("", despues=40))
    return "".join(xml)


# --------------------------------------------------------------------------
# Markdown -> bloques de Word
# --------------------------------------------------------------------------

ITEM = re.compile(r"^(?P<ind>\s*)(?P<marca>- |\d+\. |[a-z]\. )(?P<txt>.*)$")
FILA_TABLA = re.compile(r"^\s*\|.*\|\s*$")
SEPARADOR = re.compile(r"^\s*\|[\s:|-]+\|\s*$")


def nivel_de(espacios):
    if espacios == 0:
        return 0
    if espacios <= 3:
        return 1
    if espacios <= 6:
        return 2
    return 3


def md_a_word(texto, saltar_h1=True, nivel_base=0, keep_next=True):
    """Convierte un .md a una lista de párrafos/tablas de WordprocessingML."""
    lineas = texto.splitlines()
    out = []
    i = 0
    bloque = None  # (tipo, nivel, marca, texto)

    def cerrar():
        nonlocal bloque
        if bloque is None:
            return
        tipo, nivel, marca, txt = bloque
        nivel += nivel_base
        if tipo == "item":
            marca_txt = "–" if marca.strip() == "-" else marca.strip()
            out.append(parrafo(run(marca_txt + "\t") + inline(txt), nivel=nivel,
                               colgante=360 if len(marca_txt) <= 2 else 420, despues=40))
        else:
            out.append(parrafo(inline(txt), nivel=nivel))
        bloque = None

    while i < len(lineas):
        linea = lineas[i].rstrip()
        if not linea.strip():
            cerrar()
            i += 1
            continue
        if linea.startswith(">"):  # notas internas del equipo: no van a la entrega
            cerrar()
            i += 1
            continue
        m = re.match(r"^(#{1,4}) (.*)$", linea)
        if m:
            cerrar()
            nivel_h, titulo = len(m.group(1)), m.group(2)
            if not (nivel_h == 1 and saltar_h1):
                sz = {1: 24, 2: 22, 3: 20, 4: 20}[nivel_h]
                out.append(parrafo(inline(titulo, bold=True, sz=sz), antes=160,
                                   despues=80, keep_next=keep_next))
            i += 1
            continue
        if FILA_TABLA.match(linea):
            cerrar()
            espacios = len(linea) - len(linea.lstrip())
            filas = []
            while i < len(lineas) and FILA_TABLA.match(lineas[i]):
                if not SEPARADOR.match(lineas[i]):
                    celdas = lineas[i].strip().strip("|").split("|")
                    filas.append([c.strip() for c in celdas])
                i += 1
            out.append(tabla(filas, nivel=nivel_de(espacios) + nivel_base))
            continue
        m = ITEM.match(linea)
        if m:
            cerrar()
            bloque = ["item", nivel_de(len(m.group("ind"))), m.group("marca"), m.group("txt")]
            i += 1
            continue
        # Línea de texto: continúa el bloque abierto o empieza un párrafo.
        if bloque is not None:
            bloque[3] += " " + linea.strip()
        else:
            espacios = len(linea) - len(linea.lstrip())
            bloque = ["p", nivel_de(espacios), "", linea.strip()]
        i += 1
    cerrar()
    return "".join(out)


# --------------------------------------------------------------------------
# Manipulación de la plantilla
# --------------------------------------------------------------------------

def tablas_de(doc):
    return [m for m in re.finditer(r"<w:tbl>.*?</w:tbl>", doc, re.S)]


def filas_de(tbl_xml):
    return re.findall(r"<w:tr[ >].*?</w:tr>", tbl_xml, re.S)


def texto_de(xml):
    return "".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", xml))


def reemplazar_contenido_celda(tr_xml, contenido):
    """Deja el tcPr de la (única) celda de la fila y reemplaza sus párrafos."""
    m = re.search(r"(<w:tc>)(<w:tcPr>.*?</w:tcPr>)?(.*)(</w:tc>)", tr_xml, re.S)
    assert m, "fila sin celda"
    return tr_xml[:m.start()] + m.group(1) + (m.group(2) or "") + contenido + m.group(4) + tr_xml[m.end():]


def sin_partir(tr_xml):
    """Evita que Word parta la fila entre dos páginas."""
    if "<w:cantSplit/>" in tr_xml:
        return tr_xml
    if "<w:trPr>" in tr_xml:
        return tr_xml.replace("<w:trPr>", "<w:trPr><w:cantSplit/>", 1)
    return re.sub(r"(<w:tr[^>]*>)", r"\1<w:trPr><w:cantSplit/></w:trPr>", tr_xml, count=1)


def parrafo_como(tr_xml, texto):
    """Un párrafo con el formato del primer párrafo de la celda y el texto dado."""
    p = re.search(r"<w:p[ >].*?</w:p>", tr_xml, re.S).group(0)
    ppr = re.search(r"<w:pPr>.*?</w:pPr>", p, re.S)
    ppr = ppr.group(0) if ppr else ""
    rpr_m = re.search(r"<w:r[ >].*?(<w:rPr>.*?</w:rPr>)", p, re.S)
    if rpr_m:
        rpr_xml = rpr_m.group(1)
    else:  # párrafo vacío: el formato de los runs está en el rPr del pPr
        rpr_p = re.search(r"<w:rPr>.*?</w:rPr>", ppr, re.S)
        rpr_xml = rpr_p.group(0) if rpr_p else ""
    return f'<w:p>{ppr}<w:r>{rpr_xml}<w:t xml:space="preserve">{escape(texto)}</w:t></w:r></w:p>'


def dimensiones_png(ruta):
    with open(ruta, "rb") as f:
        cab = f.read(24)
    assert cab[:8] == b"\x89PNG\r\n\x1a\n", f"{ruta} no es PNG"
    return struct.unpack(">II", cab[16:24])


def imagen(rid, id_doc, nombre, ancho_px, alto_px,
           ancho_max=ANCHO_CELDA - 200, alto_max=ALTO_MAX_IMAGEN_TWIPS):
    ancho = ancho_max
    alto = int(ancho * alto_px / ancho_px)
    if alto > alto_max:
        alto = alto_max
        ancho = int(alto * ancho_px / alto_px)
    cx, cy = ancho * EMU_POR_TWIP, alto * EMU_POR_TWIP
    return (
        f'<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
        f'<wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{id_doc}" name="{escape(nombre)}"/>'
        '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        '<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        '<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        f'<pic:nvPicPr><pic:cNvPr id="{id_doc}" name="{escape(nombre)}"/><pic:cNvPicPr/></pic:nvPicPr>'
        f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
        f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
        "</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>"
    )


def leer(ruta):
    return ruta.read_text(encoding="utf-8")


# Hoja apaisada (A4 girada): ancho útil = 16838 - márgenes izq. y der. de la plantilla.
ANCHO_APAISADO = 16838 - 1701 - 1133 - 150
ALTO_IMAGEN_APAISADO = 11906 - 1985 - 1417 - 1300  # menos encabezado y título


def tabla_con_filas(tbl_xml, filas):
    """La tabla con las mismas propiedades y las filas dadas."""
    primera = re.search(r"<w:tr[ >]", tbl_xml).start()
    ultima = tbl_xml.rindex("</w:tr>") + len("</w:tr>")
    return tbl_xml[:primera] + "".join(filas) + tbl_xml[ultima:]


def ensanchar(tbl_xml, ancho):
    """Ajusta el ancho de una tabla de una columna (para hojas apaisadas)."""
    tbl_xml = re.sub(r'(<w:tblW w:w=")\d+', rf"\g<1>{ancho}", tbl_xml)
    tbl_xml = re.sub(r'(<w:gridCol w:w=")\d+', rf"\g<1>{ancho}", tbl_xml)
    return re.sub(r'(<w:tcW w:w=")\d+', rf"\g<1>{ancho}", tbl_xml)


def fin_de_seccion(sectpr_base, apaisada):
    """Párrafo que cierra una sección (con salto de página) en la orientación dada."""
    s = re.sub(r"<w:sectPr[^>]*>", "<w:sectPr>", sectpr_base, count=1)
    if apaisada:
        s = re.sub(r"<w:pgSz[^>]*/>", '<w:pgSz w:w="16838" w:h="11906" w:orient="landscape"/>', s)
    return f'<w:p><w:pPr><w:spacing w:before="0" w:after="0"/>{s}</w:pPr></w:p>'


# Párrafo mínimo con salto de página antes: separa dos tablas y hace que la
# segunda empiece en una hoja nueva.
SALTO_DE_PAGINA = ('<w:p><w:pPr><w:pageBreakBefore/><w:spacing w:before="0" w:after="0" '
                   'w:line="20" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>')


def main():
    with zipfile.ZipFile(PLANTILLA) as z:
        partes = {n: z.read(n) for n in z.namelist()}
    doc = partes["word/document.xml"].decode("utf-8")
    rels = partes["word/_rels/document.xml.rels"].decode("utf-8")
    tipos = partes["[Content_Types].xml"].decode("utf-8")

    tablas = tablas_de(doc)
    por_titulo = {}
    for m in tablas:
        filas = filas_de(m.group(0))
        por_titulo[texto_de(filas[0]).strip()] = m

    def tabla_que_empieza(prefijo):
        for titulo, m in por_titulo.items():
            if titulo.startswith(prefijo):
                return m
        sys.exit(f"No encontré en la plantilla la tabla '{prefijo}'")

    reemplazos = []  # (inicio, fin, xml nuevo)

    # Integrantes
    m = tabla_que_empieza("Integrantes")
    filas = filas_de(m.group(0))
    nuevas = [filas[0]] + [reemplazar_contenido_celda(filas[1], parrafo_como(filas[1], n))
                           for n in INTEGRANTES]
    reemplazos.append((m, nuevas))

    # 1. Alcance
    m = tabla_que_empieza("1.")
    filas = filas_de(m.group(0))
    cont = md_a_word(leer(REQ / "01-alcance.md"))
    reemplazos.append((m, [filas[0], reemplazar_contenido_celda(filas[1], cont)]))

    # 2. Requerimientos funcionales
    m = tabla_que_empieza("2.")
    filas = filas_de(m.group(0))
    cont = md_a_word(leer(REQ / "02-requerimientos-funcionales.md"))
    reemplazos.append((m, [filas[0], reemplazar_contenido_celda(filas[1], cont)]))

    # 3. Requerimientos no funcionales: una fila de título y una de contenido por RNF
    m = tabla_que_empieza("3.")
    filas = filas_de(m.group(0))
    fila_titulo, fila_cont = filas[1], filas[2]
    rnf_md = leer(REQ / "03-requerimientos-no-funcionales.md")
    secciones = re.split(r"^## ", rnf_md, flags=re.M)
    intro = md_a_word(secciones[0])
    nuevas = [filas[0]]
    if intro:
        nuevas.append(reemplazar_contenido_celda(fila_cont, intro))
    for sec in secciones[1:]:
        titulo, _, cuerpo = sec.partition("\n")
        nuevas.append(reemplazar_contenido_celda(fila_titulo, parrafo_como(fila_titulo, titulo.strip())))
        nuevas.append(reemplazar_contenido_celda(fila_cont, md_a_word(cuerpo)))
    reemplazos.append((m, nuevas))

    # Propiedades de sección del cuerpo (tamaño, márgenes, encabezado UTN).
    sectpr_base = re.search(r"<w:sectPr[ >].*?</w:sectPr>", doc[doc.rindex("<w:sectPr"):], re.S).group(0)

    # 4. Diagramas de casos de uso. Cada diagrama va en su propia sección:
    # apaisada si el diagrama es horizontal, vertical si no.
    m = tabla_que_empieza("4. Diagrama")
    tbl = m.group(0)
    filas = filas_de(tbl)
    intro = parrafo(inline(
        "El diagrama se presenta dividido en cuatro vistas por área, para que sea "
        "legible. Los casos de uso que conectan áreas (CU-024 y CU-038) aparecen en "
        "más de una vista. Las vistas horizontales se presentan en hojas apaisadas."),
        despues=80)
    bloques = [tabla_con_filas(tbl, [filas[0], reemplazar_contenido_celda(filas[1], intro)]),
               fin_de_seccion(sectpr_base, apaisada=False)]
    ids = [int(x) for x in re.findall(r'Id="rId(\d+)"', rels)]
    prox = max(ids) + 1
    for n, (archivo, nombre) in enumerate(DIAGRAMAS, start=1):
        ruta = DIAG_DIR / archivo
        if not ruta.exists():
            sys.exit(f"Falta {ruta}: renderizá los diagramas con PlantUML primero")
        rid = f"rId{prox}"
        prox += 1
        destino = f"media/diagrama-cu-{n}.png"
        partes[f"word/{destino}"] = ruta.read_bytes()
        rels = rels.replace("</Relationships>",
                            f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/'
                            f'officeDocument/2006/relationships/image" Target="{destino}"/>'
                            "</Relationships>")
        w, h = dimensiones_png(ruta)
        apaisada = w > h * 1.15
        cont = parrafo(inline(f"4.{n} {nombre}", bold=True, sz=22), antes=120)
        if apaisada:
            img = imagen(rid, 1000 + n, archivo, w, h,
                         ancho_max=ANCHO_APAISADO - 300, alto_max=ALTO_IMAGEN_APAISADO)
        else:
            img = imagen(rid, 1000 + n, archivo, w, h)
        cont += parrafo(img, jc="center", despues=120)
        tabla_diag = tabla_con_filas(tbl, [sin_partir(reemplazar_contenido_celda(filas[1], cont))])
        if apaisada:
            tabla_diag = ensanchar(tabla_diag, ANCHO_APAISADO)
        bloques += [tabla_diag, fin_de_seccion(sectpr_base, apaisada)]
    if 'Extension="png"' not in tipos:
        tipos = tipos.replace("<Default Extension=\"rels\"",
                              '<Default Extension="png" ContentType="image/png"/><Default Extension="rels"')
    reemplazos.append((m, "".join(bloques)))

    # 5. Fichas de casos de uso (en la plantilla figura como "4." por error).
    # Cada ficha es una tabla aparte y empieza en hoja nueva; la primera va
    # con el título de la sección (la sección anterior ya termina con salto).
    m = tabla_que_empieza("4. Fichas")
    tbl = m.group(0)
    filas = filas_de(tbl)
    titulo = reemplazar_contenido_celda(filas[0], parrafo_como(filas[0], "5. Fichas de Casos de Uso"))
    bloques = []
    for i, ficha in enumerate(sorted(CU_DIR.glob("CU-*.md"))):
        md = leer(ficha)
        h1 = re.search(r"^# (.*)$", md, re.M).group(1)
        # Sin keep_next: dentro de una celda, Word lo interpreta como "mantener la
        # fila con la siguiente".
        cont = parrafo(inline(h1, bold=True, sz=24), antes=60, despues=120)
        cont += md_a_word(md, keep_next=False)
        fila = reemplazar_contenido_celda(filas[1], cont)
        if i == 0:
            bloques.append(tabla_con_filas(tbl, [titulo, fila]))
        else:
            bloques += [SALTO_DE_PAGINA, tabla_con_filas(tbl, [fila])]
    reemplazos.append((m, "".join(bloques)))

    # Aplicar de atrás hacia adelante para no correr los índices. Cada
    # reemplazo es una lista de filas (misma tabla) o el XML completo.
    for m, nuevo in sorted(reemplazos, key=lambda r: r[0].start(), reverse=True):
        xml = nuevo if isinstance(nuevo, str) else tabla_con_filas(m.group(0), nuevo)
        doc = doc[:m.start()] + xml + doc[m.end():]

    partes["word/document.xml"] = doc.encode("utf-8")
    partes["word/_rels/document.xml.rels"] = rels.encode("utf-8")
    partes["[Content_Types].xml"] = tipos.encode("utf-8")

    with zipfile.ZipFile(SALIDA, "w", zipfile.ZIP_DEFLATED) as z:
        # [Content_Types].xml primero, como hace Word.
        for nombre in ["[Content_Types].xml"] + [n for n in partes if n != "[Content_Types].xml"]:
            z.writestr(nombre, partes[nombre])
    print(f"Generado: {SALIDA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
