"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

EPQS_JSON_CONTRACTS = (
    ToolUseContract(
        "epqs-json",
        (
            ToolStep(
                "epqs_elevation_point",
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
EPQS_JSON_LINKS = (
    SurfaceLink(
        "epqs-json",
        tools=("epqs_elevation_point",),
        prompts=("stratigraph-operator", "stratigraph-steward"),
        skills=("stratigraph-operations",),
    ),
)
