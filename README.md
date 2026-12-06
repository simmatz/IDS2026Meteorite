# Meteorite Landings - Where would a meteorite hit a house?

Authors: Serafina Schneider, Viktoria Konschuh, Simon Mauritz
Course: LTAT.02.002 Introduction to Data Science, University of Tartu, Autumn 2026 (group F7)

## Motivation and goal
If you build a house, how likely is it that a meteorite lands on it, and how big would it be?
Using the NASA "Meteorite Landings" data (Meteoritical Society, ~45,700 entries) we ask:
Which regions had the most frequent and the heaviest witnessed meteorite falls, and does that
pattern hold up for later years? We describe the danger by FREQUENCY (falls per km^2 and year),
MASS (kg) and FORCE (kinetic energy proxy, E = 1/2 m v^2).

## Data
Meteorite_Landings.csv  - NASA Open Data Portal, "Meteorite Landings"
(columns: name, id, nametype, recclass, mass (g), fall, year, reclat, reclong, GeoLocation).

## Files
- data (folder) - contains the raw Meteorite_Landings.csv data and also a cleaned version
- plots (folder) - contains various plots we made with the data
- scripts (folder) - .py files with the needed imports and the code for cleaning the data. 
- AwarenessScoreCalculator.ipynb - jupyter notebook containing the code for the Awareness Score Calculator
- F7.pdf - the pdf file of our Poster
- README.md - this file
- model_plots.ipynb - jupyter notebook containing the python code for the models and plots

## How to repeat the analysis
You need to download all files (the processed data file is optional, as are the plot files). First execute the file for the installs and the data cleaning (watch out that the raw data file "Meteorite_Landings.csv" is in the same folder). After that you execute the "model_plot.ipynb" (e.g with Anaconda) and if you want to also the "AwarenessScoreCalculator.ipynb". By doing that the plots and scores should be calculated in the notebooks.

