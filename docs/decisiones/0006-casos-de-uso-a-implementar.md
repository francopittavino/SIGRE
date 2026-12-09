# 0006. Casos de uso a implementar para la defensa

Fecha: 2026-12-07
Estado: Aceptada (2026-12-09)

## Contexto

En la devolución de la Entrega 2 la docente preguntó si se van a
implementar todos los casos de uso para defender el proyecto. Hay 38 CU
especificados (CU-001 a CU-039, sin CU-029). Todavía no se conoce la fecha
de la defensa ni se definió la tecnología del prototipo.

## Opciones evaluadas

- **A. Implementar los 38 CU.**
- **B. Implementar un núcleo de 25 CU** que recorre el circuito completo
  del reclamo y dejar el resto especificado, para sumarlo si alcanza el
  tiempo.
- **C. Implementar todos salvo CU-002 Recuperar contraseña** (37 CU).
  Propuesta original de Thiago en la sesión 2026-12-07.

## Decisión

Se adopta la opción B (sesión 2026-12-09, Santiago Fumis con Claude Code;
reemplaza la propuesta C antes de que se aceptara).

Núcleo a implementar (25 CU):

| Área | CU |
|---|---|
| Acceso | CU-001 Iniciar sesión, CU-004 Completar registro |
| Usuarios | CU-005 Consultar usuarios, CU-006 Invitar usuario |
| Espacio | CU-009 y CU-010 (unidades), CU-013 y CU-014 (ubicaciones compartidas), CU-017 y CU-018 (rubros): consultar y agregar |
| Reclamos del residente | CU-021 Registrar, CU-022 Mis reclamos, CU-023 Comunitarios, CU-024 Ver detalle, CU-027 Adherir, CU-028 Marcar como resuelto |
| Reclamos del administrador | CU-030 Consultar, CU-031 Categorizar, CU-032 Cambiar estado, CU-033 Comentar |
| Historial y reportes | CU-034 Historial de ubicación, CU-035 Reportes |
| Automáticos e incluidos | CU-036 Cierre automático, CU-037 Sugerir rubro (IA), CU-038 Notificación por email |

Fuera del núcleo (13 CU), en el orden en que se suman si hay tiempo:
CU-026 Cancelar reclamo, CU-025 Modificar reclamo, CU-008 Dar de baja
usuario, CU-039 Reactivar usuario, CU-007 Modificar usuario, CU-011
Modificar unidad, CU-019 Modificar rubro, CU-015 Modificar ubicación
compartida, CU-012, CU-016 y CU-020 (bajas de unidad, ubicación y rubro),
CU-003 Modificar datos de perfil y CU-002 Recuperar contraseña.

Motivos:

- El núcleo cubre todo lo que distingue a SIGRE: el circuito completo del
  reclamo, las adhesiones y la prioridad, la resolución por mayoría, el
  historial inmutable, la sugerencia por IA, las notificaciones, el cierre
  automático y los reportes de recurrencia. Es lo que se evalúa en la
  defensa.
- Lo que queda afuera son modificaciones, cancelaciones y bajas, y
  funciones estándar de cuenta: trabajo mecánico que no agrega nada nuevo
  para mostrar, y que puede sumarse después sin cambiar los modelos.
- Comprometerse a 37 CU sin fecha de defensa ni tecnología definidas es un
  riesgo alto para un equipo de tres. Es mejor prometer el núcleo y sumar
  CU que prometer todo y llegar con funciones a medias.

## Consecuencias

- Los modelos de la plantilla 03 cubren los 38 CU: no hay que rediseñar
  nada para sumar los que quedan afuera.
- Sin CU-008 ni CU-039, en el prototipo no hay bajas ni reactivaciones de
  usuarios: las reglas de los ADR 0007 y 0008 sobre bajas quedan
  modeladas pero no se ejercitan hasta sumar esos CU.
- Sin CU-011, la indicación "el propietario reside en la unidad" se fija
  al invitar (CU-006) y no se puede cambiar después.
- Sin CU-025 ni CU-026, un reclamo mal cargado se resuelve con un
  comentario o lo rechaza el administrador (CU-032).
- Respuesta a la docente: se implementa un núcleo de 25 CU que cubre el
  circuito completo del reclamo; los otros 13 (modificaciones,
  cancelaciones, bajas y funciones de cuenta) quedan especificados y se
  suman si el tiempo lo permite.
