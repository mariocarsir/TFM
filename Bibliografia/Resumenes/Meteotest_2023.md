---
title: "Meteonorm Version 8.2 – Handbook part II: Theory"
tipo: manual
autor: "Meteotest AG"
anio: 2023
densidad: estandar
fecha_resumen: 2026-10-18
fuente_original: Bibliografia/Fuentes/Meteonorm82_ManualTeoria_Meteotest2023.pdf
tags: [fotovoltaica, meteonorm, radiacion, temperatura, interpolacion, generacion-sintetica, markov, TAG, incertidumbre, base-de-datos-meteorologica]
related: []
---

# Meteonorm 8.2, Handbook part II: Theory (Meteotest, 2023)

> Convención de páginas: todas las referencias «p. N» son la **numeración impresa del manual** (cabecera «Theory N»). La página de la portada del PDF es la 1 del fichero; la p. 1 impresa es la 4.ª página del PDF (desfase +3). Las ecuaciones conservan la numeración del manual (7.x.x, 8.x.x).

## Referencia IEEE

[1] Meteotest AG, "Meteonorm Version 8.2, Handbook part II: Theory. Global Meteorological Database Version 8.2," Meteotest, Bern, Switzerland, Jul. 2023.

(Lugar de edición: Berna inferido de que Meteotest es suiza; la portada del manual no indica ciudad, solo «Meteotest», «Version 8.2 / July 2023». Verificar la ciudad antes de incluirla en `biblio.bib`.)

## Resumen

La parte II del manual de Meteonorm describe los algoritmos que convierten estaciones terrestres y datos de satélite en datos meteorológicos para cualquier punto del planeta: interpolación espacial de medias mensuales (Shepard 3-D con penalización norte-sur), fusión con satélite, modelo de cielo despejado SoDa/ESRA con turbidez de Linke, generación estocástica de valores diarios (matrices de transición de Markov) y horarios (modelo TAG), separación directa/difusa (Perez, BRL) y transposición al plano inclinado (Perez por defecto, Hay, Gueymard, Skartveit-Olseth), más generación de temperatura y parámetros suplementarios. Cada bloque se acompaña de validaciones con estaciones BSRN y un modelo de incertidumbre (cap. 8.3) que da rangos del 3-9 % para la radiación global y del 6-17 % para la directa normal, con Madrid (estación meteorológica) en 3 % global y 6 % directa. El manual es de teoría: **no** lista las estaciones fuente ni los periodos de referencia por parámetro con detalle (remite a la parte I, que no está en este PDF); sí fija los periodos de los satélites (p. 4), de los datos de temperatura (p. 42) y de la turbidez de Linke (p. 12). Es la fuente primaria para justificar cómo se obtiene un año meteorológico horario sintético en Meteonorm y con qué error cabe esperarlo.

## Contenido técnico

### 7.1 Tiempo de referencia (p. 1)

1. Los valores horarios se designan por la **hora final** del intervalo: el valor de las 14:00 es la media de 13:00-14:00 (centro 13:30). El programa guarda un desfase interno en minutos (IZRM = diferencia entre el centro efectivo del intervalo y la hora final dada; en el ejemplo, −30 min).
2. Solo hay que cambiarlo al **importar** o **generar** valores horarios cuyo centro no coincida con la media hora. Ejemplo del manual: la red suiza SMA mide de :50 a :40 del intervalo siguiente (centro 10 min después de la hora en punto), por lo que Meteonorm requiere 10 como tiempo de referencia.

### 7.2 Interpolación mundial de datos meteorológicos (pp. 2-5)

**Método (p. 2).** Para radiación global se aplica un modelo 3-D de distancia inversa (gravedad de Shepard), basado en Zelenka et al. (1992, IEA Task 9), con penalización adicional norte-sur (Wald y Lefèvre, 2001). Los datos medidos solo son directamente aplicables dentro de un radio de 50 km de la estación.

$$
G_h(x)=\sum w_i\,\big[G_h(x_i)+(z_i-z_x)\,g_v\big],\qquad
w_i=\frac{(1-\delta_i)/\delta_i^{2}}{\sum w_k},\qquad
\delta_i=\frac{d_i}{R}\ (d_i<R),\ \ w_i=0\ \text{en otro caso}
\tag{7.2.1}
$$

$$
d_i^{2}=f_{NS}^{2}\left\{s^{2}+\big[v\,(z_i-z_x)\big]^{2}\right\},\qquad
f_{NS}=1+0{,}3\,\left|\Phi_i-\Phi_x\right|\left[1+\frac{\sin\Phi_i+\sin\Phi_x}{2}\right]
$$

Donde $w_i$ = peso de la estación $i$; $R$ = radio de búsqueda (máx. 2000 km); $s$ = distancia geodésica horizontal [m]; $i$ = número de estaciones (máximo 6); $v$ = factor de escala vertical; $z_x, z_i$ = altitudes de los puntos [m]; $\Phi_i,\Phi_x$ = latitudes; $g_v$ = gradiente vertical. (El manual escribe $f_{NS}$ con «$\Phi_i-\Phi_x$» en valor absoluto, tal como figura arriba.)

**Tab. 7.2.1 (p. 2).** Factores de escala vertical $v$ y gradientes $g_v$ mensuales:

| Parámetro | v | g_v |
|---|---|---|
| Gh (radiación global horizontal) | 150 | 0,0 |
| Ta (temperatura del aire) | 400 | 0,001 |
| Td (temperatura de rocío) | 400 | 0,002 |
| FF (viento) | 300 | 0,0 |
| RR (precipitación) | 200 | 0,0 |
| Rd (días de lluvia) | 300 | 0,0 |
| Sd (duración de insolación) | 400 | 0,002 |

(Unidades de $g_v$ no indicadas en la fuente; en el contexto de temperatura sería °C/m, pero el manual no lo dice.)

**Otros parámetros (p. 3).** Temperatura, viento, humedad y lluvia se interpolan con procedimientos similares; el factor vertical $v$ se ajusta para minimizar desviaciones. Efecto de la costa: +1 m/s de viento todos los meses, temperatura mayor en invierno y menor en verano (no aplicado en regiones tropicales).

**Tab. 7.2.2 (p. 3).** Correcciones mensuales de temperatura por rasgo local en °C (modelo sia ligeramente modificado). Zona A = general; N = regiones al norte de 45° N o al sur de 45° S; S = regiones al sur de 45° N y al norte de 45° S. Enero a diciembre:

| Rasgo | Zona | Ene | Feb | Mar | Abr | May | Jun | Jul | Ago | Sep | Oct | Nov | Dic |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| open | A | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 |
| depression | A | −1,6 | −0,7 | −0,5 | −0,4 | −0,4 | −0,3 | −0,3 | −0,2 | −0,2 | −0,4 | −0,7 | −1,2 |
| cold hollow | A | −3,9 | −2,8 | −1,7 | −0,4 | −0,4 | −0,3 | −0,3 | −0,2 | −0,2 | −1,0 | −2,2 | −3,8 |
| sea/lake | A | 1,2 | 0,8 | 0,0 | −0,5 | −0,7 | −0,7 | −0,4 | −0,1 | 0,4 | 0,6 | 0,7 | 1,1 |
| city | A | 1,1 | 1,0 | 0,8 | 0,8 | 0,8 | 0,8 | 0,8 | 0,9 | 0,9 | 0,9 | 1,1 | 1,2 |

(Las filas de ladera orientada al sur, ladera E/O y valle, con valores distintos por zona N/S, no se transcriben en este nivel; ver p. 3.) Definiciones: *city* = centros de ciudades de más de 100.000 habitantes; *lake/sea* = proximidad de mar o lagos > 100 km², a no más de 1 km de la orilla.

**Tab. 7.2.3 (p. 3).** Corrección de velocidad de viento por terreno (modelo WASP simplificado, Risoe 1990): terreno protegido (ciudades) −1,0 m/s; abierto 0,0; mar/lago +1,0; cimas +3,0.

**Datos de satélite (p. 4).** Desde la versión 8.0 se usa satélite para la interpolación de radiación en todas las áreas. Método aproximado tipo Heliosat-II (Lefèvre et al., 2002): imágenes horarias del canal visible de **5 satélites geoestacionarios**, con periodos 2008-2020 (MSG), 2019-2020 (Himawari) y 2018-19 (GOES-E e Indoex). Las imágenes se procesan a medias diarias de radiación global y se suman a valores mensuales. Corrección (fusión suelo-satélite) en cuatro pasos:

1. Adaptación satélite→suelo por regresión lineal (si es significativa y el offset pequeño) por satélite geoestacionario.
2. Adaptación regional por interpolación en malla de 4 × 4° por satélite.
3. Corrección de niveles medios de radiación entre satélites con zonas solapadas (verdad de referencia: área MSG).
4. Fusión de satélites con suavizado de las zonas solapadas (10°).

Los mapas de los cuatro pasos están almacenados en el software; la adaptación local a las medidas de suelo se hace *al vuelo* en el programa.

**Fusión suelo-satélite (p. 4, §7.2.3).** Si no hay medida de radiación a menos de 200 km (Europa: 50 km) del punto, se usa solo satélite. Si la estación más cercana está a más de 30 km (Europa: 10 km), se usa una mezcla de ambas. Los valores mensuales se interpolan con medias de medidas de suelo (principalmente GEBA): la diferencia suelo-satélite se interpola espacialmente por distancia inversa (§7.2.1), lo que conserva los valores en las estaciones y la variación de las imágenes de satélite.

