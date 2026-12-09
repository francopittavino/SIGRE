# Modelos de datos y de diseño

> Redactado en las sesiones 2026-12-07 y 2026-12-09 (Thiago) y revisado en
> la sesión 2026-12-09 (Santiago). Fuente para la plantilla 03. Los modelos se derivan de los
> requerimientos funcionales (`../01-requerimientos/02-requerimientos-funcionales.md`),
> de las fichas de casos de uso y de los ADR 0002, 0004, 0007 y 0008. Si un modelo y
> una ficha no coinciden, manda la ficha y se corrige el modelo.
>
> Los gráficos están en `diagramas/` (código PlantUML `.puml` e imagen
> `.png`). Se generan con PlantUML y Graphviz, desde la carpeta `diagramas/`:
> `java -DPLANTUML_SECURITY_PROFILE=UNSECURE -jar plantuml.jar -charset UTF-8 -graphvizdot <ruta a dot.exe> -tpng *.puml`.
> El perfil de seguridad permite cargar el logo (las versiones nuevas de
> PlantUML lo bloquean) y la ruta del logo es relativa a `diagramas/`.

## 1. Listado de modelos generados

- **Modelo 1:** Diagrama de clases del dominio
  (`diagramas/1-clases-dominio.png`, con las enumeraciones en
  `diagramas/1b-enumeraciones.png`).
- **Modelo 2:** Diagrama entidad-relación (`diagramas/2-der.png`).
- **Modelo 3:** Diagrama de estados del reclamo
  (`diagramas/3-estados-reclamo.png`).

Los tres modelos se complementan: el diagrama de clases describe los
conceptos del problema y sus relaciones; el DER muestra cómo se guardan
esos conceptos en una base de datos relacional; y el diagrama de estados
describe el comportamiento del reclamo, que es la entidad central del
sistema.

## 2. Modelo 1: Diagrama de clases del dominio

### 2.1 Gráfico

`diagramas/1-clases-dominio.png` y `diagramas/1b-enumeraciones.png`.

### 2.2 Descripción y justificación de los elementos más importantes

Es un modelo conceptual: muestra las clases del dominio, sus atributos y
sus relaciones, sin métodos ni tipos de implementación. Los atributos
derivados (calculados a partir de otros datos) se marcan con "/". Para que
el diagrama sea legible, las enumeraciones (estados, prioridades, roles y
tipos) se muestran en un diagrama aparte y en el principal aparecen solo
como tipo de cada atributo.

Las clases se agrupan en cuatro paquetes: Usuarios y acceso, Espacio
compartido, Reclamos y Notificaciones.

**Usuario, Administrador y Residente.** `Usuario` es una clase abstracta
con los datos comunes de cualquier persona que usa el sistema (documento,
nombre, apellido, teléfono, email, contraseña y estado). Se especializa en
`Administrador` y `Residente` porque cumplen funciones distintas y
excluyentes: el administrador gestiona el espacio y los reclamos pero no
tiene unidades ni registra reclamos; el residente registra reclamos, adhiere
y vota, pero no administra. Modelarlo con subclases deja estas
restricciones visibles en el diagrama: las asociaciones de reclamos,
adhesiones y votos salen de `Residente`, y la de administrar el espacio sale
de `Administrador`.

**MovimientoUsuario.** La baja de un usuario no es definitiva: puede
revertirse (CU-039) y repetirse. Las fichas piden registrar tanto la baja
(con motivo, fecha y administrador, CU-008) como la reactivación (con fecha y
administrador, CU-039). Si esos datos fueran atributos de `Usuario`, cada
movimiento pisaría al anterior. Por eso cada baja o reactivación es un
`MovimientoUsuario`, asociado al usuario afectado y al administrador que la
realizó; `Usuario.estado` indica la situación actual.

**Propietario e inquilino: VinculoUnidad.** No hay clases `Propietario` ni
`Inquilino`. Según el ADR 0002, el rol es una relación entre el residente y
cada unidad, no un atributo fijo de la persona: alguien puede ser
propietario de una unidad e inquilino de otra. Por eso se modela la clase `VinculoUnidad`
(una entidad asociativa entre `Residente` y `Unidad`) con el `rol` y las
fechas `fechaDesde` y `fechaHasta`. No se dibuja como clase de asociación
de UML porque esa notación admite un solo vínculo por par residente–unidad,
y una misma persona puede vincularse con la misma unidad más de una vez, en
períodos distintos (por ejemplo, si se va y vuelve como inquilina). Las fechas son necesarias para la regla de visibilidad
(RF-23): el inquilino ve solo los reclamos registrados mientras vive en la
unidad, y el propietario los ve todos. Un vínculo vigente es el que no tiene
`fechaHasta`; cada unidad tiene a lo sumo un propietario y un inquilino
vigentes.

