# Environmental Data Science Portfolio

Projects applying geospatial analysis, remote sensing and ecological modeling to environmental questions in the Great Lakes region.

## Projects
| # | Project | Skills | Status |
|---|---------|--------|--------|
| 1 | Land-cover and vegetation change — Lake Erie shoreline & Cuyahoga Valley | Google Earth Engine, Sentinel-2/Landsat, random forest classification, change detection | Planned |
| 2 | Species distribution under climate change | R, GBIF, MaxEnt/GAM/RF ensembles, spatial cross-validation, CMIP6 | Planned |
| 3 | Lake Erie harmful algal bloom forecasting pipeline | LightGBM, rolling validation, SHAP, drift monitoring, Streamlit | Planned |

## Setup
```bash
conda env create -f environment.yml
conda activate envds
python check_setup.py
```

## Repo layout
```
notebooks/   exploratory work, numbered by week (01_crs_basics.ipynb, ...)
src/         reusable functions
data/        local data (raw/ and processed/ are git-ignored)
figures/     maps and charts used in write-ups
```

## About
Kevin — data scientist (16 years in healthcare analytics, predictive modeling since 2014) moving into environmental and ecological data science.