**Calidad de la interpolación (p. 4-5, §7.2.4).** Validación cruzada de medias **anuales**: radiación global mbe 0 W/m² (0 %), rmse 12 W/m² (6,8 %); temperatura mbe 0,0 °C y rmse 1,3 °C. Como referencia, con el método del vecino más próximo el rmse sería 14 % (radiación) y 3,4 °C (temperatura).

**Tab. 7.2.4 (pp. 4-5).** Calidad de la interpolación de valores anuales (Gh en %; Ta, Td en °C; FF en m/s; RR en %; Rd en días; Sd en %). Periodo: Gh «All»; Ta y Td 2000-19; FF 2000-19; RR y Rd 2001-19; Sd 1961-90.

| Región | Gh [%] | Ta [°C] | Td [°C] | FF [m/s] | RR [%] | Rd [d] | Sd [%] |
|---|---|---|---|---|---|---|---|
| Europe | 5,9 | 1,0 | 0,7 | 1,2 | 22 | 16 | 9,6 |
| Western Europe | 5,5 | 1,0 | 0,7 | 1,1 | 22 | 15 | 10,5 |
| Switzerland | 6,7 | 0,9 | 0,5 | 1,1 | 18 | 17 | 10,3 |
| Germany | 4,1 | 1,0 | 0,5 | 0,8 | 19 | 9 | 6,6 |
| France | 3,8 | 0,7 | 0,5 | 1,2 | 22 | 17 | 7,4 |
| Asia | 7,5 | 1,5 | 1,4 | 0,9 | 25 | 19 | 7,6 |
| Japan | 5,6 | 1,0 | 0,5 | 0,9 | 16 | 17 | 7,6 |
| Africa | 7,4 | 1,8 | 1,7 | 1,0 | 39 | 31 | 7,8 |
| North America | 4,6 | 1,0 | 1,0 | 0,8 | 25 | 21 | 8,4 |
| South America | 10,3 | 1,7 | 1,1 | 1,0 | 36 | 37 | 16,0 |
| Australia/Ocean. | 5,9 | 1,2 | 1,3 | 1,4 | 37 | 25 | 16,0 |
| **World** | **6,8** | **1,3** | **1,1** | **1,0** | **26** | **23** | **9,1** |

España no aparece desglosada en la tabla (no especificado en la fuente); el valor más próximo es «Western Europe»/«Europe».

**Conclusiones (p. 5).** Con la base de datos v8 se pueden simular sistemas solares en todo el mundo de forma consistente; los errores de interpolación quedan mayormente dentro de la variación climática interanual. La calidad mejoró en v8 con el satélite y los controles de calidad. Fig. 7.2.1: mapa de la diferencia de GHI anual entre Meteonorm 8 y 7.3.2 (periodo 1996-2015, malla 0,0625°, incertidumbre indicada 8 %; el rango de la escala va de < −400 a > +400 kWh/m²; no se extraen valores por región).

### 7.3 Trayectoria solar (pp. 6-8)

Desde la v5.0 (2003) se usa el conjunto de algoritmos del European Solar Radiation Atlas (ESRA, 2000). Ángulos en radianes salvo indicación. Posición solar: altura solar $h_s$ y acimut $\gamma_s$ (positivo hacia el oeste, referencia sur).

$$
h_s=\arcsin\!\big[\sin\varphi\sin\delta+\cos\varphi\cos\delta\cos\omega_s\big]\tag{7.3.1}
$$

$$
\gamma_s=\arcsin\!\left[\frac{\cos\delta\,\sin\omega_s}{\cos h_s}\right]\tag{7.3.2}
$$

Declinación (Bourges, 1985):

$$
\delta=0{,}0064979+0{,}405906\sin\omega_t+0{,}0020054\sin2\omega_t-0{,}002988\sin3\omega_t-0{,}0132296\cos\omega_t+0{,}0063809\cos2\omega_t+0{,}0003508\cos3\omega_t\tag{7.3.3a}
$$

$$
\omega_t=\omega_0\,(d_y+t_1),\quad t_1=-0{,}5-\frac{\lambda}{2\pi}-n_0,\quad \omega_0=\frac{2\pi}{365{,}2422},\quad n_0=78{,}8946+0{,}2422\,(y-1957)-\mathrm{INT}\!\left[\frac{y-1957}{4}\right]\tag{7.3.3b}
$$

($d_y$ = día del año, $y$ = año, $\lambda$ = longitud, INT = parte entera.) Equinoccio: $\delta=0$; solsticios ±23,4°.

Ángulo horario: $\omega_s=(ST-12)\,\pi/12$ (7.3.4), con ST = hora solar. Ángulo horario de orto/ocaso (solución de 7.3.1 con $h_s=0$): $\omega_{ss}=\arccos[-\tan\alpha\,\tan\delta]$ (7.3.5) (el manual escribe $\alpha$ donde la geometría pide la latitud; se transcribe como figura).

Desde la v6.0 se modela también la radiación en horas con elevación positiva solo al inicio o al final del intervalo (no en el centro), ponderando por la fracción de tiempo con el sol sobre el horizonte astronómico.

**Índice de claridad (7.3.6, p. 8):** $KT_m=Gh_m/Gh_{0m}$ (mensual), $KT_d=Gh_d/G_{0d}$ (diario), $KT_h=Gh/G_0$ (horario).

**Masa de aire óptica (7.3.7, p. 8):**

$$
m=\frac{p}{p_0}\Big/\Big[\sin h_s^{true}+0{,}50572\,(57{,}29578\,h_s^{true}+6{,}07995)^{-1{,}6364}\Big],\quad
\frac{p}{p_0}=\exp\!\left(-\frac{z}{8435{,}2}\right),\quad h_s^{true}=h_s+\Delta h_{s,refr}
$$

$$
\Delta h_{s,refr}=0{,}061359\,\frac{0{,}1594+1{,}1230\,h_s+0{,}065656\,h_s^{2}}{1+28{,}9344\,h_s+277{,}3971\,h_s^{2}}
$$

($z$ = altitud sobre el nivel del mar [m]; $h_s$ en rad.)

### 7.4 Radiación solar extraterrestre (p. 9)

$$
G_0=I_0\,\varepsilon\,\sin\gamma_s,\qquad I_0=1366\ \mathrm{W/m^2},\qquad
\varepsilon=1+0{,}0334\cos\!\left(d_y\frac{2\pi}{365{,}25}-0{,}048869\right)\tag{7.4.1}
$$

(Sfeir y Guarracino, 1981. El manual escribe $\sin\gamma_s$ en la ecuación, aunque en la figura y en el texto la magnitud relevante es la altura solar $h_s$; se transcribe literal. $\varepsilon$ = corrección de la distancia Tierra-Sol.)

### 7.5 Radiación de cielo despejado (pp. 10-13)

Desde la v5.0 se usa el modelo ESRA ligeramente mejorado, estudiado en el proyecto SoDa de la UE (Remund y Page, 2002; Rigollier et al., 2000).

**Pérdidas de la radiación directa (p. 10):** dispersión molecular, absorción espectral (vapor de agua, ozono, gases permanentes como CO₂) y dispersión/absorción por aerosoles. La altitud reduce el camino atmosférico efectivo.

**Turbidez de Linke (7.5.1, p. 10):** $T_L(z)=1+\delta_D(z)/\delta_R(z)$, con $\delta_R$ el espesor óptico relativo de Rayleigh y $\delta_D$ el asociado a aerosoles y absorción gaseosa distinta del ozono estratosférico (Kasten, 1983).

**Irradiancia directa normal (p. 11):**

$$
B_n=I_0\,\varepsilon\,\exp\!\big[-m\,T_L(z)\,\delta_R(z)\big]\tag{7.5.2}
$$

Para mantener la definición histórica de $T_L$ se alinean los espesores de Rayleigh nuevos y viejos en masa de aire 2, lo que da un factor de ajuste **0,8662**:

$$
B_n=I_0\,\varepsilon\,\exp\!\big[-m\cdot 0{,}8662\,T_L\,\delta_R(m)\big]\tag{7.5.3}
$$

($T_L$ = turbidez de Linke de Kasten con masa de aire 2; $m$ = masa de aire corregida por presión.)

**Tab. 7.5.1 (p. 11).** Valores típicos de $T_L$ en Europa (Kasten): aire muy limpio y frío = 2; aire húmedo cálido o estancado = 4 a 6; aire cálido limpio = 3; aire contaminado > 6.

**Difusa de cielo despejado (§7.5.2, pp. 11-12).** Con $T_L^*=(p/p_0)\,T_L$ (corrección por presión añadida frente a ESRA):

$$
D_c=I_0\,\varepsilon\,F_d(\gamma_s)\,T_{rd}(T_L^*)\tag{7.5.4}
$$

$$
T_{rd}(T_L^*)=-1{,}5843\cdot10^{-2}+3{,}0543\cdot10^{-2}\,T_L^*+3{,}797\cdot10^{-4}\,(T_L^*)^2\tag{7.5.5}
$$

