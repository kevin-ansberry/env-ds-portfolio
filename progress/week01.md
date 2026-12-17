# Week 1 progress note — Dec 1–17, 2026

**Phase 1: Geospatial foundations** · Tasks 1–4 of 149 complete

## Done
- **Environment & repo** — set up a reproducible conda environment (`environment.yml`) with geopandas, rasterio, xarray, Earth Engine and Jupyter, plus a setup check script. Created this repo.
- **Coordinate reference systems** — geographic vs projected CRSs, EPSG codes, datums (WGS 84 vs NAD83), and why area/distance must be measured in a projected CRS. Showed Web Mercator inflates area ~1.78× at Cleveland's latitude. ([01_crs_basics](../notebooks/01_crs_basics.ipynb), [01b_crs_catalog](../notebooks/01b_crs_catalog.ipynb))
- **Real data from public services** — pulled Ohio HUC8 and Cuyahoga HUC12 watersheds from the USGS Watershed Boundary Dataset map service, and Cleveland Metroparks boundaries from OpenStreetMap (Overpass API) and USGS PAD-US 4.1. ([02_watersheds_metroparks](../notebooks/02_watersheds_metroparks.ipynb))
- **Vector operations** — spatial joins, overlays, buffers, dissolve and clip; calculated the share of each Cuyahoga subwatershed that is Metroparks land. Opened the same layers in QGIS. ([03_spatial_operations](../notebooks/03_spatial_operations.ipynb))

## Key results
- My HUC8 areas (EPSG:5070) matched USGS figures within **+-0.1%**.
- Metroparks acreage: **23,361 acres** from OpenStreetMap vs **16,513 acres** from PAD-US, against ~25,350 reported by Cleveland Metroparks. PAD-US undercounts where reservations overlap Cuyahoga Valley National Park (e.g. Brecksville listed at 464 acres vs ~4,300).
- **1.6%** of the Cuyahoga basin is Cleveland Metroparks land; the most-protected subwatershed is **Willow Lake-Cuyahoga River** at **14.1%**.

## Blockers and how I solved them
| Blocker | Fix |
|---|---|
| Conda 4.8.3 (2020) couldn't solve the geospatial environment | Installed Miniforge (current conda + fast solver) alongside Anaconda |
| GitHub push rejected (403, then password refused) | Cleared a stale saved credential; switched to a personal access token |
| City of Cleveland's Metroparks layer now requires an ArcGIS sign-in | Found two public alternatives: OpenStreetMap and USGS PAD-US |
| Overpass API returned 406 | Added a User-Agent header and used a public mirror |

## What I learned
- Always check `.crs` and project before measuring — and `set_crs` labels, `to_crs` converts.
- "Official" datasets disagree. Check any dataset against an independent figure before analyzing it.
- Overlays between sources create slivers; filter them before counting.

## Next week
Raster data: bands, resolution, nodata and CRS with rasterio; clipping and resampling with rioxarray; zonal statistics of elevation and land cover by watershed. Start the UC Davis GIS Specialization.
