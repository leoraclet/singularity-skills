---
name: gis-geospatial
description: Geospatial data work — coordinate reference systems and projections (EPSG, WGS84, Web Mercator, Lambert-93), vector and raster data, QGIS, GDAL/OGR command line, PostGIS, GeoPandas, Shapely, rasterio, web maps (Leaflet, MapLibre, PMTiles), geocoding, OpenStreetMap and the ODbL licence, and French open geodata (IGN Géoplateforme, cadastre, BAN addresses, data.gouv.fr). Use when reprojecting or joining spatial data, computing distances or areas, converting Shapefile/GeoJSON/GeoPackage/GeoTIFF, building a web map, geocoding addresses, querying PostGIS, or using French parcels and addresses. Also for buffers and distances coming out wrong because coordinates are in degrees instead of meters. Mots-clés FR — SIG, système de coordonnées, projection, Lambert 93, reprojection, QGIS, cadastre, parcelle cadastrale, géocodage, Base Adresse Nationale, IGN, carte web, OpenStreetMap, données géographiques, couche vecteur, raster, zone tampon, buffer, degrés, mètres, distances fausses, coordonnées GPS
license: MIT
---

# GIS and Geospatial Data

## CRS rules (most GIS bugs live here)

- **Know the CRS of every layer before any operation.** A file without CRS metadata is a
  question for the data owner, not a guess. Check with `ogrinfo -so file layer`,
  `gdalinfo file.tif`, or `gdf.crs`.
- **Assign vs transform**: `set_crs` / `-a_srs` only labels data already in that CRS;
  `to_crs` / `-t_srs` converts coordinates. Labeling Lambert-93 metres as EPSG:4326 puts
  points off the planet.
- **Axis order**: EPSG:4326 is officially latitude, longitude; GeoJSON (RFC 7946), most web
  APIs and GIS software use longitude, latitude. In pyproj pass `always_xy=True`. Paris is
  about (2.35, 48.86) as lon/lat.
- **Measure in a projected CRS in metres**, never in degrees. France metropolitan:
  Lambert-93 (EPSG:2154; RGF93). Local precision: CC conic zones (EPSG:3942-3950).
  Overseas: UTM per territory (e.g. EPSG:5490 Antilles, 2972 Guyane, 2975 Réunion, 4471
  Mayotte; verify current). Elsewhere: local UTM zone. Areas: equal-area CRS (e.g. EPSG:6933
  global, EPSG:3035 Europe LAEA).
- **Web Mercator (EPSG:3857) is for display tiles only**: scale error grows with latitude
  (≈1.5x lengths at 48°N). Never compute areas or distances in it.
- Long distances: geodesic (`pyproj.Geod`, PostGIS `geography`), not planar.
- Vertical: altitudes in France are NGF-IGN69 (EPSG:5720), not ellipsoidal heights from GNSS.
- Datum shifts: old French data in NTF/Lambert II étendu (EPSG:27572) needs the IGN grid
  transformation; make sure PROJ grids are available (`projsync` or PROJ network), else errors
  of several metres.

## Formats

| Need | Use | Avoid |
|---|---|---|
| Vector exchange, desktop | GeoPackage (`.gpkg`) | Shapefile (10-char field names, 2 GB, no null distinction, sidecar files) |
| Web, small vector | GeoJSON (lon/lat, WGS84) | GeoJSON with projected coords |
| Large vector analytics | GeoParquet, FlatGeobuf | CSV with WKT for millions of rows |
| Raster | Cloud-Optimized GeoTIFF (COG) | Plain TIFF without tiling/overviews |
| Web map tiles | PMTiles (single file, HTTP range), MVT vector tiles | Raster tile pyramids for vector data |

## Tool choice

- **QGIS** (desktop, GPL): inspection, styling, manual edits, print layouts, Processing models.
  Use the Processing toolbox history to get the reproducible command/Python for any step.
- **GDAL/OGR CLI** for batch conversion: `ogr2ogr -f GPKG out.gpkg in.shp -t_srs EPSG:2154`,
  `gdalwarp -t_srs EPSG:2154 -r bilinear in.tif out.tif` (`-r near` for categorical rasters),
  `gdal_translate -of COG`. Recent GDAL also ships a unified `gdal` command
  (`gdal vector convert`, `gdal raster reproject`); check `gdal --version`.
- **GeoPandas/Shapely/pyogrio** for scripted vector analysis; **rasterio**/rioxarray for
  rasters; **pyproj** for CRS; OSMnx for street networks.
