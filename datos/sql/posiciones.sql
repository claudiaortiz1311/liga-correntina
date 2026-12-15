WITH equipos AS (SELECT local AS equipo FROM partidos UNION SELECT visitante AS equipo FROM partidos),
aportes AS (SELECT local AS equipo, goles_local AS gf, goles_visitante AS gc,
CASE WHEN goles_local > goles_visitante THEN 1 ELSE 0 END AS ganados,
CASE WHEN goles_local = goles_visitante THEN 1 ELSE 0 END AS empatados,
CASE WHEN goles_local < goles_visitante THEN 1 ELSE 0 END AS perdidos,
CASE WHEN goles_local > goles_visitante THEN 3 WHEN goles_local = goles_visitante THEN 1 ELSE 0 END AS puntos
FROM partidos WHERE goles_local IS NOT NULL AND goles_visitante IS NOT NULL
UNION ALL
SELECT visitante AS equipo, goles_visitante AS gf, goles_local AS gc,
CASE WHEN goles_visitante > goles_local THEN 1 ELSE 0 END AS ganados,
CASE WHEN goles_visitante = goles_local THEN 1 ELSE 0 END AS empatados,
CASE WHEN goles_visitante < goles_local THEN 1 ELSE 0 END AS perdidos,
CASE WHEN goles_visitante > goles_local THEN 3 WHEN goles_visitante = goles_local THEN 1 ELSE 0 END AS puntos
FROM partidos WHERE goles_local IS NOT NULL AND goles_visitante IS NOT NULL
)
SELECT e.equipo, COUNT(a.gf) AS partidos_jugados,
COALESCE(SUM(a.ganados), 0) AS ganados, COALESCE(SUM(a.empatados), 0) AS empatados,
COALESCE(SUM(a.perdidos), 0) AS perdidos, COALESCE(SUM(a.gf), 0) AS goles_favor,
COALESCE(SUM(a.gc), 0) AS goles_contra,
COALESCE(SUM(a.gf), 0) - COALESCE(SUM(a.gc), 0) AS diferencia_gol,
COALESCE(SUM(a.puntos), 0) AS puntos
FROM equipos AS e
LEFT JOIN aportes AS a ON e.equipo = a.equipo
GROUP BY e.equipo
ORDER BY puntos DESC, diferencia_gol DESC, goles_favor DESC, e.equipo ASC;
