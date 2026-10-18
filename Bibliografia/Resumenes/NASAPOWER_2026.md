---
title: "NASA POWER: documentación de metodología, radiación solar y validación (Release 10)"
tipo: manual
autor: "NASA POWER Project (NASA Langley Research Center / Earth Science Division)"
anio: 2026
densidad: ejecutivo
fecha_resumen: 2026-10-18
fuente_original: "Bibliografia/Fuentes/NASA_POWER/ (NASAPOWER_Metodologia.pdf, NASAPOWER_MetodologiaRadiacionSolar.pdf, NASAPOWER_ValidacionSolar.pdf, NASAPOWER_Citas.pdf; páginas web de la documentación de NASA POWER guardadas el 17/10/2026)"
tags: [fotovoltaica, radiacion-solar, base-de-datos, NASA-POWER, CERES, MERRA-2, validacion]
related: []
---

# NASA POWER: metodología, radiación solar y validación (NASA POWER Project, 2026)

## Referencia IEEE

NASA POWER Project, "POWER Data Methodology" y subapartados "Energy Fluxes Overview", "Solar Flux Assessment" y "References," *NASA POWER Docs*, NASA Langley Research Center. [En línea]. Acceso: 17 oct. 2026. (La URL no figura en los PDF guardados; añadirla desde el navegador antes de pasarla a `biblio.bib`. Versión de la documentación citada: POWER Release 10; el año de publicación no consta en la fuente, se usa el de acceso.)

## Resumen

POWER (Prediction Of Worldwide Energy Resources) ofrece datos solares y meteorológicos globales y continuos derivados de satélite y reanálisis, pensados para zonas con pocas medidas de superficie. La radiación solar procede de observaciones satelitales invertidas a insolación en superficie: SRB 4-IP para 1984-2000, CERES SYN1deg Ed. 4.2 desde 2001 hasta unos 3-4 meses antes del tiempo actual, y CERES FLASHFlux v4A hasta aproximadamente 1 semana de tiempo real. La rejilla de radiación es de 1° × 1° (WGS84). La meteorología sale del reanálisis MERRA-2 (y GEOS 5.12.4 FP-IT en casi tiempo real). La validación se hace contra estaciones BSRN y arroja sesgos de GHI cercanos a cero, con RMSE que baja al agregar en el tiempo (hora, día, mes).

## Contenido técnico

### Fuentes y resolución (Metodologia, pp. 1-3; MetodologiaRadiacionSolar)
- **Radiación (SW/LW) y nubosidad**: satélite + modelos de transferencia radiativa; resolución espacial de la rejilla de entrada, **1,0° lat × 1,0° lon** (Release 9, texto confirmado sobre la imagen de la página).
- **Meteorología**: MERRA-2 (1981 hasta unos meses del tiempo real) y GEOS 5.12.4 FP-IT (hasta unos días del tiempo real); resolución **½° lat × ⅝° lon** (leído sobre la imagen; el texto extraído del PDF lo daba corrupto). MERRA-2 y GEOS 5.12.4 son "esencialmente la misma versión", lo que minimiza discontinuidades.
- Desde la Release 9 hay datos horarios para ciertos parámetros. La Release 10 migra todo a un pipeline en la nube con cadena independiente por fuente.
- Cadena temporal de la radiación solar diaria (MetodologiaRadiacionSolar):

| Periodo | Fuente | Nota |
|---|---|---|
| 01/01/1984-31/12/2000 | GEWEX SRB R4-IP (Stackhouse et al., 2020) | rejilla 1°×1°, salida original cada 3 h |
| 01/01/2001-~3-4 meses antes del presente | CERES SYN1deg Ed. 4.2 | incorpora nubes geoestacionarias, flujos horarios globales (Rutan et al., 2015); se publica con más de 6 meses de retraso en su versión de calidad climática |
| fin de SYN1deg-~1 semana del presente | CERES FLASHFlux v4A | no es de calidad climática y no se reprocesa |

- POWER concatena estas fuentes; **no se recomienda usarlas para tendencias climáticas** que crucen cambios de fuente sin evaluar discontinuidades.

### Algoritmos
- **SRB 4-IP SW**: método de Pinker y Laszlo (1992) modificado; nubes de ISCCP HX, perfiles de ISCCP nnHIRS y MERRA-2, aerosol MACv1; radiancias satelitales a albedo TOA con modelos ERBE; el modelo radiativo ajusta albedo de superficie, espesor óptico de aerosol y de nube hasta igualar el flujo TOA. LW con Fu-Liou.
- **SYN1deg**: algoritmos CERES (Terra y Aqua) más nubes geoestacionarias; también aporta nubosidad (frecuencias: despejado ≤10 %, nubes rotas 10-70 %, casi cubierto ≥70 %) y UV (UVA 315-400 nm, UVB 280-315 nm).
- **FLASHFlux**: algoritmo paramétrico LPSA: $F_{sd} = F_{toa}\,T_a\,T_c$ (con $T_a$ transmitancia de atmósfera despejada y $T_c$ de nubes).
- DHI y DNI se tratan como componentes de la irradiancia global (GHI) horizontal en cielo real (all-sky).

