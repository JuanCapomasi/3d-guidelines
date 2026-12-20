# Environment and prop guidelines

[Overview](README.md) · [Characters](Character-Guidelines.md) · [Rendering](Rendering-Guidelines.md)

## 01 — Setting and composition

- Read the brief for purpose, condition, scale and visual hierarchy. Establish the intended viewpoints and any required access or movement.
- Block out major masses and negative space. Check the composition at display size before subdividing it.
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

1. Review the assembled environment for visible tiling, abrupt transitions and areas that need evidence of construction, use or age.
2. Use decals as the primary way to add localized variation. Work from broad transitions to fine surface marks. Place each layer according to its cause and the condition established in the brief.
3. Fit the projection to the receiving surface. Control placement independently of the base texture. Mask only the material channels affected by each layer.
4. Vary spacing, scale and coverage while preserving direction and visual hierarchy. Leave quieter areas where additional detail would compete with the focal point.
5. Toggle the layers and compare at delivery size. Check for repeated shapes, visible borders, projection spill, depth conflicts and flicker. Consolidate costly layers after approval and retain editable sources.

## 05 — Foliage and openwork

- Choose the representation by projected size, depth and viewing range. Preserve meaningful gaps and silhouette from all required angles.
- Test coverage, transparency and filtering in motion. Simplify where fine patterns become unstable.

## 06 — Scene inspection

- Review scale, contact, transitions and repetition from the intended viewpoints. Test required movement and interaction.
- Compare the blockout, material pass and final lighting at the same framing. Correct issues in the layer where they first appear.
- Run the [render and delivery checks](Rendering-Guidelines.md#07--inspection-and-delivery).
