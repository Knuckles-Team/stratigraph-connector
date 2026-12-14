"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

MRDS_ARCGIS_CONTRACTS = (
    ToolUseContract(
        "mrds-arcgis",
        (
            ToolStep(
                "mrds_deposit_feature",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "mrds_wms_capabilities",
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
MRDS_ARCGIS_LINKS = (
    SurfaceLink(
        "mrds-arcgis",
        tools=("mrds_deposit_feature", "mrds_wms_capabilities"),
        prompts=("stratigraph-operator", "stratigraph-steward"),
        skills=("stratigraph-operations",),
    ),
)
