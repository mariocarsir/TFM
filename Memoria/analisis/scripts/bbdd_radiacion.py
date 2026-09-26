# -*- coding: utf-8 -*-
"""
Comparación de bases de datos de radiación solar — CPD Tres Cantos (40,598 N; -3,717).
Fase 1.3 de la metodología ERMA. Reproducible: lee SOLO ficheros de Datos/Radiacion/.

Fuentes (descargadas el 26/09/2026, ver Memoria/analisis/comparacion-bbdd-radiacion.md §8):
  - PVsyst_SIT/Tres Cantos_MN82.SIT        Meteonorm 8.2 (2001-2020), Sat=28 %, generado por PVsyst 8.0.19
  - PVsyst_SIT/Tres Cantos_Nasa_1983.SIT   NASA-SSE 1983-2005 (legacy), generado por PVsyst 8.0.19
  - PVsyst_SIT/Tres Cantos_PVGIS_API_TMY.SIT PVGIS TMY 5.3, generado por PVsyst 8.0.19
  - pvgis53_tmy_default.json               API PVGIS 5.3 /tmy (SARAH-3 + ERA5, 2005-2023)
  - pvgis53_sarah3_MRcalc_2005-2023.json   API PVGIS 5.3 /MRcalc, GHI mensual por año (SARAH-3)
  - pvgis53_era5_MRcalc_2005-2023.json     idem con PVGIS-ERA5 (contraste)
  - pvgis53_seriescalc_horiz_2005-2023.csv.gz serie horaria SARAH-3 + T2m/WS10m ERA5
  - pvgis53_pvcalc_optimo*.json            inclinación óptima PVGIS
  - nasa_power_climatology.json            NASA POWER climatología 2001-2020 (lo que importa PVsyst)
  - nasa_power_monthly_2001-2024.json      NASA POWER serie mensual 2001-2024

Uso:  python Memoria/analisis/scripts/bbdd_radiacion.py   (desde la raíz del repo)
"""
import calendar, gzip, io, json, os, re
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
D = os.path.join(RAIZ, "Datos", "Radiacion")
FIG = os.path.join(RAIZ, "Memoria", "analisis", "figuras")
os.makedirs(FIG, exist_ok=True)
MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
DIAS = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31])


def lee_sit(nombre):
    """Lee un .SIT de PVsyst (texto) y devuelve dict con listas de 12 valores mensuales."""
    txt = open(os.path.join(D, "PVsyst_SIT", nombre), encoding="utf-8-sig").read()
    out = {"Source": re.search(r"Source=(.*)", txt).group(1).strip()}
    for k in ["GlobalH", "DiffuseH", "TAmb", "WindVel"]:
        m = re.search(k + r"=([^\n]*)", txt)
        if m:
            v = [float(x) for x in m.group(1).strip().rstrip(",").split(",")]
            out[k] = np.array(v[:12])
    m = re.search(r"YrToYrVar=([\d.]+)", txt)
    out["YrToYrVar"] = float(m.group(1)) if m else None
    return out


def js(nombre):
    return json.load(open(os.path.join(D, nombre), encoding="utf-8"))


def fmt(x, n=1):
    return f"{x:,.{n}f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ---------------------------------------------------------------- 1. Meteonorm y NASA-SSE (PVsyst)
mn = lee_sit("Tres Cantos_MN82.SIT")
sse = lee_sit("Tres Cantos_Nasa_1983.SIT")
pvsit = lee_sit("Tres Cantos_PVGIS_API_TMY.SIT")

# ---------------------------------------------------------------- 2. PVGIS 5.3 TMY (API)
tmy = pd.DataFrame(js("pvgis53_tmy_default.json")["outputs"]["tmy_hourly"])
tmy["mes"] = tmy["time(UTC)"].str[4:6].astype(int)
tmy_G = tmy.groupby("mes")["G(h)"].sum().values / 1000
tmy_D = tmy.groupby("mes")["Gd(h)"].sum().values / 1000
tmy_T = tmy.groupby("mes")["T2m"].mean().values
meses_tmy = js("pvgis53_tmy_default.json")["outputs"]["months_selected"]

# ---------------------------------------------------------------- 3. PVGIS 5.3 series mensuales por año
def mrcalc(nombre):
    df = pd.DataFrame(js(nombre)["outputs"]["monthly"])
    df["D"] = df["H(h)_m"] * df["Kd"]
    return df

