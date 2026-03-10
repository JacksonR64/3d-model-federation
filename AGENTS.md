# 3d-model-federation Agent Guide

## Project Goal

Build a standalone MCP server that federates public 3D model ecosystems into one normalized search and detail layer.

Primary user intent:

- discover useful fixes, mods, accessories, and troubleshooting patterns from public 3D model sites
- compare community model/project noise against official documentation and NotebookLM research notebooks
- prioritize Bambu workflows, so `MakerWorld` is the main connector target

## Canonical Project Directory

- `/Users/jacksonrhoden/Code/3d-model-federation`

Treat this directory as the real project root.

## What To Do First

1. Implement `MakerWorld` first.
2. Keep `Thingiverse` as the reference connector and schema sanity check.
3. Make `search_models` return stable, useful normalized results before adding fancy ranking.
4. Add `get_model_details` support for:
   - title
   - creator
   - description
   - visible stats
   - tags
   - images
   - visible public comments if available
5. Preserve raw source payloads for debugging, but keep the MCP output normalized.

## Immediate Milestone

The next working milestone is:

- `MakerWorld` search works
- `MakerWorld` detail extraction works
- visible public comments are extracted if the site exposes them
- MCP tools return useful warnings instead of failing silently
- output is good enough to feed notebook-building workflows

## What Not To Build Yet

Do not overbuild these before `MakerWorld` works:

- auth flows beyond what is strictly necessary
- hosted infrastructure
- aggressive cross-platform deduplication
- advanced ranking
- notebook export automation
- full `Printables` and `Thangs` support

## Recommended Build Order

1. `MakerWorld`
2. harden `Thingiverse`
3. `Printables`
4. `Thangs` as discovery enrichment
5. notebook export hooks for `research-architect`

## Notes For Agents

- Bambu printers are the main real-world context here.
- `MakerWorld` is more important than complete cross-platform parity.
- If a site requires brittle scraping, prefer a clear warning plus partial support over pretending the connector is stable.
- Be explicit about blockers such as pagination, comment loading, or anti-bot behavior.

## Release Goal

A small public GitHub release is acceptable once:

- one production-usable connector exists
- one high-value experimental connector exists
- README is accurate
- limitations are documented honestly

This repo does not need to be “finished” before release. It needs to be useful and honest.
