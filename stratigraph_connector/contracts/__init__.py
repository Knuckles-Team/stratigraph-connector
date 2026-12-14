"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .macrostrat_api import MACROSTRAT_API_CONTRACTS, MACROSTRAT_API_LINKS
from .mrds_arcgis import MRDS_ARCGIS_CONTRACTS, MRDS_ARCGIS_LINKS

CONTRACTS = (*MACROSTRAT_API_CONTRACTS, *MRDS_ARCGIS_CONTRACTS)
LINKS = (*MACROSTRAT_API_LINKS, *MRDS_ARCGIS_LINKS)
ROLES = (
    BusinessRole(
        "steward",
        tasks=("macrostrat-api", "mrds-arcgis"),
    ),
)
