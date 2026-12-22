"""Genera socios_sucios.csv: socios de un gimnasio INVENTADO, ensuciados a propósito.

No son datos reales. Se incluye para que se vea de dónde salen y se puedan regenerar:
    python generar_socios.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
n = 1500
HOY = pd.Timestamp("2026-12-01")

edad = np.clip(rng.gamma(9, 4.2, n), 16, 80).round()
tarifa = rng.choice(["Básica", "Completa", "Familiar"], n, p=[0.5, 0.33, 0.17])
cuota = pd.Series(tarifa).map({"Básica": 24.9, "Completa": 39.9, "Familiar": 59.9}).to_numpy()
meses = np.clip(rng.exponential(20, n), 1, 96)
clases = rng.random(n) < np.where(tarifa == "Básica", 0.2, 0.55)
visitas = rng.poisson(rng.gamma(2.2, 2.6, n) + 2 * clases)
distancia = np.clip(rng.lognormal(0.8, 0.7, n), 0.1, 25).round(1)

# El riesgo de verdad: venir poco, llevar poco tiempo y vivir lejos
logit = (0.35 - 0.34 * np.minimum(visitas, 10) - 0.035 * np.minimum(meses, 36)
         - 0.8 * clases + 0.13 * distancia + 0.015 * (cuota - 25) - 0.01 * (edad - 38))
baja = rng.random(n) < 1 / (1 + np.exp(-logit))

df = pd.DataFrame({
    "id_socio": np.arange(1, n + 1),
    "edad": edad,
    "tarifa": tarifa,
    "cuota": cuota,
    "fecha_alta": (HOY - pd.to_timedelta((meses * 30.44).round(), unit="D")).strftime("%d/%m/%Y"),
    "visitas_mes": visitas,
    "clases_grupo": np.where(clases, "sí", "no"),
    "distancia_km": distancia,
    # Solo se rellena cuando alguien ya se ha ido
    "encuesta_salida": np.where(baja & (rng.random(n) < 0.85), rng.integers(1, 6, n), np.nan),
    "baja": np.where(baja, "sí", "no"),
})

# --- Y ahora se ensucia ---
# 1. La tarifa, escrita de varias maneras
formas = {"Básica": ["Básica", "Básica", "básica", "Basica", "BASICA "],
          "Completa": ["Completa", "Completa", "completa", "COMPLETA", " Completa"],
          "Familiar": ["Familiar", "Familiar", "familiar", "FAMILIAR", "Familiar "]}
df["tarifa"] = [formas[t][rng.integers(5)] for t in df["tarifa"]]
# 2. Números con coma decimal, como texto
df["cuota"] = [f"{c:.2f} €".replace(".", ",") for c in df["cuota"]]
# 3. Algunas distancias están en metros
en_metros = rng.choice(n, 40, replace=False)
km = df["distancia_km"].to_numpy(copy=True)
df["distancia_km"] = [f"{d:.1f}".replace(".", ",") for d in km]
df.loc[en_metros, "distancia_km"] = [f"{d * 1000:.0f} m" for d in km[en_metros]]
# 4. Un -1 que quiere decir «el torno estaba roto»
df.loc[rng.choice(n, 90, replace=False), "visitas_mes"] = -1
# 5. Edades imposibles
raras = rng.choice(n, 12, replace=False)
df.loc[raras, "edad"] = rng.choice([0, 3, 126, 199], 12)
# 6. Huecos y repetidos
df.loc[rng.choice(n, 60, replace=False), "edad"] = np.nan
df = pd.concat([df, df.iloc[rng.choice(n, 25, replace=False)]]).sample(frac=1, random_state=1)

df.to_csv(Path(__file__).with_name("socios_sucios.csv"), index=False)
