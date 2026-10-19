---
title: "Selección de la base de datos de radiación solar — Meteonorm 8.2 vs PVGIS 5.3 (SARAH-3) vs NASA POWER"
tipo: analisis-tecnico
autor: ingeniero-dominio
fecha: 2026-09-26
estado: propuesta (pendiente de validación por Mario)
fase_erma: "Fase 1.3 — Datos de partida: radiación solar y clima"
encargo: "Comparar 3 BBDD de recurso solar y elegir una de forma justificada (formato Arcas 3.4 + guía ERMA diap. 8-9)"
script: "Memoria/analisis/scripts/bbdd_radiacion.py"
datos: "Datos/Radiacion/"
tags: [radiacion, meteo, PVGIS, SARAH-3, Meteonorm, NASA-POWER, TMY, P90, PVsyst, fase-1.3]
---

## Selección de la base de datos de radiación solar

> **Regla aplicada.** Todas las cifras de irradiación salen de ficheros guardados en
> `Datos/Radiacion/` y se recalculan con `Memoria/analisis/scripts/bbdd_radiacion.py`. Los
> valores de Meteonorm **no los he inventado ni estimado**: salen del `.SIT` que el propio PVsyst
> 8.0.19 de Mario generó para Tres Cantos el 30/12/2025 (copiado a `Datos/Radiacion/PVsyst_SIT/`).
> Los datos técnicos de cada base de datos llevan su fuente al final (§8). Lo que no he podido
> contrastar figura como **no verificado**.

## 0. Resultado en una línea

| | |
| --- | --- |
| **Base de datos elegida** | **PVGIS 5.3, radiación PVGIS-SARAH-3 + meteorología ERA5, 2005-2023**. Fichero para PVsyst: TMY horario de la API (`Tres Cantos_PVGIS_API_TMY`), que Mario ya tiene cargado y que es el mismo del trabajo previo. |
| **Motivo** | Es la única de las tres con **datos horarios reales** (no sintéticos) y **19 años reales** para sacar P50/P90, con el píxel más fino (0,05°) y la validación publicada más reciente. El modelo horario de batería y el criterio del 80 % renovable hora a hora lo necesitan. |
| **Lo que hay que declarar** | Con el criterio de Arcas (cercanía a la media) **ganaría Meteonorm**. El TMY de PVGIS es el **más optimista** de los tres: +2,5 % sobre la media de las tres BBDD y +1,3 % sobre la media real 2005-2023 de su propia serie. |

GHI anual de las tres candidatas (kWh/m²·año): **Meteonorm 8.2 = 1.723,9** · **PVGIS 5.3 TMY =
1.785,8** · **NASA POWER 2001-2020 = 1.717,1** · media de las tres = 1.742,2.

El trabajo previo del Módulo 6 eligió también PVGIS, pero **con una tabla de justificación que
tiene errores** (§4). La elección se mantiene y los argumentos cambian: hay que decirlo así en la
memoria, porque la corrigió el tutor.

---

## 1. Criterios de comparación y de dónde salen

### 1.1 TFM de Manuel Arcas (`TFM_M_A.pdf`, apartado 3.4, pp. 6-8 impresas)

Compara las tres bases que PVsyst importa de forma nativa (NASA-SSE, Meteonorm y PVGIS), muestra
la GHI anual de las tres en el histograma de PVsyst y **elige la que más se acerca a la media**
(Meteonorm, 1.741 kWh/m²; PVGIS la más optimista y NASA la más pesimista). Cierra con la
irradiación mensual de la elegida y una tabla de parámetros: fuentes de datos, cobertura temporal,
cobertura espacial, resolución espacial, resolución temporal, variables principales, método de
generación y actualización.

### 1.2 Guía ERMA de Julio Amador (`GUIA_PLANTILLA Estudio Autoconsumo FV ERMA20.pptx`)

- **Diap. 8** (criterios de NREL, *Best Practices Handbook for the Collection and Use of Solar
  Resource Data*, NREL/TP-5D00-63112, 2015): período de registro · resolución temporal ·
  cobertura espacial · resolución espacial · variables disponibles · control de calidad ·
  incertidumbre · disponibilidad · actualizaciones · **existencia de TMY**.
- **Diap. 9**: tabla BBDD 1/2/3 con n.º de años con medidas, resolución temporal, resolución
  espacial, fuente de datos, precisión y otras características. «Es conveniente comparar los
  valores medios diarios y/o mensuales» y «justificar la base de datos».

### 1.3 Criterios propios del proyecto (y por qué pesan)

| Criterio | Motivo en este TFM |
| --- | --- |
| **Datos horarios reales** | El modelo de batería en Excel cruza hora a hora la generación con una carga plana 24/7 (3.832 MWh/año). El proyecto de RD de CPD pide un 80 % renovable **hora a hora**. Una secuencia horaria sintética (días generados al azar) reproduce la media mensual pero no las rachas reales de días nublados, que es lo que dimensiona una batería. |
| **Resolución espacial fina** | V1 y V2 están en el edificio; V3 está a ~3 km, en Colmenar Viejo. Conviene poder distinguir los dos puntos (§5.3). |
| **Variabilidad interanual real** | P50/P90 (como hace Arcas en PVsyst) necesita la dispersión entre años, no solo la media. |
| **Reproducibilidad** | El tribunal debe poder rehacer la descarga sin licencia. |

---

## 2. Candidatas

Las tres que PVsyst 8 importa de forma nativa, como en Arcas, **sustituyendo NASA-SSE por NASA
POWER**:

1. **Meteonorm 8.2** (Meteotest), base integrada en PVsyst.
2. **PVGIS 5.3** (JRC, Comisión Europea), radiación **PVGIS-SARAH-3**.
3. **NASA POWER** (NASA Langley), radiación CERES SYN1deg + meteorología MERRA-2.

**Por qué NASA POWER y no NASA-SSE.** La propia ayuda de PVsyst dice que NASA-SSE (1983-2005,
1° × 1°) «ya no se actualiza y ha sido sustituida por NASA-POWER», y el tutorial v8 la presenta
como último recurso, «si Meteonorm devuelve errores». NASA-SSE se mantiene como **columna de
contraste** porque es la que usaron Arcas y el trabajo previo, y Mario ya la tiene importada
(`Tres Cantos_Nasa_1983.SIT`).

**Alternativas valoradas y no incluidas como candidata:**

