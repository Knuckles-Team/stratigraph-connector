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


def _require_bbox_area(value: Any, name: str, limit: float) -> None:
    """Refuse a `west,south,east,north` box larger than its declared area, in square degrees."""
    if value is None:
        return
    try:
        west, south, east, north = (float(part) for part in str(value).split(","))
    except ValueError:
        raise RefusalError(
            "INVALID_ARGUMENT", f"the argument {name} is not west,south,east,north"
        ) from None
    if (east - west) * (north - south) > limit:
        raise RefusalError(
            "INVALID_ARGUMENT", f"the argument {name} exceeds {limit} square degrees"
        )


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


class SdaApi:
    """One method per Stratigraph Sda API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def soil_map_units(self, query: str) -> dict[str, Any]:
        """POST /Tabular/post.rest: Soil Data Access query returning soil map units (key, symbol, name) for a point or box."""
        return _send(
            self._http.post,
            "/Tabular/post.rest",
            json=_compact({"format": "JSON+COLUMNNAME", "query": query}),
        )

    def soil_capability(self, query: str) -> dict[str, Any]:
        """POST /Tabular/post.rest: Soil Data Access query returning component names and capability class."""
        return _send(
            self._http.post,
            "/Tabular/post.rest",
            json=_compact({"format": "JSON+COLUMNNAME", "query": query}),
        )


class EpqsApi:
    """One method per Stratigraph Epqs API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def elevation_point(
        self,
        x: str | None = None,
        y: str | None = None,
        wkid: str | None = None,
        units: str | None = None,
        include_date: str | None = None,
    ) -> dict[str, Any]:
        """GET /v1/json: Elevation value at a point from the National Map Elevation Point Query Service."""
        return _send(
            self._http.get,
            "/v1/json",
            params=_compact(
                {
                    "x": x,
                    "y": y,
                    "wkid": wkid,
                    "units": units,
                    "includeDate": include_date,
                }
            ),
        )


class ThreedepApi:
    """One method per Stratigraph Threedep API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def elevation_surface(
        self,
        bbox: str | None = None,
        bbox_sr: str | None = None,
        size: str | None = None,
        image_sr: str | None = None,
        format: str | None = None,
        pixel_type: str | None = None,
        f: str | None = None,
    ) -> dict[str, Any]:
        """GET /arcgis/rest/services/3DEPElevation/ImageServer/exportImage: Elevation surface raster over a bounding box (3DEP image service export)."""
        _require_bbox_area(bbox, "bbox", 0.01)
        return _send(
            self._http.get,
            "/arcgis/rest/services/3DEPElevation/ImageServer/exportImage",
            params=_compact(
                {
                    "bbox": bbox,
                    "bboxSR": bbox_sr,
                    "size": size,
                    "imageSR": image_sr,
                    "format": format,
                    "pixelType": pixel_type,
                    "f": f,
                }
            ),
        )


class TnmApi:
    """One method per Stratigraph Tnm API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def lidar_tile_index(
        self,
        datasets: str | None = None,
        bbox: str | None = None,
        max: str | None = None,
        offset: str | None = None,
        prod_formats: str | None = None,
    ) -> dict[str, Any]:
        """GET /api/v1/products: Lidar point cloud tiles that cover a bounding box (National Map product index)."""
        _require_bbox_area(bbox, "bbox", 0.25)
        return _send(
            self._http.get,
            "/api/v1/products",
            params=_compact(
                {
                    "datasets": datasets,
                    "bbox": bbox,
                    "max": max,
                    "offset": offset,
                    "prodFormats": prod_formats,
                }
            ),
        )


class NwiApi:
    """One method per Stratigraph Nwi API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def wetland_features(
        self,
        where: str | None = None,
        geometry: str | None = None,
        geometry_type: str | None = None,
        spatial_rel: str | None = None,
        in_sr: str | None = None,
        out_fields: str | None = None,
        return_geometry: str | None = None,
        result_record_count: str | None = None,
        f: str | None = None,
    ) -> dict[str, Any]:
        """GET /wetlandsmapservice/rest/services/Wetlands/MapServer/0/query: Mapped wetland polygons with their classification code for a bounding box."""
        return _send(
            self._http.get,
            "/wetlandsmapservice/rest/services/Wetlands/MapServer/0/query",
            params=_compact(
                {
                    "where": where,
                    "geometry": geometry,
                    "geometryType": geometry_type,
                    "spatialRel": spatial_rel,
                    "inSR": in_sr,
                    "outFields": out_fields,
                    "returnGeometry": return_geometry,
                    "resultRecordCount": result_record_count,
                    "f": f,
                }
            ),
        )
