# Data model: stratigraph-connector

Each record class below is declared in `stratigraph_connector/ontology/stratigraph.ttl` under the core class named in the Parent column. The Source column names the client prefix in `stratigraph_connector/connector_sources.py` that serves it. A record keeps the upstream fields it was read with; the connector adds no field of its own.

| Class | Parent | Source | Identity and key fields |
|-------|--------|--------|-------------------------|
| `MacrostratUnit` | `core:ScientificEntity` | `macrostrat` | unit identifier, name, lithology, age bounds |
| `MrdsDeposit` | `core:ScientificEntity` | `mrds` | deposit identifier, name, commodity, location |
| `SoilMapUnit` | `core:Region` | `sda` | map unit key, symbol, name, component names, capability class |
| `ElevationPoint` | `core:Feature` | `epqs` | longitude, latitude, elevation value, raster resolution |
| `ElevationSurface` | `core:Feature` | `threedep` | bounding box, raster size, raster reference |
| `LidarTileIndex` | `core:Feature` | `tnm` | bounding box, tile title, download reference |
| `WetlandFeature` | `core:Feature` | `nwi` | classification code, wetland type, acres, polygon |

Soil map units resolve by map unit key. Wetland features carry the classification code that names system, class and water regime.
