"""The place each Stratigraph upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

from .api_client import (
    EpqsApi,
    MacrostratApi,
    MrdsApi,
    NwiApi,
    SdaApi,
    ThreedepApi,
    TnmApi,
)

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

_sda_http = client_factory(
    url_env="STRATIGRAPH_SDA_BASE_URL",
    auth=NoAuth(),
    tls="sda",
    delegation=True,
)

_epqs_http = client_factory(
    url_env="STRATIGRAPH_EPQS_BASE_URL",
    auth=NoAuth(),
    tls="epqs",
    delegation=True,
)

_threedep_http = client_factory(
    url_env="STRATIGRAPH_3DEP_BASE_URL",
    auth=NoAuth(),
    tls="threedep",
    delegation=True,
)

_tnm_http = client_factory(
    url_env="STRATIGRAPH_TNM_BASE_URL",
    auth=NoAuth(),
    tls="tnm",
    delegation=True,
)

_nwi_http = client_factory(
    url_env="STRATIGRAPH_NWI_BASE_URL",
    auth=NoAuth(),
    tls="nwi",
    delegation=True,
)


def get_macrostrat_client() -> MacrostratApi:
    """Return the macrostrat client over the SDK-governed HTTP client."""
    return MacrostratApi(_macrostrat_http())


def get_mrds_client() -> MrdsApi:
    """Return the mrds client over the SDK-governed HTTP client."""
    return MrdsApi(_mrds_http())


def get_sda_client() -> SdaApi:
    """Return the sda client over the SDK-governed HTTP client."""
    return SdaApi(_sda_http())


def get_epqs_client() -> EpqsApi:
    """Return the epqs client over the SDK-governed HTTP client."""
    return EpqsApi(_epqs_http())


def get_threedep_client() -> ThreedepApi:
    """Return the threedep client over the SDK-governed HTTP client."""
    return ThreedepApi(_threedep_http())


def get_tnm_client() -> TnmApi:
    """Return the tnm client over the SDK-governed HTTP client."""
    return TnmApi(_tnm_http())


def get_nwi_client() -> NwiApi:
    """Return the nwi client over the SDK-governed HTTP client."""
    return NwiApi(_nwi_http())