**Espacio.** Cada instalación del sistema gestiona un único espacio, pero
la clase se mantiene porque agrupa las ubicaciones y los rubros (los rubros
precargados de RF-15 se cargan "al crearse el espacio") y porque expresa que
hay un único administrador por espacio. Además, si en el futuro se quisiera
gestionar varios espacios (hoy fuera del alcance), el modelo ya lo admite.

**Ubicación, Unidad y UbicacionCompartida.** Un reclamo se registra sobre
una unidad privada o sobre un área común o instalación. Las dos tienen datos
distintos (la unidad tiene identificador, tipo, piso y si el propietario
reside; la ubicación compartida tiene nombre y tipo), pero el reclamo, el
historial por ubicación (CU-034) y la baja lógica las tratan igual. Por eso
se usa una clase abstracta `Ubicacion` con dos subclases, y el reclamo se
asocia a `Ubicacion`. Que un reclamo sea comunitario no se guarda: se deriva
de que su ubicación sea compartida (RF-19). CU-021 habla de registrar "la
indicación de comunitario", pero derivarla es equivalente, porque la
ubicación de un reclamo no se puede modificar (RF-25).

**Bajas de ubicaciones y rubros.** A diferencia de los usuarios, la baja de
una unidad, una ubicación compartida o un rubro es definitiva: no se
reactivan (CU-012, CU-016, CU-020). Por eso alcanza con el atributo
`activa`/`activo` y la `fechaBaja`; el administrador que la realizó, que
las fichas también piden registrar, aparece como clave foránea en el DER.
No se eliminan, porque sus reclamos e historial deben seguir siendo
consultables (RF-16).

**Rubro.** Tiene tipo (Mantenimiento o Convivencia), porque la IA sugiere
solo rubros del tipo que corresponde, y un plazo en días que sirve para
calcular la fecha objetivo al categorizar (RF-30). El reclamo tiene dos
asociaciones con `Rubro`: el rubro sugerido por la IA y el rubro definitivo
que confirma el administrador. Se guardan los dos para poder registrar en el
historial cuándo el administrador cambió la sugerencia (RF-36).

**Reclamo.** Es la clase central. Además de sus datos (número, título,
descripción, fecha, estado, si es de convivencia y la unidad involucrada,
RF-17 y RF-18), tiene dos prioridades:

- `prioridadAsignada`: la que fija el administrador al categorizar (RF-30).
- `prioridad`: la prioridad final, que suma un nivel por cada 20 % de
  residentes activos que adhirieron, con tope Urgente (RF-27). Se guarda
  porque cada cambio debe quedar en el historial y porque el administrador
  ordena y filtra por ella (RF-29). Se recalcula solo cuando cambia algo del
  propio reclamo: una adhesión, una categorización o el retiro de adhesiones
  por la baja de un usuario (ADR 0007).

Y dos atributos derivados:

- `/comunitario`: si la ubicación es una `UbicacionCompartida` (RF-19).
- `/vencido`: si el reclamo está en gestión (Ingresado, Asignado, En curso
  o Esperando) y ya pasó la fecha objetivo (RF-35). Un reclamo Resuelto ya
  no está pendiente de resolución, así que no se marca como vencido.

**Componentes del reclamo.** `Foto` (hasta 5), `Adhesion`,
`VotoResolucion`, `Comentario` y `RegistroHistorial` se modelan como
composición: no tienen sentido sin el reclamo al que pertenecen.

- `Adhesion` y `VotoResolucion` tienen el atributo `vigente`. Cuando se da
  de baja a un usuario, sus adhesiones y votos se retiran (RF-10), pero no
  se borran, para no perder el rastro de quién participó. Si el usuario es
  reactivado y vuelve a tener una unidad, puede adherir de nuevo al mismo
  reclamo: su adhesión vuelve a quedar vigente con la nueva fecha (ADR 0008).