- **PVGIS-ERA5** (reanálisis, 0,25°): sale en la misma API. Se usa solo como contraste, porque en
  Europa PVGIS da SARAH-3 por defecto y el reanálisis tiene peor resolución y, en general, más
  error en radiación que el satélite (afirmación general **no verificada** con cifra para este
  punto). Aquí da 1.749,5 kWh/m²·año, un 0,8 % por debajo de SARAH-3.
- **Solcast / Solargis / CAMS**: series horarias de satélite de calidad comparable o mejor, pero
  de pago o con registro, y el tribunal no las podría reproducir. No aportan un argumento que
  compense eso en un TFM.

---

## 3. Tabla comparativa (filas de la diap. 9 + diap. 8 + Arcas)

| Característica | **Meteonorm 8.2** | **PVGIS 5.3 (SARAH-3)** | **NASA POWER** |
| --- | --- | --- | --- |
| Organismo | Meteotest (Suiza), privado | JRC — Comisión Europea | NASA Langley Research Center |
| **Período de registro (años con medidas)** | Radiación **2001-2020** (20 años) según el `.SIT` de PVsyst («Meteonorm 8.2 (2001-2020)»). El manual de teoría [F1] **no declara ese periodo**: solo da el de las imágenes de satélite (**2008-2020** para Meteosat, §7.2.2) y el de validación de T y viento (2000-2019, tabla 7.2.4) | **2005-2023** (19 años) [F4]; la API lo devuelve como `year_min 2005 / year_max 2023` | Radiación **desde 2001** hasta casi tiempo real; la climatología que importa PVsyst es **2001-2020** (20 años) [F8, F10]. Aquí se ha descargado la serie 2001-2024 |
| **Fuente de datos** | Estaciones en tierra (GEBA y redes nacionales) interpoladas + satélite. PVsyst indica **«Sat = 28 %»** para Tres Cantos (fracción de satélite en la interpolación; interpretación **no verificada** en la documentación de PVsyst) [F1, SIT] | **Satélite** geoestacionario Meteosat (CM SAF / EUMETSAT, SARAH-3); T, viento y humedad de reanálisis **ERA5** [F4, F5] | **Satélite** (CERES SYN1deg) para la radiación; **reanálisis MERRA-2** para la meteorología [F8] |
| **Cobertura espacial** | Global, cualquier punto (interpolación) | Europa, África, gran parte de Asia; costas hasta 25 km [F4] | Global |
| **Resolución espacial** | Puntual por interpolación. En Europa, satélite pesa si no hay estación a menos de 10 km y sustituye a tierra si no la hay a menos de 50 km [F1] | **0,05° × 0,05°** (≈ 5,6 × 4,2 km a 40,6° N) [F5] | Radiación **1° × 1°** (≈ 111 × 84 km); meteorología 0,5° × 0,625° [F8]. La ayuda de PVsyst habla de 0,5° × 0,5° [F10]: **discrepancia**, manda la documentación de NASA |
| **Resolución temporal (dato de origen)** | **Mensual**. PVsyst genera la serie horaria de forma **sintética** (modelo estocástico de Collares-Pereira, matrices de Markov) [F11] | **Horaria real** (TMY y series anuales hora a hora). SARAH-3 nativo: 30 min [F5] | Horaria, diaria y mensual en la API; **PVsyst solo importa medias mensuales** y genera las horas de forma sintética [F10] |
| **Variables** | GHI, difusa, T, viento, HR, turbidez de Linke (mensuales en PVsyst) [SIT] | GHI, DNI, difusa, T, HR, viento (velocidad y dirección), IR, presión — horarias [F6] | GHI, difusa, T, T máx/mín, viento, HR… PVsyst **desaconseja usar su viento** para la temperatura de módulo [F10] |
| **Método de generación** | Interpolación espacial 3D por distancia inversa + fusión con satélite (tipo Heliosat) + generador estocástico a partir de las medias mensuales (matrices de Markov para los días y modelo TAG de Aguiar y Collares-Pereira para las horas) [F1, §7.6.1; F2] | Algoritmo SARAH-3 sobre imágenes Meteosat; TMY por **ISO 15927-4** [F5, F6] | Flujos radiativos CERES corregidos; medias de celda de 1° [F8] |
| **Control de calidad** | Validación cruzada de la interpolación; comprobaciones propias de la versión 8 [F1] | Producto climático CM SAF, validado contra estaciones **BSRN** (1994-2024) [F5] | Validado contra **BSRN** (2000-2020) [F9] |
| **Precisión / incertidumbre publicada** | Validación cruzada de la interpolación de medias **anuales**: MBE 0 %, RMSE 6,8 % (mundo) y **5,9 % (Europa; la tabla no tiene fila de España)** [F1, tab. 7.2.4]. Incertidumbre del satélite en Europa: 3-5 %; de la medida en tierra en Europa: 2-4 % [F1, §8.3]. **Valor para Tres Cantos: no verificado** (PVsyst no lo muestra; lo da el software Meteonorm) | SARAH-3 frente a BSRN, **medias mensuales**: sesgo ± 2 W/m², desviación absoluta media ≈ 5 W/m², **RMSE 7 W/m²** [F5] → **≈ 3,5 %** sobre la GHI media del punto (201 W/m²; cálculo propio) | CERES SYN1deg frente a BSRN, **medias mensuales**, todas las estaciones: sesgo **0,03 %**, **RMSE 5,7 %**; entre ±60° de latitud: −0,03 % / **4,7 %**. Diarias: 0,3 % / 13,5 % [F9] |
| **Variabilidad interanual disponible** | No en PVsyst: solo la media mensual (el `.SIT` trae `YrToYrVar = 4,417 %`, sin origen documentado; **no verificado**) | **Sí: 19 años reales** hora a hora (API `seriescalc` y `MRcalc`; PVsyst importa un `.MET` por año) [F7, F11] | Sí: serie mensual 2001-2024 por la API (no desde PVsyst) |
| **¿Año Meteorológico Tipo?** | No es un TMY en sentido ISO: es un **año medio sintético** generado a partir de medias mensuales [F2] | **Sí, TMY ISO 15927-4**: meses reales elegidos de años distintos (tabla §5.2) [F6] | **No** desde PVsyst (medias mensuales + generación sintética) |
| **Disponibilidad / licencia** | **Licencia de pago** (incluida en la licencia de PVsyst para uso dentro del programa) | **Libre**, API pública sin registro | **Libre**, API pública sin registro |
| **Actualizaciones** | Versión 8.2 (07/2023); periodo de radiación hasta 2020 | PVGIS 5.3 amplía a 2023 (antes 2020) y retira SARAH-1/ERA-Interim [F4] | Continua (casi tiempo real) |
| **Uso en los TFM de referencia** | Arcas (Meteonorm 8.1) y Fernandes/MAD9 (Meteonorm 8.2) | Trabajo previo del Módulo 6 | — (Arcas y MAD9 comparan NASA-SSE) |

