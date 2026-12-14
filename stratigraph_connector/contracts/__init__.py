"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .epqs_json import EPQS_JSON_CONTRACTS, EPQS_JSON_LINKS
from .macrostrat_api import MACROSTRAT_API_CONTRACTS, MACROSTRAT_API_LINKS
from .mrds_arcgis import MRDS_ARCGIS_CONTRACTS, MRDS_ARCGIS_LINKS
from .nwi_wetlandsmapservice import (
    NWI_WETLANDSMAPSERVICE_CONTRACTS,
    NWI_WETLANDSMAPSERVICE_LINKS,
)
from .sda_tabular import SDA_TABULAR_CONTRACTS, SDA_TABULAR_LINKS
from .threedep_arcgis import THREEDEP_ARCGIS_CONTRACTS, THREEDEP_ARCGIS_LINKS
from .tnm_api import TNM_API_CONTRACTS, TNM_API_LINKS

CONTRACTS = (
    *MACROSTRAT_API_CONTRACTS,
    *MRDS_ARCGIS_CONTRACTS,
    *SDA_TABULAR_CONTRACTS,
    *EPQS_JSON_CONTRACTS,
    *THREEDEP_ARCGIS_CONTRACTS,
    *TNM_API_CONTRACTS,
    *NWI_WETLANDSMAPSERVICE_CONTRACTS,
)
LINKS = (
    *MACROSTRAT_API_LINKS,
    *MRDS_ARCGIS_LINKS,
    *SDA_TABULAR_LINKS,
    *EPQS_JSON_LINKS,
    *THREEDEP_ARCGIS_LINKS,
    *TNM_API_LINKS,
    *NWI_WETLANDSMAPSERVICE_LINKS,
)
ROLES = (
    BusinessRole(
        "steward",
        tasks=(
            "macrostrat-api",
            "mrds-arcgis",
            "sda-tabular",
            "epqs-json",
            "threedep-arcgis",
            "tnm-api",
            "nwi-wetlandsmapservice",
        ),
    ),
)
