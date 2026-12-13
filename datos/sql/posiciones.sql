WITH resultados AS (
  SELECT local AS equipo, goles_local AS favor, goles_visitante AS contra
  FROM partidos
  WHERE goles_local IS NOT NULL
  UNION ALL
  SELECT visitante AS equipo, goles_visitante AS favor, goles_local AS contra
  FROM partidos
  WHERE goles_local IS NOT NULL
)
SELECT equipo, COUNT(*) AS jugados,
  SUM(favor > contra) AS ganados, SUM(favor = contra) AS empatados,
  SUM(favor < contra) AS perdidos, SUM(favor) AS goles_favor,
  SUM(contra) AS goles_contra, SUM(favor) - SUM(contra) AS diferencia,
  SUM(favor > contra) * ? + SUM(favor = contra) * ? AS puntos
FROM resultados
GROUP BY equipo
ORDER BY puntos DESC, diferencia DESC, goles_favor DESC, equipo ASC;
