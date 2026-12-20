# Environment and prop guidelines

[Overview](README.md) · [Environment workflow](README.md#environment-workflow) · [Characters](Character-Guidelines.md) · [Rendering](Rendering-Guidelines.md)

## 01 — Setting and composition

- Read the brief for purpose, condition, scale and visual hierarchy. Establish the intended viewpoints and any required access or movement.
- Keep the first layout rough, untextured and editable. [Hand it to the artist and stop](README.md#environment-workflow). Resume from the returned scene and follow the [environment workflow](README.md#environment-workflow) for each replacement.
- Group details by use and physical relationships. Vary density to direct attention. Check that the arrangement still communicates the intended state with effects disabled.

## 02 — Scale and modular construction

- Establish scale from a reliable reference. Validate proportions, clearances and sightlines in context.
- Build a representative section first. Agree on dimensions, origins and connection points. Test joins and boundaries before extending the kit.
- Instance shared structures. Keep local variation independent of the shared mesh where practical.
- Set edge treatment and normals from the intended silhouette and light response. Check continuity across joined surfaces.

## 03 — Props and detail

- Establish profile, support and attachment before refining construction. Separate moving parts, set pivots and test the full range of motion in context.
- Shape deformable forms around their supports and points of tension. Check that weight and contact read from the intended views.
- Use geometry where silhouette, depth or interaction changes. Use material detail for smaller surface changes. Inspect exposed areas throughout motion.
- Place repeated assets within physical constraints. Review clusters for implausible overlap, spacing and repetition. Keep important placements editable.
- Derive detail budgets from visibility and measured render performance. Validate simplified versions separately if needed.

### Set dressing

- Review the primary geometry first. Layer secondary forms, supporting objects, small details and surface evidence in order of visual importance. Check each layer against the intended history, use and condition of the space.
- Establish important groupings manually. Use linked instances, constrained procedural distribution or physics settling for repetition. Define support, collision and exclusion regions before distributing assets.
- Save seeds, controls and settled transforms so a revision can reproduce the same arrangement.
- Route any newly introduced asset, texture or decal needs through the same [model](README.md#environment-workflow) and [texture](Rendering-Guidelines.md#texture-sourcing) sourcing order.
- Review density, visual rhythm and contact from the saved views. Remove details that obscure the composition. Compare the dressed scene with the baseline before finishing.

## 04 — Atlases, markings and wear

- Follow the [shared material workflow](Rendering-Guidelines.md#texture-sourcing). Separate repeatable surface properties from large-scale variation and localized marks.
- Match texture scale and direction across connected surfaces. Test seams, filtering and repeated patterns on assembled sections before expanding coverage.
- Share maps where practical. Reserve independent mapping for details that must vary across instances.

### Decal pass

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

## 05 — Foliage and openwork

- Choose the representation by projected size, depth and viewing range. Preserve meaningful gaps and silhouette from all required angles.
- Test coverage, transparency and filtering in motion. Simplify where fine patterns become unstable.

## 06 — Scene inspection

- Review scale, contact, transitions and repetition from the intended viewpoints. Test required movement and interaction.
- Compare the blockout, material pass and final lighting at the same framing. Correct issues in the layer where they first appear.
- Run the [render and delivery checks](Rendering-Guidelines.md#07--inspection-and-delivery).