### Validación contra BSRN (ValidacionSolar)
Contexto de incertidumbre en tierra: la WCRP estimó en 1989 incertidumbres "extremo a extremo" del 6-12 % en estaciones rutinarias; las BSRN serían unas 2 veces más precisas.

Insolación SW all-sky horizontal (GHI), cifras de la fuente:

| Producto | Escala (periodo) | Región | Sesgo (%) | RMSE (%) |
|---|---|---|---|---|
| SRB 4-IP | diaria (1992-jun. 2017) | todas las estaciones | 0,7 | 16,6 |
| SRB 4-IP | mensual (1992-jun. 2017) | todas las estaciones | -5,8 | 8,6 |
| CERES SYN1deg Ed. 4.1 | horaria (ene., abr., jul., oct. 2019) | todas | -0,1 | 12,6 |
| CERES SYN1deg Ed. 4.1 | diaria (2000-2020) | todas | 0,3 | 13,5 |
| CERES SYN1deg Ed. 4.1 | mensual (2000-2020) | todas | 0,03 | 5,7 |
| FLASHFlux 4A | horaria (ene., abr., jul., oct. 2019) | todas | -1,8 | 15,3 |

- Por latitud (SYN1deg, GHI): equatorward de 60° (relevante para Madrid, ~40° N) horaria 0,9 / 13,1; diaria 0,2 / 12,1; mensual -0,03 / 4,7. Poleward de 60°: diaria 2,1 / 36,5; mensual 1,2 / 20,2.
- Componentes (SYN1deg, todas las estaciones, 2000-2020): DHI diaria -0,6 / 28,8, mensual -0,1 / 15,0; DNI diaria 3,5 / 36,3, mensual 2,0 / 13,7. **DNI y DHI son bastante peores que GHI.**
- Gráficas: dispersión y histograma de diferencias frente a BSRN (por producto y escala); en FLASHFlux horario, N = 3012, R² = 0,93, sesgo -3,2 W/m² (-1,8 %), RMS 27,9 W/m² (15,3 %).
- La validación de SRB 4-IP cubre un periodo más largo que el disponible en POWER; la fuente indica que las estadísticas son aplicables igualmente.

### Cómo citar (Citas)
- El PDF `NASAPOWER_Citas.pdf` es **solo la lista de referencias** que respaldan la documentación (ASHRAE 2013, Pinker y Laszlo 1992, Rutan et al. 2015, Stackhouse et al. 2020, White et al. 2008 y 2011, entre otras). **No contiene una fórmula de cita ni texto de agradecimiento para POWER** (no especificado en la fuente). Para el TFM se cita la propia documentación (referencia IEEE de arriba) y, si se quiere precisar la fuente de un dato, el artículo original (p. ej. Rutan et al., 2015, para SYN1deg), localizado en esa lista.

## Datos clave (con documento)
- Resolución radiación 1° × 1°; meteorología ½° × ⅝° (Metodologia, p. 2).
- Fuentes de radiación: SRB 4-IP 1984-2000, SYN1deg Ed. 4.2 desde 2001, FLASHFlux ~última semana (MetodologiaRadiacionSolar, p. 1).
- GHI SYN1deg diaria, todas las estaciones: sesgo 0,3 %, RMSE 13,5 %; mensual 0,03 % / 5,7 % (ValidacionSolar).
- GHI SYN1deg horaria: sesgo -0,1 % / RMSE 12,6 % (solo 4 meses de 2019).
- DNI diaria: sesgo 3,5 % / RMSE 36,3 %; DHI diaria: -0,6 % / 28,8 %.
- FLASHFlux horaria: -1,8 % / 15,3 %; no calidad climática.
- Validación sobre malla de 1° y estaciones BSRN; no es una validación específica para Madrid (no especificado en la fuente).

## Relevancia para el TFM
- **Capítulos del índice a los que aporta**: comparación de bases de datos de radiación y cálculo de P50/P90 (`Memoria/analisis/comparacion-bbdd-radiacion.md`), cap. 6 (recurso solar, simulación PVsyst).
- **Qué aporta exactamente**: caracteriza el origen, la resolución gruesa (1°, ~100 km) y la incertidumbre documentada de los datos POWER, útil para justificar si se usa o no frente a PVGIS/AEMET y para cuantificar la incertidumbre del recurso.
- **Confianza en los datos**: cifras leídas del texto y, donde el texto extraído venía desordenado (tabla SRB mensual, resolución meteorológica), contrastadas sobre la imagen de la página. La tabla de FLASHFlux horaria por región no se ha reproducido por riesgo de desorden de columnas (solo "todas las estaciones", confirmada por el gráfico).

## Notas de procesamiento
- Nivel Ejecutivo; los 4 PDF (4 + 3 + 5 + 10 páginas) leídos en texto; se omitieron los gráficos de dispersión (solo descritos) y los listados completos de referencias de `Citas` (no se transcriben).
- Los PDF son páginas web guardadas el 17/10/2026 (fecha de acceso); no incluyen URL ni fecha de publicación de la documentación.
- Omisiones: sin fórmula de cita oficial; sin valores de validación de MERRA-2 (meteorología) ni de otros parámetros distintos de la radiación solar, por estar fuera del encargo.
