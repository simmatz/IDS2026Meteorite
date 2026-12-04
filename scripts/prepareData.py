import pandas as pd
import numpy as np
from pathlib import Path

script_dir = Path(__file__).resolve().parent
project_root = script_dir.parent  # .../IDS2026Meteorite

input_path = project_root / "data" / "raw" / "Meteorite_Landings.csv"
raw_df = pd.read_csv(input_path)
clean_df = raw_df.copy()

# delete duplicates

before_dup = len(clean_df)
clean_df = clean_df.drop_duplicates()
if "id" in clean_df.columns:
    clean_df = clean_df.drop_duplicates(subset=["id"])

# clean datatypes (mass, coordinates, year)

clean_df["mass_g"] = pd.to_numeric(clean_df["mass (g)"], errors="coerce")
clean_df["reclat"] = pd.to_numeric(clean_df["reclat"], errors="coerce")
clean_df["reclong"] = pd.to_numeric(clean_df["reclong"], errors="coerce")

# extract dates or numbers
year_str = clean_df["year"].astype(str)
clean_df["year_num"] = pd.to_numeric(
    year_str.str.extract(r"(\d{3,4})")[0], errors="coerce"
)

# delete missing values

before_na = len(clean_df)
clean_df = clean_df.dropna(subset=["mass_g", "reclat", "reclong", "year_num"]).copy()

# unlogical values (mass <= 0, coordinates, years)
before_invalid = len(clean_df)

# mass has to be positive
clean_df = clean_df[clean_df["mass_g"] > 0]

# valid coordinates and (0, 0)
clean_df = clean_df[
    clean_df["reclat"].between(-90, 90)
    & clean_df["reclong"].between(-180, 180)
    & ~((clean_df["reclat"] == 0.0) & (clean_df["reclong"] == 0.0))
]

# valid years (860 to 2026)
clean_df = clean_df[clean_df["year_num"].between(860, 2026)].copy()
clean_df["year_num"] = clean_df["year_num"].astype(int)

# New columns (mass, material, force, grid)

clean_df["mass_kg"] = clean_df["mass_g"] / 1000.0
clean_df["log10_mass_kg"] = np.log10(clean_df["mass_kg"])

# Force-proxy: kinetic Energy E_k = 0.5 * m * v^2 (here v = 150 m/s)
ASSUMED_SPEED_MPS = 150.0
clean_df["est_kinetic_energy_j"] = 0.5 * clean_df["mass_kg"] * (ASSUMED_SPEED_MPS ** 2)
clean_df["log10_ke_j"] = np.log10(clean_df["est_kinetic_energy_j"])

def map_material_group(recclass):
    if not isinstance(recclass, str):
        return "Other"
    s = recclass.strip().lower()
    if "iron" in s and "stony" not in s and "pallasite" not in s and "mesosiderite" not in s:
        return "Iron"
    if "pallasite" in s or "mesosiderite" in s or ("stony" in s and "iron" in s):
        return "Stony-Iron"
    if s.startswith(("h", "l", "ll", "eh", "el", "ci", "cm", "cv", "co", "ck", "cr", "ch", "cb", "r", "k")):
        return "Stony-Chondrite"
    if any(k in s for k in [
        "achondrite", "howardite", "eucrite", "diogenite", "aubrite",
        "ureilite", "angrite", "lunar", "martian", "shergottite",
        "nakhlite", "chassignite", "brachinite", "acapulcoite", "lodranite", "winonaite"
    ]):
        return "Stony-Achondrite"
    return "Other"

clean_df["material_group"] = clean_df["recclass"].apply(map_material_group)
clean_df["fall"] = clean_df["fall"].fillna("Unknown").astype(str)

# 5°-coordinate-grid for analysis
GRID_DEG = 5.0
clean_df["lat_bin"] = np.floor(clean_df["reclat"] / GRID_DEG) * GRID_DEG
clean_df["lon_bin"] = np.floor(clean_df["reclong"] / GRID_DEG) * GRID_DEG

# STEP 7: Omit redundant columns
final_columns = [
    "name",
    "id",
    "recclass",
    "material_group",
    "fall",
    "year_num",
    "reclat",
    "reclong",
    "lat_bin",
    "lon_bin",
    "mass_kg",
    "log10_mass_kg",
    "est_kinetic_energy_j",
    "log10_ke_j",
]
prepared_df = clean_df[final_columns].reset_index(drop=True)

output_dir = project_root / "data" / "processed"
output_dir.mkdir(parents=True, exist_ok=True)
output_path = output_dir / "meteorite_landings_clean.csv"

prepared_df.to_csv(output_path, index=False)