- El comentario del voto es opcional, como en el voto de CU-028.
- `Comentario` tiene el atributo `interno`, que lo oculta a los residentes
  (RF-34).
- `RegistroHistorial` es de solo agregado: no se modifica ni se elimina
  (RF-36). Guarda el tipo de evento, el estado anterior y el nuevo (si el
  evento es un cambio de estado) y un detalle. El autor puede quedar vacío
  cuando el cambio lo hace el sistema (cierre automático) o la mayoría de
  los residentes (resolución de un comunitario).

**Invitación y TokenVerificacion.** Las altas de usuarios son solo por
invitación (CU-006): la `Invitacion` guarda la unidad, el rol y su
vencimiento, y al completarse genera la cuenta del residente. El
`TokenVerificacion` representa los enlaces de un solo uso que se envían por
email (cambio de email y recuperación de contraseña), con su vencimiento y
la fecha en que se usaron.

**EnvioEmail.** Registra cada email enviado, con destinatario, asunto,
intentos, fecha del último intento, resultado y, si falló, el detalle del
error, para cumplir con el registro y reintento de envíos (RF-41, CU-038).

**Lo que no se modela como clase.** Las sesiones abiertas (que CU-003,
CU-007 y CU-008 piden cerrar) y el conteo de intentos fallidos de inicio de
sesión por email y dispositivo (CU-001, RF-01) son mecanismos técnicos de
seguridad, no conceptos del dominio. Se resuelven en la etapa de diseño
técnico, según la tecnología que se elija, y por eso no aparecen en el
diagrama de clases ni en el DER.

## 3. Modelo 2: Diagrama entidad-relación

### 3.1 Gráfico

`diagramas/2-der.png`.

### 3.2 Descripción y justificación de los elementos más importantes

Es el modelo lógico de la base de datos, en notación de pata de gallo, y se
deriva del diagrama de clases. Cada entidad es una tabla. La clave primaria
está subrayada, las claves foráneas se marcan con «FK», los valores únicos
con (UQ) y las columnas que pueden quedar vacías con (N). No fija un motor de
base de datos ni tipos de dato, que se definen junto con la tecnología.

El modelo tiene 17 tablas. Las decisiones principales son:

**Herencia de Ubicación: tabla padre y dos tablas hijas.** `UBICACION`
guarda lo común (espacio, tipo de ubicación, descripción, activa), y
`UNIDAD` y `UBICACION_COMPARTIDA` guardan lo propio de cada una. En las
hijas, la clave primaria es a la vez clave foránea a `UBICACION`. Se eligió
esta opción porque `RECLAMO` necesita apuntar a "una ubicación" con una sola
clave foránea, lo que simplifica las consultas de historial por ubicación
(CU-034) y los reportes. Las alternativas eran una sola tabla, que dejaba
muchas columnas vacías según el tipo, o dos tablas sin padre, que obligaban
a `RECLAMO` a tener dos claves foráneas opcionales excluyentes.

**Herencia de Usuario: una sola tabla.** `USUARIO` tiene una columna `tipo`
(Administrador o Residente). Como las subclases del diagrama de clases no
tienen atributos propios, tablas separadas quedarían solo con el id. La
restricción de que solo un residente registra reclamos o adhiere se valida
en la aplicación según el `tipo`.

**VINCULO_UNIDAD.** Es la tabla intermedia de la relación muchos a muchos
entre usuarios y unidades (ADR 0002), con el rol y las fechas de vigencia.
Tiene un `id` propio y no una clave compuesta, porque una misma persona
puede volver a vincularse con la misma unidad en otro período.

**ADHESION y VOTO_RESOLUCION: clave compuesta.** Su clave primaria es el par
(reclamo, usuario). Así, la propia base de datos garantiza que cada residente
adhiera (RF-26) y vote (CU-028) una sola vez por reclamo. Si un usuario
reactivado vuelve a adherir, se reutiliza su fila: pasa a `vigente` y toma la
nueva fecha (ADR 0008).

