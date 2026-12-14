# CONN-STRATIGRAPH-CONNECTOR — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).
Component: Connector
Code: ../../stratigraph_connector/api_client.py ../../stratigraph_connector/connector_sources.py ../../tests/

## Summary

The connector serves one tool per brief operation across its upstreams and declares its sources, contracts, prompts, skills and ontology as data. The spec states the 5 fleet joins its classes make. A fleet agent reaches it through arbora. The runtime owner is `scion-sdk`, whose `Connector` and `client_factory` this package reuses.

## Technical Context

- **Language/Version**: Python 3.12–3.14
- **Primary Dependencies**: `scion-sdk`
- **Storage**: N/A; the connector stores nothing
- **Testing**: pytest over a mocked client; the SDK plugin covers SDK behavior
- **Target Platform**: Linux containers built by the pipelines images
- **Project Type**: connector (MCP server)
- **Performance Goals**: N/A; one provider request per call
- **Constraints**: one tool per operation; no secret in source, logs or skills
- **Scale/Scope**: the operations of one external system

## Constitution Check

- One external system: pass. The connector wraps one provider and nothing else.
- One tool per API operation: pass. Each operation is one public `Api` method.
- The SDK is the only dependency: pass. `pyproject.toml` lists `scion-sdk` and the test extra.

## Project Structure

```text
stratigraph_connector/__init__.py           new       Connector declaration
stratigraph_connector/api_client.py         new       one method per brief operation and the id guard
stratigraph_connector/auth.py               new       one client from SDK components per upstream
stratigraph_connector/connector_contracts.pynew       the declaration entry: re-exports the served tuples
stratigraph_connector/contracts/            new       one module per resource, the aggregator, the locations
stratigraph_connector/connector_sources.py  new       declared sources
stratigraph_connector/ontology/             new       record classes and join properties
tests/test_api_client.py                    new       bound tests
tests/test_ontology.py                      new       the join-property test
```

## Phase 0: Research

No unknowns. [research.md](research.md) grounds each caller, contract and cross-repo row.

## Phase 1: Design

- **Owner:** stratigraph-connector owns every row; `scion-sdk` owns the runtime.
- **Cohesion:** one method per operation; contracts are data.
- **Dependency direction:** the package depends on `scion-sdk` only.
- **Interface depth:** None. The tools reuse the SDK `Connector` registration; no extra abstraction layer exists.
- **Special cases:** an empty id refuses before any request.
- **State:** none.
- **Environment:** Python 3.12–3.14; the tests mock the transport and open no socket.

### Brief

The operations, the record classes and the fleet joins come from the connector brief; the ontology parents come from the declared catalog of the pinned medulla release.

## Phase 2: Task approach

`tasks.md` holds one task line per requirement row, producer first.

## Complexity Tracking

None. No row adds a suppression, an exception or a second client.

## Build contract

The repository pre-commit hooks apply (`uvx pre-commit run --all-files`). The offline suite opens no socket, and each row has a bound test that runs.

## Production caller chain

1. A fleet agent reaches the server through arbora over MCP.
2. The `Connector` in `stratigraph_connector/__init__.py` serves each brief operation as a tool, one prefix per upstream.
3. The SDK source lifecycle reads the declared sources and calls the read tool for each sweep.

## Cross-repo seams

- none: the SDK components own the wire shape and the connector shares no contract with another repository.
