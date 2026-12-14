"""MCP connector for Stratigraph."""

from scion_sdk.connector import Connector

from .api_client import MacrostratApi, MrdsApi
from .auth import get_macrostrat_client, get_mrds_client

connector = Connector(
    api=MacrostratApi,
    get_client=get_macrostrat_client,
    tool_prefix="macrostrat",
    verbose_targets=(
        {"client_cls": MrdsApi, "get_client": get_mrds_client, "prefix": "mrds"},
    ),
    instructions="Operate Stratigraph. Read before you change; confirm before you delete.",
)