$$
F_d(\gamma_s)=A_0+A_1\sin\gamma_s+A_2\sin^2\gamma_s\tag{7.5.6}
$$

$$
A_0=0{,}26463-0{,}061581\,T_L^*+0{,}0031408\,(T_L^*)^2,\quad
A_1=2{,}04020+0{,}018945\,T_L^*-0{,}011161\,(T_L^*)^2,\quad
A_2=-1{,}33025+0{,}03231\,T_L^*+0{,}0085079\,(T_L^*)^2\tag{7.5.7}
$$

Efecto de la corrección: por debajo de unos 500 m los cambios son pequeños; en Suiza a 1000 m la difusa de cielo despejado baja un 10 % y la global un 2,5 %; a 2500 m la difusa baja un 30 % y la global un 3 %. La validación de Rigollier et al. (2000) no se ve afectada porque solo usó estaciones por debajo de 500 m.

**Turbidez de Linke en v7.2+ (§7.5.3, pp. 12-13).** Nueva climatología basada en la base de datos de Solar Consulting Services (Gueymard, 2012), con medidas de suelo y satélite (MODIS, MISR) del periodo **2000-2015**. Ya no hace falta reducir los valores de TL como entre v6 y v7.1. Los valores altos se reducen más que los bajos (con TL ≈ 5 en latitudes medias e Europa industrializada se baja un 20 % a un valor de 4). La turbidez diaria $TL_d$ se varía estocásticamente (opcionalmente constante):

$$
TL_d(d)=\phi_1\,TL_d(d-1)+r,\quad \phi_1=0{,}7,\quad \sigma(TL'_m)=0{,}25\,TL'_m,\quad \sigma'=\sigma\,(1-\phi_1^2)^{0{,}5},\quad r=N(0,\sigma'),\quad 0{,}75\,TL'_m<TL_d<1{,}2\,TL'_m\tag{7.5.8}
$$

($\phi_1$ = autocorrelación de primer orden; la constante de σ′ se elevó de 0,1 a 0,25 en la v7.2.) Mapas digitales mundiales de TL en malla de 0,5″ (sic en la fuente) (Fig. 7.5.1, media anual de largo plazo 2000-2015; escala 1,0 a 6,5; máximos en Sahel/Sahara). La TL se ajusta a la altitud real del punto:

$$
T_L(z_1)=T_L(z_2)\,\exp\!\left(\frac{z_2-z_1}{6000}\right)\tag{7.5.9}
$$

**Solis 2017 (§7.5.4, p. 13).** Modelo de cielo despejado opcional desde la v7.3 (Ineichen, 2018), adaptado a alta turbidez (p. ej. Sahel, donde ESRA tiende a dar difusa demasiado alta). **No validado** dentro de la cadena de algoritmos de Meteonorm.

### 7.6 Generación de radiación global (pp. 14-24)

**Filosofía (p. 14).** Con valores mensuales solo se guardan los nodos; los horarios en cualquier punto se generan con modelos estocásticos que reproducen media, varianza y autocorrelación (Gansler et al., 1994: datos así generados pueden sustituir satisfactoriamente a medidas de largo plazo). Cadena: valores mensuales → diarios → horarios → minutales; el resto de parámetros (temperatura, humedad, viento, onda larga) se derivan de ellos.

**7.6.1.1 Valores diarios (pp. 14-15).** Parte del modelo de Aguiar et al. (1988) (versiones 2-4 de Meteonorm). Cambios de la v5.0 (SoDa): las matrices pasan de base «índice de claridad» a base «índice de claridad de cielo despejado» $KT_{d,c}=G_d/G_{c,d}$, de modo que $KT_{d,c}=1$ corresponde automáticamente al modelo de cielo despejado (con altitud y turbidez del sitio), y los mapas mensuales de turbidez de Linke gobiernan el modelo de cielo despejado. Hubo que rehacer las matrices.

**Procedimiento (ejemplo de enero, pp. 14-15; método de Aguiar et al., 1988):**

1. Calcular la media mensual de claridad de cielo despejado $KT_{m,c}$ a partir de la radiación global mensual y la de cielo despejado mensual. (Ejemplo: $KT_{m,c}$ = 0,424 en enero, 0,522 febrero, 0,475 noviembre, 0,389 diciembre.)
2. Seleccionar la MTM por el valor de $KT_{m,c}$ de enero: $0{,}40<KT_{m,c}\le0{,}50$ → Tab. 7.6.4.
3. El $KT_{d,c}$ del día 1 se calcula suponiendo para el «mes 0» el valor de diciembre (0,389), que cae en el intervalo 0,3-0,4 → fila 4 de la MTM.
4. Con un número aleatorio uniforme $R\in[0,1]$ (ejemplo R = 0,350) se halla el siguiente estado sumando $P_{41}+P_{42}+\dots+P_{4j}$ hasta superar R. Probabilidades acumuladas de la fila 0,3-0,4 de la Tab. 7.6.4: 0,020; 0,131; 0,306; 0,514 → se supera R en j = 4 (el manual da la suma final 0,514).
5. Dentro del intervalo del estado nuevo se interpola linealmente sobre la función de distribución acumulada del estado $i$: $F_i(KT_{d,c})=\int_0^{KT_{d,c}}P(KT'_{d,c})\,dKT'_{d,c}$ (7.6.1) (Fig. 7.6.1). Resultado del ejemplo: $KT_{d,c}(1)=0{,}321$. (Alternativa más simple: asignar el valor del intervalo.)
6. Día 2: repetir 2-4 con $KT_{d,c}(1)$ como valor previo. Se obtiene la serie diaria (31 valores en enero) y la radiación diaria como $KT_{d,c}(d_y)\cdot G_c(d_y)$.
7. Si la media de la serie no coincide con la media mensual de partida, se **repite la generación hasta que quede dentro de la precisión deseada: 1 %** (criterio SoDa).

**7.6.1.2 Nuevas matrices de Markov (MTM) (pp. 16-18).** Calculadas con **121 estaciones** (EE. UU. desde San Juan PR hasta Barrow AK, Europa, norte de África y Arabia Saudí), frente a 12 estaciones de la versión original de Aguiar. Matriz **9 × 10 × 10** (nueve matrices, una por clase de $KT_{m,c}$; cada una 10 × 10, estados de $KT_{d,c}$ en clases de 0,1). Valores mínimo 0,05 y máximo 1 del índice diario de claridad de cielo despejado; clases mensuales 0,1-0,2, 0,2-0,3, …, 0,9-1,0 (no hay $KT_{m,c}$ < 0,1, razón del 9). Solo se aceptan valores diarios menores del 102 % del cielo despejado estimado (importante en latitudes altas en primavera y otoño). Se probaron MTM distintas para clima continental/marítimo y alturas solares bajas/altas sin mejora significativa, por lo que no se usan. Para la v6, las MTM con $KT\le0{,}20$ se cambiaron para poder generar más climas: pocos datos, distribución no representativa, valores agrupados en torno a la diagonal («el tiempo no cambia mucho de un día a otro»).

Las nueve matrices (Tab. 7.6.1 a 7.6.9) cubren: $0{,}10<KT_{m,c}\le0{,}20$; 0,20-0,30; 0,30-0,40; 0,40-0,50; 0,50-0,60; 0,60-0,70; 0,70-0,80; 0,80-0,90; y $0{,}90<KT_{d,c}\le1{,}00$ (sic en la Tab. 7.6.9). **Los valores numéricos de las matrices no se transcriben** en este nivel (pp. 16-18); solo la fila usada en el ejemplo (Tab. 7.6.4, fila 0,3-0,4: 0,020; 0,111; 0,175; 0,208; 0,146; 0,104; 0,074; 0,067; 0,044; 0,052). Rasgo general visible en las tablas: las matrices de claridad media concentran probabilidad en estados vecinos de forma moderada; las de $KT_m$ alto concentran masa en estados altos (p. ej. fila 0,9-1,0 de la Tab. 7.6.8 con 0,600 en la última columna).

**7.6.1.3 Validación de la serie diaria (pp. 18-19).** Las medias se ajustan a las medidas, así que no hay diferencia a ese nivel; la distribución se probó en 5 estaciones BSRN (WRCP 2001) con el test de Kolmogorov-Smirnov (Massey 1951) y la variante «KSI over» (Espinar et al., 2009):

$$
p=\frac{x_{max}-x_{min}}{m},\ m=100\tag{7.6.2}
\qquad
D_n=\max\big|F(x_i)-R(x_i)\big|,\ x_i\in[x_{min}+(n+1)p,\,x_{min}+np]\tag{7.6.3}
$$

$$
V_c=\frac{1{,}63}{\sqrt N},\ N\ge35\ (\text{99 \% de confianza})\tag{7.6.4}
\qquad
aux=\begin{cases}D_n-V_c & D_n>V_c\\0 & D_n\le V_c\end{cases}\tag{7.6.5}
$$

$$
\text{KSI over}\,\%=\frac{\int aux\,dx}{a_{critical}}\cdot100\tag{7.6.6}
\qquad
a_{critical}=V_c\,(x_{max}-x_{min})\tag{7.6.7}
$$

Resultado: en 4 de 5 sitios las distribuciones son estadísticamente iguales.

**Tab. 7.6.10 (p. 19).** KSI over % de radiación global diaria y del índice de claridad diario (año de datos):

| Sitio | Año | Gh diaria KSI over % | Kt diario KSI over % |
|---|---|---|---|
| Payerne (CHE) | 2005 | 0,0 | 0,0 |
| Camborne (GBR) | 2005 | 0,0 | 0,0 |
| Goodwin Creek (MS, USA) | 2005 | 0,0 | 1,4 |
| Alice Springs (AUS) | 2005 | 0,0 | 0,0 |
| Ilorin (NGR) | 1997 | 7,9 | 3,8 |

Fig. 7.6.2 (p. 19): funciones de distribución acumulada de la irradiancia global diaria en Camborne (eje x: radiación global [W/m²], 0-400; eje y: proporción 0-1): medida y generada casi superpuestas; el umbral crítico (≈ 0,08) no se supera.

**7.6.1.4 Valores horarios a partir de diarios: modelo TAG (pp. 20-24).** Basado en Aguiar y Collares-Pereira (1992), modelo **T**ime dependent, **A**utoregressive, **G**aussian. Dos partes: perfil diario medio + variación horaria intermitente por proceso autorregresivo AR(1) (Box et al., 1994).

$$
k_t(h)=k_{tM}(h)+y(h)\tag{7.6.8}
$$

**Perfil diario medio** (basado en el perfil de cielo despejado; otros autores, p. ej. Grüter et al. 1986, lo usan igual):

$$
Gh=Gh_d\,\frac{Gh_c}{Gh_{c,d}}\tag{7.6.9}
$$

(Gh_d = global horizontal diaria; Gh_c = cielo despejado horario; Gh_{c,d} = cielo despejado diario.) Fig. 7.6.3 (p. 20): perfiles medios de $KT_h$ para $KT_d=0{,}6$ en San Juan PR; eje x: hora (4-22), eje y: $k_t$ (0-0,7); pico ≈ 0,65 a mediodía; el modelo nuevo queda entre las medidas y el modelo ESRA a baja altura solar; para evitar valores irreales $KT_h$ se limita a **0,8 para elevación solar < 10°**.

**Variación horaria.** La amplitud del perfil y la desviación típica de las perturbaciones dependen del $K_t$ diario y de la altura solar; la autocorrelación de primer orden es menor para $K_t$ alto y bajo que para valores centrales; la desviación típica entre dos horas adyacentes es mucho mayor para $K_t$ centrales. Por eso los perfiles son planos con $K_t$ diario bajo, muy intermitentes con valores centrales y de nuevo planos con valores altos. El modelo es independiente del sitio (definido y validado con datos de Bélgica, Alemania, Suiza, Reino Unido, Australia y EE. UU.).

$$
y(h)=\phi_1\,y(h-1)+r,\quad
\phi_1=0{,}148+2{,}356K_t-5{,}195K_t^2+3{,}758K_t^3,\quad
\sigma(K_t)=0{,}32\exp\!\big[-50(K_t-0{,}4)^2\big]+0{,}002,\quad
\sigma'=\sigma(1-\phi_1^2)^{0{,}5},\quad r=N(0,\sigma')\tag{7.6.10}
$$

