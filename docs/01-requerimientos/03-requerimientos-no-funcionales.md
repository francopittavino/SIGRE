# 3. Requerimientos No Funcionales

> Aprobado en sesión 2026-11-02. Fuente para la sección 3 de la
> plantilla 02. Se organizan según las características de calidad de la
> norma ISO/IEC 25010. Cada RNF incluye un criterio de verificación para
> poder comprobarlo en el plan de pruebas.

## 3.1 RNF-01 — Seguridad: autenticación y manejo de credenciales

- Las contraseñas deben almacenarse con una función de hash adaptativa y
  con sal (por ejemplo, bcrypt o Argon2); nunca en texto plano ni con
  cifrado reversible.
- Toda la comunicación entre el navegador y el servidor debe viajar
  cifrada mediante HTTPS (TLS 1.2 o superior).
- Los enlaces de invitación, recuperación de contraseña y confirmación de
  email deben usar tokens aleatorios no predecibles, de un solo uso y con
  vencimiento (7 días para invitaciones; 30 minutos para los demás).
- La sesión debe cerrarse automáticamente tras 60 minutos de
  inactividad.
- El sistema no debe revelar si un email está registrado (mensajes
  idénticos en inicio de sesión y recuperación; ver CU-001 y CU-002).

**Verificación:** inspección de la base de datos (no hay contraseñas
legibles); prueba de acceso por HTTP (redirige a HTTPS); prueba de
reutilización y de vencimiento de enlaces; prueba de expiración de sesión.

## 3.2 RNF-02 — Seguridad: control de acceso

- Cada operación debe autorizarse en el servidor según el rol del usuario
  y su relación con la unidad y el reclamo (reglas de visibilidad de
  RF-23), no solo ocultando opciones en la interfaz.
- Las fotos adjuntas a un reclamo solo deben poder descargarse por
  usuarios con acceso a ese reclamo; no deben ser accesibles mediante una
  URL pública.
- Los comentarios internos del administrador nunca deben enviarse al
  navegador de un residente.
- Toda entrada del usuario debe validarse en el servidor, además del
  navegador, para prevenir inyección (SQL, HTML/JS) y carga de archivos de
  tipo no permitido.

**Verificación:** pruebas de acceso directo por URL o API a reclamos,
fotos y comentarios internos con usuarios sin permiso (deben ser
rechazadas); pruebas con entradas maliciosas típicas (OWASP Top 10).

## 3.3 RNF-03 — Integridad y auditabilidad

- El historial de cada reclamo y los comentarios deben ser de solo
  agregado: el sistema no debe ofrecer ninguna operación que modifique o
  elimine sus registros, tampoco para el administrador.
- La fecha y hora de cada registro debe tomarse del reloj del servidor,
  no del dispositivo del usuario, y mostrarse en la zona horaria de
  Argentina (UTC−3).
- Ninguna entidad con reclamos asociados (usuario, unidad, ubicación,
  rubro) debe borrarse físicamente: se da de baja y se conserva.
- Las operaciones que modifican varios datos a la vez (por ejemplo, la
  baja de un usuario, que cancela reclamos y retira adhesiones) deben ser
  atómicas: se aplican completas o no se aplica ninguna.

**Verificación:** prueba de que no existe ruta, pantalla ni endpoint para
editar o eliminar historial o comentarios; prueba de interrupción a mitad
de una operación compuesta (no deben quedar datos parciales).

## 3.4 RNF-04 — Privacidad y protección de datos personales

- El tratamiento de datos personales (documento, teléfono, email) debe
  ajustarse a la Ley 25.326 de Protección de Datos Personales: se
  recolectan solo los datos necesarios para la gestión de reclamos y se
  informa su finalidad al completar el registro.
- Al servicio de inteligencia artificial solo deben enviarse el título y
  la descripción del reclamo y la lista de rubros; nunca datos personales,
  la ubicación ni las fotos (CU-037).
