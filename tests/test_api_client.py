"""Tests of the Stratigraph client logic. SDK behavior is tested by the SDK plugin."""

import json

import httpx
import pytest
from scion_sdk.exceptions import RefusalError

from stratigraph_connector.api_client import (
    EpqsApi,
    MacrostratApi,
    MrdsApi,
    NwiApi,
    SdaApi,
    ThreedepApi,
    TnmApi,
)
from stratigraph_connector.connector_contracts import CONTRACTS

BASE = "https://provider.invalid"


def _client(handler):
    """A client over the mock transport: no test opens a socket."""
    return httpx.Client(base_url=BASE, transport=httpx.MockTransport(handler))


# (client class, method, HTTP verb, path as sent, arguments, query, body)
OPERATIONS = (
    (MacrostratApi, "unit_by_id", "get", "/api/units/1", {"unit_id": "1"}, {}, None),
    (MacrostratApi, "unit_search", "get", "/api/units", {}, {}, None),
    (
        MacrostratApi,
        "column_by_id",
        "get",
        "/api/columns/1",
        {"column_id": "1"},
        {},
        None,
    ),
    (MacrostratApi, "column_search", "get", "/api/columns", {}, {}, None),
    (
        MrdsApi,
        "deposit_feature",
        "get",
        "/arcgis/rest/services/MRDS/Public_MRDS_WFS/MapServer/0/query",
        {
            "where": "x",
            "object_ids": "x",
            "out_fields": "x",
            "out_sr": "x",
            "f": "x",
            "result_offset": "x",
            "result_record_count": "x",
        },
        {
            "where": "x",
            "objectIds": "x",
            "outFields": "x",
            "outSR": "x",
            "f": "x",
            "resultOffset": "x",
            "resultRecordCount": "x",
        },
        None,
    ),
    (
        MrdsApi,
        "wms_capabilities",
        "get",
        "/arcgis/rest/services/MRDS/Public_MRDS_WMS/MapServer/WMSServer",
        {"service": "x", "version": "x", "request": "x"},
        {"service": "x", "version": "x", "request": "x"},
        None,
    ),
    (
        SdaApi,
        "soil_map_units",
        "post",
        "/Tabular/post.rest",
        {"query": "x"},
        {},
        {"query": "x", "format": "JSON+COLUMNNAME"},
    ),
    (
        SdaApi,
        "soil_capability",
        "post",
        "/Tabular/post.rest",
        {"query": "x"},
        {},
        {"query": "x", "format": "JSON+COLUMNNAME"},
    ),
    (
        EpqsApi,
        "elevation_point",
        "get",
        "/v1/json",
        {"x": "x", "y": "x", "wkid": "x", "units": "x", "include_date": "x"},
        {"x": "x", "y": "x", "wkid": "x", "units": "x", "includeDate": "x"},
        None,
    ),
    (
        ThreedepApi,
        "elevation_surface",
        "get",
        "/arcgis/rest/services/3DEPElevation/ImageServer/exportImage",
        {
            "bbox": "0,0,0.05,0.05",
            "bbox_sr": "x",
            "size": "x",
            "image_sr": "x",
            "format": "x",
            "pixel_type": "x",
            "f": "x",
        },
        {
            "bbox": "0,0,0.05,0.05",
            "bboxSR": "x",
            "size": "x",
            "imageSR": "x",
            "format": "x",
            "pixelType": "x",
            "f": "x",
        },
        None,
    ),
    (
        TnmApi,
        "lidar_tile_index",
        "get",
        "/api/v1/products",
        {
            "datasets": "x",
            "bbox": "0,0,0.25,0.25",
            "max": "x",
            "offset": "x",
            "prod_formats": "x",
        },
        {
            "datasets": "x",
            "bbox": "0,0,0.25,0.25",
            "max": "x",
            "offset": "x",
            "prodFormats": "x",
        },
        None,
    ),
    (
        NwiApi,
        "wetland_features",
        "get",
        "/wetlandsmapservice/rest/services/Wetlands/MapServer/0/query",
        {
            "where": "x",
            "geometry": "x",
            "geometry_type": "x",
            "spatial_rel": "x",
            "in_sr": "x",
            "out_fields": "x",
            "return_geometry": "x",
            "result_record_count": "x",
            "f": "x",
        },
        {
            "where": "x",
            "geometry": "x",
            "geometryType": "x",
            "spatialRel": "x",
            "inSR": "x",
            "outFields": "x",
            "returnGeometry": "x",
            "resultRecordCount": "x",
            "f": "x",
        },
        None,
    ),
)

