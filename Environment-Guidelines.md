# Environment and prop guidelines

[Overview](README.md) · [Environment workflow](README.md#environment-workflow) · [Unreal](Unreal-Guidelines.md) · [Characters](Character-Guidelines.md) · [Rendering](Rendering-Guidelines.md)

## 01 — Setting and composition

- Read the brief for purpose, condition, scale and visual hierarchy. Establish the intended viewpoints and any required access or movement.
- Keep the first layout rough, untextured and editable. [Hand it to the artist and stop](README.md#environment-workflow). Move the returned layout [into Unreal](Unreal-Guidelines.md#from-blockout-to-level) and follow the [environment workflow](README.md#environment-workflow) for each replacement.
- Group details by use and physical relationships. Vary density to direct attention. Check that the arrangement still communicates the intended state with effects disabled.

## 02 — Scale and modular construction

- Establish scale from a reliable reference. Validate proportions, clearances and sightlines in context.
- Build a representative section first. Agree on dimensions, origins and connection points. Test joins and boundaries before extending the kit.
- Reuse one mesh for repeated pieces in Unreal. Keep local variation independent of the shared mesh where practical.
- Set edge treatment and normals from the intended silhouette and light response. Check continuity across joined surfaces.

## 03 — Props and detail

- Establish profile, support and attachment before refining construction. Separate moving parts, set pivots and test the full range of motion in context.
- Shape deformable forms around their supports and points of tension. Check that weight and contact read from the intended views.
- Use geometry where silhouette, depth or interaction changes. Use material detail for smaller surface changes. Inspect exposed areas throughout motion.
- Place repeated assets within physical constraints. Review clusters for implausible overlap, spacing and repetition. Keep important placements editable.
- Derive detail budgets from visibility and measured render performance. Validate simplified versions separately if needed.

### Building believable props

- Collect photos of the real object from several sides first. Download any model to study its construction, whatever its license. Only [cleared models](Asset-Library.md#licenses) go in the scene.
- Model real parts: panel thickness, seams, vents that are open, knobs with a skirt and pointer, feet, handles, screws. Simple boxes with drawn faces are not acceptable, even in the background.
- Match detail to the best downloaded prop in the scene, so sourced and original pieces look like one set.
- Finish one prop completely and get the artist’s notes before making the rest.

### Model checks

Run these on every model before it leaves Blender, including downloaded ones:

- **Faces point outward.** Test by casting rays from outside. Checking each part’s volume misses open pieces.
- **No n-gons.** Triangles and quads only. Unreal and Painter split n-gons their own way, which has destroyed vents and other cutouts.
- **No splits or open ends.** Join corners of bent tubes and cap visible ends.
- **UVs** inside 0–1 for baked props, with even texel density.
- **Clean transforms, pivot and front direction** matching the placeholder.
- **Look at it in Painter and in Unreal**, not only in Blender.

### Set dressing

- Review the primary geometry first. Layer secondary forms, supporting objects, small details and surface evidence in order of visual importance. Check each layer against the intended history, use and condition of the space.
- Establish important groupings manually. Use linked instances, constrained procedural distribution or physics settling for repetition. Define support, collision and exclusion regions before distributing assets.
- Route any newly introduced asset, texture or decal needs through the same [model](README.md#environment-workflow) and [texture](Material-Guidelines.md#texture-sourcing) sourcing order.
- Power everything. Give each device a cord that reaches an outlet or power strip, hangs naturally and does not pass through its neighbors.
- Finish the building: trim, outlets, switches, pipes, ducts, vents, door hardware, signs and safety equipment make a room look real. Offer the artist a list to pick from.
- Put something simple and dim outside every window and open door.
- Review density, visual rhythm and contact from the saved views. Remove details that obscure the composition. Compare the dressed scene with the baseline before finishing.

## 04 — Atlases, markings and wear

- Follow the [shared material workflow](Material-Guidelines.md#texture-sourcing). Separate repeatable surface properties from large-scale variation and localized marks.
- Match texture scale and direction across connected surfaces. Test seams, filtering and repeated patterns on assembled sections before expanding coverage.
- Share maps where practical. Reserve independent mapping for details that must vary across instances.

### Decal pass

Use decals extensively on repeated surfaces and across transitions. Follow the [six passes and Unreal setup](Decal-Guidelines.md#decal-pass) and check the [decal library](Decal-Guidelines.md#decal-library) before sourcing new layers.

## 05 — Foliage and openwork

- Choose the representation by projected size, depth and viewing range. Preserve meaningful gaps and silhouette from all required angles.
- Test coverage, transparency and filtering in motion. Simplify where fine patterns become unstable.

## 06 — Scene inspection

- Review scale, contact, transitions and repetition from the intended viewpoints. Test required movement and interaction.
- Compare the blockout, material pass and final lighting at the same framing. Correct issues in the layer where they first appear.
- Run the [render and delivery checks](Rendering-Guidelines.md#07--inspection-and-delivery).
