# 0008. Nueva adhesión de un usuario reactivado

Fecha: 2026-12-09
Estado: Aceptada

## Contexto

Al dar de baja a un usuario, sus adhesiones y votos de resolución se
retiran (CU-008). En el modelo de datos no se borran: quedan con
`vigente = falso`, para conservar el rastro de quién participó. La clave
primaria de `ADHESION` y `VOTO_RESOLUCION` es el par (reclamo, usuario),
para que la base de datos garantice una adhesión y un voto por persona.

La reactivación (CU-039) no restituye las adhesiones. Pero si el usuario
reactivado vuelve a tener una unidad, puede querer adherir otra vez a un
reclamo comunitario que sigue abierto, y la fila retirada ya ocupa la clave.
Las fichas no decían qué pasa en ese caso.

## Opciones evaluadas

- **A. No permitirlo.** Simple, pero arbitrario para el usuario: es un
  residente activo como cualquier otro y el reclamo le afecta.
- **B. Permitirlo reutilizando la fila:** la adhesión vuelve a quedar
  vigente, con la fecha de la nueva adhesión.
- **C. Permitirlo con una fila nueva**, cambiando la clave por un `id`
  propio y validando en la aplicación una sola adhesión vigente por
  persona. Conserva cada adhesión por separado, pero la base deja de
  garantizar la unicidad.

## Decisión

Se adopta la opción B (decidida en la sesión 2026-12-09 por Santiago Fumis,
con Claude Code):

- Un usuario reactivado y con una unidad vinculada puede volver a adherir
  a un reclamo comunitario abierto, aunque su adhesión anterior se haya
  retirado por la baja.
- Se reutiliza su fila de `ADHESION`: pasa a `vigente` y toma la fecha y
  hora de la nueva adhesión. La prioridad se recalcula como en cualquier
  adhesión (ADR 0007).
- Su voto de resolución anterior no se restituye. Si vuelve a votar, se
  reutiliza también su fila de `VOTO_RESOLUCION`.

## Consecuencias

- La clave compuesta se mantiene y la base sigue garantizando una adhesión
  y un voto por persona y por reclamo.
- Se pierde la fecha de la primera adhesión. Se acepta: la baja y la
  reactivación quedan registradas en `MOVIMIENTO_USUARIO`, y las adhesiones
  no forman parte del historial inmutable (RF-36).
- CU-027 valida que el residente no tenga ya una adhesión **vigente** al
  reclamo.
