# Reusable asset library

[Workflow](README.md#workflow) · [Project manifest](README.md#project-manifest) · [Materials](Rendering-Guidelines.md#texture-sourcing)

Maintain a local collection across projects. Keep the catalog searchable without loading production files. Store asset files outside the guidelines repository.

## Find and reuse

1. After the artist handoff, group equivalent needs in the project inventory. Check the current scene and approved project assets first, then the local library. Search by purpose, shape, style and technical constraints. Review previews before opening full assets.
2. Compare candidates in the artist’s layout at the intended viewing distance. Check permitted use, editability, adaptation effort and runtime cost. Prefer a compatible variant of a proven asset when it meets the brief.
3. Search online for gaps in the collection. Use previews and metadata to narrow candidates before downloading production files. Record what was checked and why a candidate failed. Reuse that decision while the requirements and available assets remain the same. Retry blocked searches and revisit rejected candidates when conditions change.
4. Follow the [model](README.md#model-sourcing) or [texture](Rendering-Guidelines.md#texture-sourcing) fallback only after the online search finds no usable match.

## Catalog

Organize models, PBR materials, texture sets, decals, masks, shader groups, Geometry Nodes setups and reusable scripts by type and function. Separate incoming resources from tested entries. Keep project-specific edits in the project.

| Record | What to keep |
|---|---|
| Identity | Stable ID, version, name, type, searchable tags, preview and relative path |
| Provenance | Creator, source link or creation method, license, required credit, reuse and redistribution limits |
| Compatibility | Tested Blender version, renderer where relevant, dependencies, units and resource cost |
| Adaptation | Parent asset and version, modifications, exposed controls, known limits and validation status |

- Keep only relevant fields. Generate previews from consistent views and lighting so differences are easy to compare. For surface layers, show the effect on a receiver and identify the channels affected.
- Check source identifiers and file hashes before storing duplicates. Add search aliases to the existing entry. Keep distinct variants traceable to their parent.
- Keep restricted resources within their permitted scope. Store a source pointer when retaining a reusable copy is not allowed. Check the intended use again before delivery.

## Prepare and validate

1. Preserve the original separately. Inspect unfamiliar files in isolation with automatic script execution disabled. Review scripts and dependencies before use.
2. Normalize a working copy. Check dimensions, axes, transforms, origins, topology, normals, UVs, texture density, material inputs and naming as applicable. Preserve functional hierarchies, rigs and modifier behavior.
3. Remove unrelated scene data from the reusable copy. Replace machine-specific paths with portable references. Expose meaningful controls and document required inputs.
4. Test the entry in a clean scene. Verify dependencies, scale, response to lighting and supported behavior. Compare performance and appearance with the intended use. Mark unresolved entries as pending.
5. After project review, add tested reusable work back to the collection with its provenance and preview. Keep artist-specific work private to the project unless cleared for reuse.

## Protect existing work

- Record the exact library version used by each project. Keep shared masters stable. Use instances for common changes and local overrides or independent copies for unique edits.
- Publish improvements as new local versions. Keep versions referenced by existing projects available. Test upgrades on a copy and compare against saved views before adopting them.
- For repeated builds, match stable asset and placement IDs. Update only affected components. Preserve artist overrides, deliberate deletions and hand-placed details. Running the same build twice should produce no duplicates.
- When a dependency changes, review affected placements, materials and exports. Retire superseded entries from new searches without breaking older scenes.
