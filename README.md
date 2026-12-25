# Handheld Anime 3D

Build stylized characters and environments in Blender (Cycles, ACES 2.0) using physically based rendering (PBR). Let the references guide visual decisions.

## Start here

Use Blender 5.0 or later with Cycles and ACES 2.0. Run [preflight](Automation-Guidelines.md#preflight) before editing. Read the guides relevant to the active stage.

| Stage | Guides |
|---|---|
| Setup and recovery | [Automation](Automation-Guidelines.md) · [Hardware profiles](Hardware-Profiles.md) |
| Modeling and sourcing | [Environments](Environment-Guidelines.md) · [Characters](Character-Guidelines.md) · [Asset library](Asset-Library.md) |
| Surface development | [Materials](Material-Guidelines.md) · [Substance 3D Designer](Material-Guidelines.md#substance-3d-designer) · [Decals](Decal-Guidelines.md) |
| Review and delivery | [Rendering](Rendering-Guidelines.md) · [Validation](Validation-Guidelines.md) |

## Workflow

The AI performs the production steps below. The artist takes over at the blockout handoff. Keep a [project manifest](#project-manifest) and run the [visual review loop](Rendering-Guidelines.md#visual-review-loop) after every major pass.

Follow the **Environment workflow** for scenes and props, or the **Character workflow** for standalone characters.

### Environment workflow

#### Layout and artist handoff

1. **Analyze the references.** Record the intended style, framing, scale relationships, focal hierarchy, density, material character, viewing distance and render delivery requirements. Separate visible evidence from assumptions.
2. **Build a rough blockout only.** Use simple, independently movable, untextured shapes. Establish major masses and negative space. Save the editable file and a neutral overview. Defer asset searches, detailed modeling, lighting design, materials and decals.
3. **Hand the file to the artist and stop.** Wait for the artist to reposition, reshape or add elements and return the edited scene.
4. **Resume from the returned file.** Save a recoverable copy, compare it with the blockout, and record intentional changes. Save the artist’s views (or standard overview and hero cameras if none were saved) as the new baseline.
5. **Prioritize the inventory.** Identify hero, primary, secondary, background and surface assets. Group repeated needs. Allocate effort by visual impact, interaction and projected size.
6. **Block in lighting.** Establish an editable first pass in Cycles for direction, value hierarchy and visibility. Keep a neutral inspection setup available.

#### Model sourcing

7. **Find models.** Check existing assets and the [reusable library](Asset-Library.md). Search online for each remaining distinct model. Use [candidate scoring](Asset-Library.md#candidate-scoring) against the edited layout. Record the decision. If an online search is blocked, mark the item pending and continue independent work.
8. **Build missing models.** Only after a completed search finds no suitable match, refine the corresponding placeholder using the [environment guide](Environment-Guidelines.md).
9. **Normalize and integrate.** [Prepare working copies](Asset-Library.md#prepare-and-validate) of sourced and original assets. Fit replacements to the layout’s scale, placement and silhouette. Validate one instance before propagating changes.
10. **Refine geometry.** Review the assembled scene for edge treatment, thickness, connections, contact deformation, intersections and unintended uniformity. Correct drift in the replacement assets.

#### Materials and detail

11. **Source textures and decals.** After geometry is in place, follow the [texture sourcing order](Material-Guidelines.md#texture-sourcing) across existing resources, the library and online sources. Keep useful finds as reference.
12. **Fill verified gaps.** Where a completed online search found no suitable match, make tileable materials in [Substance 3D Designer](Material-Guidelines.md#substance-3d-designer). Use image generation only for textures or decals that Designer does not suit.
13. **Calibrate stylized PBR.** Compare representative materials together under neutral and preliminary lighting using the ACES 2.0 view transform. Establish a shared standard before scaling up.
14. **Apply materials.** Check the assembled result against the calibration set. Keep shared surfaces and local overrides independently adjustable.
15. **Dress the scene.** Build [successive layers of detail](Environment-Guidelines.md#set-dressing) around the layout. Route any newly introduced asset, texture or decal needs through the same sourcing order.
16. **Complete the [decal passes](Decal-Guidelines.md#decal-pass).** Start with construction and transitions as surfaces come together. Revisit variation, wear and storytelling after dressing.

#### Finish and render

17. **Resolve pending items.** Before final lighting, escalate any items still pending due to blocked searches (request the asset from the user or get approval to build/generate a fallback).
18. **Refine lighting and atmosphere.** Compare against the preliminary setup. Preserve the focal hierarchy and intended contrast.
19. **Compare and correct.** Review the baseline and references from matching views. Resolve the highest-impact differences first.
20. **Validate and render.** Run the [delivery checks](Rendering-Guidelines.md#07--inspection-and-delivery), render the final outputs, update the manifest and return tested reusable assets to the library.

---

### Character workflow

#### Blockout and handoff

1. **Analyze the references.** Record proportions, silhouette, graphic shapes, material character, viewing distance and render delivery requirements. Separate visible evidence from assumptions.
2. **Build a rough blockout only.** Establish primary proportions and silhouette with simple untextured masses. Save the editable file and neutral turnaround views (front, side, 3/4).
3. **Hand the file to the artist and stop.** Wait for the artist to adjust proportions or forms and return the edited file.
4. **Resume from the returned file.** Save a recoverable copy, compare it with the blockout, and save the updated turnaround views as the baseline.

#### Modeling and topology

5. **Find reusable parts.** Check existing assets and the [reusable library](Asset-Library.md), then search online for missing reusable components and [score candidates](Asset-Library.md#candidate-scoring). If a search is blocked, mark the item pending and continue independent work.
6. **Build and refine character geometry.** Follow the [character guide](Character-Guidelines.md) from art direction through head, body, hair, clothing and accessories.
7. **Finalize master topology.** Clean up redundant geometry, internal faces, normals and edge flow **before** UV unwrapping, texturing or creating shape keys.

#### UVs, materials and expressions

8. **Unwrap and pack UVs.** Place seams along natural boundaries, check distortion and texel density, and pack islands.
9. **Source and calibrate materials.** Follow the [texture sourcing order](Material-Guidelines.md#texture-sourcing), establish preliminary lighting, calibrate stylized PBR under neutral and preliminary lighting (Cycles, ACES 2.0), and texture skin, hair and clothing.
10. **Build expressions.** Add facial shape keys on the finalized topology with a clean neutral Basis.

#### Finish and render

11. **Resolve pending items.** Escalate any remaining blocked-search items before final look-dev.
12. **Refine lighting and presentation.** Compare neutral, wireframe and shaded turnaround views against references.
13. **Validate and render.** Run the [delivery checks](Rendering-Guidelines.md#07--inspection-and-delivery), render the final outputs, update the manifest and return tested reusable assets to the library.

## Blocked searches

A blocked search leaves the asset pending. Continue independent work and retry when possible. If still blocked before final lighting, request the asset or explicit approval for a fallback. Asking alone does not authorize creation. Record the outcome in the manifest.

## Project manifest

Keep a short, persistent `manifest.md` (or `manifest.json`) beside the working `.blend` file. Use relative paths and link to catalog entries instead of copying their metadata. Update it at each milestone so another session can resume without repeating completed work.

- **State** — Current workflow (environment or character), stage, latest artist file, working revision, review views, open issues and next action.
- **Direction** — Reference priorities, decisions, assumptions, constraints and any intentional departures.
- **Inventory** — Stable placement IDs, priority, status, source decisions, exact [library versions](Asset-Library.md#versioning), material assignments and project-specific changes.
- **Checks** — Last inspected renders, corrections, unresolved dependencies, performance observations and recoverable checkpoints.

On resuming, compare the manifest with the latest working file and rerun only dependent passes.

## Project conventions

- **Units and axes** — Use meters with +Z up, −Y forward and +X toward the character’s left. Follow the [transform checks](Automation-Guidelines.md#transforms) before applying rotation or scale.
- **Versioning** — Keep modifiers, source geometry, material layers and placements editable. Save numbered revisions before destructive operations (e.g. `scene_v001.blend`, `scene_master.blend`, `scene_render.blend`). Keep project decisions in the manifest and shared rules in their subject guides.
- **References and clearance** — Keep reference boards separate from production assets. Include only resources cleared for the intended delivery.
