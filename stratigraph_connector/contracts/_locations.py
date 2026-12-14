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
)