**RECLAMO.** Tiene claves foráneas al autor, a la ubicación, a la unidad
involucrada (opcional, solo en convivencia), al rubro y al rubro sugerido
(los dos opcionales hasta que se categoriza o si la IA no respondió). La
prioridad final se guarda en la columna `prioridad`, además de la
`prioridad_asignada` por el administrador. Se guarda, en lugar de calcularla
en cada consulta, porque el listado del administrador ordena y filtra por
prioridad (RF-29), y porque cada cambio de prioridad ya se registra en el
historial (RF-27); se recalcula al adherir, al categorizar y al retirar
adhesiones por la baja de un usuario, y no cuando cambia la cantidad de
residentes activos por otros motivos (ADR 0007). En cambio, "comunitario" y "vencido" no se guardan: se
obtienen del tipo de ubicación y de la fecha objetivo.

**REGISTRO_HISTORIAL.** Tiene una relación obligatoria con el reclamo (todo
reclamo tiene al menos el registro de su alta) y una opcional con el autor.
Su inmutabilidad (RF-36) se garantiza desde la aplicación, que solo inserta
registros, y puede reforzarse con permisos de la base de datos.

**Bajas lógicas.** Usuarios, ubicaciones y rubros no se borran: se
desactivan, para que los reclamos y el historial sigan siendo consultables
(RF-16).

- `USUARIO` guarda su `estado` actual, y cada baja o reactivación queda en
  `MOVIMIENTO_USUARIO`, con el tipo, la fecha y hora, el motivo (obligatorio
  en las bajas) y el administrador que la hizo (CU-008, CU-039). La tabla
  tiene dos relaciones con `USUARIO`: el usuario afectado y el administrador.
- `UBICACION` y `RUBRO` guardan `activa`/`activo`, `fecha_baja` e
  `id_admin_baja`, porque su baja es definitiva y se registra una sola vez
  (CU-012, CU-016, CU-020).
- Por la misma razón, el identificador de una unidad y el nombre de una
  ubicación o un rubro no tienen restricción de único en la tabla: solo deben
  ser únicos entre los activos (RF-12 a RF-14), así que pueden reutilizarse
  después de una baja. Esa regla se valida en la aplicación.

**Enumeraciones.** Los estados, prioridades, roles y tipos se guardan como
columnas con un conjunto fijo de valores (los del diagrama de enumeraciones), sin
tablas de catálogo, porque no son configurables por el usuario. Los rubros sí
son una tabla, porque el administrador los da de alta y los modifica.

## 4. Modelo 3: Diagrama de estados del reclamo

### 4.1 Gráfico

`diagramas/3-estados-reclamo.png`.

### 4.2 Descripción y justificación de los elementos más importantes

Es un diagrama de máquina de estados que muestra el ciclo de vida de un
reclamo: en qué estados puede estar, qué evento lo hace pasar de uno a otro,
quién lo dispara y de qué caso de uso sale. Se eligió porque el circuito de
estados es el núcleo del sistema: de él dependen el historial inmutable,
las notificaciones, la visibilidad de las acciones en la pantalla y los
reportes de tiempos de resolución. Implementa RF-31 y el ADR 0004.

**Estados.**

- **Ingresado:** estado inicial al registrar el reclamo (CU-021). Es el
  único estado en el que el autor puede modificarlo o cancelarlo.
- **Asignado:** el administrador lo categorizó, es decir, confirmó el rubro,
  fijó la prioridad y la fecha objetivo (CU-031).
- **En curso** y **Esperando repuesto/tercero:** el administrador indica el
  avance de la reparación (CU-032), que se coordina por fuera del sistema.
- **Resuelto:** el problema se solucionó. Todavía admite comentarios.
- **Cerrado, Rechazado y Cancelado:** estados finales.

**Estado compuesto "En gestión".** Agrupa los cuatro estados en los que el
reclamo espera una solución (Ingresado, Asignado, En curso y Esperando). Se usa porque el autor puede
marcar su reclamo como resuelto desde cualquiera de ellos (CU-028): en lugar
de cuatro flechas iguales, se dibuja una sola que sale del estado compuesto.
En los reclamos comunitarios, esta transición ocurre cuando más de la mitad
del autor y los adherentes votaron.

**Notación de las transiciones.** Cada flecha se rotula como en UML,
`evento [guarda]`, y debajo, entre paréntesis, quién la dispara y el caso de
uso del que sale.

