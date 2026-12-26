# Decals and surface variation

[Environment](Environment-Guidelines.md) · [Unreal](Unreal-Guidelines.md#materials) · [Materials](Material-Guidelines.md) · [Library](Asset-Library.md)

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

- Choose the Unreal decal method to fit the surface:
  - **Material layers** (a decal projected in world space inside the receiver’s master material): use for wear that belongs to one surface, such as dust on shelves or grime across a wall. Nothing can float or flicker.
  - **Mesh decals** (thin cards with a Deferred Decal material): use for marks that sit in one place or cross several objects. Turn off shadows and Nanite on the cards.
  - **Decal actors** (Unreal’s own projection boxes): use for quick placement on flat areas. Limit the box depth so it does not print on objects behind. Not used on a finished scene yet, so test one first.
- Mesh decals can sink into Nanite walls, whose simplified surface moves slightly. Push the card toward the camera in the material by about 0.25% of its distance, between 1 and 12 mm. The mark does not visibly shift.
- Give overlapping cards slightly different heights.
- Give the whole scene one strength slider per pass, in a [parameter collection](Unreal-Guidelines.md#materials).
- Fit each projection to its receiver. Keep placement independent of base UVs and attach it to the correct moving surface. Check that transitions stay aligned when modules move.
- Use roughness-only or normal-only decals when color stays unchanged. For multilayer PBR decals, mask the affected channels independently, preserve the underlying response elsewhere and check normal blending under moving light.
- Go easy. Most first attempts are either invisible or too heavy. Judge from the review cameras, then from one close view. Leave some surfaces calm.
- Keep passes independently adjustable. Toggle each group at render size. Check borders, projection spill, depth conflicts and flicker.

## Decal library

Decals are made once and reused on every project, so they must tile or repeat cleanly. Make them in [Designer](Material-Guidelines.md#substance-3d-designer), following its [graph rules](Material-Guidelines.md#graph-rules), with a random seed and sliders for coverage, strength, color, roughness and relief.

| Kind | Repeats | Border |
|---|---|---|
| Strip | Along its length | Fades out across the width |
| Sheet | In both directions | None. Use a mask to end it |
| Stamp | Does not repeat | Empty on all four sides |

- Cover a wide range: cracks, chips, broken concrete, splinters, spills, drips, rust, dust, grime, smudges, scratches, tape, burns and marks left by removed objects.
- Pack opacity, roughness and height into one map. State the real size of each decal.
- Before release, check seams, new seeds, zero coverage and zero strength. Zero must leave the surface unchanged.
- Never overwrite a released version. Add a new one.
- Photo decals found online are mostly single marks that do not repeat. Use them as reference.

Use the shared [asset catalog](Asset-Library.md#catalog) and its version rules. Index each entry by purpose and surface compatibility. Use multiple tags when a decal serves more than one purpose.

| Group | Suggested tags |
|---|---|
| Construction and transitions | joints, adhesives, sealants, material transitions |
| Condition | damage, exposure, dirt, grime, moisture, deposits, repairs |
| Markings and finish | graphics, roughness variation, normal variation |

Record physical dimensions, available PBR channels, opacity and mask behavior, compatible projections and receivers, edge behavior and repeatability. Show the result against the same receiver with and without the decal. Include grazing light for changes visible mainly in reflection.

Follow the [texture sourcing order](Material-Guidelines.md#texture-sourcing) for missing entries. Validate overlapping layers, projection boundaries and render cost before adding a reusable variant.