sar = mrcalc("pvgis53_sarah3_MRcalc_2005-2023.json")
era = mrcalc("pvgis53_era5_MRcalc_2005-2023.json")
sar_m = sar.groupby("month")["H(h)_m"].mean().values
sar_d = sar.groupby("month")["D"].mean().values
sar_t = sar.groupby("month")["T2m"].mean().values
era_m = era.groupby("month")["H(h)_m"].mean().values
sar_y = sar.groupby("year")["H(h)_m"].sum()
era_y = era.groupby("year")["H(h)_m"].sum()

# ---------------------------------------------------------------- 4. NASA POWER
cl = js("nasa_power_climatology.json")["properties"]["parameter"]
K = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
np_G = np.array([cl["ALLSKY_SFC_SW_DWN"][k] for k in K]) * DIAS   # kWh/m2/día -> kWh/m2/mes
np_D = np.array([cl["ALLSKY_SFC_SW_DIFF"][k] for k in K]) * DIAS
np_T = np.array([cl["T2M"][k] for k in K])
mo = js("nasa_power_monthly_2001-2024.json")["properties"]["parameter"]
filas = []
for clave, v in mo["ALLSKY_SFC_SW_DWN"].items():
    y, m = int(clave[:4]), int(clave[4:])
    if m == 13 or v < 0:
        continue
    filas.append((y, m, v * calendar.monthrange(y, m)[1]))
npw = pd.DataFrame(filas, columns=["year", "month", "H"])
npw_y = npw.groupby("year")["H"].sum()
npw_m = npw.groupby("month")["H"].mean().values

# ---------------------------------------------------------------- 5. Tabla mensual y desviaciones
tab = pd.DataFrame({
    "Meteonorm 8.2": mn["GlobalH"],
    "PVGIS 5.3 TMY": tmy_G,
    "NASA POWER 2001-2020": np_G,
}, index=MESES)
tab["Media 3 BBDD"] = tab.mean(axis=1)
contraste = pd.DataFrame({
    "PVGIS SARAH-3 media 2005-2023": sar_m,
    "PVGIS-ERA5 media 2005-2023": era_m,
    "NASA POWER media 2001-2024": npw_m,
    "NASA-SSE 1983-2005 (PVsyst)": sse["GlobalH"],
}, index=MESES)

print("=" * 90)
print("GHI MENSUAL (kWh/m2) — tres candidatas")
print("=" * 90)
print(tab.round(1).to_string())
tot = tab.sum()
print("\nTotales anuales (kWh/m2·año):")
for c in tab.columns:
    print(f"  {c:28s} {fmt(tot[c])}   desv. frente a la media: {(tot[c]/tot['Media 3 BBDD']-1)*100:+.1f} %")
print("\nDesviación mensual frente a la media (%):")
print(((tab.iloc[:, :3].div(tab['Media 3 BBDD'], axis=0) - 1) * 100).round(1).to_string())

print("\nContraste (kWh/m2):")
print(contraste.round(1).to_string())
for c in contraste.columns:
    print(f"  {c:32s} {fmt(contraste[c].sum())}")

print("\nComprobación de trazabilidad PVsyst <-> API:")
print(f"  SIT PVGIS TMY GlobalH = {fmt(pvsit['GlobalH'].sum())}  |  API TMY = {fmt(tmy_G.sum())}")
print(f"  SIT PVGIS TMY DiffuseH = {fmt(pvsit['DiffuseH'].sum())} |  API TMY = {fmt(tmy_D.sum())}")
print(f"  Meses TMY: " + ", ".join(f"{MESES[d['month']-1]} {d['year']}" for d in meses_tmy))

# ---------------------------------------------------------------- 6. Difusa y temperatura
dt = pd.DataFrame({
    "DifH MN82": mn["DiffuseH"], "DifH PVGIS TMY": tmy_D, "DifH NASA POWER": np_D,
    "T MN82": mn["TAmb"], "T PVGIS TMY": tmy_T, "T NASA POWER": np_T,
}, index=MESES)
print("\nDifusa horizontal (kWh/m2) y temperatura media (°C):")
print(dt.round(2).to_string())
print(f"  Totales difusa: MN82 {fmt(mn['DiffuseH'].sum())} | PVGIS TMY {fmt(tmy_D.sum())} | NASA POWER {fmt(np_D.sum())}")
print(f"  Fracción difusa anual: MN82 {mn['DiffuseH'].sum()/mn['GlobalH'].sum():.3f} | "
      f"PVGIS {tmy_D.sum()/tmy_G.sum():.3f} | NASA {np_D.sum()/np_G.sum():.3f}")