**Límites y correcciones.** $KT_h$ limitado por cielo despejado con sobreimpulso del 10 % permitido y solo valores positivos; esto altera el AR(1) (reduce la autocorrelación). Desde la v6.0, en lugar de recortar los valores fuera de límites, los $y$ se estiran a los mínimos/máximos permitidos. Se aplica un factor multiplicativo $k$ para corregir la distorsión de la autocorrelación (la desviación típica sí se reproduce bien y se mantiene):

$$
y(h)=k\,\phi_1\,y(h-1)+r,\qquad k=2{,}0\tag{7.6.11}
$$

(En el cálculo de σ se usa la autocorrelación sin corregir.) La función de autocorrelación se ajustó a 5 sitios BSRN de EE. UU.; la desviación típica se modeló a mano (Fig. 7.6.4: AC(1) crece de ≈ 0,15 en $K_t=0$ a meseta ≈ 0,5 entre 0,3 y 0,7 y ≈ 0,78 en $K_t\approx0{,}9$; σ(K_t) es una campana con máximo ≈ 0,32 en $K_t=0{,}4$).

**Ajuste a las medias (p. 22).** TAG admite pequeñas discrepancias entre medias diarias/mensuales generadas y dadas: se corrigen siempre para que las medias coincidan; si la media diaria o mensual generada difiere en menos del 5 %, se multiplica por un factor de normalización; si no, se **regeneran** los valores horarios con una nueva corrida. La generación horaria está ligada a la generación de difusa: cambiar este modelo cambia la difusa.

**Validación horaria (pp. 22-24).** Medias ajustadas a las medidas; distribuciones validadas en 5 sitios BSRN con KS: buen acuerdo general, pero en todos los sitios hay zonas donde se supera el valor crítico; las mayores diferencias en la mayoría de sitios están entre 50 y 300 W/m².

**Tab. 7.6.11 (p. 22).** KSI over % de radiación global horaria y del índice de claridad:

| Sitio | Gh KSI over % | Kt KSI over % |
|---|---|---|
| Payerne (CHE) | 37,9 | 0,9 |
| Camborne (GBR) | 3,6 | 3,2 |
| Goodwin Creek (MS, USA) | 14,3 | 2,8 |
| Alice Springs (AUS) | 14,2 | 2,2 |
| Ilorin (NGR) | 19,5 | 0,2 |

La autocorrelación se examinó en 17 sitios (Tab. 7.6.12 lista 10): $ac(1)$ se infraestima de media un **14 %** y la desviación típica un **23 %** (la tabla 7.6.12 muestra factores medios de 76,7 % para AC(1) y 83,8 % para la desviación típica, ver abajo). Valores reforzados mejoraban esto pero empeoraban mucho la separación directa/difusa, por lo que se dejaron así.

**Tab. 7.6.12 (p. 24).** Autocorrelación (AC(1)) y desviación típica medidas y factor del generado respecto al medido:

| Sitio | AC(1) medida | AC(1) gen. factor [%] | Desv. típ. medida | Desv. típ. factor [%] |
|---|---|---|---|---|
| Payerne | 0,590 | 78,8 | 0,174 | 68,0 |
| Alice Springs | 0,473 | 71,5 | 0,121 | 105,6 |
| Camborne | 0,476 | 93,3 | 0,108 | 77,9 |
| Bondville | 0,561 | 74,0 | 0,144 | 78,8 |
| Goodwin Creek | 0,538 | 84,4 | 0,127 | 90,3 |
| Penn State Univ. | 0,489 | 86,3 | 0,128 | 89,3 |
| Desert Rock | 0,599 | 52,2 | 0,158 | 73,1 |
| Sioux Falls | 0,548 | 80,6 | 0,140 | 85,7 |
| Table Mountain | 0,495 | 79,9 | 0,157 | 87,7 |
| Fort Peck | 0,564 | 66,7 | 0,140 | 81,6 |
| **Media** | | **76,7** | | **83,8** |

(Nota de coherencia: el texto de p. 23 dice 14 % y 23 % de infraestimación sobre 17 sitios; la tabla de 10 sitios da factores medios de 76,7 % y 83,8 %, es decir infraestimaciones del 23,3 % y 16,2 %. Las dos cifras no coinciden entre sí en la fuente; no se concilia.)

Figs. 7.6.5-7.6.7 (pp. 23-24): CDF horaria (proporción vs. global [W/m²], 0-1000), histogramas de Gh horaria de Camborne separados por $K_t$ diario (todos, < 0,3, 0,3-0,6, > 0,6) y comparación de ac(1) y sd medidos/generados frente a $K_t$: el generado reproduce las formas pero con picos suavizados.

### 7.7 Radiación sobre superficies inclinadas (pp. 25-33)

Dos pasos: (1) separar la global horizontal horaria en directa y difusa; (2) transponer al plano inclinado.

$$
G_h=D_h+B_h=D_h+B_n\sin h_s\tag{7.7.1}
$$

($B_n$ = directa normal, $B_h$ = directa horizontal, $D_h$ = difusa).

**Modelos de separación (p. 25).** Perez (1991) (defecto) y Boland-Ridley-Lauret (BRL; Ridley et al., 2010; añadido en la v7.0). Perez transforma Gh horaria en DNI; entradas: Gh o índice $k_t'$ normalizado; ángulo cenital; índice de estabilidad $\Delta k_t'=0{,}5\left(|k_{t,i}'-k_{t,i+1}'|+|k_{t,i}'-k_{t,i-1}'|\right)$ si hay series temporales; y temperatura de rocío (humedad por Wright et al., 1989). Modelo empírico de tablas (look-up) con dos a cuatro parámetros según los datos de entrada, derivado de datos de Europa y América.

**Validación de la separación (pp. 26-28).**

*Con Gh medida (4 estaciones BSRN, año 2005, Gh > 0):* Perez mbe medio 3 W/m² y rmse 86 W/m²; BRL mbe 12 W/m² y rmse 93 W/m².

| Estación | Año | mbe Perez [W/m²] | mbe BRL [W/m²] | rmse Perez [W/m²] | rmse BRL [W/m²] |
|---|---|---|---|---|---|
| Payerne | 2005 | 4,8 | 2,3 | 78,5 | 73,3 |
| Camborne | 2005 | 17,0 | 14,2 | 70,7 | 72,7 |
| Goodwin Creek | 2005 | −15,2 | −6,0 | 85,4 | 102,6 |
| Desert Rock | 2005 | 3,5 | 37,2 | 108,5 | 123,8 |

