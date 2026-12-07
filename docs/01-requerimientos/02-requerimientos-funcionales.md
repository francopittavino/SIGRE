# 2. Requerimientos Funcionales

> Borrador de la sesión 2026-11-02. Fuente para la sección 2 de la
> plantilla 02. Los RF se derivan de las fichas de casos de uso
> (`casos-de-uso/`): no agregan comportamiento nuevo, lo resumen en forma
> verificable. Si un RF y una ficha no coinciden, manda la ficha y se
> corrige el RF.

Convenciones: cada RF se identifica como RF-NN e indica los casos de uso
de los que surge. "Reclamo abierto" es un reclamo en un estado distinto
de Cerrado, Rechazado o Cancelado. "Residente activo" es un usuario en
estado Activo con al menos una unidad vinculada.

## 2.1 Acceso y cuenta

- **RF-01 — Iniciar sesión.** El sistema debe permitir que un usuario
  registrado inicie sesión con su email y contraseña. Ante 3 intentos
  fallidos consecutivos para un mismo email desde un mismo dispositivo,
  debe aplicar una espera escalonada de 1, 5 y 15 minutos, sin bloquear la
  cuenta. El mensaje de error debe ser el mismo exista o no el email.
  *(CU-001)*
- **RF-02 — Recuperar contraseña.** El sistema debe permitir que un
  usuario defina una nueva contraseña mediante un enlace de un solo uso
  enviado por email, válido por 30 minutos, con un máximo de 5 solicitudes
  por cuenta y por mes calendario. Al cambiar la contraseña, debe cerrar
  todas las sesiones abiertas de la cuenta. *(CU-002)*
- **RF-03 — Modificar datos de perfil.** El sistema debe permitir que el
  usuario modifique su nombre, apellido, teléfono, email y contraseña. El
  cambio de email debe aplicarse recién cuando el usuario lo confirma desde
  la casilla nueva, y se debe avisar a la casilla anterior. El tipo y
  número de documento no pueden ser modificados por el usuario. *(CU-003)*
- **RF-04 — Completar registro por invitación.** El sistema debe permitir
  que una persona invitada cree su cuenta desde el enlace de invitación,
  dentro de los 7 días de enviado, con tipo y número de documento (DNI o
  Pasaporte, único en el sistema), nombre, apellido, teléfono y
  contraseña. La cuenta debe quedar asociada a la unidad y el rol de la
  invitación. *(CU-004)*
- **RF-05 — Reglas de contraseña.** El sistema debe exigir contraseñas de
  entre 8 y 64 caracteres con al menos una letra y un número, en el
  registro, la recuperación y el cambio de contraseña. *(CU-002, CU-003,
  CU-004)*

## 2.2 Usuarios y roles

- **RF-06 — Roles por unidad.** El sistema debe gestionar el rol de
  propietario o inquilino como una relación entre el usuario y cada unidad.
  Una unidad debe tener a lo sumo un propietario y un inquilino; un usuario
  puede tener roles en varias unidades. Si el propietario reside en la
  unidad, debe registrarse esa indicación y la unidad no admite inquilino.
  Debe existir un único administrador por espacio. *(ADR 0002; CU-006,
  CU-011)*
- **RF-07 — Consultar usuarios.** El sistema debe permitir que el
  administrador busque usuarios e invitaciones por texto, unidad, rol y
  estado (Activo, Dado de baja, Invitación pendiente, Invitación vencida).
  *(CU-005)*
- **RF-08 — Invitar usuario.** El sistema debe permitir que el
  administrador invite por email a una persona para ocupar el rol de
  propietario o inquilino de una unidad. La invitación debe vencer a los 7
  días y reservar el rol mientras está pendiente. Solo se puede invitar un
  inquilino a una unidad con propietario que no reside en ella. Si el email
  ya corresponde a una cuenta activa, la unidad debe asociarse
  directamente a esa cuenta. *(CU-006)*
- **RF-09 — Modificar usuario.** El sistema debe permitir que el
  administrador corrija los datos personales de un usuario (incluidos el
  documento y el email), lo desvincule de sus unidades y reinicie su
  contador mensual de solicitudes de recuperación. No se puede desvincular
  al propietario de una unidad que tiene inquilino vinculado o invitado.
  *(CU-007)*
- **RF-10 — Dar de baja usuario.** El sistema debe permitir que el
  administrador dé de baja a un usuario indicando un motivo. La baja debe
  cerrar sus sesiones, desvincularlo de sus unidades, cancelar sus
  reclamos en estado Ingresado sin adhesiones y retirar sus adhesiones y
  votos de resolución. Los datos y el historial del usuario se conservan.
  *(CU-008)*
