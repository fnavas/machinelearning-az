"""Genera pisos_sucios.csv: anuncios de pisos INVENTADOS, ensuciados a propósito.

No son datos reales. Se incluye para que se vea de dónde salen y se puedan regenerar:
    python generar_pisos.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(2026)
n = 600

precio_m2 = {"Centro": 4200, "Norte": 3300, "Playa": 3800, "Sur": 2300, "Universidad": 2800}
distrito = rng.choice(list(precio_m2), n, p=[0.22, 0.20, 0.13, 0.27, 0.18])
m2 = np.clip(rng.gamma(9, 9.5, n) + 15, 30, 220).round()
habitaciones = np.clip((m2 / 28 + rng.normal(0, 0.6, n)).round(), 1, 6)
banos = np.clip((m2 / 60 + rng.normal(0, 0.35, n)).round(), 1, 4)
planta = rng.integers(0, 9, n)
ascensor = rng.random(n) < np.where(planta >= 4, 0.85, 0.5)
anio = rng.integers(1950, 2024, n)

# El precio de verdad: el ascensor importa más cuanto más alto está el piso
base = np.array([precio_m2[d] for d in distrito])
factor = (1 + 0.004 * (anio - 1985)
          + np.where(ascensor, 0.03, -0.035 * planta)
          + 0.03 * (banos - 1))
precio = base * m2**0.93 * 1.35 * factor * np.exp(rng.normal(0, 0.09, n))
precio = (precio / 1000).round() * 1000

df = pd.DataFrame({
    "id_anuncio": np.arange(10_001, 10_001 + n),
    "distrito": distrito,
    "m2": m2,
    "habitaciones": habitaciones.astype(int),
    "banos": banos.astype(int),
    "planta": planta,
    "ascensor": np.where(ascensor, "sí", "no"),
    "anio_construccion": anio.astype(float),
    "comision_agencia": (precio * 0.03).round(),
    "precio": precio,
})

# --- Y ahora se ensucia ---
# 1. El distrito y el ascensor, escritos de varias maneras
formas = [str, str, str, str.lower, str.upper, lambda t: f" {t}", lambda t: f"{t} "]
df["distrito"] = [formas[rng.integers(len(formas))](d) for d in df["distrito"]]
formas_asc = {"sí": ["sí", "sí", "Si", "SI", "s"], "no": ["no", "no", "No", "NO", "n"]}
df["ascensor"] = [formas_asc[a][rng.integers(5)] for a in df["ascensor"]]
# 2. El precio, como texto con puntos de miles y el símbolo del euro
df["precio"] = [f"{p:,.0f} €".replace(",", ".") for p in df["precio"]]
# 3. Huecos
df.loc[rng.choice(n, 70, replace=False), "anio_construccion"] = np.nan
df.loc[rng.choice(n, 45, replace=False), "ascensor"] = np.nan
df.loc[rng.choice(n, 20, replace=False), "banos"] = np.nan
# 4. Erratas: metros con un cero de más
erratas = rng.choice(n, 5, replace=False)
df.loc[erratas, "m2"] *= 10
# 5. Anuncios repetidos
df = pd.concat([df, df.iloc[rng.choice(n, 18, replace=False)]]).sample(frac=1, random_state=1)

df.to_csv(Path(__file__).with_name("pisos_sucios.csv"), index=False)
