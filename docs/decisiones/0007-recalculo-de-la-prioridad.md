# 0007. Cuándo se recalcula la prioridad guardada del reclamo

Fecha: 2026-12-09
Estado: Aceptada

## Contexto

La prioridad final de un reclamo es la asignada por el administrador (o
Media) más un nivel por cada 20 % de los residentes activos que adhirieron,
con tope Urgente (RF-27). En el modelo de datos de la plantilla 03 esa
prioridad se guarda en `RECLAMO.prioridad`, porque el administrador ordena y
filtra por ella (RF-29) y cada cambio debe quedar en el historial.

El porcentaje se calcula sobre los residentes activos del espacio, y ese
número cambia por motivos que no tienen que ver con el reclamo: alguien
completa su registro (CU-004), se le asocia una unidad (CU-006), se lo
desvincula (CU-007) o se lo da de baja (CU-008). Había que definir si cada
uno de esos cambios recalcula la prioridad de todos los reclamos abiertos.

## Opciones evaluadas

- **A. Recalcular todos los reclamos cada vez que cambia la cantidad de
  residentes activos.** La prioridad siempre refleja el porcentaje del
  momento, pero un vecino nuevo puede bajar la prioridad de reclamos que
  nadie tocó, y el historial se llena de cambios de prioridad sin una
  acción sobre el reclamo que los explique.
- **B. Recalcular solo cuando cambia algo del propio reclamo:** una
  adhesión (CU-027), una categorización (CU-031) o el retiro de adhesiones
  por la baja de un usuario (CU-008). La cantidad de residentes activos se
  toma en ese momento y la prioridad queda fija hasta el próximo cambio.
- **C. No guardar la prioridad y calcularla en cada consulta.** Siempre
  exacta, pero cada listado ordenado por prioridad recalcula todo, y no hay
  un momento concreto para registrar el cambio en el historial.

## Decisión

Se adopta la opción B (decidida en la sesión 2026-12-09 por Santiago Fumis,
con Claude Code):

- La prioridad se recalcula al registrar una adhesión, al categorizar o
  recategorizar, y al retirar adhesiones por la baja de un usuario, solo en
  los reclamos afectados.
- Los residentes activos se cuentan al momento del cálculo, como ya dice
  CU-027.
- Registros, asociaciones, desvinculaciones y reactivaciones no recalculan
  la prioridad de los reclamos existentes.

## Consecuencias

- Cada cambio de prioridad del historial tiene una causa visible en el mismo
  reclamo (una adhesión, una categorización o una baja), lo que hace el
  historial explicable para el residente y para la defensa.
- La prioridad de un reclamo puede quedar algo desfasada respecto del
  porcentaje actual si cambia mucho la cantidad de residentes. Se acepta: es
  un criterio de urgencia, no una medida exacta, y el administrador puede
  recategorizar en cualquier momento.
- `01-modelos.md` lo explica en las secciones del diagrama de clases y del
  DER.
