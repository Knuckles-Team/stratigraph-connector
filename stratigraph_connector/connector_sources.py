"""Declared data sources: typed data the SDK reads with `load_declaration`."""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="macrostrat_unit_by_id",
        source_id="macrostrat_macrostrat_unit",
        record_type="MacrostratUnit",
        id_field="id",
        ontology_class="MacrostratUnit",
        fields={"id": "id"},
    ),
    source_meta(
        tool="mrds_deposit_feature",
        source_id="mrds_mrds_deposit",
        record_type="MrdsDeposit",
        id_field="id",
        ontology_class="MrdsDeposit",
        fields={"id": "id"},
    ),
)
