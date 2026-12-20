# Handheld Anime 3D

Build stylized characters and environments in Blender using physically based rendering (PBR). Let the project references determine the visual choices. Preserve the artist’s latest edits.

## Workflow

1. **AI — Rough blockout only.** Use simple, untextured shapes to establish scale, framing, major masses and negative space. Keep placeholders independently movable and easy to identify. Skip asset searches, detailed modeling, materials and decals.
2. **Artist — Layout and art direction.** Hand over the editable Blender file and **stop**. Wait for the artist to reposition, reshape or add elements and return the edited scene. A completed blockout alone does not start production.
3. **AI — Models first.** Resume from the returned file. Follow the [model sourcing order](#model-sourcing) before building detailed geometry. Check replacements against the artist’s layout.
4. **AI — Textures second.** Once the geometry is in place, [search online for missing textures and decals](Rendering-Guidelines.md#texture-sourcing). Use image generation only for gaps left after that search.
5. **AI — Surface variation.** Establish stylized PBR materials, then make a [dedicated decal pass](Environment-Guidelines.md#decal-pass) across the assembled scene. Revisit repeated surfaces, damage and transitions before [final inspection](Rendering-Guidelines.md#07--inspection-and-delivery).

## Model sourcing

- Treat the returned scene as the source of truth. Preserve the artist’s work and distinguish finished assets from placeholders. Keep a recoverable copy of the layout.
- **Search online for each distinct model needed before making it from scratch.** Compare candidates with the edited shapes, proportions, style, intended use and technical requirements. Check licensing and redistribution rights at the source. Record provenance and required credits.
- Import suitable candidates separately and adapt them to the artist’s placement, scale and silhouette. If the search yields no usable match, build the detailed model from the edited placeholder using the [character](Character-Guidelines.md) or [environment](Environment-Guidelines.md) guide.
- Compare the assembled result with the returned layout from the same views. Correct drift in the replacements. If search is blocked, flag the unresolved asset and continue with other items. Apply the same rule to texture searches.

## Project conventions

- Use meters with +Z up, −Y forward and +X toward the character’s left. Check transforms before rigging, normal editing and export.
- Keep project-specific choices with the project. Maintain each shared rule in its subject guide and link to it elsewhere.
- Keep reference boards separate from production assets. Include only resources cleared for the intended delivery.