print(f"  T media anual: MN82 {mn['TAmb'].mean():.2f} | PVGIS TMY {tmy['T2m'].mean():.2f} | NASA POWER {np_T.mean():.2f}")

# ---------------------------------------------------------------- 7. Variabilidad interanual (P50/P90)
def var(serie, nombre):
    mu, sd = serie.mean(), serie.std(ddof=1)
    cv = sd / mu
    print(f"  {nombre:30s} n={len(serie):2d}  media={fmt(mu)}  σ={fmt(sd)}  CV={cv*100:.2f} %  "
          f"mín={fmt(serie.min())} ({serie.idxmin()})  máx={fmt(serie.max())} ({serie.idxmax()})  "
          f"P90(1 año)=media·(1−1,282·CV)={fmt(mu*(1-1.282*cv))}")
    return mu, sd, cv

print("\nVariabilidad interanual de la GHI anual:")
v_sar = var(sar_y, "PVGIS SARAH-3 2005-2023")
v_era = var(era_y, "PVGIS-ERA5 2005-2023")
v_npw = var(npw_y, "NASA POWER 2001-2024")
comun = sar_y.index.intersection(npw_y.index)
r = np.corrcoef(sar_y[comun], npw_y[comun])[0, 1]
print(f"  Correlación anual SARAH-3 vs NASA POWER ({comun.min()}-{comun.max()}): r = {r:.2f}")
print(f"  Sesgo medio NASA POWER / SARAH-3 en el periodo común: {(npw_y[comun].mean()/sar_y[comun].mean()-1)*100:+.1f} %")
print(f"  YrToYrVar declarado en los SIT de PVsyst: {mn['YrToYrVar']} %")
print(f"  Posición del TMY dentro de la serie SARAH-3: TMY={fmt(tmy_G.sum())} vs media={fmt(v_sar[0])} "
      f"({(tmy_G.sum()/v_sar[0]-1)*100:+.1f} %)")

# ---------------------------------------------------------------- 8. Temperaturas extremas y viento (PVGIS horario)
raw = gzip.open(os.path.join(D, "pvgis53_seriescalc_horiz_2005-2023.csv.gz"), "rt").read().splitlines()
ini = next(i for i, l in enumerate(raw) if l.startswith("time,"))
fin = next(i for i, l in enumerate(raw[ini + 1:], ini + 1) if not re.match(r"^\d{8}:", l))
hs = pd.read_csv(io.StringIO("\n".join(raw[ini:fin])))
hs["G"] = hs["Gb(i)"] + hs["Gd(i)"] + hs["Gr(i)"]
dia = hs[hs["G"] > 0]
print("\nPVGIS 5.3 horario 2005-2023 (T2m y WS10m de ERA5, píxel 0,25°):")
print(f"  GHI anual media (serie horaria) = {fmt(hs['G'].sum()/1000/19)}")
print(f"  T mín absoluta = {hs['T2m'].min():.1f} °C ({hs.loc[hs['T2m'].idxmin(),'time']})")
print(f"  T mín con G>0 (diurna) = {dia['T2m'].min():.1f} °C ({dia.loc[dia['T2m'].idxmin(),'time']})")
print(f"  T máx absoluta = {hs['T2m'].max():.1f} °C ({hs.loc[hs['T2m'].idxmax(),'time']})")
g200 = hs[hs["G"] >= 200]
print(f"  T mín con G≥200 W/m2 = {g200['T2m'].min():.1f} °C")
print(f"  Viento 10 m: medio = {hs['WS10m'].mean():.2f} m/s; máx horario = {hs['WS10m'].max():.1f} m/s")
print(f"  TMY: T mín = {tmy['T2m'].min():.1f}; T máx = {tmy['T2m'].max():.1f}; WS medio = {tmy['WS10m'].mean():.2f}; WS máx = {tmy['WS10m'].max():.1f}")
tmin = [v for k, v in mo["T2M_MIN"].items() if not k.endswith("13") and v > -900]
tmax = [v for k, v in mo["T2M_MAX"].items() if not k.endswith("13") and v > -900]
print(f"  NASA POWER (MERRA-2) 2001-2024: T mín absoluta = {min(tmin):.1f} °C; T máx absoluta = {max(tmax):.1f} °C")

