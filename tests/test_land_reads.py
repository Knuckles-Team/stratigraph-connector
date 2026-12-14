"""Soil, elevation, lidar and wetland reads: documented response shapes, no live calls."""

import json

import httpx
import pytest
from scion_sdk.exceptions import RefusalError

from stratigraph_connector.api_client import (
    EpqsApi,
    NwiApi,
    SdaApi,
    ThreedepApi,
    TnmApi,
)

BASE = "https://provider.invalid"

# Documented reply shapes of each public service.
SDA_REPLY = {
    "Table": [
        ["mukey", "musym", "muname", "nirrcapcl"],
        ["ColumnOrdinal=0", "ColumnOrdinal=1", "ColumnOrdinal=2", "ColumnOrdinal=3"],
        ["2924289", "Ca", "Cecil sandy loam", "3"],
    ]
}
EPQS_REPLY = {
    "location": {"x": -105.0, "y": 40.0, "spatialReference": {"wkid": 4326}},
    "locationId": 0,
    "value": "1589.838378906",
    "rasterId": 26923,
    "resolution": 1,
}
SURFACE_REPLY = {
    "href": "https://provider.invalid/elevation.tif",
    "width": 10,
    "height": 10,
}
TILE_REPLY = {
    "total": 1,
    "items": [
        {
            "title": "USGS Lidar Point Cloud CO",
            "downloadLazURL": "https://provider.invalid/t.laz",
        }
    ],
}
WETLAND_REPLY = {
    "fields": [{"name": "ATTRIBUTE"}, {"name": "WETLAND_TYPE"}, {"name": "ACRES"}],
    "features": [
        {
            "attributes": {
                "ATTRIBUTE": "E1UBL",
                "WETLAND_TYPE": "Estuarine and Marine Deepwater",
                "ACRES": 38.27,
            }
        }
    ],
}


def _client(handler):
    """A client over the mock transport: no test opens a socket."""
    return httpx.Client(base_url=BASE, transport=httpx.MockTransport(handler))


def _recorder(reply, status=200):
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(status, json=reply)

    return calls, handler


def _blocked(request):
    raise httpx.ConnectError("blocked", request=request)


SOIL_QUERY = "SELECT mukey, musym, muname FROM mapunit WHERE mukey = 2924289"


@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R004")
@pytest.mark.parametrize("method", ["soil_map_units", "soil_capability"])
def test_soil_operations_call_their_endpoints(method):
    calls, handler = _recorder(SDA_REPLY)
    result = getattr(SdaApi(_client(handler)), method)(query=SOIL_QUERY)
    (request,) = calls
    assert request.method == "POST"
    assert request.url.path == "/Tabular/post.rest"
    assert json.loads(request.content) == {
        "format": "JSON+COLUMNNAME",
        "query": SOIL_QUERY,
    }
    assert result["Table"][2][3] == "3"


@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R004")
@pytest.mark.parametrize("method", ["soil_map_units", "soil_capability"])
def test_a_blocked_soil_surface_refuses_upstream_unavailable(method):
    with pytest.raises(RefusalError) as error:
        getattr(SdaApi(_client(_blocked)), method)(query=SOIL_QUERY)
    assert error.value.reason == "UPSTREAM_UNAVAILABLE"


@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R004")
@pytest.mark.parametrize(
    "status,code", [(429, "RATE_LIMITED"), (400, "INVALID_ARGUMENT")]
)
def test_soil_reply_errors_refuse_with_their_typed_code(status, code):
    _, handler = _recorder({}, status)
    with pytest.raises(RefusalError) as error:
        SdaApi(_client(handler)).soil_map_units(query=SOIL_QUERY)
    assert error.value.reason == code


@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R005")
def test_elevation_point_calls_its_endpoint():
    calls, handler = _recorder(EPQS_REPLY)
    result = EpqsApi(_client(handler)).elevation_point(
        x="-105.0", y="40.0", wkid="4326", units="Meters"
    )
    (request,) = calls
    assert request.url.path == "/v1/json"
    assert dict(request.url.params) == {
        "x": "-105.0",
        "y": "40.0",
        "wkid": "4326",
        "units": "Meters",
    }
    assert result["value"] == "1589.838378906"


