# Plan: Tabla de posiciones

**Módulo:** datos
**Spec:** `spec.md`

## Archivo de código

- `liga.py`

## Enfoque

- Agregar `sql/posiciones.sql` para derivar equipos y estadísticas desde SQLite.
- Agregar en `liga.py` una función pública que delegue la consulta a `consultar`.
- Mostrar el resultado de esa función en la ejecución directa del módulo.
- Usar SQL determinista para el orden y excluir partidos incompletos de los cálculos.

## Estándares que aplican

- SQL independiente en `sql/`, columnas explícitas, alias `AS`, palabras clave en mayúscula y máximo 25 líneas.
- Python con nombres `snake_case`, type hints en funciones nuevas y docstring pública de una línea.
- No asumir orden de entrada; tratar explícitamente goles `NULL`; sin dependencias nuevas.

## Riesgos y casos borde

- Un partido parcialmente cargado no debe afectar ninguna estadística.
- Equipos sin partidos completos deben aparecer con estadísticas en cero.
- Desempates deben producir el mismo orden en cada ejecución.
