# 3D Model Federation

A small MCP server for federated search across public 3D model ecosystems.

It is meant to help research workflows answer questions like:

- what models already exist for a fix, mod, or upgrade?
- what are creators repeatedly saying in descriptions and public comments?
- what community patterns are worth comparing against official docs?

The project is Bambu-first, so `MakerWorld` is the main practical target even though the first live connector is `Thingiverse`.

## Current status

- normalized search/detail schema is implemented
- MCP server is implemented
- `Thingiverse` connector is wired and requires `THINGIVERSE_TOKEN`
- `MakerWorld`, `Printables`, and `Thangs` are scaffolded and ready for implementation

## Tools

- `search_models`
  - federated search across supported platforms
- `get_model_details`
  - fetch detailed metadata for one model URL or ID
- `list_platforms`
  - show connector readiness and requirements

## Quick start

```bash
uv sync
cp .env.example .env
uv run model-federation
```

## MCP usage

Local run:

```bash
uv run model-federation
```

Example config snippet:

```toml
[mcp_servers.model_federation]
command = "uv"
args = ["run", "--directory", "/absolute/path/to/3d-model-federation", "model-federation"]
```

## Project docs

- [Architecture](./docs/ARCHITECTURE.md)
- [Roadmap](./docs/ROADMAP.md)

## Notes

- `Thingiverse` is the first concrete connector target because it exposes a documented API surface.
- `MakerWorld` and `Printables` are scaffolded as web adapters. They need site-specific extraction and rate-limit handling before production use.
- `Thangs` is planned as a discovery-oriented connector, not the only source of truth.
