# Tabla de posiciones

**Módulo:** datos
**Estado:** implementada

## Problema
La liga no tiene una consulta que muestre la tabla de posiciones del torneo. Se necesita obtenerla desde los partidos cargados y verla al ejecutar `python liga.py`.

## Decisiones
- Incluir todos los equipos de `partidos.csv`, aun sin partidos jugados.
- Contar solo partidos con ambos goles cargados; esos partidos aportan estadísticas.
- Mostrar equipo, partidos jugados, ganados, empatados, perdidos, goles a favor, goles en contra, diferencia de gol y puntos. Victoria: 3 puntos; empate: 1; derrota: 0.
- Ordenar por puntos, diferencia de gol y goles a favor descendentes; desempatar por nombre ascendente.
- La ejecución manual imprime encabezados y una fila por equipo.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | seguidor del torneo | consultar la tabla de posiciones | conocer el rendimiento de cada equipo |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | hay equipos registrados en partidos, incluso sin partidos completos | se consulta la tabla | aparece una fila por equipo con todas las estadísticas definidas; los equipos sin partidos completos tienen todas sus estadísticas en cero, incluidos goles a favor, goles en contra y diferencia de gol |
| CA-2 | HU-1 | hay partidos completos y partidos sin goles cargados | se consulta la tabla | solo los completos cuentan; victorias, empates, derrotas y puntos siguen el sistema 3/1/0 |
| CA-3 | HU-1 | dos o más equipos tienen estadísticas | se consulta la tabla | las filas siguen el orden por puntos, diferencia, goles a favor y nombre definido arriba |
| CA-4 | HU-1 | están cargados los partidos del torneo | se ejecuta `python liga.py` | se imprime la tabla con encabezados y una fila por equipo |

## Fuera de alcance
- Cambiar el formato o los datos fuente del CSV.
- Incorporar estadísticas o criterios de desempate adicionales.
