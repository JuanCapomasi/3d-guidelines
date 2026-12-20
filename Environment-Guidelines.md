# Environment and prop guidelines

[Overview](README.md) · [Characters](Character-Guidelines.md) · [Rendering](Rendering-Guidelines.md)

## 01 — Setting and composition

- Read the brief for purpose, condition, scale and visual hierarchy. Establish the intended viewpoints and any required access or movement.
- Keep the first layout rough, untextured and editable. [Hand it to the artist and stop](README.md#workflow). Resume from the returned scene and complete the [online model search](README.md#model-sourcing) for each replacement before detailing it.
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
- Derive detail budgets from visibility and measured performance. Validate simplified versions separately.

## 04 — Atlases, markings and wear

- Follow the [shared material workflow](Rendering-Guidelines.md#texture-sourcing). Separate repeatable surface properties from large-scale variation and localized marks.
- Match texture scale and direction across connected surfaces. Test seams, filtering and repeated patterns on assembled sections before expanding coverage.
- Share maps where practical. Reserve independent mapping for details that must vary across instances.

### Decal pass

**Use decals extensively throughout the scene.** Plan for multiple layers of local variation on shared materials. Review whole surfaces and the boundaries between them separately.

1. **Break repetition.** Inspect adjacent instances together. Use independently placed decals to interrupt recurring patterns and give repeated components distinct histories while retaining shared base materials.
2. **Bridge transitions.** Trace visible joins between surfaces. Use continuous or overlapping decals to connect finishes, soften abrupt changes and cover small visual gaps. Repair actual openings or broken silhouettes in the geometry first.
3. **Describe surface changes.** Use decals as the first choice for localized damage, deposits, repairs and changes in finish. Build from broad changes to smaller marks. Follow the underlying form and the cause of each change.
4. **Control the layers.** Fit projections to their receivers. Vary placement, footprint, spacing and coverage independently of the base texture. Mask only the affected PBR channels. Keep layers editable.
5. **Review coverage.** Toggle decals off and on at delivery size. Revisit any conspicuous repeats or disconnected transitions. Check for visible borders, projection spill, depth conflicts and flicker in motion. Simplify competing marks where they weaken the focal point. Consolidate costly layers while retaining editable sources.

## 05 — Foliage and openwork

- Choose the representation by projected size, depth and viewing range. Preserve meaningful gaps and silhouette from all required angles.
- Test coverage, transparency and filtering in motion. Simplify where fine patterns become unstable.

## 06 — Scene inspection

- Review scale, contact, transitions and repetition from the intended viewpoints. Test required movement and interaction.
- Compare the blockout, material pass and final lighting at the same framing. Correct issues in the layer where they first appear.
- Run the [render and delivery checks](Rendering-Guidelines.md#07--inspection-and-delivery).
