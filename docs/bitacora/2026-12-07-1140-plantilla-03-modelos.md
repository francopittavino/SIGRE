# Sesión 2026-12-07 11:40

Integrantes: Thiago (con Claude Code)
Objetivo: Plantilla 03 — modelos de datos y de diseño.

## Qué se hizo

- Se recibió la devolución de la Entrega 2: RF, RNF, diagrama de CU y
  fichas aprobados. La docente preguntó si se van a implementar todos los
  CU para la defensa.
- Se eligieron los tres modelos de la plantilla 03: diagrama de clases del
  dominio, diagrama entidad-relación y diagrama de estados del reclamo.
- Se armaron los tres en PlantUML, con la misma paleta que los diagramas
  de CU, en `docs/02-diseno/diagramas/`. Las enumeraciones del diagrama de
  clases van en un diagrama aparte para que sea legible.
- Se redactó la descripción y justificación de cada modelo en
  `docs/02-diseno/01-modelos.md` (secciones 1 a 4 de la plantilla).

## Decisiones

- Para la defensa se implementan todos los CU salvo CU-002 Recuperar
  contraseña (propuesta de Thiago, a confirmar por el equipo; ver
  [ADR 0006](../decisiones/0006-casos-de-uso-a-implementar.md)).
- Clases: Usuario abstracto con subclases Administrador y Residente; se
  mantiene la clase Espacio; propietario/inquilino como clase de asociación
  VinculoUnidad con fechas (ADR 0002).
- DER (notación pata de gallo, modelo lógico): Ubicación con tabla padre y
  dos hijas; Usuario en una sola tabla con columna tipo; la prioridad final
  del reclamo se guarda, "comunitario" y "vencido" se derivan; enumeraciones
  como columnas de valores fijos.
- Estados: los estados abiertos se agrupan en el compuesto "En gestión" para
  representar la resolución por el autor (CU-028) con una sola transición.
- Los diagramas se renderizan con el layout interno de PlantUML (smetana),
  sin Graphviz:
  `java -jar plantuml.jar -charset UTF-8 -tpng docs/02-diseno/diagramas/*.puml`

## Archivos tocados

- `docs/02-diseno/01-modelos.md`
- `docs/02-diseno/diagramas/` (`_estilo.iuml`, `1-clases-dominio`,
  `1b-enumeraciones`, `2-der`, `3-estados-reclamo`, `.puml` y `.png`)

## Pendientes

- Revisar entre los tres los diagramas y el texto de `01-modelos.md`.
- Confirmar el recorte de CU (ADR 0006) y responderle a la docente.
- Armar el .docx de la plantilla 03 (adaptar `scripts/generar_plantilla_02.py`).
- Opcional: instalar Graphviz para mejorar el layout del diagrama de clases.