---

## 4. Revisión crítica de la tabla del trabajo previo (Módulo 6)

Tabla original (§1.3 de `trabajo-previo-modulo6-cpd.md`) contrastada con las fuentes:

| Dato del trabajo previo | Qué pasa | Corrección |
| --- | --- | --- |
| Meteonorm: 20 años | **Correcto** | 2001-2020 |
| Meteonorm: resolución temporal «mensual» | **Incompleto**: el dato es mensual, pero PVsyst simula con una serie **horaria sintética** | «Mensual (horaria sintética en PVsyst)» |
| Meteonorm: «estaciones + satélite (~28 %)» | **Correcto** si se lee como fracción de satélite | «Sat = 28 %» en el `.SIT` |
| Meteonorm: MBE ≈ 0 %, RMS ≈ 6,8 % | **Cita mal contextualizada**: es la validación cruzada de la interpolación de medias **anuales** a escala **mundial**, no la incertidumbre en Tres Cantos | Europa: RMSE 5,9 %; incertidumbre del punto sin verificar |
| PVGIS: «TMY: 1990» como n.º de años | **Error**. 1990 es la **etiqueta que PVsyst pone a todo dato que no corresponde a un año real** (TMY o sintético), según su tutorial v8 [F11] | **19 años (2005-2023)**; meses del TMY entre 2009 y 2023 |
| PVGIS: resolución ~5 km | **Correcto** (0,05°) | — |
| PVGIS: «fuente: PVGIS (API) – TMY» | Describe el formato, no la fuente | Satélite Meteosat (SARAH-3) + ERA5 |
| PVGIS: MBE ≈ 0,07 %, RMS ≈ −0,45 % | **Error**: un RMS no puede ser negativo, y no he encontrado la fuente de ninguna de las dos cifras | Validación SARAH-3 vs BSRN: sesgo ± 2 W/m², RMSE 7 W/m² (mensual) |
| NASA-SSE: 13 años | **No cuadra** con el `.SIT` de PVsyst («NASA-SSE satellite data 1983-2005», 22 años). La ayuda de PVsyst dice en otra página «1983-1993». Origen del 13 **no verificado** | 1983-2005 según el propio fichero |
| NASA-SSE: ~111 km | **Correcto** (1°) | — |
| NASA-SSE: MBE ≈ −1 %, RMS ≈ 14,5 % | **Fuente no localizada**; no verificado | Si se sustituye por NASA POWER: 0,03 % / 5,7 % (mensual) |
| Conclusión: PVGIS por «menor error» | **No se sostiene** con esas cifras (una es imposible) | Los argumentos válidos son los de §6 |
| (No figuraba) | NASA-SSE está **descatalogada** | Sustituir por NASA POWER |

Lo que el trabajo previo sí tenía bien: la **resolución horaria** y la **resolución espacial** como
motivos. Esos dos argumentos se conservan.

Confirmado además que el TMY que usó el trabajo previo es exactamente el que devuelve hoy la API:
GHI 1.785,8 y difusa 558,4 kWh/m² en ambos (`.SIT` de PVsyst y `pvgis53_tmy_default.json`). Es
decir, **el TMY del Módulo 6 ya era SARAH-3 2005-2023**, y la VC0 seguirá reproduciendo los
166,55 MWh si no se cambia de fichero.

---

## 5. Valores mensuales

### 5.1 GHI mensual de las tres candidatas (kWh/m²)

| Mes | Meteonorm 8.2 | PVGIS 5.3 TMY | NASA POWER 2001-2020 | Media | Desv. MN | Desv. PVGIS | Desv. NASA |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ene | 63,5 | 79,2 | 65,7 | 69,4 | −8,6 % | **+14,0 %** | −5,4 % |
| Feb | 84,5 | 95,4 | 85,4 | 88,4 | −4,4 % | +7,8 % | −3,4 % |
| Mar | 133,7 | 149,8 | 131,6 | 138,4 | −3,4 % | +8,2 % | −4,9 % |
| Abr | 167,2 | 151,5 | 163,4 | 160,7 | +4,1 % | −5,7 % | +1,7 % |
| May | 205,5 | 207,5 | 203,2 | 205,4 | +0,1 % | +1,0 % | −1,1 % |
| Jun | 225,6 | 232,2 | 224,2 | 227,3 | −0,8 % | +2,2 % | −1,4 % |
| Jul | 241,2 | 240,9 | 241,3 | 241,1 | 0,0 % | −0,1 % | +0,1 % |
| Ago | 211,7 | 207,4 | 209,6 | 209,5 | +1,0 % | −1,0 % | 0,0 % |
| Sep | 157,2 | 167,1 | 155,4 | 159,9 | −1,7 % | +4,5 % | −2,8 % |
| Oct | 108,3 | 116,6 | 108,2 | 111,1 | −2,5 % | +5,0 % | −2,5 % |
| Nov | 68,7 | 72,4 | 69,7 | 70,3 | −2,2 % | +3,0 % | −0,8 % |
| Dic | 56,6 | 65,9 | 59,5 | 60,7 | −6,7 % | +8,7 % | −2,0 % |
| **Año** | **1.723,9** | **1.785,8** | **1.717,1** | **1.742,2** | **−1,1 %** | **+2,5 %** | **−1,4 %** |

Notas: el total de Meteonorm es el del `.SIT` (la suma de los mensuales redondeados da 1.723,7).
NASA POWER convertido de kWh/m²·día a kWh/m²·mes con días del mes (febrero de 28).

**Lectura.** En verano las tres coinciden (±2 %). Toda la diferencia del TMY de PVGIS está en
**invierno y entretiempo** (enero +14 %, diciembre +9 %, marzo +8 %), compensada en parte por un
abril flojo (−6 %). Eso es un efecto de la **selección de meses** del TMY, no de la base de datos:
la media real de SARAH-3 en enero es 69,7 kWh/m², prácticamente la media de las tres (tabla §5.2).
El enero de 2015 que eligió el TMY fue un mes especialmente soleado. **Para la batería importa**:
el TMY de PVGIS es optimista justo en los meses en que un sistema con almacenamiento lo tiene más
difícil.

