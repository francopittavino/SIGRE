# 0006. Casos de uso a implementar para la defensa

Fecha: 2026-12-07
Estado: Propuesta

## Contexto

En la devolución de la Entrega 2 la docente preguntó si se van a
implementar todos los casos de uso para defender el proyecto. Hay 38 CU
especificados (CU-001 a CU-039, sin CU-029).

## Opciones evaluadas

- **A. Implementar los 38 CU.**
- **B. Implementar un núcleo de ~24 CU** que recorre el circuito completo
  del reclamo y dejar los ABM secundarios solo especificados.
- **C. Implementar todos salvo CU-002 Recuperar contraseña.**

## Decisión

Opción C. Los ABM (modificar y dar de baja usuarios, unidades, ubicaciones
y rubros), la gestión de perfil y la modificación y cancelación de
reclamos se consideran parte importante del sistema. Recuperar contraseña
es una funcionalidad estándar que no aporta al dominio del problema, por lo
que queda especificada pero no se implementa.

## Consecuencias

- Se implementan 37 de los 38 CU.
- RF-02 queda especificado y fuera de la implementación; el token de
  verificación se sigue usando para el cambio de email (CU-003).
- CU-007 Modificar usuario se implementa sin la opción de reiniciar el
  contador mensual de solicitudes de recuperación (parte de RF-09), que
  solo tiene sentido con CU-002.
- Respuesta a la docente: se implementan todos los CU salvo CU-002.
