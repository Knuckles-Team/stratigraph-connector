"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

SDA_TABULAR_CONTRACTS = (
    ToolUseContract(
        "sda-tabular",
        (
            ToolStep(
                "sda_soil_map_units",
                params=("query",),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "sda_soil_capability",
                params=("query",),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
SDA_TABULAR_LINKS = (
    SurfaceLink(
        "sda-tabular",
        tools=("sda_soil_map_units", "sda_soil_capability"),
        prompts=("stratigraph-operator", "stratigraph-steward"),
        skills=("stratigraph-operations",),
    ),
)
