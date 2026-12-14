# CONN-STRATIGRAPH-CONNECTOR — Stratigraph connector

Owner: stratigraph-connector.

## Outcome

The Stratigraph connector serves one MCP tool per brief operation and states the fleet joins.

## Scope

In scope: the operations, source mappings, prompts, skills, ontology and fleet joins of Stratigraph.
Out of scope: server start, tests of SDK behavior, version files, container files and gates (the SDK and pipelines own them).

## Why a new spec

No spec in this repository owns the Stratigraph operations.

## User Scenarios & Testing

### User Story 1 - Call a tool (Priority: P1)

An operator calls a served Stratigraph tool.

**Acceptance Scenarios**:

1. **Given** a valid call, **When** the tool runs, **Then** the tool sends its one request through the sdk client and returns the decoded body.

### User Story 2 - Every refusal is declared and produced (Priority: P1)

A caller makes the call the row refuses: when a caller invokes a tool and the call fails: an empty id, a refused argument, a refused credential, a rate limit, a timeout or an unreachable upstream.

**Acceptance Scenarios**:

1. **Given** that call, **When** the tool runs, **Then** The call refuses with the typed code the contracts declare, never as a swallowed result or a raw exception.

### Edge Cases

- An empty id refuses before any request is sent.
- A provider error reaches the caller as the SDK error, never as a swallowed result.

## Assumptions

- The Stratigraph upstreams stay reachable at the configured base URLs.
- The SDK keeps owning transport, authentication, TLS and retries.
- The operations are the brief's real ones; extending them extends the rows in the same change.

## Cross-connector use cases

The Stratigraph record classes join with the classes other fleet connectors serve
through the identities below. Each competency question joins this connector's classes
with the classes served by at least two other fleet connectors.

### CQ-1 Which stratigraph units and deposits carry the minerals that periodica catalogs as compounds and the identities that concordance resolves?

- Join keys: unit names and deposit names to QIDs and compound identities
- OWL: MacrostratUnit mineralAnalogue core:ChemicalEntityTerm; MrdsDeposit depositIdentity core:Entity
- SHACL: every unit names its mineral analogue; every deposit carries an identity
- UQL: SELECT ?u ?c WHERE { ?u a st:MacrostratUnit ; st:mineralAnalogue ?c }

The join properties the ontology declares for this question:

- `:mineralAnalogue` joins `:MacrostratUnit` onto the declared core class `core:ChemicalEntityTerm`.
- `:depositIdentity` joins `:MrdsDeposit` onto the declared core class `core:ScientificEntity`.

### CQ-2 Where do the soils, wetlands and ground conditions stratigraph maps overlap the flood zones and parcels that breakwater and deedline track?

- Join keys: unit and deposit geography to flood zone and parcel geography
- OWL: MacrostratUnit groundRegion core:Region; MrdsDeposit depositRegion core:Region
- SHACL: every ground record names the region it covers
- UQL: SELECT ?g ?r WHERE { ?g a st:MacrostratUnit ; st:groundRegion ?r }

The join properties the ontology declares for this question:

- `:groundRegion` joins `:MacrostratUnit` onto the declared core class `core:Region`.
- `:depositRegion` joins `:MrdsDeposit` onto the declared core class `core:Region`.

### CQ-3 Which stratigraph rocks and units underlie the communities and utility sites townsquare and utilityline catalog?

- Join keys: unit geography to community geography and utility site geography
- OWL: MacrostratUnit underlyingRegion core:Region
- SHACL: every unit names the region it underlies
- UQL: SELECT ?u ?r WHERE { ?u a st:MacrostratUnit ; st:underlyingRegion ?r }

The join properties the ontology declares for this question:

- `:underlyingRegion` joins `:MacrostratUnit` onto the declared core class `core:Region`.

### CQ-4 Which fieldguide taxa and occurrences are recorded against the stratigraph units and deposits in the same region?

- Join keys: unit and deposit geography to occurrence geography
- OWL: MrdsDeposit fossilBearingRegion core:Region
- SHACL: every fossil-bearing region names its unit
- UQL: SELECT ?d ?r WHERE { ?d a st:MrdsDeposit ; st:fossilBearingRegion ?r }

The join properties the ontology declares for this question:

- `:fossilBearingRegion` joins `:MrdsDeposit` onto the declared core class `core:Region`.

### CQ-5 Which stratigraph soil map units, elevation surfaces, lidar tiles and wetland features cover the flood zones and parcels that breakwater and deedline track?

- Join keys: map unit key, bounding box and wetland code to flood zone and parcel geography
- OWL: SoilMapUnit soilRegion core:Region; ElevationPoint elevationPlace core:Place; ElevationSurface surfaceRegion core:Region; LidarTileIndex tileRegion core:Region; WetlandFeature wetlandRegion core:Region
- SHACL: every soil map unit, surface, tile index and wetland feature names the region it covers
- UQL: SELECT ?w ?r WHERE { ?w a st:WetlandFeature ; st:wetlandRegion ?r }

The join properties the ontology declares for this question:

- `:soilRegion` joins `:SoilMapUnit` onto the declared core class `core:Region`.
- `:elevationPlace` joins `:ElevationPoint` onto the declared core class `core:Place`.
- `:surfaceRegion` joins `:ElevationSurface` onto the declared core class `core:Region`.
- `:tileRegion` joins `:LidarTileIndex` onto the declared core class `core:Region`.
- `:wetlandRegion` joins `:WetlandFeature` onto the declared core class `core:Region`.