- Los datos personales de un residente solo deben mostrarse a quienes los
  necesitan según las reglas de visibilidad (RF-23).

**Verificación:** revisión de las solicitudes enviadas al servicio de IA;
revisión del texto informativo en el registro.

## 3.5 RNF-05 — Usabilidad

- La interfaz debe estar en español (variante rioplatense, coherente con
  los mensajes definidos en las fichas de CU).
- Los errores de validación deben mostrarse junto al campo afectado,
  indicando la regla incumplida, y conservar los datos ya ingresados.
- Las acciones irreversibles (bajas, cancelación de reclamos, marcar como
  resuelto) deben pedir confirmación explícita.
- Un residente sin capacitación previa debe poder registrar un reclamo en
  menos de 3 minutos.

**Verificación:** prueba de usabilidad con al menos 3 personas ajenas
al equipo, midiendo el tiempo para registrar un reclamo y consultar su
estado.

## 3.6 RNF-06 — Compatibilidad y portabilidad

- El sistema debe ser una aplicación web; no requiere instalación en el
  dispositivo del usuario.
- Debe funcionar en las dos últimas versiones estables de Chrome,
  Firefox, Edge y Safari.
- La interfaz debe adaptarse a pantallas desde 360 px de ancho
  (teléfonos), ya que se espera que los residentes registren reclamos y
  saquen fotos desde el celular.

**Verificación:** prueba de los CU principales (CU-001, CU-021, CU-024,
CU-031, CU-032) en cada navegador y en un teléfono.

## 3.7 RNF-07 — Eficiencia de desempeño

- Las consultas paginadas (20 resultados por página) y el detalle de un
  reclamo deben responder en menos de 2 segundos con un volumen de
  200 unidades y 10.000 reclamos.
- Registrar un reclamo debe completarse en menos de 15 segundos, incluido
  el tiempo máximo de espera de 10 segundos del servicio de IA (CU-037).
- El envío de emails no debe demorar la respuesta al usuario (se realiza
  en segundo plano; CU-038).

**Verificación:** prueba de carga con un conjunto de datos generado de
ese volumen.

## 3.8 RNF-08 — Fiabilidad

- La falla o lentitud del servicio de IA no debe impedir registrar ni
  modificar un reclamo (CU-037).
- La falla del servicio de email no debe impedir ninguna operación; los
  envíos fallidos se reintentan y quedan registrados (CU-038).
- El cierre automático de reclamos (CU-036) debe ser idempotente: si se
  ejecuta dos veces el mismo día, o se ejecuta tarde, no debe duplicar
  registros ni omitir reclamos vencidos.
- Debe realizarse una copia de seguridad de la base de datos y de las
  fotos diariamente, conservando las últimas 7.

**Verificación:** pruebas con los servicios externos simulados caídos;
ejecución repetida del proceso de cierre; restauración de una copia de
seguridad en un entorno de prueba.

## 3.9 RNF-09 — Mantenibilidad

- El modelo de dominio debe poder aplicarse a otros espacios de
  convivencia compartida (barrios privados, residencias) sin cambios
  estructurales: los tipos de unidad, de ubicación compartida y los rubros
  son datos configurables, no código (objetivo específico 2 de la
  propuesta; ADR 0001).
- Los servicios externos (IA y email) deben accederse a través de una
  interfaz propia del sistema, de modo que puedan reemplazarse por otro
  proveedor sin modificar la lógica de los casos de uso.
- Los parámetros de negocio (plazo de cierre automático, porcentaje de
  adhesiones por nivel de prioridad, vencimientos de enlaces, límites de
  fotos) deben estar centralizados en configuración.
- Las reglas del circuito de estados deben tener pruebas automatizadas
  (objetivo específico 5 de la propuesta).

**Verificación:** revisión de código; ejecución de las pruebas
automatizadas del circuito de estados y del historial.
