# Handheld Anime 3D

Build stylized characters and environments in Blender using physically based rendering (PBR). Let the references guide visual decisions. The artist’s latest edits take precedence.

## Workflow

The AI performs the production steps below. The artist takes over at the blockout handoff. Keep a [project manifest](#project-manifest) and run the [visual review loop](Rendering-Guidelines.md#visual-review-loop) after every major pass.

### Layout and artist handoff

1. **Analyze the references.** Record the intended style, framing, scale relationships, focal hierarchy, density, material character, viewing distance and delivery constraints. Separate visible evidence from assumptions.
2. **Build a rough blockout only.** Use simple, independently movable, untextured shapes. Establish major masses and negative space. Save the editable file and a neutral overview. Defer asset searches, detailed modeling, lighting design, materials and decals.
3. **Hand the file to the artist and stop.** Wait for the artist to reposition, reshape or add elements and return the edited scene.
4. **Resume from the returned file.** Save a recoverable copy. Compare it with the blockout, record intentional changes and distinguish finished work from placeholders. Save the artist’s views as the new baseline.
5. **Prioritize the inventory.** Identify hero, primary, secondary, background and surface assets. Group repeated needs. Allocate effort by visual impact, interaction and projected size.
6. **Block in lighting.** Establish an editable first pass for direction, value hierarchy and visibility. Keep a neutral inspection setup available.

### Model sourcing

7. **Find models.** Check existing assets and the [reusable library](Asset-Library.md). Search online for each remaining distinct model. Evaluate fit against the edited layout, style and technical requirements. Record the decision. A blocked search leaves the item pending. Continue independent work.
8. **Build missing models.** Only after a completed search finds no suitable match, refine the corresponding placeholder using the [character](Character-Guidelines.md) or [environment](Environment-Guidelines.md) guide.
9. **Normalize and integrate.** [Prepare working copies](Asset-Library.md#prepare-and-validate) of sourced and original assets. Fit replacements to the artist’s scale, placement and silhouette. Validate one instance before propagating changes.
10. **Refine geometry.** Review the assembled scene for edge treatment, thickness, connections, contact deformation, intersections and unintended uniformity. Correct drift in the replacement assets.

### Materials and detail

11. **Source textures and decals.** After geometry is in place, follow the [texture sourcing order](Rendering-Guidelines.md#texture-sourcing) across existing resources, the library and online sources.
12. **Fill verified gaps.** Use image generation only where a completed online search found no suitable texture or decal.
13. **Calibrate stylized PBR.** Compare representative materials together under neutral and preliminary lighting. Establish a shared standard before scaling up.
14. **Apply materials.** Check the assembled result against the calibration set. Keep shared surfaces and local overrides independently adjustable.
15. **Dress the scene.** Build [successive layers of detail](Environment-Guidelines.md#set-dressing) around the artist’s layout. Route new asset needs through the same sourcing order.
16. **Complete the [decal passes](Environment-Guidelines.md#decal-pass).** Start with construction and transitions as surfaces come together. Revisit variation, wear and storytelling after dressing.

### Finish and deliver

17. **Refine lighting and atmosphere.** Compare against the preliminary setup. Preserve the focal hierarchy and intended contrast.
18. **Compare and correct.** Review the artist’s baseline and references from matching views. Resolve the highest-impact differences first.
19. **Optimize a copy.** Measure costs, address actual bottlenecks and verify visual consistency. Keep the editable master intact.
20. **Validate and deliver.** Run the [delivery checks](Rendering-Guidelines.md#07--inspection-and-delivery), update the manifest and return tested reusable assets to the library.

## Project manifest

Keep a short, persistent record beside the working scene. Use relative paths and link to catalog entries instead of copying their metadata. Update it at each milestone so another session can resume without repeating completed work.

- **State** — Current stage, latest artist file, working revision, review views, protected edits, open issues and next action.
- **Direction** — Reference priorities, decisions, assumptions, constraints and any intentional departures.
- **Inventory** — Stable placement IDs, priority, status, source decisions, exact [library versions](Asset-Library.md#catalog), material assignments and project-specific changes.
- **Checks** — Last inspected renders, corrections, unresolved dependencies, performance observations and recoverable checkpoints.

On resuming, compare the record with the latest artist file. Reconcile changed items before proceeding. Preserve unaffected work and rerun only dependent passes.

## Project conventions

- Use meters with +Z up, −Y forward and +X toward the character’s left. Check transforms before rigging, normal editing and export.
- Keep modifiers, source geometry, material layers and placements editable. Save revisions before destructive operations. Keep project decisions in the manifest and shared rules in their subject guides.
- Keep reference boards separate from production assets. Include only resources cleared for the intended delivery.