- **RF-11 — Reactivar usuario.** El sistema debe permitir que el
  administrador reactive a un usuario dado de baja, sin restituirle
  unidades, reclamos cancelados ni adhesiones. *(CU-039)*

## 2.3 Configuración del espacio

- **RF-12 — Gestionar unidades.** El sistema debe permitir que el
  administrador consulte, agregue, modifique y dé de baja unidades
  privadas, con identificador (único entre las activas), tipo
  (Departamento, Casa, Habitación, Local, Cochera, Otro), piso/sector y
  descripción. La baja debe ser definitiva y solo posible si la unidad no
  tiene usuarios vinculados, invitaciones pendientes ni reclamos abiertos.
  *(CU-009 a CU-012)*
- **RF-13 — Gestionar ubicaciones compartidas.** El sistema debe permitir
  que el administrador consulte, agregue, modifique y dé de baja áreas
  comunes e instalaciones, con nombre (único entre las activas), tipo y
  descripción. La baja debe ser definitiva y solo posible si la ubicación
  no tiene reclamos abiertos. *(CU-013 a CU-016)*
- **RF-14 — Gestionar rubros.** El sistema debe permitir que el
  administrador consulte, agregue, modifique y dé de baja rubros, con
  nombre (único entre los activos), tipo (Mantenimiento o Convivencia),
  descripción y plazo objetivo de resolución en días (1 a 365). El tipo no
  puede cambiarse si el rubro tiene reclamos abiertos, y un cambio de plazo
  solo afecta a los reclamos categorizados después. *(CU-017 a CU-020)*
- **RF-15 — Rubros precargados.** Al crearse el espacio, el sistema debe
  cargar un conjunto inicial de rubros activos: Plomería, Electricidad,
  Gas, Ascensores, Limpieza, Albañilería y Portones y accesos
  (Mantenimiento), y Ruidos molestos, Mascotas y Uso de espacios comunes
  (Convivencia). *(CU-017)*
- **RF-16 — Conservación del historial ante bajas.** La baja de una
  unidad, ubicación compartida, rubro o usuario no debe eliminar los
  reclamos ni el historial asociados, que deben seguir siendo
  consultables. *(CU-008, CU-012, CU-016, CU-020, CU-034)*

## 2.4 Reclamos del residente

- **RF-17 — Registrar reclamo.** El sistema debe permitir que un residente
  con al menos una unidad vinculada registre un reclamo sobre una de sus
  unidades o sobre una ubicación compartida, con título, descripción y
  hasta 5 fotos JPG o PNG de hasta 5 MB cada una. El reclamo debe quedar en
  estado Ingresado, con número correlativo, fecha y hora, autor y
  prioridad base Media. *(CU-021)*
- **RF-18 — Reclamos de convivencia.** El sistema debe permitir indicar
  que un reclamo es un problema de convivencia y, opcionalmente, la unidad
  involucrada. *(CU-021, CU-025)*
- **RF-19 — Reclamos comunitarios.** El sistema debe considerar
  comunitario a todo reclamo registrado sobre una ubicación compartida. Al
  registrar uno sobre una ubicación que ya tiene reclamos abiertos, debe
  ofrecer adherir a alguno de ellos en lugar de registrar uno nuevo.
  *(CU-021, CU-027)*
- **RF-20 — Sugerencia automática de rubro.** Al registrar o modificar un
  reclamo, el sistema debe solicitar a un servicio de inteligencia
  artificial el rubro activo más adecuado del tipo correspondiente,
  enviándole solo el título, la descripción y la lista de rubros. Si el
  servicio no responde en 10 segundos, falla o devuelve un rubro inválido,
  el reclamo debe registrarse igual, sin rubro sugerido. *(CU-037, CU-021,
  CU-025)*
- **RF-21 — Consultar mis reclamos.** El sistema debe permitir que el
  residente liste, con filtros por texto, estado, ubicación y origen, los
  reclamos que registró, los comunitarios a los que adhirió y los
  registrados sobre sus unidades según las reglas de visibilidad (RF-23).
  *(CU-022)*
- **RF-22 — Consultar reclamos comunitarios.** El sistema debe permitir que
  el residente liste los reclamos comunitarios del espacio, con filtros por
  texto, ubicación compartida y estado, mostrando autor y cantidad de
  adhesiones. *(CU-023)*