@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R005")
def test_elevation_surface_calls_its_endpoint():
    calls, handler = _recorder(SURFACE_REPLY)
    result = ThreedepApi(_client(handler)).elevation_surface(
        bbox="-105.01,40.0,-105.0,40.01",
        bbox_sr="4326",
        size="10,10",
        format="tiff",
        f="json",
    )
    (request,) = calls
    assert (
        request.url.path
        == "/arcgis/rest/services/3DEPElevation/ImageServer/exportImage"
    )
    assert request.url.params["bboxSR"] == "4326"
    assert result["width"] == 10


@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R005")
def test_lidar_tile_index_calls_its_endpoint():
    calls, handler = _recorder(TILE_REPLY)
    result = TnmApi(_client(handler)).lidar_tile_index(
        datasets="Lidar Point Cloud (LPC)", bbox="-105.01,40.0,-105.0,40.01", max="1"
    )
    (request,) = calls
    assert request.url.path == "/api/v1/products"
    assert request.url.params["datasets"] == "Lidar Point Cloud (LPC)"
    assert result["items"][0]["title"].startswith("USGS Lidar")


@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R005")
@pytest.mark.parametrize(
    "call",
    [
        lambda c: EpqsApi(c).elevation_point(x="-105.0", y="40.0"),
        lambda c: ThreedepApi(c).elevation_surface(bbox="-105.01,40.0,-105.0,40.01"),
        lambda c: TnmApi(c).lidar_tile_index(bbox="-105.01,40.0,-105.0,40.01"),
    ],
)
def test_elevation_reply_errors_and_a_blocked_surface_refuse_typed(call):
    for status, code in ((429, "RATE_LIMITED"), (400, "INVALID_ARGUMENT")):
        _, handler = _recorder({}, status)
        with pytest.raises(RefusalError) as error:
            call(_client(handler))
        assert error.value.reason == code
    with pytest.raises(RefusalError) as error:
        call(_client(_blocked))
    assert error.value.reason == "UPSTREAM_UNAVAILABLE"


@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R006")
def test_wetland_features_calls_its_endpoint_and_returns_the_classification():
    calls, handler = _recorder(WETLAND_REPLY)
    result = NwiApi(_client(handler)).wetland_features(
        where="1=1",
        geometry="-90.1,30.0,-90.09,30.01",
        geometry_type="esriGeometryEnvelope",
        in_sr="4326",
        out_fields="ATTRIBUTE,WETLAND_TYPE,ACRES",
        f="json",
    )
    (request,) = calls
    assert (
        request.url.path
        == "/wetlandsmapservice/rest/services/Wetlands/MapServer/0/query"
    )
    assert request.url.params["outFields"] == "ATTRIBUTE,WETLAND_TYPE,ACRES"
    assert result["features"][0]["attributes"]["ATTRIBUTE"] == "E1UBL"


@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R006")
def test_a_blocked_wetland_surface_refuses_upstream_unavailable():
    with pytest.raises(RefusalError) as error:
        NwiApi(_client(_blocked)).wetland_features(where="1=1")
    assert error.value.reason == "UPSTREAM_UNAVAILABLE"


@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R005")
@pytest.mark.parametrize(
    "call",
    [
        lambda c: ThreedepApi(c).elevation_surface(bbox="-106,39,-105,40"),
        lambda c: TnmApi(c).lidar_tile_index(bbox="-110,35,-100,45"),
        lambda c: ThreedepApi(c).elevation_surface(bbox="not,a,box"),
    ],
)
def test_an_oversized_or_malformed_box_refuses_before_any_request(call):
    calls, handler = _recorder({})
    with pytest.raises(RefusalError) as error:
        call(_client(handler))
    assert error.value.reason == "INVALID_ARGUMENT"
    assert calls == []