*Con Gh generada (18 sitios de calidad con series de varios años):* Perez: mbe relativo medio **−0,9 %**, rmse **7,0 %** de la directa anual; BRL: mbe −2,1 %, rmse 6,6 %. El error no muestra patrón regional; hay ligero patrón anual con rmse algo mayor en invierno. La mayor exactitud respecto a exámenes antiguos se atribuye al uso de medias mensuales medidas de entrada y solo medidas recientes de alta calidad.

**Tab. 7.7.1 (p. 27).** Medias anuales medidas y diferencias de la directa generada (selección de las 18 estaciones; años medidos; DNI en kWh/m²):

| Estación | Años | Medida [kWh/m²] | Dif. Perez [%] | Dif. BRL [%] |
|---|---|---|---|---|
| Payerne | 1996-2010 | 1183 | 1,2 | −1,5 |
| Lindenberg | 1995-2006 | 972 | 6,9 | 1,3 |
| Cabauw | 2005-2015 | 915 | 6,1 | 1,4 |
| Tateno | 2001-2015 | 1232 | −13,4 | −13,2 |
| Carpentras | 1997-2015 | 1839 | −4,6 | −7,6 |
| Billings | 1994-2011 | 1794 | −6,7 | −7,7 |
| Chesapeake | 2001-2015 | 1598 | −10,3 | −11,3 |
| Alice Springs | 1996-2015 | 2643 | −7,3 | −7,4 |
| Kwajalein | 1998-2015 | 1490 | −10,3 | −4,6 |
| Toravere | 2006-2015 | 1044 | −0,7 | −5,8 |
| S. Martinho | 2008-2014 | 1524 | 2,4 | 3,1 |
| Fort Peck | 1999-2015 | 1676 | 12,2 | 7,8 |
| Goodwin Creek | 1999-2015 | 1617 | −4,7 | −4,7 |
| Table Mountain | 1999-2015 | 1975 | 5,9 | 7,5 |
| Sioux Falls | 1999-2015 | 1628 | 7,2 | 1,8 |
| Desert Rocks | 1999-2015 | 2800 | 1,8 | 2,1 |
| Bondville | 1999-2015 | 1481 | 2,6 | 0,8 |
| Penn State | 1999-2015 | 1241 | 0,6 | −0,4 |
| **Sesgo %** | | | **−0,9** | **−2,1** |
| **RMSE %** | | | **7,0** | **6,6** |

Fig. 7.7.1: DNI modelada vs. medida (Perez) con ajuste $y=0{,}9946x+3{,}0432$, $R^2=0{,}9525$ (ejes en W/m² [sic; son valores anuales], 0-3000).

Las distribuciones de directa generada y medida son similares pero difieren estadísticamente (Tab. 7.7.2, KSI over % de DNI horaria: Payerne 278 % Perez / 106 % BRL; Camborne 400 / 62; Billings 225 / 151; Carpentras 46 / 308). La variación entre sitios es grande y el manual dice que «la razón no se conoce».

**Plano inclinado (pp. 29-30).** En la v6.0 se incluyen 4 modelos; el de Perez et al. (1986) sigue por defecto. Los otros: Hay (1979), Skartveit y Olseth (1986), Gueymard (1987) y un modelo de resolución minutal (Skartveit y Olseth, 1986). Solo se describe Perez:

$$
G_k=B_k+D_k^{c}+D_k^{r}\tag{7.7.2}
\qquad
D_k^{r}=\frac{1-\cos\beta}{2}\,(\rho\,G_h)=r_R\,\rho\,G_h\tag{7.7.3}
$$

$$
D_k^{c}=D_h(1-F_1)\,\frac{1+\cos\beta}{2}+D_h F_1\,\frac{a}{b}+D_h F_2\sin\beta\tag{7.7.4}
$$

(términos isótropo, circunsolar y banda de horizonte; $r_D$ = factor de visión isótropo.) $a=\max(0,\cos\Theta)$, $b=\max(0{,}087,\cos Z)$ (7.7.5), con $\Theta$ ángulo de incidencia y $Z$ ángulo cenital; $r_R=1-r_D$ (7.7.6). $F_1$ y $F_2$ = coeficientes de anisotropía circunsolar y de horizonte/cénit (tablas en Perez et al. 1986, 1987, 1990a; no incluidas en este manual).

**Albedo y nieve (§7.7.2.1, p. 30).** Desde la v7, cobertura de nieve simulada a partir de temperatura, radiación global, viento y precipitación (potencial de fusión):

$$
smp=smp_{tt}+smp_{rad}+smp_{prec},\quad
smp_{tt}=\tfrac{1}{92{,}6}(4+1{,}6\,ff)\,tt\ (ff>0,tt>0),\quad
smp_{rad}=(Gh-300)\,0{,}0008\ (Gh>300,tt>-5),\quad
smp_{prec}=0{,}01255\,rr\,tt\ (tt>0,rr>0)\tag{7.7.7}
$$

Densidad de nieve constante (profundidad solo aproximada). Como la nieve varía mucho entre generaciones estocásticas, se simulan **5 años distintos** y se toma el más próximo a la media. Incertidumbre de los días con nieve: 22 días/año (≈ 280 sitios de Europa); 13 días para regiones con menos de 50 días de nieve. Albedo: 0,2 a 0 cm de nieve y 0,5 a 5 cm, lineal entre medias. Decaimiento con el tiempo desde la última nevada: $\rho_c=\rho-0{,}083+\exp(-0{,}049\,hss-1{,}156)$ (7.7.8; hss = horas desde la última nevada). En nevada, albedo 0,73; tras 3 días baja a 0,42. Sin datos suficientes de precipitación se usa el modelo de la v6 (albedo función de la temperatura).

**Validación del plano inclinado (§7.7.2.2, pp. 30-32).** Con Gh horaria medida en 2 sitios suizos (Berne-Marzili, 35°, 37° E; Locarno-Magadino, 35°, 15° O; año 1993): mbe horario 5 W/m², rmse 33 W/m² (Gh > 0); mensual mbe 3 W/m² (5 %), rmse 5 W/m². Fachada oeste en Holzkirchen: mbe horario 3 W/m², rmse 51 W/m²; mensual mbe 3 (0 %) y rmse 8 W/m² (13 %). Con Gh generada: 14 sitios de varias zonas climáticas e inclinaciones 18-90° (PVPS 2007), solo piranómetros; 12 sitios listados en la Tab. 7.7.3 (Locarno-Magadino 45°, Akamatsu 27°, Gelsenkirchen 30°, Mexicali 18°, Cloppenburg 32°, Varennes 45°, Burgdorf 28°, Huvudsta 80°, Bern-Marzili 35°, Mt. Soleil 50°, Faro 25°, Holzkirchen 90°).

**Tab. 7.7.4 (p. 31).** Exactitud de valores mensuales y anuales sobre plano inclinado (Gh generada):

| | Perez | Hay | Gueymard | Skartveit |
|---|---|---|---|---|
| mbe mensual [W/m²] | 2,4 | −1,6 | −0,3 | −2,8 |
| rmse mensual [W/m²] | 9,8 | 10,5 | 10,1 | 11,5 |
| mbe anual [W/m²] | 1,3 | −4,0 | −2,4 | −5,8 |
| rmse anual [W/m²] | 7,0 | 8,1 | 7,5 | 9,5 |
| rmse anual [%] | 4,6 | 5,3 | 4,9 | 6,2 |
| rmse anual 0-50° [W/m²] | 4,6 | 5,3 | 4,9 | 6,2 |
| rmse anual > 50° [W/m²] | 5,2 | 6,1 | 5,5 | 7,8 |

Los cuatro modelos son similares; las diferencias son demasiado pequeñas para clasificarlos con seriedad, aunque para valores mensuales Perez es el mejor, seguido de Gueymard, Hay y Skartveit. Algunos sitios muestran sobreestimación invernal (p. ej. Suiza). Con inclinación > 50° el cálculo es algo peor; en fachadas Perez y Gueymard son los mejores.

**Horizonte (§7.7.3, pp. 32-33).** La directa sobre el plano inclinado se pone a cero si: el sol no ha salido o se ha puesto ($h_s<0$); el sol está detrás del plano ($\cos\Theta<0$); o el sol está por debajo del perfil de horizonte (se comprueba cada hora con acimut y altura solares). Difusa: la componente circunsolar se trata como la directa; la banda de horizonte no cambia (se asume más brillante); la isótropa y la reflejada se recalculan modificando los factores de visión $r_D,r_R$ con el perfil de horizonte (polígono cerrado acimut-altura, integración numérica) y recalculando la Gh horizontal con horizonte elevado:

$$
\cos\Theta>0,\ h_s>\text{altura horizonte}:\ G_h^{hor}=\frac{B_n+D_h\big[(1-F_1)\,r_D^{hor}+F_1\,a/b\big]}{1-\rho\,r_R^{hor}};\qquad
0<h_s<\text{altura horizonte}:\ G_h^{hor}=\frac{D_h\,(1-F_1)\,r_D^{hor}}{1-\rho\,r_R^{hor}}\tag{7.7.9}
$$