- **RF-23 — Visibilidad de reclamos.** El sistema debe mostrar el detalle
  de un reclamo solo a quienes tienen acceso a él: el administrador; el
  autor; el propietario actual de la unidad (incluidos los reclamos
  anteriores a que lo fuera); el inquilino actual (solo los registrados
  mientras es inquilino); el propietario y el inquilino actuales de la
  unidad involucrada, si es de convivencia; y cualquier residente con
  unidades vinculadas, si es comunitario. No hay anonimato: quien accede ve
  autor, adherentes y autores de los comentarios. *(CU-024, ADR 0002)*
- **RF-24 — Ver detalle de reclamo.** El sistema debe mostrar los datos
  del reclamo, sus fotos, su historial, sus comentarios y, si es
  comunitario, sus adhesiones y votos de resolución, junto con las acciones
  disponibles según el usuario y el estado. *(CU-024)*
- **RF-25 — Modificar y cancelar reclamo.** El sistema debe permitir que el
  autor modifique el título, la descripción, las fotos y los datos de
  convivencia de su reclamo, o lo cancele con un motivo opcional, solo
  mientras está en estado Ingresado y no tiene adhesiones. La ubicación no
  se puede modificar. *(CU-025, CU-026)*
- **RF-26 — Adherir a reclamo comunitario.** El sistema debe permitir que
  un residente adhiera a un reclamo comunitario abierto (no Resuelto) que
  no registró, una sola vez. El adherente pasa a recibir las
  notificaciones de cambio de estado. Las adhesiones no pueden retirarse a
  pedido del residente. *(CU-027)*
- **RF-27 — Prioridad por adhesiones.** El sistema debe calcular la
  prioridad de un reclamo como la asignada por el administrador (o Media si
  no fue categorizado) más un nivel por cada 20 % de los residentes activos
  que adhirieron, con tope Urgente, y registrar cada cambio en el
  historial. *(CU-027, CU-031)*
- **RF-28 — Marcar reclamo como resuelto.** El sistema debe permitir que el
  autor de un reclamo abierto lo pase a Resuelto, con un comentario
  obligatorio. En los reclamos comunitarios, el autor y los adherentes
  votan, y el reclamo pasa a Resuelto cuando lo indica más de la mitad;
  la mayoría se recalcula al cambiar la cantidad de participantes.
  *(CU-028, ADR 0004)*

## 2.5 Gestión de reclamos por el administrador

- **RF-29 — Consultar reclamos.** El sistema debe permitir que el
  administrador liste todos los reclamos del espacio con filtros por
  texto, estado, rubro, tipo, ubicación, prioridad, solo comunitarios y
  solo vencidos, ordenados por defecto por prioridad descendente y
  antigüedad. *(CU-030)*
- **RF-30 — Categorizar reclamo.** El sistema debe permitir que el
  administrador confirme o cambie el rubro sugerido, asigne la prioridad y
  fije la fecha objetivo de resolución (por defecto, hoy más el plazo del
  rubro). La primera categorización debe pasar el reclamo de Ingresado a
  Asignado. *(CU-031)*
- **RF-31 — Circuito de estados.** El sistema debe aplicar solo las
  transiciones permitidas: Ingresado → Asignado (al categorizar) o
  Rechazado; Asignado → En curso, Resuelto o Rechazado; En curso →
  Esperando repuesto/tercero o Resuelto; Esperando repuesto/tercero → En
  curso o Resuelto; cualquier estado abierto → Resuelto por el autor
  (RF-28); Ingresado → Cancelado (RF-25, RF-10); Resuelto → Cerrado
  (RF-33). Cerrado, Rechazado y Cancelado son finales y no hay reapertura.
  *(CU-032, ADR 0004)*
- **RF-32 — Cambiar estado de reclamo.** El sistema debe permitir que el
  administrador cambie el estado de un reclamo según RF-31, con un
  comentario para el residente que es obligatorio al rechazar o resolver.
  *(CU-032)*
- **RF-33 — Cierre automático.** El sistema debe pasar a Cerrado,
  diariamente a las 00:00 hs, los reclamos que llevan más de 7 días en
  estado Resuelto. *(CU-036)*
- **RF-34 — Comentarios.** El sistema debe permitir que el administrador y
  los residentes con acceso a un reclamo no finalizado agreguen
  comentarios. El administrador puede marcarlos como internos, y estos no
  deben ser visibles para los residentes. Los comentarios no pueden
  editarse ni eliminarse. *(CU-033)*
