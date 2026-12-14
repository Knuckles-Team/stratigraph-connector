"""MCP connector for Stratigraph."""

from scion_sdk.connector import Connector

from .api_client import (
    EpqsApi,
    MacrostratApi,
    MrdsApi,
    NwiApi,
    SdaApi,
    ThreedepApi,
    TnmApi,
)
from .auth import (
    get_epqs_client,
    get_macrostrat_client,
    get_mrds_client,
    get_nwi_client,
    get_sda_client,
    get_threedep_client,
    get_tnm_client,
)

connector = Connector(
    api=MacrostratApi,
    get_client=get_macrostrat_client,
    tool_prefix="macrostrat",
    verbose_targets=(
        {"client_cls": MrdsApi, "get_client": get_mrds_client, "prefix": "mrds"},
        {"client_cls": SdaApi, "get_client": get_sda_client, "prefix": "sda"},
        {"client_cls": EpqsApi, "get_client": get_epqs_client, "prefix": "epqs"},
        {
            "client_cls": ThreedepApi,
            "get_client": get_threedep_client,
            "prefix": "threedep",
        },
        {"client_cls": TnmApi, "get_client": get_tnm_client, "prefix": "tnm"},
        {"client_cls": NwiApi, "get_client": get_nwi_client, "prefix": "nwi"},
    ),
    instructions="Operate Stratigraph. Read before you change; confirm before you delete.",
)
