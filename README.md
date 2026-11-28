# Meteorite Landings - Where would a meteorite hit a house?

Authors: Serafina Schneider, Viktoria Konschuh, Simon Mauritz
Course: LTAT.02.002 Introduction to Data Science, University of Tartu, Autumn 2026 (group F7)

## Motivation and goal
If you build a house, how likely is it that a meteorite lands on it, and how big would it be?
Using the NASA "Meteorite Landings" data (Meteoritical Society, ~45,700 entries) we ask:
Which regions had the most frequent and the heaviest witnessed meteorite falls, and does that
pattern hold up for later years? We describe the hazard by FREQUENCY (falls per km^2 and year),
MASS (kg) and FORCE (kinetic energy proxy, E = 1/2 m v^2 with an assumed speed of 150 m/s).

## Data
Meteorite_Landings.csv  - NASA Open Data Portal, "Meteorite Landings"
(columns: name, id, nametype, recclass, mass (g), fall, year, reclat, reclong, GeoLocation).

## Files
- Meteorite_Landings.csv - raw data
- main.py 
- README.md - this file

## How to repeat the analysis
