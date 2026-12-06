# Registro de decisiones en PVsyst

Registro de cada parámetro que se ha tocado en PVsyst (proyecto, componentes y variantes): dónde está, qué es, qué valor se puso y por qué. Las simulaciones actuales son iniciales; si algo cambia, se añade una fila nueva con la fecha y se deja la antigua tachada o marcada como superada, nunca se borra.

**Etiquetas de origen:** **[VERIFICADO]** leído en archivo, captura, ficha o ayuda de PVsyst · **[MARIO]** decidido o indicado por Mario · **[DEDUCCIÓN]** criterio o cálculo propuesto por Claude, sin comprobar.

**Estado:** *Provisional* (supuesto a revisar) · *Cerrado* (contrastado con su fuente) · *Superado* (sustituido por una fila posterior).

**Ruta:** se escribe con los nombres exactos de PVsyst 8.1.5, de ventana a campo, separados por `>`. Si un nombre no se ha visto en pantalla, va marcado con *(nombre sin comprobar)*.

---

## 1. Proyecto y sitio (`TFM_DataCenter2.PRJ`)

| Fecha | Ruta en PVsyst | Valor | Qué es | Por qué | Origen | Estado |
| --- | --- | --- | --- | --- | --- | --- |
| 26/09/2026 | Project > Site File | `Ronda Europa, 5, Tres Cantos_PVGIS_API_TMY.SIT` | Situación geográfica del proyecto | Corregir el sitio: antes apuntaba a otra localización (Carrasqueira) | [MARIO], [VERIFICADO] en captura del 05/12 | Cerrado |
| 26/09/2026 | Project > Weather data File | `Ronda Europa_ 5_ Tres Cantos_PVGIS_API_TMY.MET` (PVGIS TMY 5.3, horario) | Año meteorológico tipo con el que se simula | Datos de radiación del propio emplazamiento | [MARIO], [VERIFICADO] en captura del 05/12 | Cerrado |

## 2. Componentes: módulos (.PAN)

Los .PAN se crearon duplicando una entrada parecida de la base de PVsyst y corrigiendo los datos con la ficha técnica (decisión de Mario del 06/11/2026). El .PAN de trabajo está en `PVsyst8.1_Data/ComposPV/PVmodules`; la copia definitiva, en `Datos/Fichas Técnicas/PAN/`.

| Fecha | Variante | Ruta en PVsyst | Valor | Qué es | Por qué | Origen | Estado |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 06/11/2026 | V1b, V2, V3 | Base de módulos > duplicar entrada *(nombre sin comprobar)* | Plantillas: `AIKO-A475-MAH54Mw` (V1b), `JKM-48HL4M-BDV-470` (V2), `TSM-NEG19R-20-620` (V3) | Archivo de partida del que se copian los datos que la ficha no da | Mantener los módulos elegidos en el apartado 6.1.1; se anula el filtro del 02/11 (usar solo módulos de la base) | [MARIO] | Cerrado |
| 07/11/2026 | V1b | Editor .PAN > Basic data | AIKO Neostar 2P+ 475 vidrio-vidrio (MAH54Dw): Pmax 475, Voc 41,24 V, muISC 7,18, muVoc −90,7 mV/°C, peso 24,5 kg, bifacialidad 0 | Datos eléctricos y físicos del módulo | Copiar la ficha DSDr_EN_2405_V1.5 | [VERIFICADO] contra la ficha | Cerrado |
| 07/11/2026 | V1b | Editor .PAN > Model parameters | Rs 0,135 Ω y Gamma 1,076 (calculados); `RShunt` 1000 Ω y `Rp_0` 4000 Ω heredados | Parámetros del modelo de un diodo | La ficha no los da; el nº de células en serie no cambia respecto a la plantilla, así que se heredan sin escalar | [VERIFICADO] en el .PAN; herencia = [DEDUCCIÓN] | Cerrado |
| 07/11/2026 | V1b | Editor .PAN > superficie frontal *(nombre sin comprobar)* | `fsNormalGlass` (heredado) | Tipo de vidrio, que fija el modificador de ángulo de incidencia (IAM) | La ficha dice «coated semi tempered glass» sin precisar si es antirreflectante | [VERIFICADO] en el .PAN | Provisional |
| 07/11/2026 | V2 | Editor .PAN > Basic data | Jinko Tiger Neo 54HL4M-BDV 525: Voc 41,23 V, muISC 7,15, muVoc −103,1 mV/°C, 54×2 células, 27 kg, bifacialidad 0,800 | Datos eléctricos y físicos del módulo | Copiar la ficha JKM495-525N-54HL4M-BDV-Z2-EU | [VERIFICADO] contra la ficha | Cerrado |
| 07/11/2026 | V2 | Editor .PAN > Model parameters | `Rsh` 675 Ω (Default sin marcar), `Rs` 0,120 Ω manual; `Rsh(G=0)` 2500 Ω con Default | Resistencias del modelo de un diodo | La plantilla es de 48 células en serie y el módulo de 54: se escala `Rsh` 600 × 54/48. No se acepta el aviso «consider increasing… Voc» porque cambiaría la Voc de ficha | `Rsh` escalado = [DEDUCCIÓN]; valores guardados [VERIFICADO] | Cerrado |
| 07/11/2026 | V3 | Editor .PAN > Basic data | Trina Vertex N TSM-620NEG19RC.20: `muISC` 6,50 mA/°C (corregido desde 6,36), bifacialidad 0,800, VMaxUL 1500 | Datos eléctricos del módulo | La entrada de la base no coincidía con la ficha TSM_NA_EN_2025_A | [VERIFICADO] contra la ficha | Cerrado |