# ---------------------------------------------------------------- 9. Inclinación óptima PVGIS
for f, lab in [("pvgis53_pvcalc_optimo.json", "inclinación y azimut óptimos"),
               ("pvgis53_pvcalc_optimo_sur.json", "inclinación óptima, azimut 0°"),
               ("pvgis53_pvcalc_optimo_az-30.json", "inclinación óptima, azimut −30°")]:
    o = js(f)
    ms = o["inputs"]["mounting_system"]["fixed"]
    print(f"  PVGIS {lab:32s}: β={ms['slope']['value']}°, γ={ms['azimuth']['value']}°, "
          f"H(i)_y={fmt(o['outputs']['totals']['fixed']['H(i)_y'])} kWh/m2")

# ---------------------------------------------------------------- 10. Figuras
C = {"MN": "#2a78d6", "PV": "#eb6834", "NA": "#1baf7a", "gris": "#8a8984", "txt": "#52514e"}
plt.rcParams.update({"font.family": "serif", "font.size": 10, "axes.edgecolor": C["txt"],
                     "axes.labelcolor": "#0b0b0b", "xtick.color": C["txt"], "ytick.color": C["txt"],
                     "axes.formatter.use_locale": False})
coma = matplotlib.ticker.FuncFormatter(lambda x, p: fmt(x, 0))

fig, ax = plt.subplots(figsize=(7.2, 3.8))
x = np.arange(12)
series = [("Meteonorm 8.2 (2001-2020)", mn["GlobalH"], C["MN"], "o"),
          ("PVGIS 5.3 TMY (SARAH-3, 2005-2023)", tmy_G, C["PV"], "s"),
          ("NASA POWER (2001-2020)", np_G, C["NA"], "^")]
for lab, v, c, mk in series:
    ax.plot(x, v, color=c, lw=2, marker=mk, ms=6, label=f"{lab}: {fmt(v.sum(),0)} kWh/m²")
ax.plot(x, sse["GlobalH"], color=C["gris"], lw=1.2, ls="--",
        label=f"NASA-SSE 1983-2005 (contraste): {fmt(sse['GlobalH'].sum(),0)} kWh/m²")
ax.set_xticks(x, MESES)
ax.set_ylabel("GHI (kWh/m²·mes)")
ax.yaxis.set_major_formatter(coma)
ax.grid(axis="y", color="#e4e3df", lw=0.8)
ax.set_axisbelow(True)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
ax.legend(frameon=False, fontsize=8.5, loc="upper left")
ax.set_ylim(0, 330)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "bbdd_radiacion_ghi_mensual.png"), dpi=200)

fig, ax = plt.subplots(figsize=(7.2, 3.4))
ax.plot(sar_y.index, sar_y.values, color=C["PV"], lw=2, marker="s", ms=5, label="PVGIS 5.3 SARAH-3")
ax.plot(npw_y.index, npw_y.values, color=C["NA"], lw=2, marker="^", ms=5, label="NASA POWER")
ax.axhline(v_sar[0], color=C["PV"], lw=1, ls=":")
ax.axhline(v_npw[0], color=C["NA"], lw=1, ls=":")
ax.axhline(mn["GlobalH"].sum(), color=C["MN"], lw=1.5, ls="--", label="Meteonorm 8.2 (media 2001-2020)")
ax.axhline(tmy_G.sum(), color=C["txt"], lw=1, ls="-.", label="PVGIS TMY usado en PVsyst")
ax.set_ylabel("GHI anual (kWh/m²·año)")
ax.yaxis.set_major_formatter(coma)
ax.grid(axis="y", color="#e4e3df", lw=0.8)
ax.set_axisbelow(True)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
ax.legend(frameon=False, fontsize=8, ncol=2, loc="lower center")
ax.set_ylim(1500, 1900)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "bbdd_radiacion_ghi_interanual.png"), dpi=200)
print("\nFiguras guardadas en", FIG)
