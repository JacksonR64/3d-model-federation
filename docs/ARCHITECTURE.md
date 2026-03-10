# Architecture

## Goal

Provide a single MCP server that can search public 3D model ecosystems and normalize noisy platform-specific metadata into one schema that downstream tools can trust.

Primary use case:

- discover practical fixes, mods, and project signals from public model ecosystems
- compare community noise against official documentation and NotebookLM research notebooks
- prioritize `MakerWorld` because the printer fleet is Bambu-first

## Design

The project is split into three layers:

1. MCP layer
   - exposes stable tools like `search_models` and `get_model_details`
2. Connector layer
   - one connector per platform
   - hides site-specific auth, scraping, pagination, and response quirks
3. Schema layer
   - normalized Pydantic models for summaries, details, comments, and platform status

## Connector strategy

### MakerWorld

- priority connector
- likely requires web extraction
- target data:
  - title
  - creator
  - tags
  - description
  - visible stats
  - comments if public
  - files and images if public

### Thingiverse

- first concrete API-backed connector
- useful for proving the schema and MCP flow
- requires `THINGIVERSE_TOKEN`

### Printables

- planned web extraction connector
- likely good for models, makes, tags, and comments if the site exposes them publicly

### Thangs

- discovery-focused connector
- useful as an aggregator signal, not necessarily the only source of truth

## Output philosophy

The server should prefer:

- public and attributable URLs
- normalized counts and creator metadata
- explicit warnings when a connector is partial or blocked

It should avoid:

- pretending scraped data is canonical
- silently dropping platforms
- mixing raw source payloads into the main response without normalization

## Future extensions

- export notebook-ready manifests for `research-architect`
- ranking and deduplication across platforms
- comment/theme clustering
- compatibility tags for printer family, material, and slicer