- **PostGIS** when data is shared, large, or updated: GiST index on geometry
  (`CREATE INDEX ... USING GIST (geom)`), `ST_DWithin` (index-aware) instead of
  `ST_Distance(...) < d`, store in a projected SRID or use `geography` for metres,
  `ST_MakeValid` on import, `ST_Subdivide` big polygons before joins. See `databases-sql`.

## Analysis traps

| Trap | Fix |
|---|---|
| Spatial join on mismatched CRS | `assert a.crs == b.crs` before `sjoin`/overlay |
| Invalid geometries (self-intersections) break overlays | `make_valid` / `ST_MakeValid`, then check `is_valid` |
| Buffer in degrees | Reproject to metres first |
| Point-in-polygon on boundaries counted twice or zero | Decide predicate (`within` vs `intersects`) explicitly |
| Raster resampled with bilinear on land-cover classes | Nearest neighbour for categorical data |
| Slow joins on big data | Spatial index (`sindex`, GiST), bbox pre-filter, GeoParquet |
| Choropleth of raw counts | Normalize by area or population (see `data-visualization`) |
| Coordinate precision 15 decimals | 6 decimals of degrees ≈ 0.1 m; round for web payloads |

## Web maps

- Simple markers/polygons: Leaflet (BSD-2). Vector tiles, large data, 3D, styling: MapLibre GL
  JS (BSD-3 fork of Mapbox GL v1; Mapbox GL JS v2+ is proprietary and needs a token).
- Large vector data: `tippecanoe` to PMTiles, serve from static hosting; no tile server needed.
- Basemaps: IGN Géoplateforme WMTS (Plan IGN, orthophotos), OSM-based providers. Do not hammer
  `tile.openstreetmap.org` in production; its tile usage policy forbids heavy use.
- Always display attribution (© OpenStreetMap contributors, © IGN, etc.).

## French open geodata

| Data | Source | Notes |
|---|---|---|
| Base maps, BD TOPO, orthophotos, altimetry (RGE ALTI, LiDAR HD) | IGN Géoplateforme (geoservices.ign.fr, cartes.gouv.fr) | Open licence (Licence Ouverte Etalab 2.0) since 2021; WMS/WMTS/WFS and downloads |
| Addresses (BAN) | Géoplateforme geocoding API `data.geopf.fr/geocodage` | The old `api-adresse.data.gouv.fr` moved to IGN; migrate code; CSV batch endpoint for bulk |
| Cadastre parcels | cadastre.data.gouv.fr (Etalab GeoJSON/Shapefile, quarterly), PCI Vecteur, API Carto cadastre | Plan, not legal boundaries (bornage by a géomètre-expert is) |
| Property sales (DVF) | data.gouv.fr / explore.data.gouv.fr | Personal-data reuse limits; no re-identification, no indexing by search engines |
| Admin boundaries | IGN ADMIN EXPRESS; geo.api.gouv.fr for communes/INSEE codes | Use INSEE code, not commune name, as the join key |
| Catalogue | data.gouv.fr, geo catalogs of regions (datasud, etc.) | Check licence and vintage (millésime) |

## Geocoding

1. Clean and split addresses (number, street, postcode, city); keep the original string.
2. France: BAN via Géoplateforme (free, CSV batch; 50 requests/s per IP, verify current). Worldwide: Nominatim (OSM) for low volume
   only (usage policy: max 1 request/s, single thread, cache results, identifying User-Agent, no regular bulk; self-host or a paid
   provider for volume), Photon, or commercial APIs.
3. Keep the score and match type; review low scores manually; never treat a city-centroid
   match as an address match.
4. Geocoded personal addresses are personal data (see `gdpr-compliance`).

## OpenStreetMap and ODbL

- Data is ODbL: attribution required; a **derivative database** you distribute or use
  publicly must be shared under ODbL (share-alike); a **produced work** (map image, tiles)
  needs attribution only. Mixing OSM with proprietary data in one database you publish
  triggers share-alike; read the OSMF community guidelines before commercial use.
- Extract with Overpass (small queries) or Geofabrik extracts + osmium/pyosmium (large).
- Information, not legal advice; for licensing of a commercial product, consult a lawyer.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every layer has a known, checked CRS; measurements were made in a metric projected or geodesic
system; geometries are valid; outputs are in an appropriate format (GPKG/GeoParquet/COG/PMTiles);
geocoding results carry scores and were spot-checked; and attribution and licence (ODbL,
Licence Ouverte) are displayed where the data is shown.