![GHI mensual de las tres bases de datos](figuras/bbdd_radiacion_ghi_mensual.png)

*Figura: GHI mensual en el CPD de Tres Cantos según las tres bases de datos candidatas, con
NASA-SSE como contraste. Elaboración propia con los datos de §8 (script `bbdd_radiacion.py`).*

### 5.2 Contraste: medias multianuales y NASA-SSE (kWh/m²)

| Mes | PVGIS SARAH-3 media 2005-2023 | PVGIS-ERA5 media 2005-2023 | NASA POWER media 2001-2024 | NASA-SSE 1983-2005 | Mes elegido en el TMY de PVGIS |
| --- | ---: | ---: | ---: | ---: | --- |
| Ene | 69,7 | 66,2 | 66,7 | 62,9 | 2015 |
| Feb | 89,8 | 87,1 | 86,7 | 82,9 | 2011 |
| Mar | 135,3 | 137,3 | 130,5 | 133,0 | 2009 |
| Abr | 167,0 | 168,7 | 164,8 | 153,3 | 2012 |
| May | 207,8 | 212,4 | 204,2 | 184,5 | 2023 |
| Jun | 225,3 | 224,6 | 222,0 | 212,7 | 2022 |
| Jul | 245,0 | 244,1 | 241,9 | 223,2 | 2020 |
| Ago | 216,2 | 214,9 | 210,2 | 196,5 | 2009 |
| Sep | 160,0 | 157,6 | 153,8 | 146,1 | 2016 |
| Oct | 113,1 | 111,6 | 107,4 | 97,0 | 2010 |
| Nov | 72,1 | 67,7 | 69,8 | 63,9 | 2010 |
| Dic | 62,3 | 57,3 | 59,4 | 52,7 | 2017 |
| **Año** | **1.763,5** | **1.749,5** | **1.717,5** | **1.608,7** | TMY: 1.785,8 |

- **NASA-SSE es un 7-8 % más pesimista** que las otras tres. Es el mismo patrón que vieron Arcas
  («NASA la más pesimista») y el TFM de MAD9 (NASA-SSE ~1.608,7 en Alcalá de Henares, con los
  mismos valores de enero, junio, julio y diciembre que aquí: Alcalá y Tres Cantos caen en la
  misma celda de 1°). Usarla hoy como una de las tres
  bases **sesgaría la media** hacia abajo: otro motivo para sustituirla.
- En el periodo común 2005-2023, NASA POWER queda un **2,2 % por debajo** de SARAH-3, con una
  correlación entre años de **r = 0,95**: las dos ven los mismos años buenos y malos.

### 5.3 Difusa, temperatura y píxel de la V3

| Mes | Difusa MN (kWh/m²) | Difusa PVGIS TMY | Difusa NASA POWER | T MN (°C) | T PVGIS TMY | T NASA POWER |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ene | 27,6 | 23,0 | 26,3 | 5,8 | 3,5 | 3,8 |
| Feb | 34,9 | 27,8 | 33,2 | 7,0 | 6,2 | 4,7 |
| Mar | 48,0 | 45,7 | 54,7 | 10,5 | 10,0 | 7,9 |
| Abr | 57,1 | 69,0 | 69,7 | 13,0 | 9,8 | 11,2 |
| May | 64,2 | 76,5 | 80,4 | 17,9 | 17,2 | 15,7 |
| Jun | 62,7 | 72,5 | 73,7 | 23,6 | 23,6 | 21,8 |
| Jul | 55,9 | 60,2 | 62,0 | 27,1 | 27,6 | 25,3 |
| Ago | 52,7 | 49,8 | 61,0 | 26,5 | 25,9 | 24,8 |
| Sep | 45,6 | 46,0 | 54,3 | 21,4 | 21,9 | 20,0 |
| Oct | 38,1 | 37,8 | 41,4 | 16,0 | 12,8 | 14,1 |
| Nov | 27,3 | 28,3 | 27,8 | 9,4 | 7,0 | 7,6 |
| Dic | 23,5 | 22,0 | 23,6 | 6,4 | 4,8 | 4,4 |
| **Año** | **537,5** | **558,4** | **608,0** | **15,4** | **14,2** | **13,5** |

Fracción difusa anual: Meteonorm 0,31 · PVGIS 0,31 · NASA POWER 0,35. Meteonorm es ~1,2 °C más
cálido que PVGIS de media anual: favorece a PVGIS en pérdidas térmicas (PVGIS no es más
optimista por la temperatura, sino por la irradiación).

**Píxel de la V3.** En el centroide del polígono `Layout1` de la V3 (40,62235 N / −3,74762 O,
Colmenar Viejo) SARAH-3 da **1.776,2 kWh/m²·año** de media 2005-2023, un **+0,7 %** sobre el
píxel del CPD (1.763,5). Son píxeles distintos y la diferencia es pequeña pero no nula: **la V3
debe llevar su propio sitio en PVsyst**. Con NASA POWER (1°) el CPD y la V3 caen en la misma
celda y la base no los distinguiría.

---

## 6. Puntuación (método Arcas, 1 = peor, 3 = mejor; empates a media) y justificación

### 6.1 Puntuación

| Criterio (origen) | Meteonorm 8.2 | PVGIS 5.3 | NASA POWER |
| --- | ---: | ---: | ---: |
| Resolución temporal: horas reales frente a sintéticas (diap. 8-9; propio) | 1,5 | 3 | 1,5 |
| Resolución espacial (diap. 8-9) | 2 | 3 | 1 |
| Período de registro y actualidad (diap. 8) | 1,5 | 3 | 1,5 |
| Incertidumbre publicada (diap. 8-9) | 1,5 | 3 | 1,5 |
| Variabilidad interanual para P50/P90 (propio) | 1 | 3 | 2 |
| **Cercanía a la media de las tres (criterio de Arcas)** | **3** | **1** | **2** |
| Control de calidad y validación documentada (diap. 8) | 2 | 3 | 2 |
| Disponibilidad y reproducibilidad (diap. 8) | 1 | 2,5 | 2,5 |
| Variables disponibles (diap. 8) | 2,5 | 2,5 | 1 |
| **Total** | **16** | **24** | **15** |