**Conclusiones (p. 33).** El modelo completo sobreestima la radiación global anual en 0 W/m² por defecto, con rmse de 6 W/m² (4 %). Distribuciones diarias similares a las medidas en todos los sitios; en horarias las discrepancias son mayores y en directa las distribuciones no pasan la hipótesis nula KS, aunque son similares en la mayor parte del rango (sobre todo > 500 W/m²). Los modelos de eliminación/superposición de horizontes elevados **no se pudieron comprobar** por falta de datos.

### 7.8 Datos de radiación de resolución minutal (pp. 34-39)

Introducida en la v6 (basada en TAG); en la v7 se añadió Skartveit y Olseth (1991); en la v7.2 dos modelos nuevos: Hofmann et al. (2014) y un modelo de **series temporales** (Remund, 2017). El modelo TAG minutal se excluyó por desviaciones relativamente grandes.

- **Series temporales (§7.8.1.1):** adaptado con 17 sitios BSRN (Tab. 7.8.1: Alice Springs, Bermuda, Billings, Cabauw, Camborne, Carpentras, Cesapeak Light, Florianópolis, Lauder, Lindenberg, Momote, Payerne, Regina, Sede Boker, Tamanrasset, Tateno, Toravere; dos años cada uno entre 1997-98 y 2010-11). Series minutales de 2 años normalizadas por cielo despejado y guardadas en 3 clases de viento, 10 de nubosidad y 5 de insolación; 20 curvas almacenadas, una de las cuales se elige estocásticamente según las condiciones del tiempo horario.
- **Hofmann (§7.8.1.2):** algoritmo en dos pasos que sintetiza series de 1 min a partir de medias horarias con cadenas de Markov discretas basadas en matrices de probabilidad de transición (TPM) para cielo despejado, nubes rotas y cubierto; independiente de la ubicación.
- **Skartveit-Olseth (§7.8.1.3):** para 1-10 min; la serie se modela con un AR(1) simple y luego se mapea a la distribución calculada, en lugar de permutar valores hasta alcanzar la autocorrelación.

**Tab. 7.8.3 (p. 35).** Desviación típica σ y autocorrelación φ del índice de claridad (minutal), medido y generado (media de 4 sitios; entre paréntesis la desviación relativa respecto a lo medido): medido σ = 0,243, φ = 0,790; S&O σ = 0,138 (−43 %), φ = 0,654 (−17 %); Hofmann σ = 0,203 (−16 %), φ = 0,818 (+4 %); series temporales σ = 0,143 (−41 %), φ = 0,826 (+5 %). Hofmann da las menores desviaciones, seguido de series temporales y S&O. Tab. 7.8.4 y 7.8.5 (KSI over % de DNI minutal, medias 1289 / 902 / 1198 para sitios y 2048 / 1245 / 1836 para S&O / Hofmann / series): las distribuciones difieren estadísticamente. Los picos de la distribución bimodal se reproducen pero infraestimados, con un pico anómalo en 0,1 que el manual no pudo explicar (Figs. 7.8.1-7.8.3).

**Directa minutal (§7.8.2, p. 37-38).** Misma separación de Perez que en horario. Validación en 18 sitios BSRN (Tab. 7.8.4): sesgo anual de la DNI **1,8 % (S&O), 1,9 % (Hofmann), 2,7 % (series)** y RMSE 7,0 / 7,2 / 7,2 %.

**Plano inclinado minutal (§7.8.3, p. 39).** Modelo de Skartveit y Olseth (1986). En 17 sitios: mbe mensual 3,8 → 0,2 W/m², rmse mensual 9,9 → 9,5 W/m²; rmse 20-50° 5,7 → 5,5 %; 80-90° 9,8 → 9,1 % (Perez horario → Skartveit minutal; Tab. 7.8.3 segunda).

### 8.1 Generación de temperatura (pp. 40-47)

Principio (p. 40): la amplitud diurna de la temperatura es aproximadamente proporcional a la del perfil diario de radiación global; por tanto el perfil de temperatura se obtiene transformando el de radiación. Tres partes: (1) generación estocástica de valores diarios a partir de temperatura mensual y radiación diaria y distribuciones medidas; (2) mínimos y máximos diarios a partir de la temperatura diaria y radiaciones diaria/mensual; (3) valores horarios a partir de mínimos/máximos diarios y radiación horaria. Modelo base de la v5.0 (SoDa), ligeramente cambiado en la v6 (menor enfriamiento en la segunda mitad de la noche, proceso que da distribuciones más extremas).

**Base de datos de entrada (pp. 40-43).** Base mundial de patrones estadísticos creada con unas **8.000 estaciones de Globalsod** (US NCDC) para **1996-2005**; **4.951 estaciones** utilizables (Tab. 8.1.1: Europa sin Rusia 1.212; Asia con Rusia 1.463; África 204; Norteamérica 1.375; Sudamérica 240; Australia y Nueva Zelanda 457). Control de calidad automático de la USAF (más de 400 algoritmos). El manual reconoce que el periodo de la base es climatológicamente corto («8 year period» en el texto frente a «10 years 1996-2005» en el mismo párrafo: incoherencia interna de la fuente) y que da una pista de la distribución reciente. Red poco densa en África, aunque la variación anual es menor cerca del ecuador.

**Variables estadísticas almacenadas (p. 42-43):** distribución mensual de la temperatura diaria en 7 cuantiles (1/31, 3/31, 6/31, 15/31, 25/31, 28/31, 30/31); media mensual; media mensual de mínimas y máximas horarias diarias; mínimos y máximos horarios medios mensuales; desviación típica y diferencia media día a día (separadas para días por debajo/encima de la diferencia media máx-mín, que equivale a días despejados/cubiertos); mínima diaria media anual; mínima media de 4 días por año; máxima diaria media anual; y (nuevo en la v6) mínimo y máximo horarios mensuales de los 10 años, que permiten generar series con los extremos horarios de 10 años. Los valores se ajustan por la diferencia de temperatura media mensual entre el sitio real y las estaciones de referencia.

**Generación estocástica diaria (8.1.2.1, p. 41):**

$$
Ta_d(d_y)=Ta_d(d_y-1)+\delta T,\quad \delta T=dT'+r\,dT'_{sd},\quad r=N(0,1),\quad
dT'=\frac{dT(d_y-1)+dT(d_y)}{2},\quad dT'_{sd}=\frac{dT_{sd}(d_y-1)+dT_{sd}(d_y)}{2}\tag{8.1.1}
$$

($dT$ = diferencia media día a día; $dT_{sd}$ = su desviación típica.) Si la radiación diaria supera el 50 % del cielo despejado se usan los valores «mayormente despejado», si no «mayormente cubierto». Tras cada mes se comprueba que la diferencia entre el último valor del mes y la media del mes actual y el siguiente no supere 4 °C (si la supera se añade un término de corrección); el mes de partida es diciembre. Después se mapea la distribución a la distribución media medida (interpolada entre los 7 cuantiles); mínimo y máximo anuales de un día se adoptan como mínimo de enero (hemisferio norte; julio en el sur) y máximo de verano. El mínimo de 4 días (enero/julio) se corrige: si el generado supera al medido en más de 0,25 °C se corrigen los 4 días; si la diferencia es < 1 °C no se tocan los demás días; si es > 1 °C se suben los 4 días siguientes o previos.

**Mínimos y máximos diarios (8.1.2.2, p. 43):**

$$
dX=\frac{\overline{Ta_{d,max}}-\overline{Ta_{d,min}}}{Gh_m}\tag{8.1.2}
\qquad
\Delta Ta_d=Gh_d\,dX\tag{8.1.3}
\qquad
Ta_{d,min}=Ta_d-\frac{\Delta Ta_d}{2},\quad Ta_{d,max}=Ta_d+\frac{\Delta Ta_d}{2}\tag{8.1.4}
$$

(Los extremos diarios se limitan a los extremos horarios mensuales, con 0,5 °C de tolerancia.)

**Perfil horario a partir de la irradiancia (8.1.2.3, pp. 44-45; Dumortier, 2002).** Cociente suelo/extraterrestre acumulado desde el amanecer:

$$
kx(t)=\frac{\int_{sunrise}^{t}Gh(t)\,dt}{\int_{sunrise}^{t}I_0\,dt}\tag{8.1.5}
$$

La temperatura crece con $kx$ y alcanza el máximo cuando lo hace $kx$; durante el día varía linealmente con $kx$:

$$
slp_{before\,kx_{max}}=\frac{Ta_{d,max}-Ta_{d,min}}{kx_{max}},\qquad slp_{after\,kx_{max}}=1{,}7\,slp_{before\,kx_{max}}\tag{8.1.6}
$$

$$
t_{sunrise}<t\le t_{kx_{max}}:\ Ta(t)=Ta(t_{sunrise})+slp_{before}\,kx(t);\qquad
t_{kx_{max}}<t\le t_{sunset}:\ Ta(t)=Ta(t_{max})-slp_{after}\,(kx_{max}-kx(t))\tag{8.1.7}
$$

