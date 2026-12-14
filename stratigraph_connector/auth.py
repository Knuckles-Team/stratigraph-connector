"""The place each Stratigraph upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

from .api_client import MacrostratApi, MrdsApi

# Auth scheme, TLS profile, delegation, retries and credential rotation are SDK
# components. Swap a scheme — `Bearer`, `NoAuth`, `ApiKey`, `Basic`,
# `ClientCredentials`, `RefreshToken` or `SessionLogin` — to match the API.

_macrostrat_http = client_factory(
    url_env="STRATIGRAPH_MACROSTRAT_BASE_URL",
    auth=NoAuth(),
    tls="macrostrat",
    delegation=True,
)

_mrds_http = client_factory(
    url_env="STRATIGRAPH_MRDS_BASE_URL",
    auth=NoAuth(),
    tls="mrds",
    delegation=True,
)


def get_macrostrat_client() -> MacrostratApi:
    """Return the macrostrat client over the SDK-governed HTTP client."""
    return MacrostratApi(_macrostrat_http())


def get_mrds_client() -> MrdsApi:
    """Return the mrds client over the SDK-governed HTTP client."""
    return MrdsApi(_mrds_http())
