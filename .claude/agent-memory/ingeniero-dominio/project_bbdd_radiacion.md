---
name: project-bbdd-radiacion
description: Fase 1.3 (26/09/2026) — propuesta PVGIS 5.3 SARAH-3; GHI MN82 1723,9 / PVGIS TMY 1785,8 / NASA POWER 1717,1; los .SIT reales de Mario están en PVsyst8.1_Data
metadata:
  type: project
---

Propuesta del 26/09/2026 (pendiente de validar por Mario): base de radiación = **PVGIS 5.3 SARAH-3 (2005-2023)**, TMY horario de la API. Análisis en `Memoria/analisis/comparacion-bbdd-radiacion.md`, script `Memoria/analisis/scripts/bbdd_radiacion.py`, datos en `Datos/Radiacion/`.

- GHI anual: Meteonorm 8.2 (2001-2020) 1.723,9 · PVGIS TMY 1.785,8 · NASA POWER clim. 2001-2020 1.717,1 · NASA-SSE 1.608,7 · media real SARAH-3 1.763,5 (σ 43,1, CV 2,44 %).
- El TMY de PVGIS es el más optimista (+1,3 % sobre su propia media; enero +14 %). Por criterio de Arcas (cercanía a la media) ganaría Meteonorm: hay que declararlo.
- Los valores de Meteonorm NO hay que pedirlos: Mario ya creó en PVsyst 8.0.19 (30/12/2025) `Tres Cantos_MN82.SIT`, `Tres Cantos_Nasa_1983.SIT` y `Tres Cantos_PVGIS_API_TMY.SIT` en `C:\Users\Usuario\PVsyst8.1_Data\Sites\` (copias en `Datos/Radiacion/PVsyst_SIT/`). Los `.SIT` son texto legible.
- La tabla de BBDD del trabajo previo M6 tenía errores (PVGIS «TMY: 1990» = etiqueta de PVsyst, RMS negativo, NASA-SSE «13 años»).
- ERA5 da Tmín −12,4 °C (17/01/2021), por debajo del −10 °C AEMET (1978) del M6; no cambia strings (24 / 33 módulos AIKO).

**Why:** la elección condiciona todas las simulaciones y el modelo horario de batería.
**How to apply:** usar estas cifras como canónicas de clima; si Mario elige otra base o la opción multianual para P90, actualizar. Relacionado: [[project-seleccion-modulos-fv]], [[project-superficies-3d-variantes]].
