# Sesión 2026-12-09 10:53

Integrantes: Fumis, Santiago (con Claude Code)
Objetivo: revisar la plantilla 03 de Thiago contra los casos de uso y
dejarla lista para la entrega 3.

## Qué se hizo

- Revisión de los tres modelos contra las 38 fichas de CU, los 41 RF y los
  ADR. Los modelos cubren todos los CU. Se encontraron 8 problemas; se
  corrigieron 6 y se descartó el de legibilidad en A4 (no se imprime).
- Correcciones: el DER tiene 17 tablas (decía 18); el comentario del voto
  de resolución es opcional; la descripción del rubro es obligatoria;
  VinculoUnidad deja de llevar «clase de asociación» (es una entidad
  asociativa, se explica por qué); las transiciones del diagrama de estados
  siguen la notación evento [guarda]; "estados abiertos" pasa a "en
  gestión" y se redefine /vencido; EnvioEmail suma fecha del último intento
  y detalle del error.
- Fecha de presentación 11/12/2026 (fecha límite) en la portada, vía la
  constante FECHA_PRESENTACION de `generar_plantilla_03.py`.
- Se re-renderizaron los PNG y se regeneraron el .docx y el PDF (10 págs.).
- Resumen de la revisión en una página: `docs/02-diseno/revision-plantilla-03.html`
  (se abre en el navegador; usa los diagramas del repo). También está
  publicado como artifact de Claude en
  https://claude.ai/artifact/R8brw6efECN3gjmbCieHFF (privado de Santiago
  hasta que lo comparta).

## Decisiones

- ADR 0006 aceptado con la opción B: núcleo de 25 CU para el prototipo; los
  otros 13 quedan especificados y se suman si alcanza el tiempo.
- ADR 0007: la prioridad guardada se recalcula solo con adhesiones,
  categorizaciones o retiro de adhesiones por baja.
- ADR 0008: un usuario reactivado puede volver a adherir; se reutiliza la
  fila de la adhesión.
- ADR 0005 restaurado con estado "Rechazada" (se había borrado).
- CU-004: se quita la invitación "anulada" y se agrega el texto sobre el
  uso de los datos que pide RNF-04. CU-027: valida adhesión vigente.

## Archivos tocados

- `docs/02-diseno/` (puml, png, `01-modelos.md`, `revision-plantilla-03.html`)
- `docs/decisiones/0005` a `0008`
- `CU-004`, `CU-027`
- `scripts/generar_plantilla_03.py`
- `docs/00-gestion/03_Modelos de Datos y de Diseño - SIGRE.docx/.pdf`

## Pendientes

- Que Franco y Thiago revisen el recorte a 25 CU (ADR 0006) y los ADR
  0007/0008.
- Responderle a la docente (texto sugerido en el ADR 0006).
- Actualizar la fecha si se entrega otro día que no sea el 11/12.
- PlantUML 1.2026.9 bloquea el logo: renderizar desde `diagramas/` con
  -DPLANTUML_SECURITY_PROFILE=UNSECURE (documentado en `01-modelos.md`).
