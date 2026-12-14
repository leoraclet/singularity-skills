# GIS and Geospatial: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [EPSG registry](https://epsg.org/) — authoritative CRS definitions and codes.
- [PROJ](https://proj.org/) — transformations, grids (`projsync`), axis-order notes.
- [GDAL documentation](https://gdal.org/) — drivers, `ogr2ogr`, `gdalwarp`, COG driver, new `gdal` CLI.
- [PostGIS manual](https://postgis.net/documentation/) — spatial SQL, indexes, `geography`.
- [RFC 7946 GeoJSON](https://datatracker.ietf.org/doc/html/rfc7946) — WGS84 lon/lat only.
- [OGC standards](https://www.ogc.org/standards/) — GeoPackage, WMS/WMTS/WFS, OGC API.
- [IGN Géoplateforme services](https://geoservices.ign.fr/) — WMTS/WMS/WFS, geocoding, altimetry.
- [Géocodage Géoplateforme (BAN)](https://www.data.gouv.fr/dataservices/api-geoplateforme-geocodage) — successor of api-adresse.data.gouv.fr.
- [cadastre.data.gouv.fr](https://cadastre.data.gouv.fr/) — Etalab cadastre downloads.
- [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) and [OSM copyright](https://www.openstreetmap.org/copyright) — attribution and share-alike.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Desktop GIS | [QGIS](https://qgis.org/) | GPL-2.0; LTR for stability |
| Format conversion, reprojection | [GDAL/OGR](https://github.com/OSGeo/gdal) | MIT-style; the engine under most tools |
| Spatial database | [PostGIS](https://postgis.net/) | GPL-2.0 |
| Python vector | [GeoPandas](https://github.com/geopandas/geopandas), [Shapely](https://github.com/shapely/shapely) | BSD-3 |
| Python raster | [rasterio](https://github.com/rasterio/rasterio) | BSD-3 |
| CRS in Python | [pyproj](https://github.com/pyproj4/pyproj) | MIT |
| Web map, simple | [Leaflet](https://github.com/Leaflet/Leaflet) | BSD-2 |
| Web map, vector tiles | [MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js) | BSD-3 |
| Build vector tiles | [tippecanoe](https://github.com/felt/tippecanoe), [PMTiles](https://github.com/protomaps/PMTiles) | BSD-2 / BSD-3 |
| Street networks | [OSMnx](https://github.com/gboeing/osmnx) | MIT |
| Raster tile server | [TiTiler](https://github.com/developmentseed/titiler) | MIT; dynamic tiles from COGs |
| Commercial GIS | ArcGIS Pro (paid) | Industry standard in some public bodies |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Drive a running QGIS (layers, processing, render) | [qgis-mcp](https://github.com/nkarasiak/qgis-mcp) | Community, GPL-2.0; QGIS plugin + stdio server; can modify projects |
| GDAL-style raster/vector ops on local files | [gdal-mcp](https://github.com/JordanGunn/gdal-mcp) | Community, MIT; restrict with workspace allow-list |

No mature PostGIS-specific server; use a read-only database role with `psql` or a vetted Postgres MCP.

## Learning (books, courses, guides)
- [QGIS training manual](https://docs.qgis.org/latest/en/docs/training_manual/) — official course.
- [Geocomputation with Python](https://py.geocompx.org/) — free book, GeoPandas/rasterio.
- Obe and Hsu, *PostGIS in Action* (Manning) — spatial SQL patterns.
- [Spatial Thoughts courses](https://courses.spatialthoughts.com/) — free QGIS and Python GIS material.

## Quick references
- [epsg.io](https://epsg.io/) — search CRS codes and bounds.
- [OSM tile usage policy](https://operations.osmfoundation.org/policies/tiles/) and [Nominatim usage policy](https://operations.osmfoundation.org/policies/nominatim/).
- [Geofabrik downloads](https://download.geofabrik.de/) — regional OSM extracts.

## Communities / where experts answer
- [GIS Stack Exchange](https://gis.stackexchange.com/) — QGIS, GDAL, PostGIS questions.
- [OSM France forum](https://forum.openstreetmap.fr/) — French OSM community.
- [GeoRezo](https://georezo.net/) — French-speaking GIS forum.