## 3. Componentes: inversores (.OND)

| Fecha | Variante | Ruta en PVsyst | Valor | Qué es | Por qué | Origen | Estado |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 25/11/2026 | V1b, V2 | Base de inversores | `SMA_Tripower_STP110_60_Core2.OND`, sin modificar | Modelo de inversor | Coincide con la ficha 01/2025 en potencia, tensiones y MPPT. No trae `Maximum current per MPPT` (N/A; ficha: 26 A) | [VERIFICADO] | Cerrado |
| 26/11/2026 | V1a | Base de inversores | `Huawei_SUN2000_60KTL_M0_400Vac.OND` | Modelo de inversor | Es la versión de 400 Vac, la de la ficha v04 | [VERIFICADO] | Cerrado |
| 26/11/2026 | V3 | Editor .OND (copia propia) | `Sungrow_SG350_HX_propio.OND`: eficiencia máx. 99,02 %, curva térmica de ficha, VMpp 500-1500 V | Modelo de inversor corregido | La entrada de la base difería de la ficha V20 | [VERIFICADO] | Cerrado |

## 4. V1b, cubierta en domo Este-Oeste

Variantes: **VC2** `V1b - sombras lineales` y **VC3** `V1b - sombras strings`. La VC3 es una copia de la VC2 que solo cambia el tratamiento de las sombras cercanas.

