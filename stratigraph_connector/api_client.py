"""The Stratigraph API operations, generated from the connector brief.

The SDK serves one MCP tool per public method, one prefix per upstream. The HTTP
verb in each docstring sets the tool's risk class: GET is read-only, PUT and POST
write, DELETE is destructive and asks the caller to confirm.
"""

from typing import Any

import httpx
from scion_sdk.exceptions import RefusalError


def _compact(values: dict[str, Any]) -> dict[str, Any]:
    """The arguments the caller set; an unset optional argument is not sent."""
    return {key: value for key, value in values.items() if value is not None}


def _result(response: Any) -> dict[str, Any]:
    """The decoded body, or an empty object for a reply with no body."""
    return response.json() if getattr(response, "content", b"") else {}


def _send(call: Any, *args: Any, **kwargs: Any) -> dict[str, Any]:
    """One request: transport failures and error replies become the typed refusals."""
    try:
        response = call(*args, **kwargs)
    except httpx.TimeoutException:
        raise RefusalError("TIMEOUT", "the call exceeded its bound") from None
    except httpx.RequestError:
        raise RefusalError(
            "UPSTREAM_UNAVAILABLE", "the upstream is unreachable"
        ) from None
    if response.status_code == 429:
        raise RefusalError("RATE_LIMITED", "the upstream rate limited the call")
    if response.status_code in (401, 403):
        raise RefusalError("AUTH_FAILED", "the upstream refused the credential")
    if response.status_code == 404:
        raise RefusalError("NOT_FOUND", "no record has the id")
    if response.status_code in (400, 422):
        raise RefusalError("INVALID_ARGUMENT", "the upstream refused the arguments")
    return _result(response)


def _require_id(value: Any, name: str = "id") -> None:
    """Refuse an empty path argument with the code `connector_contracts.py` declares, before any request."""
    if value is None or value == "":
        raise RefusalError("NOT_FOUND", f"the {name} is empty, so no record has it")


class MacrostratApi:
    """One method per Stratigraph Macrostrat API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def unit_by_id(self, unit_id: str) -> dict[str, Any]:
        """GET /api/units/{id}: One stratigraphic unit by Macrostrat id."""
        _require_id(unit_id, "unit_id")
        return _send(
            self._http.get,
            f"/api/units/{unit_id}",
        )

    def unit_search(self) -> dict[str, Any]:
        """GET /api/units: Search stratigraphic units (requires at least one filter parameter)."""
        return _send(
            self._http.get,
            "/api/units",
        )

    def column_by_id(self, column_id: str) -> dict[str, Any]:
        """GET /api/columns/{id}: One stratigraphic column by id."""
        _require_id(column_id, "column_id")
        return _send(
            self._http.get,
            f"/api/columns/{column_id}",
        )

    def column_search(self) -> dict[str, Any]:
        """GET /api/columns: Search stratigraphic columns."""
        return _send(
            self._http.get,
            "/api/columns",
        )


class MrdsApi:
    """One method per Stratigraph Mrds API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def deposit_feature(
        self,
        where: str | None = None,
        object_ids: str | None = None,
        out_fields: str | None = None,
        out_sr: str | None = None,
        f: str | None = None,
        result_offset: str | None = None,
        result_record_count: str | None = None,
    ) -> dict[str, Any]:
        """GET /arcgis/rest/services/MRDS/Public_MRDS_WFS/MapServer/0/query: Mineral deposit features via the MRDS WFS query endpoint."""
        return _send(
            self._http.get,
            "/arcgis/rest/services/MRDS/Public_MRDS_WFS/MapServer/0/query",
            params=_compact(
                {
                    "where": where,
                    "objectIds": object_ids,
                    "outFields": out_fields,
                    "outSR": out_sr,
                    "f": f,
                    "resultOffset": result_offset,
                    "resultRecordCount": result_record_count,
                }
            ),
        )

    def wms_capabilities(
        self,
        service: str | None = None,
        version: str | None = None,
        request: str | None = None,
    ) -> dict[str, Any]:
        """GET /arcgis/rest/services/MRDS/Public_MRDS_WMS/MapServer/WMSServer: WMS service capabilities document (request=GetCapabilities)."""
        return _send(
            self._http.get,
            "/arcgis/rest/services/MRDS/Public_MRDS_WMS/MapServer/WMSServer",
            params=_compact(
                {"service": service, "version": version, "request": request}
            ),
        )