Las incertidumbres no son homogéneas (Meteonorm publica el error de interpolación de medias
anuales; SARAH-3 y NASA POWER, el error frente a BSRN de medias mensuales). La fila de
incertidumbre ordena por la calidad y la actualidad de la validación, no por comparar números de
distinta naturaleza.

### 6.2 Justificación de la elección — PVGIS 5.3 (SARAH-3)

**Con el criterio único de Arcas, la elección sería Meteonorm** (−1,1 % frente a la media, el más
cercano). Aquí no se aplica ese criterio como decisivo, y hay que decir por qué: estar cerca de
la media de tres bases **no es estar cerca del valor verdadero**, sobre todo cuando dos de ellas
(Meteonorm y NASA POWER) se generan en PVsyst a partir de medias mensuales. Lo que decide en este
TFM es otra cosa:

1. **Horas reales.** El núcleo del TFM es el balance horario con batería y el 80 % renovable hora
   a hora. Con Meteonorm o NASA POWER, PVsyst fabrica las horas con un generador estocástico:
   el propio tutorial de PVsyst avisa de que dos generaciones con los mismos datos dan
   **resultados anuales distintos en un 0,5-1 %** [F11]. Con PVGIS las horas, las rachas de
   días nublados y la correlación entre irradiancia y temperatura son las medidas.
2. **P50/P90 con datos, no con un parámetro.** PVGIS da 19 años reales. La variabilidad
   interanual de la GHI en el píxel del CPD es **σ = 43,1 kWh/m² (CV = 2,44 %)**; año más flojo
   2008 (1.688,1) y mejor 2017 (1.826,6). Con Meteonorm solo habría la media y un `YrToYrVar`
   sin origen documentado.
3. **Resolución espacial de 0,05°**, suficiente para distinguir la V3 del CPD (§5.3).
4. **Validación reciente y abierta** (SARAH-3, 2024, contra BSRN) y **descarga libre y
   reproducible**.
5. **Continuidad con el trabajo previo**: la VC0 reproduce los 166,55 MWh del Módulo 6 y las
   variantes nuevas se comparan contra ella con la misma base.

**Lo que hay que declarar como debilidad**, y conviene hacerlo antes de que lo diga el tribunal:
el TMY de PVGIS es **el más optimista**: +2,5 % sobre la media de las tres bases y **+1,3 %
sobre la media real de su propia serie** (1.785,8 frente a 1.763,5). El sesgo se concentra en
enero, marzo y diciembre (§5.1). Se trata en §7.2.

**Por qué no NASA POWER.** Celda de 1° (≈ 100 km, no distingue el CPD de la V3), solo medias
mensuales dentro de PVsyst y viento no apto para el modelo térmico según el propio PVsyst. Su
papel en este TFM es el de **contraste independiente**: queda un 2,2 % por debajo de SARAH-3 con
r = 0,95 entre años, lo que da confianza en la variabilidad interanual de PVGIS.

**Por qué no Meteonorm.** Es la opción clásica y la de los dos TFM de referencia, pero en PVsyst
llega como 12 medias mensuales y una serie horaria sintética, con licencia de pago y sin
variabilidad interanual. Sirve de **análisis de sensibilidad**: la GHI anual es un 3,5 % menor
que la del TMY de PVGIS.

---

## 7. Implicaciones inmediatas

### 7.1 Qué fichero cargar en PVsyst