| Fecha | Variante | Ruta en PVsyst | Valor | Qué es | Por qué | Origen | Estado |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 28/11/2026 | VC2 | System > Select the PV module | `AIKO-A475-MAH54Dw` | Módulo del subcampo | Módulo elegido para V1b en el 6.1.1 | [MARIO] | Cerrado |
| 28/11/2026 | VC2 | System > Select the inverter | 3 × SMA Sunny Tripower STP110-60-Core2 (330 kWac) | Inversores del subcampo | Inversor propuesto en el 6.1.2; con 3 queda ratio DC:AC 1,21 | [MARIO] | Provisional |
| 28/11/2026 | VC2 | System > Design the array | 40 strings × 21 módulos (840 módulos, 399 kWp) | Cómo se agrupan los módulos | Cuadrar con los 840 módulos de la escena 3D (420 por orientación). Sustituye al 36 × 22 del borrador del 6.1.2 | [MARIO] | Provisional |
| 28/11/2026 | VC2 | System > `PNom sharing within the inverter` *(ubicación exacta sin comprobar)* | Activado | Reparte la potencia nominal del inversor entre sus entradas | Hay dos orientaciones conectadas a los mismos inversores | [MARIO] | Cerrado |
| 28/11/2026 | VC2 | System > Select the inverter > Orient distrib. | `Mix distributed on all inverter inputs` (7+6, 7+6, 6+8) | Cómo se reparten las dos orientaciones entre los inversores | Que cada inversor reciba las dos caras. Primero se propuso `One only mixed inverter` por error, y dejaba inversores de una sola cara | [MARIO]; error = [DEDUCCIÓN] corregida | Cerrado |
| 28/11/2026 | VC2 | System > Overload loss *(se lee, no se escribe)* | Aceptado el recorte (0,2 % simulado) | Energía que el inversor no puede convertir por sobrepotencia | Se acepta de momento; un 4.º SMA se valorará con su sobrecoste frente a la cobertura ganada | [MARIO] | Provisional |
| 28/11/2026 | VC2 | Self-consumption | `carga_horaria_CPD_general_8760.csv` (3.831,96 MWh), primera línea de datos 3, `ELoadIN` columna 2, formato DD/MM/YY HH:MM, unidad kW, sin reescalar | Perfil horario de consumo del CPD | Antes había 1.260 MWh (solo refrigeración, del trabajo del módulo 6). El alcance del TFM es el consumo total | [VERIFICADO] contra los contadores; alcance = [MARIO] | Cerrado |
| 28/11/2026 | VC2 | Self-consumption | Sin inyección a red | Modalidad sin excedentes | V1b es autoconsumo en red interior sin excedentes | [MARIO] | Cerrado |
| 28/11/2026 | VC2 | Detailed losses > Thermal parameter | Uc 27 W/m²K (preajuste `Domes`), Uv 0 | Pérdidas térmicas del módulo según su ventilación | Montaje en domo; la ayuda da ese valor para una altura de unos 40-70 cm, sin comprobar con la estructura real | [VERIFICADO] en la ayuda; aplicabilidad = [DEDUCCIÓN] | Provisional |
| 28/11/2026 | VC2 | Detailed losses > Ohmic Losses > DC circuit > Loss fraction at STC | 1,50 % (Default) | Pérdida en el cableado de continua | Valor por defecto, a falta de longitudes reales | [VERIFICADO] en captura | Provisional |
| 28/11/2026 | VC2 | Detailed losses > Module quality - LID - Mismatch | Calidad −0,75 %, LID 0 %, mismatch 2 % | Tolerancia de potencia, degradación inicial y dispersión entre módulos | Calidad a partir de la tolerancia positiva de la ficha; LID 0 por ser célula tipo n | [VERIFICADO] en el informe; criterio = [DEDUCCIÓN] | Provisional |
| 28/11/2026 | VC2 | Detailed losses > Soiling Loss | 1 % anual | Pérdida por suciedad | Supuesto, sin justificar con una fuente | [DEDUCCIÓN] | Provisional |
| 28/11/2026 | VC2 | Detailed losses > IAM Losses | Fresnel, vidrio normal (del .PAN) | Pérdida por reflexión con incidencia oblicua | Lo que trae el .PAN | [VERIFICADO] | Provisional |
| 28/11/2026 | VC2 | Detailed losses > Ageing | Sin envejecimiento | Degradación anual | La simulación es del año 1; la degradación (≤ 1 % el año 1 y ≤ 0,35 %/año después, según la ficha AIKO) va al Excel económico | [VERIFICADO] en la ficha; reparto = [DEDUCCIÓN] | Cerrado |
| 28/11/2026 | VC2 | Detailed losses > Unavailability | 0,5 % (3 periodos, noviembre-diciembre) | Tiempo de parada por averías o mantenimiento | Supuesto, sin justificar con una fuente | [DEDUCCIÓN] | Provisional |
| 28/11/2026 | VC2 | Detailed losses > Spectral correction | Sin corrección | Efecto del espectro solar en la célula | Corrección no aplicada | [VERIFICADO] en captura | Provisional |
| 28/11/2026 | VC2 | Near Shadings > Use in simulation | `Linear shadings`, `Slow (simul.)` | Sombras cercanas solo como pérdida de luz | Primera simulación: valor mínimo de la pérdida por sombras | [VERIFICADO] | Cerrado |
| 01/12/2026 | VC2 | System > subcampo (nombre) | `V1b` (antes `Generador FV`) | Nombre del subcampo en el informe | Que el informe identifique la variante | [MARIO] | Cerrado |
| 01/12/2026 | VC3 | Variant > Save > Description | `V1b - sombras strings` (copia de la VC2) | Variante nueva | Conservar la lineal intacta para comparar | [MARIO] | Cerrado |
| 05/12/2026 | VC3 | Near Shadings > Construction / Perspective > campo > Partition | `Define partition` marcado; `Nb. rectangles in height (Y)` 4, `in width (X)` 1 (rectángulos de 0,57 m); `Apply the partition to:` `All tables of same size` en el campo de tablas de 7×2 y en el de 21×2; resultado: todas las tablas de la escena | Divide cada mesa en zonas que se pierden enteras cuando la sombra las toca | Supone un string por fila de módulos: módulo en horizontal con 2 filas por mesa, 2 particiones por fila según la ayuda de PVsyst (caso 1L) | Ayuda = [VERIFICADO]; un string por fila = [DEDUCCIÓN] aceptada por [MARIO] | Provisional |
| 05/12/2026 | VC3 | Near Shadings > Use in simulation / Calculation mode / Fraction for electrical effect | `According to module strings`, `Slow (simul.)`, 100 % | Sombras con efecto eléctrico | Añadir la pérdida eléctrica que la lineal no calcula. Con 100 % es el límite superior que da la ayuda para sombras regulares entre filas | [VERIFICADO] en la ayuda y en la VC3 guardada | Cerrado |
| 06/12/2026 | VC3 | Detailed losses > Ohmic Losses > AC circuit: inverter to injection point (per inverter) | `Uses AC circuit ohmic loss` marcado, `per inverter`; longitud 40 m; sección 70 mm² cobre; `Uses one or several MV transformers` sin marcar. Resultado: 0,87 % a STC (3,5 V, calculado a 186,3 A, por encima de los 158,8 A máx. del inversor, por lo que es conservador) | Pérdida en el cable de alterna desde cada inversor hasta el cuadro de BT | Estaba sin definir. Longitud: supuesto máximo por intuición, se desconoce la ubicación del cuadro de BT. Sección: valor por defecto de PVsyst, no es un diseño | Longitud = [MARIO]; sección por defecto y resultado = [VERIFICADO] | Provisional (sección y longitud por confirmar) |
| 06/12/2026 | V1b | Ubicación de los inversores (decisión de implantación, sin campo en PVsyst) | Cuarto de la escalera de subida a cubierta; SMA STP110-60 IP66, rango de temperatura −30 a +60 °C | Dónde se instalan los 3 inversores | Ubicación propuesta por Mario; no se ha comprobado la evacuación, la ventilación (unos 5 kW de disipación) ni el espacio. Rango térmico de la ficha | Ubicación = [MARIO]; rango = [VERIFICADO] en la ficha | Provisional |

### Resultados de V1b registrados

| Fecha | Variante | Producción | kWh/kWp | PR | Cobertura (SF) | Informe |
| --- | --- | --- | --- | --- | --- | --- |
| 01/12/2026 | VC2, sombras lineales | 613.655 kWh | 1.538 | 86,54 % | 16,01 % | `Informes/V1b_sombras_lineales.pdf` |
| 05/12/2026 | VC3, sombras por strings | 610.130 kWh *(Superado como cifra de referencia por la fila del 06/12)* | 1.529 | 86,04 % | 15,92 % | `Informes/V1b_sombras_strings.pdf` |
| 06/12/2026 16:19 | VC3, sombras por strings con pérdida AC | 607.222 kWh (−2.908 kWh, −0,48 % frente a strings sin AC); red 3.224.738 kWh; AC ohmic −0,5 %; indisponibilidad −0,1 % | 1.522 | 85,63 % | 15,85 % | `Informes/V1b_sombras_strings_AC.pdf` |

**[DEDUCCIÓN, pendiente de Mario]** Se propone la fila del 06/12 (strings con pérdida AC) como cifra de referencia de V1b.
