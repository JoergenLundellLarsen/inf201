import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta, timezone

# Din Frost API nøkkel
client_id = "5209f364-62ad-4342-a32b-ed19f650049d"

def hent_temp(station_id, start, end):
    endpoint = "https://frost.met.no/observations/v0.jsonld"
    parameters = {
        "sources": station_id,
        "elements": "air_temperature",
        "referencetime": f"{start}/{end}"
    }

    r = requests.get(endpoint, params=parameters, auth=(client_id, ""))
    r.raise_for_status()
    data = r.json()

    rows = []
    for item in data["data"]:
        timestamp = item["referenceTime"]
        for obs in item["observations"]:
            rows.append({
                "time": timestamp,
                "temperature": obs["value"]
            })
    df = pd.DataFrame(rows)
    df["time"] = pd.to_datetime(df["time"])
    return df.sort_values("time")

# Automatisk siste 7 dager (bruker timezone.utc)
end_date = datetime.now(timezone.utc).date()
start_date = end_date - timedelta(days=7)

start_date_str = start_date.isoformat()
end_date_str = end_date.isoformat()

print(f"Henter data fra {start_date_str} til {end_date_str}")

# Hent data for Ås (SN50540) og Blindern (SN18700)
df_aas = hent_temp("SN50540", start_date_str, end_date_str)
df_blindern = hent_temp("SN18700", start_date_str, end_date_str)

# Merge på tid (bare tidspunkt som finnes hos begge stasjoner)
df = pd.merge(df_aas, df_blindern, on="time", suffixes=("_aas", "_blindern"))

# --- Plot 1: temperatur som funksjon av tid ---
plt.figure(figsize=(10, 5))
plt.plot(df["time"], df["temperature_aas"], label="Ås (SN50540)")
plt.plot(df["time"], df["temperature_blindern"], label="Blindern (SN18700)")
plt.xlabel("Tid")
plt.ylabel("Temperatur (°C)")
plt.title("Temperatur ved Ås og Blindern siste 7 dager")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# --- Plot 2: scatter Blindern vs Ås ---
plt.figure(figsize=(6, 6))
plt.scatter(df["temperature_aas"], df["temperature_blindern"], alpha=0.7)
plt.xlabel("Temperatur Ås (°C)")
plt.ylabel("Temperatur Blindern (°C)")
plt.title("Temperatur Blindern (y) vs Ås (x)")
plt.grid(True)
plt.tight_layout()
plt.show()
