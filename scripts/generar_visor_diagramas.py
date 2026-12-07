"""Genera el visor web (HTML autocontenido) de los diagramas de casos de uso.

Toma los SVG que genera PlantUML en docs/01-requerimientos/casos-de-uso/
diagramas/ y los incrusta en una sola página con pestañas, zoom y arrastre.
La página se publica como Artifact de claude.ai para compartirla por link.

Uso (desde la raíz del repo, después de renderizar los SVG):
    python scripts/generar_visor_diagramas.py --completo
        -> docs/01-requerimientos/casos-de-uso/diagramas/visor-casos-de-uso.html
           (archivo autocontenido, se abre con doble clic)
    python scripts/generar_visor_diagramas.py ruta.html
        -> fragmento para publicar como Artifact
"""

from __future__ import annotations

import base64
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIAG = RAIZ / "docs/01-requerimientos/casos-de-uso/diagramas"
LOGO = RAIZ / "docs/branding/logo-small.png"

VISTAS = [
    ("general", "General", "cu-0-general.svg",
     "Los 38 casos de uso del sistema en un solo diagrama."),
    ("acceso", "1 · Acceso y usuarios", "cu-1-acceso-y-usuarios.svg",
     "Inicio de sesión, cuenta propia y administración de usuarios."),
    ("configuracion", "2 · Configuración", "cu-2-configuracion-del-espacio.svg",
     "Unidades, ubicaciones compartidas y rubros del espacio."),
    ("residente", "3 · Reclamos del residente", "cu-3-reclamos-del-residente.svg",
     "Registro, consulta, adhesión y resolución de reclamos."),
    ("gestion", "4 · Gestión y reportes", "cu-4-gestion-historial-y-reportes.svg",
     "Categorización, estados, historial, reportes y cierre automático."),
]


def preparar_svg(texto: str, prefijo: str) -> tuple[str, int, int]:
    texto = re.sub(r"<\?xml[^>]*\?>", "", texto).strip()
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', texto)
    ancho, alto = int(float(vb.group(1))), int(float(vb.group(2)))
    # Ids únicos por diagrama, para que no choquen al estar todos en la misma página.
    texto = re.sub(r'\bid="([^"]+)"', rf'id="{prefijo}-\1"', texto)
    texto = re.sub(r'url\(#([^)]+)\)', rf'url(#{prefijo}-\1)', texto)
    texto = re.sub(r'href="#([^"]+)"', rf'href="#{prefijo}-\1"', texto)
    # Tamaño natural fijo; el zoom lo maneja el visor.
    texto = re.sub(r'<svg\b[^>]*>', lambda m: re.sub(
        r'\s(width|height|style|preserveAspectRatio)="[^"]*"', "", m.group(0)
    ).replace("<svg", f'<svg width="{ancho}" height="{alto}"', 1), texto, count=1)
    return texto, ancho, alto


SALIDA_REPO = DIAG / "visor-casos-de-uso.html"

# Esqueleto mínimo para que el archivo se abra solo en un navegador. Al
# publicar como Artifact no se usa: la plataforma agrega el suyo.
ESQUELETO = (
    '<!doctype html><html lang="es"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
    "<style>:root{color-scheme:light;box-sizing:border-box}body{margin:0;padding:0;"
    "font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}"
    "</style></head><body>\n{{CONTENIDO}}\n</body></html>\n"
)


def main():
    """Uso: generar_visor_diagramas.py [--completo] [ruta_salida.html]

    --completo: agrega el esqueleto HTML (archivo que se abre solo con doble
    clic). Sin ruta, con --completo se escribe en la carpeta de diagramas.
    """
    args = sys.argv[1:]
    completo = "--completo" in args
    args = [a for a in args if a != "--completo"]
    if args:
        salida = Path(args[0])
    else:
        salida = SALIDA_REPO if completo else RAIZ / "visor-diagramas.html"
    plantilla = (Path(__file__).parent / "visor_diagramas.template.html").read_text(encoding="utf-8")
    pestanas, paneles = [], []
    for clave, nombre, archivo, desc in VISTAS:
        ruta = DIAG / archivo
        if not ruta.exists():
            sys.exit(f"Falta {ruta}: renderizá los SVG con PlantUML (-tsvg) primero")
        svg, w, h = preparar_svg(ruta.read_text(encoding="utf-8"), clave)
        pestanas.append(
            f'<button type="button" class="tab" role="tab" id="tab-{clave}" '
            f'data-vista="{clave}" aria-controls="panel-{clave}">{nombre}</button>')
        paneles.append(
            f'<section class="panel" role="tabpanel" id="panel-{clave}" data-vista="{clave}" '
            f'data-w="{w}" data-h="{h}" data-desc="{desc}" hidden>'
            f'<div class="lienzo">{svg}</div></section>')
    logo = "data:image/png;base64," + base64.b64encode(LOGO.read_bytes()).decode("ascii")
    html = (plantilla.replace("{{LOGO}}", logo)
            .replace("{{PESTANAS}}", "\n".join(pestanas))
            .replace("{{PANELES}}", "\n".join(paneles)))
    if completo:
        html = ESQUELETO.replace("{{CONTENIDO}}", html)
    salida.write_text(html, encoding="utf-8")
    print(f"Generado: {salida}")


if __name__ == "__main__":
    main()
