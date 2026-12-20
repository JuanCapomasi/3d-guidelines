# Decals and surface variation

[Environment](Environment-Guidelines.md) · [Materials](Material-Guidelines.md) · [Library](Asset-Library.md)

## Decal pass

**Use decals extensively throughout the scene.** Plan for multiple layers of local variation on shared materials. Review whole surfaces and the boundaries between them separately.

Work through the following passes as the scene develops. Match coverage to the reference. A clean surface can still benefit from construction and transition detail.

| Pass | What to inspect and change |
|---|---|
| Construction | Follow the assembly of the underlying geometry. Define joints, seals and bonds where they contribute to the construction. |
| Transition | Trace material boundaries. Bridge small visual gaps and connect adjoining finishes. Repair actual openings and silhouette errors in geometry first. |
| Variation | Compare neighboring instances. Break recognizable repeats through independent placement, scale, footprint and coverage. |
| Deterioration | Use decals first for localized damage and changes in finish. Build from broad changes to fine marks according to their cause. |
| Narrative | Connect marks across related surfaces to show how the space has been used, altered or maintained. |
| Finishing | Review the complete frame for remaining uniformity, disconnected transitions and marks that compete with the intended focus. |

- Choose the Blender Cycles decal method to fit the surface:
  - **Shader-projected decals** (empty/object-projected coordinates blended in the receiver’s node tree): preferred for multilayer PBR decals that selectively override roughness, normal or color channels without Z-fighting.
  - **Mesh-card decals** (shrinkwrapped or slightly offset cards): use for standalone markings across multiple meshes; disable Shadow ray visibility on the decal object and verify offset clearance to avoid Z-fighting, floating edges or projection spill.
- Fit each projection to its receiver. Keep placement independent of base UVs and attach it to the correct moving surface. Check that transitions stay aligned when modules move.
- Use roughness-only or normal-only decals when color stays unchanged. For multilayer PBR decals, mask the affected channels independently, preserve the underlying response elsewhere and check normal blending under moving light.
- Keep passes independently adjustable. Toggle each group at render size. Check borders, projection spill, depth conflicts and flicker.

## Decal library

Use the shared [asset catalog](Asset-Library.md#catalog) and its version rules. Index each entry by purpose and surface compatibility. Use multiple tags when a decal serves more than one purpose.

| Group | Suggested tags |
|---|---|
| Construction and transitions | joints, adhesives, sealants, material transitions |
| Condition | damage, exposure, dirt, grime, moisture, deposits, repairs |
| Markings and finish | graphics, roughness variation, normal variation |

Record physical dimensions, available PBR channels, opacity and mask behavior, compatible projections and receivers, edge behavior and repeatability. Show the result against the same receiver with and without the decal. Include grazing light for changes visible mainly in reflection.

Follow the [texture sourcing order](Material-Guidelines.md#texture-sourcing) for missing entries. Validate overlapping layers, projection boundaries and render cost before adding a reusable variant.