**Transiciones con condición.** Rechazar exige un motivo y resolver exige un
comentario (RF-32), que además se agrega a los comentarios visibles del
reclamo (CU-032). Según RF-31, solo se puede rechazar desde Ingresado o
Asignado, es decir, antes de que empiece el trabajo. La cancelación solo es
posible desde Ingresado y sin adhesiones, ya sea por el autor (CU-026) o
automáticamente al dar de baja al autor (CU-008).

**Recategorización.** En Asignado, En curso y Esperando, el administrador
puede volver a categorizar el reclamo (cambiar rubro, prioridad o fecha
objetivo) sin que cambie de estado (CU-031). Como no es una transición, se
indica en una nota del estado compuesto.

**Cierre automático y sin reapertura.** Un reclamo Resuelto pasa a Cerrado a
los 7 días, en el proceso diario de las 00:00 hs (CU-036, actor Tiempo).
Ese período permite seguir comentando antes del cierre definitivo. No hay un
estado Reabierto: según el ADR 0004, si el problema vuelve se registra un
reclamo nuevo, que además queda en el historial de la ubicación y cuenta para
detectar problemas recurrentes (RF-37).

**Efectos de cada transición.** Toda transición genera un registro en el
historial del reclamo con fecha, autor, estado anterior y nuevo (RF-36), y
una notificación por email (RF-39): los cambios de estado se notifican a los
interesados del reclamo (RF-40), y la cancelación, al administrador
(CU-026). El estado "Vencido" no
es un estado del circuito: es una marca que se calcula para los reclamos
en gestión cuya fecha objetivo ya pasó (RF-35).

## 5. Trazabilidad de los modelos con los requerimientos

| Elemento del modelo | Clases / tablas / estados | RF | CU / ADR |
|---|---|---|---|
| Usuarios y roles | Usuario, Administrador, Residente / USUARIO | RF-04, RF-06 | CU-004, CU-006 |
| Rol por unidad | VinculoUnidad / VINCULO_UNIDAD | RF-06, RF-23 | ADR 0002, CU-011 |
| Invitaciones | Invitacion / INVITACION | RF-08 | CU-005, CU-006 |
| Enlaces por email | TokenVerificacion / TOKEN_VERIFICACION | RF-02, RF-03 | CU-002, CU-003 |
| Bajas y reactivaciones | MovimientoUsuario / MOVIMIENTO_USUARIO | RF-10, RF-11 | CU-008, CU-039 |
| Espacio y configuración | Espacio, Ubicacion, Unidad, UbicacionCompartida, Rubro | RF-12 a RF-16 | CU-009 a CU-020 |
| Reclamo | Reclamo / RECLAMO | RF-17 a RF-19, RF-25 | CU-021, CU-025 |
| Sugerencia de rubro | Reclamo → rubro sugerido | RF-20 | CU-037 |
| Prioridad | Reclamo.prioridadAsignada, prioridad | RF-27, RF-30 | CU-027, CU-031, ADR 0007 |
| Fotos | Foto / FOTO | RF-17 | CU-021 |
| Adhesiones | Adhesion / ADHESION | RF-19, RF-26 | CU-027, ADR 0008 |
| Resolución por el autor | VotoResolucion / VOTO_RESOLUCION; transición "marcar como resuelto" | RF-28 | CU-028, ADR 0004 |
| Comentarios | Comentario / COMENTARIO | RF-34 | CU-033 |
| Historial inmutable | RegistroHistorial / REGISTRO_HISTORIAL | RF-36, RF-37 | CU-024, CU-034 |
| Circuito de estados | Diagrama de estados; Reclamo.estado | RF-31 a RF-33, RF-35 | CU-031, CU-032, CU-036 |
| Visibilidad | VinculoUnidad (fechas), Reclamo (autor, ubicación, unidad involucrada) | RF-21 a RF-24 | CU-022 a CU-024 |
| Reportes | Reclamo, RegistroHistorial, Rubro, Ubicacion (consultas) | RF-38 | CU-035 |
| Notificaciones | EnvioEmail / ENVIO_EMAIL | RF-39 a RF-41 | CU-038 |

Los reportes (RF-38) no tienen una clase propia: se calculan con consultas
sobre los reclamos, su historial (para los tiempos de resolución), sus
rubros y sus ubicaciones. Los modelos cubren los 38 casos de uso
especificados, también los 13 que quedan fuera del núcleo a implementar en
el prototipo (ADR 0006), para que puedan sumarse sin rediseñar.