Noche: índice de nebulosidad de Perraudeau $IN$ (basado en la fracción difusa; interpolado linealmente entre el último valor del día y el primero del siguiente, con límite de elevación solar de 5°). Tasa de enfriamiento nocturno (solo el primer día): $NCR=0{,}231+0{,}458\,IN$ [°C/h] (8.1.8). Resto: $NCR(j)=\dfrac{Ta_{sunset}(j)-Ta_{d,min}(j+1)}{t_{sunset}(j)-t_{sunrise}(j+1)}$ y $Ta(t)=Ta(t_{sunset})-NCR(j)\,(t-t_{sunset})$ (8.1.9). Desde la v6.0 el NCR se reduce en la segunda mitad de la noche (50 % durante los primeros 2/3 de ese periodo, 67 % en el último 1/3). En la v7.2 la temperatura mínima diaria de ciudades se eleva 1 °C si $KT_d>0{,}4$. Los algoritmos están definidos para latitudes medias; en regiones polares hay casos especiales (día virtual máximo de 19 h).

**Validación (§8.1.3, pp. 45-47).** 6 estaciones de EE. UU. y Suiza (Miami, Denver, Portland ME, Seattle, Berna, Locarno-Magadino; comparación con medidas 1981-90). Resultado cualitativo: perfiles diarios generados algo planos y próximos a la media mensual; mínimos y máximos de invierno bien reproducidos; máximos de verano a veces algo bajos; buenas distribuciones y extremos medios; la media se corrige automáticamente. Como el generador de radiación produce valores simétricos respecto a la altura solar, el de temperatura produce perfiles simétricos, con discrepancias sobre todo con alturas solares altas. La desviación típica de las diferencias de medianoche está bien reproducida (con sobreestimación en Seattle). No se dan cifras numéricas de error horario en el texto.

**Modelo de isla de calor urbana (§8.1.4, p. 47).** Desde la v7.3, a partir del proyecto H2020 climate-fit.city (Remund y Grossenbacher, 2018; ERA-Interim / urbclim) con datos de Berna y Viena: 400 puntos dentro de las ciudades (malla de 2-400 m en el centro y 1-2 km en zonas menos centrales) con distribuciones de temperatura propias y el índice de isla de calor relativo respecto a la estación meteorológica exterior, en lugar de un valor fijo de ≈ 1 °C (Tab. 7.2.2). Más ciudades «en futuras actualizaciones».

### 8.2 Parámetros suplementarios (pp. 48-71): visión mínima

Están generados con fórmulas simples y **no tienen la misma calidad ni validación** que radiación y temperatura (adaptación con datos de 15 estaciones de EE. UU. y Suiza). Lista: temperatura de rocío, humedad relativa, razón de mezcla, temperatura de bulbo húmedo, nubosidad, brillo global y difuso, onda larga, viento (velocidad y dirección), precipitación, lluvia dirigida, presión, UV (UVA, UVB, eritemal), entalpía, duración de insolación, PAR, agua precipitable.

- **Rocío y humedad (pp. 48-49):** $T_d=\left[\frac{1}{T_a+273{,}15}-1{,}85\cdot10^{-4}\ln\frac{RH}{100}\right]^{-1}-273{,}15$ (8.2.1); $RH=100\,e_s/e$ con $e(T_a)=6{,}11\exp\!\big(17{,}1T_a/(234{,}2+T_a)\big)$ y $e_s(T_d)=6{,}11\exp\!\big(17{,}1T_d/(234{,}2+T_d)\big)$ [hPa] (8.2.2); humedad al amanecer: $RH_{m,06}(m)=23+0{,}79\,RH(m)$ con 30 < RH₀₆ < 95 (8.2.3); correcciones diarias por nubosidad nocturna (±5), lluvia de los 3 días anteriores y ruido blanco; la humedad horaria se ajusta a las medias mensuales medidas (pp. 48-49).
- **Espectral/UV (p. 70):** modelo UMIST del proyecto SoDa; UVA 320-400 nm, UVB 290-320 nm, eritemal e índice UV; **no validado**.
- **PAR (8.2.54, p. 71):** $G_{PAR}=Gh\,\dfrac{1{,}832-0{,}191\ln(kt)+0{,}099\sin h_s}{4{,}6}$ (Alados-Arboledas 2000); validación en 3 sitios (2004-2006): mbe 2 W/m², rmse 4 W/m² (5 %) en medias mensuales.
- **Duración de insolación (8.2.53, p. 71):** $Sd=Sd_{max}\exp[c_h(kt-kt_l)^2]$ con $kt_l=0{,}75$ y $c_h=-10{,}239+0{,}001368\,z$.
- **Agua precipitable (8.2.55, p. 71):** $PrecW=10\exp(0{,}07\,T_d-0{,}075)$ [mm] (Reitan, 1963); opcional desde la v7.2.
- **Entalpía (p. 70):** $h=cp_l\,T+x\,(r_0+cp_d\,T)$ con $r_0=2500{,}5$ kJ/kg y polinomios en T para $cp_l$ y $cp_d$ (8.2.51-52).

### 8.3 Modelo de incertidumbre (pp. 72-75)

Introducido en la v7 y actualizado en la v7.2. Da la incertidumbre de los valores anuales de radiación global, directa y sobre plano inclinado. Se basa en tres fuentes: (i) incertidumbre de las medidas de suelo (medida en sí y variabilidad climática de largo plazo), (ii) incertidumbre de la interpolación (suelo y satélite), (iii) incertidumbre de la separación difusa/directa y del plano inclinado.

**Tab. 8.3.1 (p. 72).** Parámetros de incertidumbre de las medidas de suelo (nivel de calidad 1 = bajo, 2 = medio, 3 = alto):

| Parámetro | Baja (1) | Media (2) | Alta (3) |
|---|---|---|---|
| Duración | < 10 años | 10-19 años | ≥ 20 años |
| Desv. típica | > 7 W/m² | 4-7 W/m² | < 4 W/m² |
| Tendencia | > 6 W/m²/década | 3-6 W/m²/década | < 3 W/m²/década |
| Actualidad | fin < 1980 | fin 1981-2000 | fin > 2000 |

$$
U_m=Sd_m+\frac{12-\sum U_q}{3}\tag{8.3.1}
$$

($Sd_m$ = desviación típica de las medias de largo plazo (10 o 20 años); $\sum U_q$ = suma de los niveles 1-3 de los cuatro parámetros; el manual habla de valores «sumados, ponderados» sin dar los pesos, pero la fórmula es la de arriba.)

**Interpolación (p. 73).** $U_i=a\,U_{sat}+(1-a)\,U_{i,g}$ (8.3.2), con $a=0$ si distancia $<d_1$; $a=(\text{distancia}-d_1)/(d_2-d_1)$ si $d_1\le$ distancia $<d_2$; $a=1$ si $\ge d_2$. Europa y norte de África (alta resolución Meteosat): $d_1=10$ km, $d_2=50$ km; zona cubierta por Meteosat fuera de esa área: 20 y 100 km; fuera de Meteosat: 30 y 200 km. Sin interpolación $U_t=U_m$ (8.3.3); con interpolación $U_t=\sqrt{U_m^2+U_i^2}$ (8.3.4), suponiendo independencia.

**Resultados (pp. 73-75).**

- Incertidumbre de las medidas de suelo: **2-10 %**; en Europa la mayoría de estaciones entre 2 y 4 %. Mínimas: San Sebastián (España), Bermuda y Broome Airport (Australia) con 2 %. Máximas: Nueva Delhi 8,3 %, Hirado (Japón) 9,7 %, Nandi (Fiyi) 11,5 %.
- Interpolación de estaciones de suelo (Fig. 8.3.1, eje x distancia [km], eje y desviación típica relativa [%]): 1 % a 2 km; ≈ 5,4 % a 60 km; ≈ 6,4 % a 100 km (el manual dice «generalmente 6 %» a 100 km); ≈ 7,5 % a 400 km; 8 % constante para > 2000 km.
- Incertidumbre del satélite: **3-5 %** en Europa y África (Meteosat) y **3,4-5,4 %** en el resto (Fig. 8.3.2; mínimo en |latitud| ≤ 30°, crece hacia 66°). Con albedo anual > 0,2: $U_{sat,alb}=(\rho-0{,}2)\,0{,}08/0{,}6$ (8.3.5), reducida un 50 % en Europa por el modelo de MeteoSwiss (Helioclim).
- Directa: $U_{dir}=4{,}0+2\,(U_t-2)$ (8.3.6) (típicamente el doble que la global).
- Plano inclinado: si $U_t<2$: $U_{incl}=U_t+\sin\beta$; si $U_t\ge2$: $U_{incl}=U_t+0{,}6\,(U_t-1)\sin\beta$ (8.3.7).
- Rangos globales: radiación global **3-9 %**; DNI **6-17 %**. Ejemplos europeos: Pully (CH, estación) 3 % global / 5 % directa; Olten (interpolado) 4 % / 7 %; **Madrid (estación meteorológica) 3 % global / 6 % directa**; Pleven (Bulgaria) 8 % / 16 %. Mediana continental mundial: 7 % global, 13 % directa. El manual advierte que el propio modelo de incertidumbre tiene una incertidumbre sin estimar.

### 8.4 Resumen de resultados (p. 76)

