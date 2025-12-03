from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="F1 Dashboard", layout="wide")

DATA_DIR = Path("data2/a")

# === LOAD DATA ===
df = pd.read_csv(DATA_DIR / "results.csv")

# === Convert fastest lap time ===
def lap_to_ms(t):
    if pd.isna(t):
        return None

    # valori non validi
    if not isinstance(t, str):
        return None
    if ":" not in t:
        return None

    try:
        m, s = t.split(":")
        return int(m) * 60000 + float(s) * 1000
    except:
        return None
    

df["fastestLap_ms"] = df["fastestLapTime"].apply(lap_to_ms)

# === Take fastest lap per circuit per year ===
df_fast = df.groupby(["year", "circuitId"], as_index=False)["fastestLap_ms"].min()

st.title("⏱️ Evoluzione del giro più veloce per circuito (Matplotlib)")

# Optional: filtro circuito
circuiti = sorted(df_fast["circuitId"].unique())
scelta = st.selectbox("Seleziona circuito (o 'Tutti'):", ["Tutti"] + list(map(str, circuiti)))

# === Plot Matplotlib ===
fig, ax = plt.subplots(figsize=(14, 7))

if scelta == "Tutti":
    # UNA LINEA PER OGNI CIRCUITO
    for circuit, d in df_fast.groupby("circuitId"):
        ax.plot(d["year"], d["fastestLap_ms"], marker="o", label=str(circuit))
else:
    # SOLO IL CIRCUITO SELEZIONATO
    d = df_fast[df_fast["circuitId"] == int(scelta)]
    ax.plot(d["year"], d["fastestLap_ms"], marker="o", label=scelta)

ax.set_title("Evoluzione del giro più veloce")
ax.set_xlabel("Anno")
ax.set_ylabel("Tempo (ms)")
ax.legend(title="Circuito")
ax.grid(True)

st.pyplot(fig)
