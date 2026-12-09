# Sesión 2026-12-09 09:55

Integrantes: Thiago (con Claude Code)
Objetivo: terminar la plantilla 03: diagramas prolijos y justificaciones
trazadas a RF y CU.

## Qué se hizo

- Se compararon los tres modelos con las fichas de CU y los RF, y se
  corrigieron los faltantes:
  - Nueva clase/tabla MovimientoUsuario / MOVIMIENTO_USUARIO para las bajas
    y reactivaciones de usuarios, con el administrador que las hizo
    (CU-008, CU-039). Reemplaza los campos de baja de USUARIO.
  - UBICACION y RUBRO guardan fecha y administrador de su baja definitiva
    (CU-012, CU-016, CU-020).
  - Reclamo.prioridad pasa a atributo guardado, igual que en el DER.
  - Estados: "sin adhesiones" vale también para la cancelación por baja del
    autor; nota sobre la recategorización (CU-031).
- Los diagramas se renderizan con Graphviz (antes, layout interno smetana)
  y a 150 dpi; el de clases queda de arriba hacia abajo y con menos notas.
- `01-modelos.md`: párrafos nuevos (MovimientoUsuario, bajas de ubicaciones
  y rubros, lo que no se modela, recategorización) y sección 5 de
  trazabilidad modelo → RF → CU/ADR.
- Se versionó la plantilla 03 original (se había perdido de la carpeta
  local) y se creó `scripts/generar_plantilla_03.py`, que genera el .docx
  desde `01-modelos.md` y los PNG. Se generaron el .docx y el PDF
  (10 páginas).

## Decisiones

- Sesiones abiertas e intentos fallidos de inicio de sesión no se modelan:
  son mecanismos técnicos que se definen con la tecnología.
- ADR 0006: CU-007 se implementa sin reiniciar el contador de recuperación.
- La entrega agrega una sección 5 de trazabilidad que la plantilla no pide.
- La fecha de presentación queda en blanco para completar al entregar.

## Archivos tocados

- `docs/02-diseno/` (diagramas y `01-modelos.md`)
- `docs/decisiones/0006-casos-de-uso-a-implementar.md`
- `docs/00-gestion/03_Modelos de Datos y de Diseño*.docx/.pdf`
- `scripts/generar_plantilla_03.py`

## Pendientes

- Revisión de Franco y Negro antes de entregar.
- Confirmar el ADR 0006 y responderle a la docente.
- Completar la fecha de presentación.
- Para regenerar: PlantUML + Graphviz
  (`-graphvizdot <ruta a dot.exe>`) y `python scripts/generar_plantilla_03.py`.