- **Simulaciones de cada variante (P50 de referencia):** `Tres Cantos_PVGIS_API_TMY.SIT` /
  `.MET` (ya existe en `C:\Users\Usuario\PVsyst8.1_Data\`). Para la **V3**, crear un segundo sitio
  PVGIS en las coordenadas de la parcela.
- **Sitio del proyecto — corregido por Mario el 26/09/2026** (comprobado el 16/10/2026 leyendo
  los ficheros): `TFM_DataCenter.PRJ` y la variante **VC4 (V1)** usan
  `Ronda Europa, 5, Tres Cantos_PVGIS_API_TMY.SIT` / `.MET` (PVGIS TMY 5.3, 40,5982 / −3,7172,
  741 m; GHI 1.785,8, difusa 558,4, T 14,23 °C: pasa el checkpoint 1). La **VC5 (V2)**, guardada
  el 15/09 y **nunca simulada** (`VersionSimul = 0.0.0`), conserva en sus bloques `SiteSimul` /
  `MeteoSimul` la referencia a `Carrasqueira_MN82`: es la copia del meteo que tenía al guardarse,
  no una configuración propia. El meteo se define a nivel de proyecto (que ya es Tres Cantos),
  así que **previsiblemente la V2 simulará con Tres Cantos**. Comprobación: al abrir la V2,
  ver en el panel del proyecto que el meteo es el de Tres Cantos y volver a guardarla; en el
  informe de la primera simulación, comprobar la cabecera de datos meteorológicos.
- El proyecto tiene `DesignTempMin = −10 °C` (dato del trabajo previo): revisar tras la consulta
  de AEMET (§7.3).
- Horizonte lejano: PVGIS da una altura media de **1,44°** (máx. 3,1° a 150°), coherente con el
  1,5° del trabajo previo (`pvgis53_horizonte.json`).

### 7.2 P50/P90 y el sesgo del TMY

**Qué dicen las fuentes consultadas el 17/10/2026:**

- **Manual de PVsyst 8.1, §6.4 (pp. 46-47)** [F11b]: la herramienta P50-P90 supone una
  distribución normal de las producciones anuales. Si hay series multianuales de 15 a 25 años,
  hay que calcular el RMS de la GlobInc anual con `Databases` → `Compare Weather Data`
  (opción «Histo and Probabilities») sobre los `.MET` de cada año. Un TMY o unas medias
  mensuales dan el **P50** (media de la gaussiana). Las incertidumbres adicionales deben ser
  **«variabilidad aleatoria de año en año, no incertidumbre absoluta»**. El P90 solo vale con
  valores **anuales**.
- **Manual de buenas prácticas, 4.ª ed. 2024, §11.3** [F12]: un proyecto grande no debe
  diseñarse ni financiarse solo con un TMY (no es base apropiada para la probabilidad de
  excedencia). Con 10 años o más (mejor más de 20) recomienda el método de la distribución
  acumulada y, como alternativa preferible, **simular la serie multianual completa y leer el
  P90 en la salida**, que no depende del método de TMY.
- **Arcas (informe PVsyst de su Anexo 4, p. 68 impresa):** variabilidad interanual del
  Meteonorm 8.1 = **4,0 %**; incertidumbres del sistema 1,0 % (módulo) + 0,5 % (inversor) +
  1,0 % (suciedad y mismatch) + 1,0 % (degradación); suma cuadrática = **4,4 %** (el 4,4 % es
  la variabilidad *global*, no la climática). P90 = 2.106 MWh sobre P50 = 2.233 (0,943).

**Recomendación (corrige la versión del 26/09):**

1. **Iterar el diseño con el TMY** de PVGIS (rápido, una simulación por variante).
2. **Para las cifras definitivas del TFM, método de PVsyst con σ medida:** σ climática = RMS
   de los 19 años (**2,44 % en GHI horizontal**; PVsyst dará la suya sobre GlobInc, algo
   distinta) + las incertidumbres aleatorias del sistema (las de Arcas son un punto de
   partida a confirmar). Con esos valores σ global ≈ **3,03 %** y P90 ≈ **96,1 %** del P50
   (cálculo propio; con la σ climática de Arcas saldría 94,4 %).
3. **Para la batería y el 80 % renovable, simular los 19 años** (un `.MET` por año) y usar
   2008 (el año más flojo, 1.688 kWh/m² de GHI) como caso de estudio del capítulo 7. Es el
   método que recomienda el manual de buenas prácticas y no supone normalidad.
4. **Se retira la propuesta de sumar «≈ 3,5 %» de incertidumbre de la base de datos:** es una
   incertidumbre absoluta (sesgo posible), y PVsyst pide solo variabilidad aleatoria interanual.
   Se declara aparte, como incertidumbre sistemática de la fuente.
5. **P50 real.** El TMY queda un **+1,3 % por encima** de la media 2005-2023 (1.785,8 frente a
   1.763,5 kWh/m²). Si el P50 de las cifras definitivas sale de la serie completa, ese sesgo
   desaparece.

**¿Se puede introducir la σ a mano? Sí** (ayuda en línea de PVsyst, comprobado el 17/10/2026
[F13]). La herramienta está en `Energy Management` → pestaña «P50-P90 estimation». La
variabilidad se toma sola de Meteonorm o de un TMY que la incluya; si no (es el caso del `.SIT`
de PVGIS, que no trae `YrToYrVar`), PVsyst propone una por defecto, y el usuario puede calcularla
con una serie de ficheros meteo y **«overwrite the default suggestion»**. El valor por defecto de
PVsyst 8.1.5 sale de un modelo lineal ajustado a medidas GEBA: 5,1 % a 900 kWh/m² y **3,5 % a
1.700 kWh/m²**; hasta 8.1.4 era el modelo de Ineichen (2,5 % por encima de 1.700). Hay que
sustituirlo por el 2,44 % medido. Además, con 19 años se queda justo por debajo de los «más de 20»
que prefiere el manual de buenas prácticas.

### 7.3 Temperaturas extremas para el cálculo de strings

| Fuente | T mínima | T máxima | Comentario |
| --- | --- | --- | --- |
| **AEMET, Colmenar Viejo** (valores extremos absolutos, serie de temperatura 1978-2026; consulta de Mario el 17/10/2026, capturas) | **−10,0 °C** (20/01/1978) | **40,0 °C** (**12/08/1987**) | **Verificado.** El trabajo previo tenía mal el mes de la máxima («12/04/1987»; es agosto). Estación a 1.004 m, mientras que el CPD está a 741 m (ver más abajo) |
| PVGIS / ERA5 horario 2005-2023 (píxel 0,25°) | **−12,4 °C** (17/01/2021, 08:10 UTC; semana posterior a la borrasca Filomena — contexto no verificado con fuente) | 40,2 °C (14/08/2021) | Con irradiancia ≥ 200 W/m² la mínima es −6,9 °C |
| NASA POWER / MERRA-2 2001-2024 | −12,0 °C | 41,4 °C | Máx./mín. de las series mensuales |
| TMY de PVGIS | −5,0 °C | 37,9 °C | Un TMY no sirve para extremos |

- Ninguna base de radiación sustituye a una estación para los extremos: un reanálisis de 0,25°
  suaviza los picos. **Se usa AEMET**, como pide la guía ERMA (efemérides extremas).
- **Estación elegida: Colmenar Viejo**, la más cercana para todas las variantes. El mapa de la
  Comunidad de Madrid de AEMET solo ofrece siete observatorios: Colmenar Viejo, Getafe, Madrid
  Cuatro Vientos, Madrid Retiro, Madrid Aeropuerto, Puerto de Navacerrada y Torrejón de Ardoz.
  Coordenadas de la estación: 40° 41′ 46″ N, 3° 45′ 54″ O, **1.004 m**; datos de temperatura
  1978-2026 (actualizados a 30/09/2026).
- **Distancias y altitud (cálculo propio):** unos **11,6 km** al CPD (741 m) y unos **8,3 km** a
  la parcela provisional de V3 (729 m); la estación queda **≈ 260-275 m más alta** que ambos.
  Con el gradiente estándar de 6,5 K/km (estimación propia, no medida) eso supone ≈ 1,7-1,8 K:
  la **mínima del CPD sería algo menos fría** que −10 °C (usar −10 °C queda del lado seguro para
  el Voc máximo), pero la **máxima del CPD podría rondar 41-42 °C** en lugar de 40,0 °C. Esa
  cifra encaja con los 40,2 °C de ERA5 y los 41,4 °C de NASA POWER de la tabla. **Decisión de
  Mario (18/10/2026): se usan los datos de la estación tal cual (−10,0 °C y 40,0 °C), sin margen
  por altitud.** El efecto de altitud queda aquí solo como nota informativa.
- El **`DesignTempMin = −10 °C`** del proyecto de PVsyst (heredado del trabajo previo) **queda
  confirmado**: coincide con la mínima absoluta de Colmenar Viejo.
- **No cambia el diseño previsto.** Con la mínima de AEMET (−10 °C) el Voc del AIKO 475 es
  41,24 · (1 + 0,0022 · 35) ≈ 44,4 V; incluso con los −12,4 °C de ERA5 sube solo a ≈ 44,6 V. Siguen siendo **máx. 24 módulos** en serie con
  1.100 V y **33** con 1.500 V (cálculo propio, datos de `comparacion-modulos-fv.md` §5.2).
- **Viento:** ERA5 da 2,03 m/s de media y 10,8 m/s de máximo horario a 10 m. Sirve para el
  modelo térmico de PVsyst, **no para cargas estructurales** (fase 6: CTE DB SE-AE).

### 7.4 Inclinación óptima (dato que pide la guía)

PVGIS 5.3 (SARAH-3): **37°** con azimut 0° (y 37° / −4° si también se optimiza el azimut),
2.075 kWh/m²·año en el plano. Con el azimut del edificio (−30°), **35°** y 2.027 kWh/m²·año.
Coincide con los 37-38° del trabajo previo.

---

## 8. Procedimiento en PVsyst 8 (para que la comparación salga de la herramienta, como en Arcas)

Mario ya tiene creados, con PVsyst 8.0.19 (30/12/2025), en `C:\Users\Usuario\PVsyst8.1_Data\`:
`Tres Cantos_MN82.SIT` + `_SYN.MET`, `Tres Cantos_Nasa_1983.SIT` + `Tres Cantos_Nasa_SYN.MET` y
`Tres Cantos_PVGIS_API_TMY.SIT` + `.MET`. Falta NASA POWER.

1. **NASA POWER:** `Databases` → `Geographical sites` → `New` (o abrir `Tres Cantos`) →
   coordenadas 40,5982 / −3,7173 / 741 m → pestaña de datos mensuales → **`Import from NASA-POWER`**
   → guardar como `Tres Cantos_NASAPOWER.SIT` → `Synthetic data generation` → `Execute Generation`
   para crear el `.MET` [F10, F11]. Comprobar que la GHI anual ronda los 1.717 kWh/m² de §5.1.
2. **Comparativa de Arcas:** `Databases` → **`Compare weather data`** → seleccionar los `.MET` de
   Meteonorm, PVGIS TMY y NASA POWER (y NASA-SSE si se quiere mostrar el contraste) → histograma
   de la GHI anual. Captura para la memoria.
3. **Tabla mensual de la elegida:** `Databases` → `Weather tables and graphs` → `.MET` de PVGIS →
   pestaña `Tables` → mensual → `Export / Copy as text`.
4. **Serie multianual (opción 7.2 b):** `Databases` → `Known format` → `PVGIS` → mismas
   coordenadas → `Import` → un `.MET` por año 2005-2023.
5. **Proyecto:** abrir `TFM_DataCenter.PRJ` → sitio y meteo → sustituir Carrasqueira por
   `Tres Cantos_PVGIS_API_TMY`.

> Los nombres exactos de botones salen del tutorial v8 y de la ayuda en línea de PVsyst; en 8.1.5
> puede variar alguna etiqueta. Si algo no aparece donde dice, pasar la captura a `piloto-pvsyst`.

---

## 9. Pendientes

| # | Pendiente | Quién | Bloquea |
| --- | --- | --- | --- |
| 1 | ~~Cambiar el sitio del proyecto~~ **Hecho el 26/09** en el proyecto y en VC4 (V1). La **VC5 (V2)** guarda una referencia antigua a Carrasqueira porque no se ha simulado nunca; comprobar al abrirla que usa el meteo del proyecto (§7.1) | Mario en PVsyst | Nada (comprobación) |
| 2 | Importar **NASA POWER** en PVsyst y sacar el histograma de `Compare weather data` para la figura de la memoria | Mario en PVsyst | Figura del apartado (formato Arcas) |
| 3 | Acordar con el tutor el método del P90 (recomendación en §7.2: PVsyst con la σ de los 19 años + simulación multianual para la batería). La σ sí se puede sobrescribir en PVsyst (§7.2): sustituir el 3,5 % por defecto por el 2,44 % medido | Mario + tutor | Cap. 6 (P50/P90) y cap. 7 (batería) |
| 4 | ~~Consultar AEMET~~ **Hecho el 17/10/2026** con las capturas de Mario: Colmenar Viejo, −10,0 °C (20/01/1978) y 40,0 °C (12/**08**/1987). Margen por altitud: **descartado por Mario (18/10/2026)**, se usan los datos de la estación tal cual (§7.3) | Mario | Nada |
| 5 | **V3, aplazado hasta fijar el layout:** crear la variante, el sitio PVGIS, la escena 3D y el sombreado. Las coordenadas del sitio serán las del centroide del layout final: las de `pvgis53_sarah3_MRcalc_V3_Layout1.json` (40,6224 / −3,7476, 729 m) son **provisionales**. Sí se puede avanzar ya con la elección de módulo e inversor | Mario en PVsyst | Simulación de V3 |
| 6 | Dar de alta como **fuentes citables** (vía `bibliotecario-pdf`): Pfeifroth et al. 2024 (SARAH-3, ESSD), Huld et al. 2018 (TMY PVGIS). **Ya guardados en `Bibliografia/Fuentes/` (17/10/2026):** manual de teoría de Meteonorm 8.2, manual de buenas prácticas **4.ª ed. 2024** y cuatro páginas de NASA POWER en PDF (`NASA_POWER/`: metodología, metodología de radiación solar, validación solar y citas; NASA no publica un manual completo) | `bibliotecario-pdf` | Redacción del apartado (regla 10) |
| 7 | Incertidumbre de Meteonorm **para Tres Cantos** (la muestra el software Meteonorm, no PVsyst) | Solo si se quiere completar la fila | Nada crítico |
| 8 | Origen de «Sat = 28 %» y de `YrToYrVar = 4,417 %` en la documentación de PVsyst | `piloto-pvsyst` | Nada crítico |
| 9 | **Resúmenes hechos el 18/10/2026** (`Bibliografia/Resumenes/`: `Meteotest_2023.md`, `IEAPVPS_2024.md` solo caps. 8, 10 y 11, `NASAPOWER_2026.md`). Antes de pasarlos a `biblio.bib`: añadir la **URL de NASA POWER** (los PDF no la traen), verificar que Meteotest edita en **«Bern, Switzerland»** (inferencia del agente) y recordar que la fórmula del P90 no sale del manual IEA PVPS (se toma del manual de PVsyst) | Mario / `bibliotecario-pdf` | Entrada en `biblio.bib` |

---

## 10. Fuentes

### Criterios y formato

- M. Arcas, TFM (2024), apartado 3.4 — `Documentacion de apoyo/Ejemplos TFM/TFM_M_A.pdf`; resumen en `conocimiento fotovoltaico/Referencia/autoconsumo-industrial-san-martin-pyl.md`
- J. Amador, *GUIA_PLANTILLA Estudio Autoconsumo FV ERMA20.pptx*, diap. 8-9 — `Documentacion de apoyo/Trabajo Autoconsumo CPD/`
- La diap. 8 cita el manual NREL/TP-5D00-63112 (2015). Está superado por la 2.ª edición (2017), la 3.ª (2021) y la **4.ª (IEA-PVPS T16-6:2024, 09/2024)**; esta última se ha consultado completa el 17/10/2026 [F12]

### Documentación técnica de las bases

- [F1] Meteotest, *Meteonorm Handbook part II: Theory, v8.2* (07/2023), §7.2 y §8.3 — <https://mn8.meteonorm.com/assets/downloads/mn82_theory.pdf>
- [F2] Meteotest, *Meteonorm v8.2 Software and Handbook part I* — <https://mn8.meteonorm.com/assets/downloads/mn82_software.pdf>
- [F4] JRC, *PVGIS 5.3 release notes* — <https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/pvgis-releases/pvgis-53_en>
- [F5] U. Pfeifroth et al., «SARAH-3 – satellite-based climate data records of surface solar radiation», *Earth Syst. Sci. Data* 16, 5243-5265 (2024) — <https://essd.copernicus.org/articles/16/5243/2024/>
- [F6] JRC, *PVGIS TMY generator* (método ISO 15927-4; Huld et al., 2018) — <https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/pvgis-tools/pvgis-typical-meteorological-year-tmy-generator_en>
- [F7] API PVGIS 5.3 (`MRcalc`, `tmy`, `seriescalc`, `PVcalc`, `printhorizon`) — <https://re.jrc.ec.europa.eu/api/v5_3/>
- [F8] NASA POWER, *Methodology* — <https://power.larc.nasa.gov/docs/methodology/>
- [F9] NASA POWER, *Solar validation* — <https://power.larc.nasa.gov/docs/methodology/energy-fluxes/solar-validation/>
- [F10] PVsyst, ayuda en línea: *NASA-POWER satellite data* y *Importing data from NASA-POWER* — <https://www.pvsyst.com/help/meteo-database/import-meteo-data/nasa-satellite-data/index.html>; *Known format import* — <https://www.pvsyst.com/help/meteo-database/import-meteo-data/index.html>
- [F11] PVsyst SA, *Tutorial v8: Meteorological data handling* — `conocimiento fotovoltaico/Manuales PVsyst/pvsyst-tutorial-v8-meteorological-data-en.pdf` (pp. 3-4, 8-11, 16-18)
- [F11b] PVsyst SA, *Grid Connected Systems – User's manual v8.1*, §6.4 «P50 - P90 Estimation» (pp. 46-47) — `conocimiento fotovoltaico/Manuales PVsyst/pvsyst-tutorial-v8-1-grid-connected-en.pdf`
- [F12] M. Sengupta et al. (eds.), *Best Practices Handbook for the Collection and Use of Solar Resource Data for Solar Energy Applications, Fourth Edition*, IEA-PVPS T16-6:2024 (09/2024, 516 págs.) — <https://iea-pvps.org/key-topics/best-practices-handbook-for-the-collection-and-use-of-solar-resource-data-for-solar-energy-applications-fourth-edition/> (§8.3-8.4 TMY y selección de datasets; §11.3 P50/P90)
- [F13] PVsyst, ayuda en línea: *P50 - P90 evaluations* — <https://www.pvsyst.com/help/project-design/p50-p90-evaluations.html>; *Interannual variability* — <https://www.pvsyst.com/help/meteo-database/compare-meteo-data/annual-variability.html>
- [F14] JRC, *PVGIS 5 user manual* (documentación oficial) — <https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/using-pvgis-5/pvgis-5-user-manual_en>
- [F15] AEMET, *Valores extremos absolutos* (efemérides extremas), estación Colmenar Viejo, consultado el 17/10/2026 — <https://www.aemet.es/es/serviciosclimaticos/datosclimatologicos/efemerides_extremos>. Datos leídos de las capturas de Mario (la tabla se carga con JavaScript)
- Aviso: `pvgis.com` **no es el sitio del JRC**: no lo menciona, vende suscripciones y describe PVGIS con SARAH-2 y 2005-2020, no con SARAH-3 y 2005-2023. No usarlo como fuente.
- Copias locales en `Bibliografia/Fuentes/`: `Meteonorm82_ManualTeoria_Meteotest2023.pdf` [F1], `IEAPVPS_ManualBuenasPracticasRecursoSolar_4ed_2024.pdf` [F12] y `NASA_POWER/NASAPOWER_*.pdf` [F8, F9] (páginas web impresas el 17/10/2026; la metodología indica radiación de CERES SYN1deg **Ed. 4.2** desde 2001).

**Datos (descargados el 26/09/2026, en `Datos/Radiacion/`)**

- `PVsyst_SIT/Tres Cantos_MN82.SIT`, `Tres Cantos_Nasa_1983.SIT`, `Tres Cantos_PVGIS_API_TMY.SIT` — copiados de `C:\Users\Usuario\PVsyst8.1_Data\Sites\` (PVsyst 8.0.19, 30/12/2025)
- `pvgis53_tmy_default.json` — TMY SARAH-3 + ERA5 2005-2023 (con horizonte; sin horizonte la GHI del TMY es idéntica)
- `pvgis53_sarah3_MRcalc_2005-2023.json`, `pvgis53_sarah3_MRcalc_sinhorizonte.json`, `pvgis53_era5_MRcalc_2005-2023.json`, `pvgis53_sarah3_MRcalc_V3_Layout1.json`
- `pvgis53_seriescalc_horiz_2005-2023.csv.gz` — serie horaria (T2m y WS10m para extremos)
- `pvgis53_pvcalc_optimo*.json`, `pvgis53_horizonte.json`
- `nasa_power_climatology.json` (2001-2020) y `nasa_power_monthly_2001-2024.json`

### Documentos internos

- `conocimiento fotovoltaico/Referencia/trabajo-previo-modulo6-cpd.md` §1.1 y §1.3
- `conocimiento fotovoltaico/Referencia/instalacion-fotovoltaica-centro-logistico-mad9.md` (comparativa de MAD9)
- `conocimiento fotovoltaico/Referencia/guia-diseno-pvsyst.md` §2 (sitio de Portugal)
- `Memoria/analisis/comparacion-modulos-fv.md` §5.2 (datos del AIKO para el cálculo de strings)
