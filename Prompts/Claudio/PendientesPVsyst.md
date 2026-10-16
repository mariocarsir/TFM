# PendientesPVsyst

- **Fecha de la petición:** 16/10/2026 (hora no registrada)
- **Contexto (cuándo):** después de que Claude hiciera el recap «qué tenemos hecho y qué nos queda pendiente para seguir con la simulación de PVsyst», reconstruido desde los commits de `master`, `capitulo06.tex`, `seleccion-modulos-por-variante.md` y `guia-diseno-pvsyst.md`. Estado en ese momento: `master` en `b902060`; capítulo 6.1.1 (módulos) fusionado; ramas `worktree-comparacion-inversores` y `worktree-comparacion-bbdd-radiacion` sin fusionar; `Datos/PVsyst/` solo con entradas (cargas horarias), sin ninguna simulación hecha.
- **Objetivo (por qué):** poder arrancar en otra sesión, sin repetir el recap, las tareas que faltan para empezar a simular en PVsyst, con su orden y sus dependencias.

---

## Prompt

```markdown
# Preparar la simulación en PVsyst: tareas pendientes (16/10/2026)

Contexto: TFM de Mario Carrión (autoconsumo FV con almacenamiento en un CPD de Tres Cantos). El
capítulo 6.1.1 ya fija un módulo por variante, pero la guía de PVsyst y los strings siguen con la
configuración anterior y aún no hay ninguna simulación hecha. Tu trabajo es dejar todo listo para
empezar a simular. No simules nada en esta sesión: PVsyst lo maneja Mario, guiado por `piloto-pvsyst`.

## 0. Antes de empezar
- Entra en un worktree con nombre descriptivo (`EnterWorktree` con `name`, nunca en blanco) y
  comprueba el merge-base con `master` local: el worktree parte de `origin/master` y pueden faltarle
  commits locales.
- Lee `CLAUDE.md`, el índice de memoria y, sobre todo: `feedback_fichas_tecnicas_fuente_unica`,
  `feedback_formato_tablas_y_notas_editor`, `feedback_no_citar_documentacion_interna`,
  `feedback_vc0_eliminada_calibracion`, `project_recalculo_superficies_3d`,
  `project_estructura_soporte_pendiente`.
- Lee entero `conocimiento fotovoltaico/Referencia/guia-diseno-pvsyst.md` y
  `Memoria/Capitulos/capitulo06.tex` (apartado 6.1.1). El documento
  `Memoria/analisis/seleccion-modulos-por-variante.md` está SUPERADO: solo vale para fichas, strings por
  tensión de inversor y el pendiente 18 (estructura soporte). Ninguna elección ni potencia suya es
  vigente.
- Estado de partida: elecciones vigentes del cap. 6.1.1 = V1a Solarwatt Vision 36M glass (190 Wp,
  ~79,8 kWp provisional; reserva Onyx GL.03), V1b AIKO Neostar 2P+ 475 vidrio-vidrio, V2 Jinko Tiger Neo
  525, V3 Trina Vertex N 620. Inversores propuestos (sin validar): Huawei SUN2000-100KTL-M2 para V1a,
  V1b y V2; Sungrow SG350HX para V3 (reserva Huawei 330KTL-H1).

## 1. Orden de trabajo
Las tareas 1 a 3 son secuenciales; el resto puede avanzar en paralelo cuando no dependa de una
decisión de Mario. Cuando algo dependa de Mario, deja el trabajo preparado, no lo inventes.

### Tarea 1. Fusionar las ramas de inversores y radiación
- Ramas `worktree-comparacion-inversores` (`c39f498`) y `worktree-comparacion-bbdd-radiacion`
  (`12162bf`), ambas del 26/09/2026 y sin fusionar en `master`.
- Tú no fusionas en `master` (la copia compartida está bloqueada). Prepara y entrégale a Mario un
  mensaje de integración para pegar en una sesión abierta en `master`: `git status` limpio, merge de la
  rama, borrar rama y worktree, sin push. Antes, comprueba si hay conflictos esperables en los ficheros
  que tocan y avísale.
- La comparativa de inversores se hizo con el AIKO 475 W como hipótesis. Anota en qué cambia si el
  módulo de V1b ya es el AIKO Neostar 2P+ 475 vidrio-vidrio (mismas cifras de ficha: verifícalo).

### Tarea 2. Validación de inversores (decisión de Mario)
- Presenta a Mario la propuesta en una tabla corta: inversor por variante, motivo y reserva.
- Pídele su visto bueno o su cambio, antes de recalcular strings.

### Tarea 3. Datos de entrada que faltan (con `investigador-cientifico`)
- Tmín y Tmáx diurnas de AEMET para Tres Cantos (V1 y V2) y para Colmenar Viejo (V3). Hoy se usa −10 °C
  provisional. Fuente trazable; si no se puede verificar, dilo.
- Corriente máxima por MPPT del Huawei SUN2000-100KTL-M2 (los 30 A no están verificados) y número de
  entradas DC (de ello depende que V1b sean 338,40 o 355,32 kWp en la guía antigua). Solo de la ficha
  de `Datos/Fichas Técnicas`. Si la ficha no está, avisa a Mario en negrita y rojo.
- Clase de fuego del Trina NEG9RC.27 solo si se mantiene como reserva de V2.

### Tarea 4. Recalcular strings y potencias por variante (con `ingeniero-dominio`)
- Con los módulos vigentes, el inversor validado y las temperaturas de la tarea 3: módulos por string,
  strings por MPPT, ratio DC/AC, número de inversores y kWp finales de V1a, V1b, V2 y V3.
- Script reproducible en `Memoria/analisis/scripts/` (ya existe `modulos_por_variante.py` como base).
  Cada cifra con su ficha de origen. Lo que no salga de ficha, «N/D».
- V1b: rehacer la disposición de sheds con el módulo nuevo y el paso real del sistema lastrado
  (depende de la tarea 6). Dímelo si queda como supuesto.
- V1a: comprueba en el cap. 6.1.1 cómo queda la transparencia del Solarwatt frente al requisito del
  20 % (el Onyx quedaba un punto por debajo) y no cierres V1a si sigue siendo una decisión abierta.
- V2: strings 126 o 127 queda diferido por Mario para el momento de montarlo en PVsyst.

### Tarea 5. Reescribir la guía de PVsyst
- `conocimiento fotovoltaico/Referencia/guia-diseno-pvsyst.md`: actualizar el apartado 7 (7.1 V1b y 7.2
  V1a), el 12 (V2 y V3), el 13 (puntos abiertos) y el 14 (orden de trabajo) con los módulos, inversores,
  strings y kWp de la tarea 4. Quitar todo lo del Onyx, los 720 módulos REC y los 57,89 kWp como
  configuración vigente.
- Mantener el flujo sin VC0 y los checkpoints 1 a 4 (rango de productividad 1.400–1.700 kWh/kWp).
- Anotar en la cabecera una «Revisión 4» con fecha y qué cambia.

### Tarea 6. Estructura soporte (pendiente 18)
- Elegir la estructura de las cuatro variantes con producto, fabricante y ficha real: V1a perfilería
  existente del lucernario; V1b sistema lastrado no perforante compatible con la membrana líquida;
  V2 marquesina concreta (vía A estanca con perfiles canalón o vía B estándar); V3 fija o seguidor a
  un eje.
- Es decisión de Mario con tu apoyo. Prepara una comparativa corta por variante (misma plantilla que
  las del 6.1.1) y deja las preguntas abiertas. Decidir también si va dentro del 6.1 o como sección
  propia del capítulo 6.
- Bloquea la disposición de sheds de V1b y la parte de carga de viento (CTE, succión).

### Tarea 7. Componentes en PVsyst (con `piloto-pvsyst`)
- Comprobar que existen en la base de datos de PVsyst 8.1.5 los .PAN de los cuatro módulos y los .OND
  de los dos inversores. Si faltan, preparar para Mario los datos a teclear desde la ficha y dónde.
- Solarwatt Vision 36M glass: el PAN de un módulo BIPV puede requerir parámetros que la ficha no da.
  Lista qué falta antes de que Mario se atasque.

### Tarea 8. Secuencia de PVsyst para Mario
- Cuando 1 a 7 estén, entrega a Mario el paso a paso (con `piloto-pvsyst`): proyecto
  `TFM_CPD_TresCantos` → PVGIS 5.3 TMY → carga horaria → VC1 con V1b (cubierta) → V1a → V2 → V3.
- Pendientes que se resuelven DENTRO de PVsyst: sombras cercanas en V1 (reposicionar el hotel) y en V2
  (modelar desde cero), ganancia bifacial del Trina sobre el pavimento real (umbral de decisión ~8 %).

## 2. Decisiones que son de Mario (no las tomes tú)
1. Validación de los dos inversores.
2. Transparencia del Solarwatt (V1a) frente al requisito del 20 %.
3. Validación de la elección de V2 (Jinko frente a la reserva).
4. Marquesina de V2: vía A o vía B.
5. Estructura soporte de las cuatro variantes y su ubicación en la memoria.

## 3. Fuera de alcance (no los toques; condicionan V3, no la simulación)
Capacidad de acceso i-DE al nudo GIS de Tres Cantos, si la subparcela de V3 es N o P, volcado del peaje
6.1TDA al documento, y el seguimiento del proyecto de RD de centros de datos.

## 4. Reglas que aplican a todo
- Cifras solo de fichas de `Datos/Fichas Técnicas`, de informes de PVsyst o de las hojas de cálculo.
  Nunca de la memoria del modelo. Avisos para Mario siempre en **negrita y rojo**.
- Tablas: dato no encontrado «N/D», dato que no aplica «N/A».
- No citar guías de asignatura ni TFM ajenos como origen del método.
- La normativa no se cita en `biblio.bib`: va al apartado 2.5.
- Todo `.tex` tocado se compila y se entrega su PDF en el mismo turno.
- Español con tildes y eñes. Commit proactivo con título según la convención del `CLAUDE.md`
  (máx. 4 palabras, PascalCase, sin tildes). El push lo decide Mario.
- Al terminar, informa de qué tareas quedan cerradas, cuáles esperan a Mario y cuál es el siguiente paso.
```
