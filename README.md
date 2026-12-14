# stratigraph-connector

![PyPI - Version](https://img.shields.io/pypi/v/stratigraph-connector)
![PyPI - License](https://img.shields.io/pypi/l/stratigraph-connector)
![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/stratigraph-connector)

> MCP connector for Stratigraph.

## Overview

The connector serves the Stratigraph API over MCP, one tool per operation, one prefix per upstream. The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

## Tools

The SDK serves one tool per operation, named `<prefix>_<method>`, one prefix per upstream. The HTTP verb sets the risk class: GET reads, PUT and POST write, DELETE asks for confirmation.

| Tool | What it does |
|---|---|
| `macrostrat_unit_by_id` | One stratigraphic unit by Macrostrat id |
| `macrostrat_unit_search` | Search stratigraphic units (requires at least one filter parameter) |
| `macrostrat_column_by_id` | One stratigraphic column by id |
| `macrostrat_column_search` | Search stratigraphic columns |
| `mrds_deposit_feature` | Mineral deposit features via the MRDS WFS query endpoint |
| `mrds_wms_capabilities` | WMS service capabilities document (request=GetCapabilities) |

## Data sources

Declared in `stratigraph_connector/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `macrostrat_macrostrat_unit` | `macrostrat_unit_by_id` | `MacrostratUnit` |
| `mrds_mrds_deposit` | `mrds_deposit_feature` | `MrdsDeposit` |

## Installation

```bash
pip install stratigraph-connector
stratigraph-connector --transport stdio
```

For HTTP, `stratigraph-connector --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind | Meaning |
|---|---|---|
| `STRATIGRAPH_MACROSTRAT_BASE_URL` | Endpoint | The macrostrat API base URL. |
| `STRATIGRAPH_MRDS_BASE_URL` | Endpoint | The mrds API base URL. |

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/stratigraph-connector/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written. `specs/stratigraph-connector/research.md` ends with a `Reviewer:` line that reads `pending` until a different agent has run the `spec-red-team` skill.

## Development

```bash
uv sync --all-extras
uv run pytest
uvx pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
