"""Declared data sources: typed data the SDK reads with `load_declaration`."""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="macrostrat_unit_by_id",
        source_id="macrostrat_macrostrat_unit",
        record_type="MacrostratUnit",
        id_field="id",
        ontology_class="MacrostratUnit",
        fields={"id": "id"},
    ),
    source_meta(
        tool="mrds_deposit_feature",
        source_id="mrds_mrds_deposit",
        record_type="MrdsDeposit",
        id_field="id",
        ontology_class="MrdsDeposit",
        fields={"id": "id"},
    ),
    source_meta(
        tool="sda_soil_map_units",
        source_id="sda_soil_map_unit",
        record_type="SoilMapUnit",
        id_field="id",
        ontology_class="SoilMapUnit",
        fields={"id": "id"},
    ),
    source_meta(
        tool="epqs_elevation_point",
        source_id="epqs_elevation_point",
        record_type="ElevationPoint",
        id_field="id",
        ontology_class="ElevationPoint",
        fields={"id": "id"},
    ),
    source_meta(
        tool="threedep_elevation_surface",
        source_id="threedep_elevation_surface",
        record_type="ElevationSurface",
        id_field="id",
        ontology_class="ElevationSurface",
        fields={"id": "id"},
    ),
    source_meta(
        tool="tnm_lidar_tile_index",
        source_id="tnm_lidar_tile_index",
        record_type="LidarTileIndex",
        id_field="id",
        ontology_class="LidarTileIndex",
        fields={"id": "id"},
    ),
    source_meta(
        tool="nwi_wetland_features",
        source_id="nwi_wetland_feature",
        record_type="WetlandFeature",
        id_field="id",
        ontology_class="WetlandFeature",
        fields={"id": "id"},
    ),
)
