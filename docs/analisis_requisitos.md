# Análisis de Requisitos y Cálculo RPN

## Funcionalidades Críticas y Evaluación de Riesgos
RPN = Severidad × Ocurrencia × Detección
(Escala 1-10 para cada factor)

1. Autenticación de Usuarios
   - Severidad (9): La falla podría comprometer datos sensibles
   - Ocurrencia (4): Problemas ocasionales con el proceso de login
   - Detección (2): Fácil de detectar mediante logs y monitoreo
   - RPN = 9 × 4 × 2 = 72

2. Búsqueda de Habitaciones Disponibles
   - Severidad (8): Mostrar disponibilidad incorrecta afecta directamente las reservas
   - Ocurrencia (5): Problemas moderados con la sincronización de datos
   - Detección (3): Detectable mediante validación de reservas
   - RPN = 8 × 5 × 3 = 120

3. Proceso de Reserva
   - Severidad (9): Errores pueden resultar en reservas duplicadas o pérdidas
   - Ocurrencia (3): Baja frecuencia debido a validaciones
   - Detección (4): Requiere verificación manual en algunos casos
   - RPN = 9 × 3 × 4 = 108

4. Procesamiento de Pagos
   - Severidad (10): Errores financieros son críticos
   - Ocurrencia (2): Sistema de pagos es generalmente confiable
   - Detección (3): Sistema automatizado de reconciliación
   - RPN = 10 × 2 × 3 = 60

5. Validación de Disponibilidad
   - Severidad (8): Puede resultar en overbooking
   - Ocurrencia (4): Problemas ocasionales con reservas simultáneas
   - Detección (3): Sistema de bloqueo temporal implementado
   - RPN = 8 × 4 × 3 = 96

6. Gestión de Sesiones de Usuario
   - Severidad (7): Puede afectar la experiencia del usuario
   - Ocurrencia (3): Problemas ocasionales con tokens
   - Detección (2): Fácil de detectar con monitoreo
   - RPN = 7 × 3 × 2 = 42

7. Cálculo de Precios
   - Severidad (9): Errores afectan directamente los ingresos
   - Ocurrencia (2): Sistema de cálculo es estable
   - Detección (3): Verificable mediante auditorías
   - RPN = 9 × 2 × 3 = 54

8. Cancelación de Reservas
   - Severidad (7): Puede afectar la disponibilidad
   - Ocurrencia (3): Frecuencia moderada
   - Detección (2): Fácilmente detectable
   - RPN = 7 × 3 × 2 = 42

9. Gestión de Base de Datos
   - Severidad (10): Crítico para toda la operación
   - Ocurrencia (2): Sistema de base de datos es estable
   - Detección (4): Requiere monitoreo constante
   - RPN = 10 × 2 × 4 = 80

10. Validación de Fechas
    - Severidad (8): Puede causar conflictos en reservas
    - Ocurrencia (4): Problemas ocasionales con zonas horarias
    - Detección (2): Fácil de detectar mediante validación
    - RPN = 8 × 4 × 2 = 64

## Resumen de Prioridades (ordenado por RPN)
1. Búsqueda de Habitaciones (RPN: 120)
2. Proceso de Reserva (RPN: 108)
3. Validación de Disponibilidad (RPN: 96)
4. Gestión de Base de Datos (RPN: 80)
5. Autenticación de Usuarios (RPN: 72)
6. Validación de Fechas (RPN: 64)
7. Procesamiento de Pagos (RPN: 60)
8. Cálculo de Precios (RPN: 54)
9. Gestión de Sesiones (RPN: 42)
10. Cancelación de Reservas (RPN: 42)

## Conclusiones
Las áreas que requieren mayor atención según el análisis RPN son:
1. Sistema de búsqueda y disponibilidad de habitaciones
2. Proceso de reserva y validación
3. Gestión y consistencia de la base de datos