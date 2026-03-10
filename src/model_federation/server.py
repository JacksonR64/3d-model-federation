from __future__ import annotations

from fastmcp import FastMCP

from model_federation.registry import build_connectors
from model_federation.schemas import ModelDetails, Platform, PlatformInfo, SearchResponse


connectors = build_connectors()
mcp = FastMCP("3d-model-federation")


def _selected_platforms(platforms: list[str] | None) -> list[Platform]:
    if not platforms:
        return list(connectors.keys())
    return [Platform(platform) for platform in platforms]


@mcp.tool()
async def list_platforms() -> list[PlatformInfo]:
    """List supported model platforms and connector readiness."""
    return [connector.info() for connector in connectors.values()]


@mcp.tool()
async def search_models(
    query: str,
    platforms: list[str] | None = None,
    limit_per_platform: int = 5,
) -> SearchResponse:
    """Search across configured 3D model platforms and normalize the results."""
    chosen = _selected_platforms(platforms)
    warnings: list[str] = []
    results = []
    for platform in chosen:
        connector = connectors[platform]
        try:
            results.extend(await connector.search(query=query, limit=limit_per_platform))
        except Exception as exc:
            warnings.append(f"{platform.value}: {exc}")
    return SearchResponse(query=query, platforms=chosen, results=results, warnings=warnings)


@mcp.tool()
async def get_model_details(model_ref: str, platform: str) -> ModelDetails:
    """Fetch normalized details for one model from a specific platform."""
    connector = connectors[Platform(platform)]
    return await connector.get_details(model_ref)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
