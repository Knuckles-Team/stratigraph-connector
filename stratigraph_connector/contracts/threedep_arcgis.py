"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

THREEDEP_ARCGIS_CONTRACTS = (
    ToolUseContract(
        "threedep-arcgis",
        (
            ToolStep(
                "threedep_elevation_surface",
                params=(),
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
THREEDEP_ARCGIS_LINKS = (
    SurfaceLink(
        "threedep-arcgis",
        tools=("threedep_elevation_surface",),
        prompts=("stratigraph-operator", "stratigraph-steward"),
        skills=("stratigraph-operations",),
    ),
)
