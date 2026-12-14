# CONN-STRATIGRAPH-CONNECTOR — Data model

The records below are the types this connector adds. The row that defines each type is `CONN-STRATIGRAPH-CONNECTOR-R001`; the classes and join properties are declared in the ontology block of `stratigraph_connector/ontology/stratigraph.ttl`.

## Record classes

- `MacrostratUnit` (Macrostrat Unit) rolls up onto `core:ScientificEntity`, `core:Concept`.
  - Source `macrostrat_macrostrat_unit` read by `macrostrat_unit_by_id`; the id is `id`; fields: `id` from `id`.
- `MrdsDeposit` (Mrds Deposit) rolls up onto `core:ScientificEntity`, `core:Concept`.
  - Source `mrds_mrds_deposit` read by `mrds_deposit_feature`; the id is `id`; fields: `id` from `id`.
- `SoilMapUnit` (Soil Map Unit) rolls up onto `core:Region`, `core:Concept`.
  - Source `sda_soil_map_unit` read by `sda_soil_map_units`; the id is `id`; fields: `id` from `id`.
- `ElevationPoint` (Elevation Point) rolls up onto `core:Feature`, `core:Concept`.
  - Source `epqs_elevation_point` read by `epqs_elevation_point`; the id is `id`; fields: `id` from `id`.
- `ElevationSurface` (Elevation Surface) rolls up onto `core:Feature`, `core:Concept`.
  - Source `threedep_elevation_surface` read by `threedep_elevation_surface`; the id is `id`; fields: `id` from `id`.
- `LidarTileIndex` (Lidar Tile Index) rolls up onto `core:Feature`, `core:Concept`.
  - Source `tnm_lidar_tile_index` read by `tnm_lidar_tile_index`; the id is `id`; fields: `id` from `id`.
- `WetlandFeature` (Wetland Feature) rolls up onto `core:Feature`, `core:Concept`.
  - Source `nwi_wetland_feature` read by `nwi_wetland_features`; the id is `id`; fields: `id` from `id`.

## Ontology

Join properties the ontology declares:

- `mineralAnalogue` joins `MacrostratUnit` onto the core class `ChemicalEntityTerm`.
- `depositIdentity` joins `MrdsDeposit` onto the core class `ScientificEntity`.
- `groundRegion` joins `MacrostratUnit` onto the core class `Region`.
- `depositRegion` joins `MrdsDeposit` onto the core class `Region`.
- `underlyingRegion` joins `MacrostratUnit` onto the core class `Region`.
- `fossilBearingRegion` joins `MrdsDeposit` onto the core class `Region`.
- `soilRegion` joins `SoilMapUnit` onto the core class `Region`.
- `elevationPlace` joins `ElevationPoint` onto the core class `Place`.
- `surfaceRegion` joins `ElevationSurface` onto the core class `Region`.
- `tileRegion` joins `LidarTileIndex` onto the core class `Region`.
- `wetlandRegion` joins `WetlandFeature` onto the core class `Region`.

## Identity and key fields

A record keeps the upstream fields it was read with; the connector adds no field of its own.

| Class | Identity and key fields |
|-------|-------------------------|
| `MacrostratUnit` | unit identifier, name, lithology, age bounds |
| `MrdsDeposit` | deposit identifier, name, commodity, location |
| `SoilMapUnit` | map unit key, symbol, name, component names, capability class |
| `ElevationPoint` | longitude, latitude, elevation value, raster resolution |
| `ElevationSurface` | bounding box, raster size, raster reference |
| `LidarTileIndex` | bounding box, tile title, download reference |
| `WetlandFeature` | classification code, wetland type, acres, polygon |

Soil map units resolve by map unit key. Wetland features carry the classification code that names system, class and water regime.
