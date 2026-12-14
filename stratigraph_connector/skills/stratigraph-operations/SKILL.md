---
name: stratigraph-operations
skill_type: skill
domain: connector
description: Operate Stratigraph through its MCP tools. Use when reading or changing Stratigraph records.
---

# Stratigraph operations

Read before you change. Ask for approval before any write; delete only after the user confirms.

## Macrostrat
- `macrostrat_unit_by_id`: read. One stratigraphic unit by Macrostrat id.
- `macrostrat_unit_search`: read. Search stratigraphic units (requires at least one filter parameter).
- `macrostrat_column_by_id`: read. One stratigraphic column by id.
- `macrostrat_column_search`: read. Search stratigraphic columns.

## Mrds
- `mrds_deposit_feature`: read. Mineral deposit features via the MRDS WFS query endpoint.
- `mrds_wms_capabilities`: read. WMS service capabilities document (request=GetCapabilities).

## Sda
- `sda_soil_map_units`: write. Soil Data Access query returning soil map units (key, symbol, name) for a point or box.
- `sda_soil_capability`: write. Soil Data Access query returning component names and capability class.

## Epqs
- `epqs_elevation_point`: read. Elevation value at a point from the National Map Elevation Point Query Service.

## Threedep
- `threedep_elevation_surface`: read. Elevation surface raster over a bounding box (3DEP image service export).

## Tnm
- `tnm_lidar_tile_index`: read. Lidar point cloud tiles that cover a bounding box (National Map product index).

## Nwi
- `nwi_wetland_features`: read. Mapped wetland polygons with their classification code for a bounding box.
