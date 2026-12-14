# CONN-STRATIGRAPH-CONNECTOR — Test specification

| Test ID | Requirement | Proving test |
|---|---|---|
| T-001 | `CONN-STRATIGRAPH-CONNECTOR-R001` | `tests/test_api_client.py::test_each_operation_calls_its_endpoint` |
| T-002 | `CONN-STRATIGRAPH-CONNECTOR-R002` | `tests/test_api_client.py::test_an_empty_id_refuses_with_not_found` |
| T-003 | `CONN-STRATIGRAPH-CONNECTOR-R002` | `tests/test_api_client.py::test_every_contract_step_declares_its_refusals` |
| T-004 | `CONN-STRATIGRAPH-CONNECTOR-R002` | `tests/test_api_client.py::test_an_error_reply_refuses_with_its_typed_code` |
| T-005 | `CONN-STRATIGRAPH-CONNECTOR-R002` | `tests/test_api_client.py::test_a_transport_failure_refuses_with_its_typed_code` |
| T-006 | `CONN-STRATIGRAPH-CONNECTOR-R003` | `tests/test_ontology.py::test_the_join_properties_exist_with_core_ranges` |

SDK-generated behavior tests (fleet name, content, ontology, source, startup,
version) run from the SDK pytest plugin in any environment that installs it;
this repository copies none of them.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-STRATIGRAPH-CONNECTOR-R001` | CONN-STRATIGRAPH-CONNECTOR-R002 (an empty id refuses before any request) | n/a: the SDK client owns the HTTP dependency | n/a: the tool holds no state | n/a: one request returns one reply | n/a: the SDK client owns retries and each tool call is independent | n/a: the SDK client owns the timeout and the retries | n/a: the SDK client sends the declared credential and the provider enforces access | n/a: the tool holds no stored data |
| `CONN-STRATIGRAPH-CONNECTOR-R002` | CONN-STRATIGRAPH-CONNECTOR-R002 (the guards and the `_send` mapping refuse the bad arguments) | n/a: the SDK client owns the HTTP dependency | n/a: the tool holds no state | n/a: a refusal returns its code and changes nothing here | n/a: the SDK client owns retries; a refusal is returned, not retried | CONN-STRATIGRAPH-CONNECTOR-R002 (the `_send` helper maps the timeout to TIMEOUT) | n/a: the SDK client sends the declared credential and the provider enforces access | n/a: the codes are the connector's own |
| `CONN-STRATIGRAPH-CONNECTOR-R003` | n/a: the ontology file takes no input | CONN-STRATIGRAPH-CONNECTOR-R001 (the join properties name this connector's record classes) | n/a: the ontology file is static data | n/a: the ontology file loads whole | n/a: no I/O beyond a file read | n/a: the test reads one file | n/a: the ontology holds no credential or data | CONN-STRATIGRAPH-CONNECTOR-R003 (a missing join property or a non-core range fails the test) |
| `CONN-STRATIGRAPH-CONNECTOR-R004` | CONN-STRATIGRAPH-CONNECTOR-R002 (the guards refuse the bad arguments before any request) | n/a: the SDK client owns the HTTP dependency | n/a: the tool holds no state | n/a: one request returns one reply | n/a: the SDK client owns retries and each tool call is independent | CONN-STRATIGRAPH-CONNECTOR-R002 (the `_send` helper maps the timeout to TIMEOUT) | n/a: the SDK client sends the declared credential and the provider enforces access | n/a: the tools hold no stored data |
| `CONN-STRATIGRAPH-CONNECTOR-R005` | CONN-STRATIGRAPH-CONNECTOR-R002 (the guards refuse the bad arguments before any request) | n/a: the SDK client owns the HTTP dependency | n/a: the tool holds no state | n/a: one request returns one reply | n/a: the SDK client owns retries and each tool call is independent | CONN-STRATIGRAPH-CONNECTOR-R002 (the `_send` helper maps the timeout to TIMEOUT) | n/a: the SDK client sends the declared credential and the provider enforces access | n/a: the tools hold no stored data |
| `CONN-STRATIGRAPH-CONNECTOR-R006` | CONN-STRATIGRAPH-CONNECTOR-R002 (the guards refuse the bad arguments before any request) | n/a: the SDK client owns the HTTP dependency | n/a: the tool holds no state | n/a: one request returns one reply | n/a: the SDK client owns retries and each tool call is independent | CONN-STRATIGRAPH-CONNECTOR-R002 (the `_send` helper maps the timeout to TIMEOUT) | n/a: the SDK client sends the declared credential and the provider enforces access | n/a: the tools hold no stored data |

## Row test entries

- `CONN-STRATIGRAPH-CONNECTOR-R004`: `tests/test_land_reads.py::test_soil_operations_call_their_endpoints`: each soil operation calls its endpoint and a blocked surface refuses UPSTREAM_UNAVAILABLE.
- `CONN-STRATIGRAPH-CONNECTOR-R005`: `tests/test_land_reads.py::test_elevation_point_calls_its_endpoint` and `tests/test_land_reads.py::test_an_oversized_or_malformed_box_refuses_before_any_request`: each elevation operation calls its endpoint and an oversized bounding box refuses INVALID_ARGUMENT.
- `CONN-STRATIGRAPH-CONNECTOR-R006`: `tests/test_land_reads.py::test_wetland_features_calls_its_endpoint_and_returns_the_classification`: each wetland operation calls its endpoint and a blocked surface refuses UPSTREAM_UNAVAILABLE.
