---
name: stratigraph-operations
skill_type: skill
domain: connector
description: Operate Stratigraph through its MCP tools. Use when reading or changing Stratigraph records.
---

# Stratigraph operations

Read before you change. Ask for approval before any write; delete only after the user confirms.

## Macrostrat
- `macrostrat_unit_by_id`: read. One stratigraphic unit by Macrostrat id.
- `macrostrat_unit_search`: read. Search stratigraphic units (requires at least one filter parameter).
- `macrostrat_column_by_id`: read. One stratigraphic column by id.
- `macrostrat_column_search`: read. Search stratigraphic columns.

## Mrds
- `mrds_deposit_feature`: read. Mineral deposit features via the MRDS WFS query endpoint.
- `mrds_wms_capabilities`: read. WMS service capabilities document (request=GetCapabilities).
