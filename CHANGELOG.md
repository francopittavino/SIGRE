# Changelog

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [Unreleased]

### Added

- Skills de gestión de sesión (`abrir-sesion`, `cerrar-sesion`) y
  convenciones del equipo documentadas en `AGENTS.md`.
- Propuesta de tema para aprobación de cátedra
  (`docs/00-gestion/propuesta-tema.md`, con versiones `.html`/`.pdf`
  con identidad de marca SIGRE).
- Plantilla oficial "01: Presentación de la Idea-Proyecto" completada
  para la cátedra.
- Assets de marca SIGRE (`docs/branding/`).
- ADR 0001: alcance del prototipo generalizado a espacios de convivencia
  compartida, sin rol de prestador externo.
- Plantilla oficial "02: Especificación de Requerimientos" y material de
  cátedra sobre especificación de casos de uso (`docs/00-gestion/`).
- Alcance del problema y especificación de 39 casos de uso
  (`docs/01-requerimientos/`), con inventario de actores y relaciones.
- ADR 0002: roles de propietario e inquilino por unidad.
- ADR 0003: circuito de estados del reclamo y cierre por confirmación.
- ADR 0004: resolución por el autor (por mayoría en comunitarios) y
  eliminación de la reapertura.
- Diagramas de casos de uso en PlantUML: un general y cuatro por área, con
  identidad visual SIGRE, en PNG y SVG, más un visor web autocontenido
  (`docs/01-requerimientos/casos-de-uso/diagramas/`).
- Requerimientos funcionales RF-01 a RF-41 y no funcionales RNF-01 a
  RNF-09 (`docs/01-requerimientos/`).
- Plantilla 02 "Especificación de Requerimientos" completada en .docx y
  .pdf, generada desde los .md con `scripts/generar_plantilla_02.py`.
- Modelos de datos y de diseño (plantilla 03): diagrama de clases del
  dominio, diagrama entidad-relación y diagrama de estados del reclamo, con
  su descripción y justificación (`docs/02-diseno/`).
- ADR 0006 (propuesta): casos de uso a implementar para la defensa.

### Changed

- Revisión de supuestos de los casos de uso CU-009 a CU-038: visibilidad
  por unidad, convivencia, sin anonimato, prioridad por porcentaje de
  adhesiones, notificaciones y rubros precargados. ADR 0003 reemplazado
  por el 0004.

### Removed

- CU-029 "Reabrir reclamo" y el estado "Reabierto".

### Fixed

- Inventario de casos de uso: faltaban los «include» a CU-038 de CU-003,
  CU-007, CU-008 y CU-039.
- Nombre de la docente (Ballejos) en la propuesta de tema.
