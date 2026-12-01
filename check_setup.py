"""Run inside the envds environment:  python check_setup.py"""
import importlib

PACKAGES = ["pandas", "numpy", "matplotlib", "sklearn", "lightgbm", "geopandas",
            "shapely", "pyproj", "rasterio", "rasterstats", "xarray", "rioxarray",
            "netCDF4", "folium", "mapclassify", "ee", "geemap", "jupyterlab"]

failed = []
for name in PACKAGES:
    try:
        mod = importlib.import_module(name)
        print(f"OK    {name:12s} {getattr(mod, '__version__', '')}")
    except Exception as exc:  # report every failure, keep going
        failed.append(name)
        print(f"FAIL  {name:12s} {exc}")

# Quick geospatial smoke test: build a point, reproject it, measure a buffer
if "geopandas" not in failed:
    import geopandas as gpd
    from shapely.geometry import Point
    cle = gpd.GeoDataFrame(geometry=[Point(-81.69, 41.50)], crs="EPSG:4326")  # Cleveland
    utm = cle.to_crs("EPSG:32617")  # UTM zone 17N, units in meters
    area_km2 = utm.buffer(1000).area.iloc[0] / 1e6
    print(f"\nSmoke test: 1 km buffer around Cleveland = {area_km2:.2f} km2 (expect ~3.14)")

print("\nAll good!" if not failed else f"\nProblems with: {', '.join(failed)}")
