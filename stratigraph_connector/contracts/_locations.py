"""The data locations of the surface: one per declared source."""

from scion_sdk.surface_contracts import DataLocation

LOCATIONS = (
    DataLocation(
        "macrostrat_macrostrat_unit",
        ("MacrostratUnit",),
        "STRATIGRAPH_MACROSTRAT_BASE_URL",
        "macrostrat_unit_by_id",
        federation_key="id",
    ),
    DataLocation(
        "mrds_mrds_deposit",
        ("MrdsDeposit",),
        "STRATIGRAPH_MRDS_BASE_URL",
        "mrds_deposit_feature",
        federation_key="id",
    ),
    DataLocation(
        "sda_soil_map_unit",
        ("SoilMapUnit",),
        "STRATIGRAPH_SDA_BASE_URL",
        "sda_soil_map_units",
        federation_key="id",
    ),
    DataLocation(
        "epqs_elevation_point",
        ("ElevationPoint",),
        "STRATIGRAPH_EPQS_BASE_URL",
        "epqs_elevation_point",
        federation_key="id",
    ),
    DataLocation(
        "threedep_elevation_surface",
        ("ElevationSurface",),
        "STRATIGRAPH_3DEP_BASE_URL",
        "threedep_elevation_surface",
        federation_key="id",
    ),
    DataLocation(
        "tnm_lidar_tile_index",
        ("LidarTileIndex",),
        "STRATIGRAPH_TNM_BASE_URL",
        "tnm_lidar_tile_index",
        federation_key="id",
    ),
    DataLocation(
        "nwi_wetland_feature",
        ("WetlandFeature",),
        "STRATIGRAPH_NWI_BASE_URL",
        "nwi_wetland_features",
        federation_key="id",
    ),
)
