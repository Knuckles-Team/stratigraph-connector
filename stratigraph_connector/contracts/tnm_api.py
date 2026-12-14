"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

TNM_API_CONTRACTS = (
    ToolUseContract(
        "tnm-api",
        (
            ToolStep(
                "tnm_lidar_tile_index",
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
TNM_API_LINKS = (
    SurfaceLink(
        "tnm-api",
        tools=("tnm_lidar_tile_index",),
        prompts=("stratigraph-operator", "stratigraph-steward"),
        skills=("stratigraph-operations",),
    ),
)