**Tab. 8.3.1 (resumen, rmse de medias/sumas anuales):** Gh 7 %; Ta 1,2 °C; Td 1,1 °C; FF 1,1 m/s; RR 25 mm; Rd 26 días; Sd 9,1 %. (Nótese la numeración repetida «Tab. 8.3.1» del manual, que coincide con la tabla de incertidumbre de la p. 72; y que la Ta aquí es 1,2 °C frente a 1,3 °C de la p. 4-5.)

**Tab. 8.3.2 (resumen de validación de la generación):** nubosidad N (horaria) mbe −0,1 octas, rmse 1,8 octas; directa horaria con Gh medida mbe 3 W/m², rmse 86 W/m² (Gh > 0); directa mensual con Gh generada rmse 6,6 W/m² (3,4 %); Gk con plano a 35° (horario, Gh medida) mbe 5, rmse 33 W/m²; plano a 90° mbe 3, rmse 51 W/m²; todos (Perez, mensual, Gh generada) mbe 2,4, rmse 9,8 W/m²; Hay mbe −1,6, rmse 10,5 W/m²; Perez 0-50° anual rmse 4,6 W/m²; > 50° anual rmse 5,2 W/m².

## Datos clave (con página impresa de origen)

- **Fuentes de radiación (p. 4):** interpolación de estaciones de suelo (principalmente GEBA) + satélite de 5 geoestacionarios (MSG 2008-2020; Himawari 2019-2020; GOES-E e Indoex 2018-19). Solo satélite si no hay estación a < 200 km (Europa < 50 km); mezcla si la estación está a > 30 km (Europa > 10 km).
- **Radio de aplicabilidad directa de una medida de suelo (p. 2):** 50 km; interpolación con hasta 6 estaciones, radio máx. 2000 km.
- **Error de interpolación anual (p. 4):** radiación global rmse 12 W/m² (6,8 %), mbe 0; temperatura rmse 1,3 °C, mbe 0,0 °C. Para Europa (Tab. 7.2.4, p. 4): Gh 5,9 %, Ta 1,0 °C; Europa occidental: Gh 5,5 %, Ta 1,0 °C.
- **Referencia de temperatura (pp. 42):** 4.951 estaciones Globalsod, 1996-2005 (Europa sin Rusia: 1.212).
- **Turbidez de Linke (p. 12):** climatología 2000-2015 (MODIS, MISR + suelo; Gueymard 2012); factor 0,8662 en $B_n$; AR(1) diario con $\phi_1=0{,}7$ y límites 0,75-1,2 de la media mensual (p. 12).
- **MTM diarias (p. 16):** 121 estaciones, matrices 9 × 10 × 10; criterio de ajuste de la media mensual de la serie diaria: 1 % (p. 15).
- **TAG horario (pp. 20-21):** $\phi_1=0{,}148+2{,}356K_t-5{,}195K_t^2+3{,}758K_t^3$; $\sigma(K_t)=0{,}32\exp[-50(K_t-0{,}4)^2]+0{,}002$; factor $k=2{,}0$; $KT_h\le0{,}8$ con elevación < 10°.
- **Limitación del generador horario (pp. 22-23):** la autocorrelación se infraestima ~14 % y la desviación típica ~23 % (17 sitios, texto), distribuciones horarias de Gh no iguales estadísticamente (KSI over 3,6-37,9 %, Tab. 7.6.11, p. 22).
- **Directa a partir de Gh generada (p. 26-27):** mbe −0,9 %, rmse 7,0 % anual (Perez, 18 sitios).
- **Plano inclinado a partir de Gh generada (p. 31):** Perez rmse anual 7,0 W/m² (4,6 %), mbe 1,3 W/m²; rmse mensual 9,8 W/m²; peor con inclinación > 50° (5,2 vs 4,6 W/m²).
- **Todo el modelo, global horizontal anual (p. 33):** mbe 0 W/m², rmse 6 W/m² (4 %).
- **Incertidumbre (p. 74):** global 3-9 %, DNI 6-17 %; Madrid estación: 3 % / 6 %; mediana continental 7 % / 13 %.
- **Incertidumbre de interpolación de suelo (p. 73, Fig. 8.3.1):** 1 % a 2 km, ≈ 6 % a 100 km, 8 % > 2000 km.
- **Resolución temporal:** horaria (por defecto), con valores etiquetados por hora final (p. 1); modelos minutales desde v6 (pp. 34-39).
- **Resumen de errores de interpolación (p. 76):** Gh 7 %, Ta 1,2 °C, Td 1,1 °C, FF 1,1 m/s.

## Relevancia para el TFM

- **Capítulos del índice a los que aporta** (ver `Memoria/indice_propuesto.md`): 3.3 «Recurso solar: elección y contraste de bases de datos meteorológicas» (descripción de cómo Meteonorm 8.2 obtiene sus datos, errores de interpolación, periodos, generación sintética e incertidumbre) y 6.4 «Simulación en PVsyst» (comprensión del año meteorológico de entrada: Meteonorm es una de las fuentes que PVsyst puede usar; este manual no describe PVsyst).
- **Qué aporta exactamente:** (i) método de interpolación espacial y fusión suelo/satélite con sus errores anuales por región; (ii) forma de generar el año horario (Markov diario + TAG horario) y sus limitaciones documentadas (autocorrelación y varianza infraestimadas, distribuciones horarias no estadísticamente idénticas), relevante porque la carga del CPD es plana 24/7 y la batería depende de la dinámica horaria; (iii) modelo de incertidumbre que permite justificar el P90 frente al valor de Meteonorm (global 3-9 %, Madrid estación 3 %); (iv) modelo de plano inclinado por defecto (Perez) y su error, útil para contrastar con PVsyst (V1/V2/V3 con distintas inclinaciones); (v) temperatura horaria sintética derivada de la radiación, con 1,2-1,3 °C de rmse en medias anuales.
- **Limitaciones de la fuente para el TFM:** no lista las estaciones de suelo usadas ni el periodo de referencia de la radiación (remite a la parte I, fuera de este PDF); no hay desglose para España en la Tab. 7.2.4; no se caracteriza el sitio concreto de Tres Cantos/Colmenar Viejo (la fila más próxima de la Tab. 7.2.4 es «Europe/Western Europe»); no hay validación del generador horario en el sur de Europa en el texto.
- **Confianza en los datos:** cifras transcritas de las páginas leídas (60 de las 84 páginas del PDF, ver abajo); ecuaciones transcritas literalmente, con las inconsistencias de la fuente señaladas en el texto. No se ha completado ningún dato con conocimiento externo salvo la nota entre paréntesis de la referencia IEEE (ciudad de edición, inferida y marcada como pendiente de verificar).

## Notas de procesamiento

- **Nivel:** Estándar, fijado por Mario en el encargo.
- **Leído (páginas impresas):** portada e índice; **§7.1-7.8 completos (pp. 1-39)**; **§8.1 completo (pp. 40-47)**; **§8.2.1 (pp. 48-49)** y **§8.2.9-8.2.14 en su tramo final (pp. 70-71)**; **§8.3 y §8.4 completos (pp. 72-76)**; inicio de la bibliografía (p. 77).
- **Omitido deliberadamente (Estándar):** §8.2 pp. 50-69 (validación humedad, bulbo húmedo y razón de mezcla, nubosidad, onda larga, iluminancia, viento, presión, grados-día de calefacción, precipitación y lluvia dirigida): parámetros suplementarios que el propio manual califica de menor calidad y no validados con el mismo rigor; el resumen de la sección 8.2 se limita a lo visible en las pp. 48-49 y 70-71. Esos apartados **no** figuran en este resumen más allá de la lista de parámetros y las ecuaciones citadas. El resto de la bibliografía del manual (pp. 77-81 impresas, 4 últimas páginas del PDF sin leer) tampoco se ha transcrito.
- **Omitido dentro de secciones leídas:** valores numéricos de las 9 matrices de Markov (Tab. 7.6.1-7.6.9) excepto la fila usada en el ejemplo; filas de ladera/valle de la Tab. 7.2.2; la Tab. 7.7.3 completa (solo se listan sitios e inclinaciones); detalle de Tab. 7.7.2/7.8.4/7.8.5 por sitio (se dan medias o selección); gráficas de distribución y de series temporales (descritas sin cifras salvo las indicadas); coeficientes $F_1$, $F_2$ de Perez (el manual remite a Perez et al.).
- **Imágenes/mapas no extraíbles como texto:** Fig. 7.2.1 (mapa de diferencias MN8 vs MN7.3.2), Fig. 7.5.1 (mapa de turbidez de Linke) y las figuras de distribución/series; solo descritas.
- **Inconsistencias internas de la fuente señaladas:** título del §7.2.4 («yearly means» en el cuerpo, «monthly means» en el índice); periodo de temperatura («10 years 1996-2005» vs «8 year period», p. 42); Ta rmse 1,3 °C (p. 4) vs 1,2 °C (p. 76); infraestimación de ac(1) y sd (14 %/23 % en texto vs 23,3 %/16,2 % calculado a partir de la Tab. 7.6.12); numeración duplicada de Tab. 8.3.1; referencia a «Table B5» en el ejemplo de la MTM (p. 15) cuando la tabla es la 7.6.4; ecuaciones con $\sin\gamma_s$ (7.4.1) y $\alpha$ (7.3.5) tal como se imprimen.
- **Verificación pendiente para citar:** ciudad de edición del manual en la referencia IEEE.