# (status, refusal code) an error reply maps to
MAPPED = (
    (429, "RATE_LIMITED"),
    (401, "AUTH_FAILED"),
    (403, "AUTH_FAILED"),
    (404, "NOT_FOUND"),
    (400, "INVALID_ARGUMENT"),
    (422, "INVALID_ARGUMENT"),
)

# (failure, refusal code) a transport failure maps to
TRANSPORT = (
    (httpx.TimeoutException, "TIMEOUT"),
    (httpx.ConnectError, "UPSTREAM_UNAVAILABLE"),
)


# spec: CONN-STRATIGRAPH-CONNECTOR-R001
@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R001")
@pytest.mark.parametrize("case", OPERATIONS)
def test_each_operation_calls_its_endpoint(case):
    client, name, verb, path, args, query, body = case
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    getattr(client(_client(handler)), name)(**args)
    (request,) = calls
    assert request.method == verb.upper()
    assert request.url.path == path
    assert dict(request.url.params) == query
    if body is None:
        assert request.content == b""
    else:
        assert json.loads(request.content) == body


# spec: CONN-STRATIGRAPH-CONNECTOR-R002
@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R002")
@pytest.mark.parametrize("status,code", MAPPED)
def test_an_error_reply_refuses_with_its_typed_code(status, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        return httpx.Response(status, json={"error": "the provider refused the call"})

    client = MacrostratApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-STRATIGRAPH-CONNECTOR-R002
@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R002")
@pytest.mark.parametrize("failure,code", TRANSPORT)
def test_a_transport_failure_refuses_with_its_typed_code(failure, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        raise failure("the provider never answered")

    client = MacrostratApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-STRATIGRAPH-CONNECTOR-R002
@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R002")
def test_every_contract_step_declares_its_refusals():
    for contract in CONTRACTS:
        for step in contract.steps:
            assert step.refusals, f"{contract.task}: {step.tool} declares no refusal"


# (client class, method, arguments with one guarded argument out of bounds)
BREACHES = (
    (
        ThreedepApi,
        "elevation_surface",
        {
            "bbox": "0,0,1.01,1",
            "bbox_sr": "x",
            "size": "x",
            "image_sr": "x",
            "format": "x",
            "pixel_type": "x",
            "f": "x",
        },
    ),
    (
        TnmApi,
        "lidar_tile_index",
        {
            "datasets": "x",
            "bbox": "0,0,1.25,1",
            "max": "x",
            "offset": "x",
            "prod_formats": "x",
        },
    ),
)


# spec: CONN-STRATIGRAPH-CONNECTOR-R002
@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R002")
@pytest.mark.parametrize("case", BREACHES)
def test_a_guarded_argument_out_of_bounds_refuses_before_any_request(case):
    client, name, args = case
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    with pytest.raises(RefusalError) as error:
        getattr(client(_client(handler)), name)(**args)
    assert error.value.reason == "INVALID_ARGUMENT"
    assert calls == []


# (client class, method, arguments with the path argument empty)
GUARDED = (
    (MacrostratApi, "unit_by_id", {"unit_id": ""}),
    (MacrostratApi, "column_by_id", {"column_id": ""}),
)


# spec: CONN-STRATIGRAPH-CONNECTOR-R002
@pytest.mark.spec("CONN-STRATIGRAPH-CONNECTOR-R002")
@pytest.mark.parametrize("case", GUARDED)
def test_an_empty_id_refuses_with_not_found(case):
    client, name, args = case
    declared = {
        refusal.code
        for contract in CONTRACTS
        for step in contract.steps
        for refusal in step.refusals
    }
    assert "NOT_FOUND" in declared
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    with pytest.raises(RefusalError) as error:
        getattr(client(_client(handler)), name)(**args)
    assert error.value.reason == "NOT_FOUND"
    assert calls == []
