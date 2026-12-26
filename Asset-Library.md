# Reusable asset library

[Workflow](README.md#workflow) · [Project manifest](README.md#project-manifest) · [Materials](Material-Guidelines.md#texture-sourcing)

Maintain a local collection across projects. Keep a searchable catalog file (`catalog.json` or `catalog.md`) at the library root so entries can be queried without loading production files. Store asset files outside the guidelines repository.

## Find and reuse

1. After the artist handoff, group equivalent needs in the project inventory. Check the current scene and approved project assets first, then the local library. Search by purpose, shape, style and technical constraints. Review previews before opening full assets.
2. Compare candidates in the layout at the intended viewing distance. Check permitted use, editability, adaptation effort and runtime cost. Prefer a compatible variant of a proven asset when it meets the brief.
3. Search online for gaps in the collection. Use previews and metadata to narrow candidates before downloading production files. Record what was checked and why a candidate failed. Reuse that decision while the requirements and available assets remain the same. Retry blocked searches and revisit rejected candidates when conditions change.
4. Follow the [environment model](README.md#environment-workflow), [character model](README.md#character-workflow) or [texture](Material-Guidelines.md#texture-sourcing) fallback only after the online search finds no usable match (or with explicit approval under [blocked searches](README.md#blocked-searches)).

## Licenses

- **Reference:** any model may be downloaded to study its shape, topology or UVs. Keep it out of the project.
- **In the scene:** CC0 only, unless the artist approves another license and its credit line. Check the license at the source before placing anything.
- Good CC0 sources so far: [Poly Haven](https://polyhaven.com) and [ambientCG](https://ambientcg.com).
- Record every asset used, with its link and any changes, in the [texture log](Material-Guidelines.md#texture-log) or the catalog.

## Candidate scoring

Check usage rights and required dependencies first. Exclude unusable candidates. Score remaining options as poor, workable or strong for silhouette, proportions, geometry, materials, style, dependency compatibility and adaptation effort. Weight the criteria by the asset’s role. Record the deciding trade-off in the inventory.

Compare adaptation cost with original construction. When every available option needs disproportionate reconstruction, record why none fits and follow the appropriate sourcing fallback.

## Catalog

Organize models, PBR materials, texture sets, decals, masks, master materials, material functions and reusable scripts by type and function. Separate incoming resources from tested entries. Keep project-specific edits in the project.

| Record | What to keep |
|---|---|
| Identity | Stable ID, version, name, type, searchable tags, preview and relative path |
| Provenance | Creator, source link or creation method, license, required credit, reuse and redistribution limits |
| Compatibility | Tested Unreal and Blender versions, dependencies, units and resource cost |
| Adaptation | Parent asset and version, modifications, exposed controls, known limits and validation status |

- Keep only relevant fields. Generate previews in Unreal from consistent views, lighting and exposure so differences are easy to compare. For surface layers, show the effect on a receiver and identify the channels affected.
- Check source identifiers and file hashes before storing duplicates. Add search aliases to the existing entry. Keep distinct variants traceable to their parent.
- Keep restricted resources within their permitted scope. Store a source pointer when retaining a reusable copy is not allowed. Check the intended use again before delivery.

## Prepare and validate

1. Preserve the original separately. Inspect unfamiliar files in isolation with automatic script execution disabled. Review scripts and dependencies before use.
2. Normalize a working copy. Check dimensions, axes, [transforms](Automation-Guidelines.md#transforms), topology, normals, UVs, texture density, material inputs and naming as applicable. Preserve functional hierarchies and modifier behavior.
3. Remove unrelated scene data from the reusable copy. Replace machine-specific paths with relative references. Expose meaningful controls and document required inputs.
4. Test the entry in a clean Unreal level with the standard [project settings](Unreal-Guidelines.md#project-setup). Verify dependencies, scale, response to lighting and supported behavior. Compare performance and appearance with the intended use. Mark unresolved entries as pending.
5. After project review, add tested reusable work back to the collection with its provenance and preview.

## Versioning

- Assign each library asset a stable ID and each release a distinct version. Record the exact versions of assets and their dependencies in the project manifest. Keep shared masters stable and store project variations as local overrides or independent copies.
- Add improvements as new versions. Retain releases referenced by existing projects. Retire superseded entries from new searches without breaking existing references.
- Test upgrades on a project copy. Review affected placements, materials, dependencies and outputs against saved views. Update the manifest only after validation. Keep the previous version available for rollback.
- Link catalog records to the [decal library](Decal-Guidelines.md#decal-library) and [reusable shaders](Material-Guidelines.md#reusable-shader-groups) where applicable.