- **RF-35 — Reclamos vencidos.** El sistema debe identificar como
  "Vencido" a todo reclamo abierto cuya fecha objetivo de resolución ya
  pasó. *(CU-024, CU-030)*

## 2.6 Historial y reportes

- **RF-36 — Historial inmutable.** El sistema debe registrar en el
  historial de cada reclamo, con fecha y hora y autor, su alta, cada cambio
  de estado (con estado anterior, nuevo y motivo), cada categorización
  (incluido el rubro sugerido si se cambió), cada cambio de prioridad,
  cada modificación del autor y cada voto de resolución. Los registros del
  historial no pueden modificarse ni eliminarse. *(CU-021, CU-025,
  CU-027, CU-028, CU-031, CU-032, CU-036)*
- **RF-37 — Historial por ubicación.** El sistema debe permitir que el
  administrador (sobre cualquier unidad o ubicación compartida, incluidas
  las dadas de baja) y el propietario (sobre sus unidades) consulten todos
  los reclamos registrados sobre una ubicación en un período, con la
  cantidad por rubro y la indicación "Problema recurrente" para los rubros
  con 3 o más reclamos en los últimos 12 meses. *(CU-034)*
- **RF-38 — Reportes.** El sistema debe permitir que el administrador
  genere, para un período, los reportes "Reclamos por estado y rubro",
  "Tiempos de resolución" (promedio, máximo y porcentaje fuera de plazo por
  rubro) y "Reclamos recurrentes por ubicación" (con un mínimo
  configurable de reclamos), y descargarlos en formato CSV. *(CU-035)*

## 2.7 Notificaciones

- **RF-39 — Notificaciones por email.** El sistema debe enviar un email,
  con el formato institucional de SIGRE, ante: invitaciones, asociación de
  unidades, recuperación y cambio de contraseña o email, baja y
  reactivación de usuarios, desvinculación de unidades, registro de un
  reclamo (al administrador y, si es comunitario, a todos los residentes
  activos), cancelación, cambios de estado, resolución, cierre automático y
  nuevos comentarios visibles. *(CU-038 y los CU que lo incluyen)*
- **RF-40 — Destinatarios de los cambios de estado.** El sistema debe
  notificar los cambios de estado a los interesados del reclamo: autor,
  adherentes, propietario actual de la unidad (si no es el autor) y, en los
  reclamos de convivencia con unidad involucrada, su propietario e
  inquilino actuales. Debe omitir al usuario que realizó la acción y a los
  usuarios dados de baja. *(CU-038)*
- **RF-41 — Registro y reintento de envíos.** El sistema debe registrar
  cada envío de email con fecha y hora, destinatario, asunto y resultado,
  y reintentar hasta 3 veces, cada 5 minutos, los envíos fallidos. El envío
  debe hacerse en segundo plano, sin bloquear la operación que lo origina.
  *(CU-038)*

## Trazabilidad CU → RF

| CU | RF |
|---|---|
| CU-001 | RF-01 |
| CU-002 | RF-02, RF-05 |
| CU-003 | RF-03, RF-05 |
| CU-004 | RF-04, RF-05 |
| CU-005 | RF-07 |
| CU-006 | RF-06, RF-08 |
| CU-007 | RF-09 |
| CU-008 | RF-10, RF-16 |
| CU-009 a CU-012 | RF-12, RF-16 |
| CU-013 a CU-016 | RF-13, RF-16 |
| CU-017 a CU-020 | RF-14, RF-15, RF-16 |
| CU-021 | RF-17, RF-18, RF-19, RF-20, RF-36 |
| CU-022 | RF-21, RF-23 |
| CU-023 | RF-22 |
| CU-024 | RF-23, RF-24, RF-35 |
| CU-025 | RF-18, RF-20, RF-25, RF-36 |
| CU-026 | RF-25 |
| CU-027 | RF-19, RF-26, RF-27, RF-36 |
| CU-028 | RF-28, RF-31, RF-36 |
| CU-030 | RF-29, RF-35 |
| CU-031 | RF-27, RF-30, RF-36 |
| CU-032 | RF-31, RF-32, RF-36 |
| CU-033 | RF-34 |
| CU-034 | RF-16, RF-37 |
| CU-035 | RF-38 |
| CU-036 | RF-33, RF-36 |
| CU-037 | RF-20 |
| CU-038 | RF-39, RF-40, RF-41 |
| CU-039 | RF-11 |
