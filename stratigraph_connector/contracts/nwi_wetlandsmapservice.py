"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

NWI_WETLANDSMAPSERVICE_CONTRACTS = (
    ToolUseContract(
        "nwi-wetlandsmapservice",
        (
            ToolStep(
                "nwi_wetland_features",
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
NWI_WETLANDSMAPSERVICE_LINKS = (
    SurfaceLink(
        "nwi-wetlandsmapservice",
        tools=("nwi_wetland_features",),
        prompts=("stratigraph-operator", "stratigraph-steward"),
        skills=("stratigraph-operations",),
    ),
)
