# Hyperrealistic 3D

Build hyperrealistic characters and environments in Unreal Engine 5 using physically based rendering (PBR). **The target is always hyperrealism:** finished work should pass for a photo of the real thing. Blender is for modeling and the first blockout only. Let photos of the real subject guide visual decisions.

## Start here

Use Unreal Engine 5.9 or later and Blender 5.0 or later. Run [preflight](Automation-Guidelines.md#preflight) before editing. Read the guides relevant to the active stage.

| Stage | Guides |
|---|---|
| Setup and recovery | [Unreal](Unreal-Guidelines.md) · [Automation](Automation-Guidelines.md) · [Hardware profiles](Hardware-Profiles.md) |
| Modeling and sourcing | [Environments](Environment-Guidelines.md) · [Characters](Character-Guidelines.md) · [Asset library](Asset-Library.md) |
| Surface development | [Materials](Material-Guidelines.md) · [Designer](Material-Guidelines.md#substance-3d-designer) · [Painter](Material-Guidelines.md#substance-3d-painter) · [Photoshop](Material-Guidelines.md#photoshop) · [Decals](Decal-Guidelines.md) |
| Lighting, review and delivery | [Rendering](Rendering-Guidelines.md) · [Validation](Validation-Guidelines.md) · [Portfolio](Portfolio-Guidelines.md) |

## What happens where

| Program | Used for | Not used for |
|---|---|---|
| Blender | Rough blockout, modeling, UVs, mesh checks | Scene assembly, final materials, lighting, cameras, final renders |
| Substance 3D Designer | Tileable materials and decals | One-off prop textures |
| Substance 3D Painter | Prop textures, wear, aging | Lettering layout |
| Photoshop | Lettering, labels, dials, printed graphics | Surface wear |
| Unreal Engine 5 | The scene: layout after handoff, materials, decals, lighting, cameras, stills, video | Detailed modeling |

**The scene is never built in Blender and ported.** After the blockout is handed back, the Unreal level is the only scene file. Models go into it one at a time as they are finished. See [why](Unreal-Guidelines.md#why-there-is-no-port).

## Workflow

The AI performs the production steps below. The artist takes over at the blockout handoff and directs the look throughout. Keep a [project manifest](#project-manifest) and run the [visual review loop](Rendering-Guidelines.md#visual-review-loop) after every major pass.

Follow the **Environment workflow** for scenes and props, or the **Character workflow** for standalone characters.

### Environment workflow

#### Layout and artist handoff

1. **Analyze the references.** Record the setting, period, framing, scale relationships, focal hierarchy, density, material character, viewing distance and delivery requirements. Separate visible evidence from assumptions. Note where each reference came from, because it will need crediting.
2. **Build a rough blockout in Blender.** Use simple, independently movable, untextured shapes at real size. Give each one its own mesh, a clear name and a sensible pivot, since it will be swapped for the real model later. Save the editable file and a neutral overview. Defer asset searches, detailed modeling, lighting, materials and decals.
3. **Hand the file to the artist and stop.** Wait for the artist to reposition, reshape or add elements and return the edited scene. Ask which hero assets the artist will make, and leave those alone.
4. **Move the returned blockout into Unreal.** Save a recoverable copy and record what the artist changed. Set up the [project](Unreal-Guidelines.md#project-setup), bring the blockout in as [placeholder actors](Unreal-Guidelines.md#from-blockout-to-level), and check sizes and positions. Add the review cameras. From here on, layout changes happen in Unreal.
5. **Prioritize the inventory.** Identify hero, primary, secondary, background and surface assets. Group repeated needs. Allocate effort by visual impact, interaction and projected size.
6. **Block in lighting in Unreal.** Set exposure first, then an editable first pass for direction, value hierarchy and visibility. Keep a neutral inspection setup available.

#### Models

7. **Find models.** Check existing assets and the [reusable library](Asset-Library.md). Search online for each remaining distinct model. Use [candidate scoring](Asset-Library.md#candidate-scoring) against the edited layout and follow the [license rules](Asset-Library.md#licenses). Record the decision. If an online search is blocked, mark the item pending and continue independent work.
8. **Build missing models in Blender.** Only after a completed search finds no suitable match. Follow the [environment guide](Environment-Guidelines.md).
9. **Finish one test prop and stop.** Take one representative prop all the way through modeling, textures and Unreal. Get the artist’s notes on it before starting the rest.
10. **Bring models in as they are finished.** Pass the [model checks](Environment-Guidelines.md#model-checks), then [replace the placeholder](Unreal-Guidelines.md#bringing-in-models) in the level. Validate one instance before propagating changes.
11. **Refine geometry.** Review the assembled level for edge treatment, thickness, connections, contact, intersections and unintended uniformity. Correct the model in Blender and reimport it.

#### Materials and detail

12. **Source textures and decals.** Follow the [texture sourcing order](Material-Guidelines.md#texture-sourcing). Keep useful finds as reference.
13. **Fill verified gaps.** Where a completed online search found no suitable match, make tileable materials in [Designer](Material-Guidelines.md#substance-3d-designer) and prop textures in [Painter](Material-Guidelines.md#substance-3d-painter). Use image generation only for what these do not suit, and [log it](Material-Guidelines.md#image-generation-log).
14. **Calibrate realistic PBR in Unreal.** Compare representative materials with photos of the real surfaces and with each other under neutral and preliminary lighting with the project’s tone curve and exposure. Establish a shared standard before scaling up.
15. **Apply materials.** Build shared [master materials](Unreal-Guidelines.md#materials) and make one instance per surface. Check the assembled result against the calibration set.
16. **Dress the scene.** Build [successive layers of detail](Environment-Guidelines.md#set-dressing) around the layout. Route any newly introduced needs through the same sourcing order.
17. **Complete the [decal passes](Decal-Guidelines.md#decal-pass).** Start with construction and transitions as surfaces come together. Revisit variation, wear and storytelling after dressing.

#### Finish and render

18. **Resolve pending items.** Before final lighting, escalate any items still pending due to blocked searches (request the asset from the user or get approval to build or generate a fallback).
19. **Refine lighting and atmosphere.** Compare against the preliminary setup. Preserve the focal hierarchy and intended contrast.
20. **Compare and correct.** Review the baseline and references from matching views. Resolve the highest-impact differences first.
21. **Validate and render.** Run the [delivery checks](Rendering-Guidelines.md#07--inspection-and-delivery), render [stills and video](Rendering-Guidelines.md#05--cameras-stills-and-video), prepare the [portfolio set](Portfolio-Guidelines.md) if wanted, update the manifest and return tested reusable assets to the library.

---

### Character workflow

Model, unwrap and build expressions in Blender. Finish materials, lighting and renders in Unreal. The environment path above has been used on a full scene. **The character path into Unreal has not been tested yet**, so prove it with a simple head and one expression before committing to a full character.

#### Blockout and handoff

1. **Analyze the references.** Record real proportions, silhouette, anatomy, material character, viewing distance and delivery requirements. Separate visible evidence from assumptions.
2. **Build a rough blockout only.** Establish primary proportions and silhouette with simple untextured masses. Save the editable file and neutral turnaround views (front, side, 3/4).
3. **Hand the file to the artist and stop.** Wait for the artist to adjust proportions or forms and return the edited file.
4. **Resume from the returned file.** Save a recoverable copy, compare it with the blockout, and save the updated turnaround views as the baseline.

#### Modeling and topology

5. **Find reusable parts.** Check existing assets and the [reusable library](Asset-Library.md), then search online for missing reusable components and [score candidates](Asset-Library.md#candidate-scoring). If a search is blocked, mark the item pending and continue independent work.
6. **Build and refine character geometry.** Follow the [character guide](Character-Guidelines.md) from art direction through head, body, hair, clothing and accessories.
7. **Finalize master topology.** Clean up redundant geometry, internal faces, normals and edge flow **before** UV unwrapping, texturing or creating shape keys.

#### UVs, expressions and materials

8. **Unwrap and pack UVs.** Place seams along natural boundaries, check distortion and texel density, and pack islands.
9. **Build expressions.** Add facial shape keys on the finalized topology with a clean neutral Basis.
10. **Bring the character into Unreal.** Import it as a skeletal mesh with its shape keys as morph targets. Check scale, normals and every expression against Blender.
11. **Source and calibrate materials.** Follow the [texture sourcing order](Material-Guidelines.md#texture-sourcing), establish preliminary lighting, and calibrate skin, hair and clothing in Unreal under neutral and preliminary lighting.

#### Finish and render

12. **Resolve pending items.** Escalate any remaining blocked-search items before final look-dev.
13. **Refine lighting and presentation.** Compare neutral, wireframe and shaded turnaround views against references.
14. **Validate and render.** Run the [delivery checks](Rendering-Guidelines.md#07--inspection-and-delivery), render the final outputs, update the manifest and return tested reusable assets to the library.

## Working with the artist

- **The artist directs the look.** Stop for notes after the first finished test prop and after each major pass. Do not teach or suggest exercises unless asked.
- **Look for the artist’s edits first.** Before running anything that writes to a file or level, check whether it changed since your last save. Keep those changes.
- **Work on a copy, always from the latest.** Take the newest file from the project’s working folder, work on a copy, and put it back as a new version beside the others. Never replace a file.
- **Hand over editable sources.** With every delivery, put the current `.blend`, `.sbs`, `.spp` and layered `.psd` (live text, not flattened) in the working folder.
- **Say what was not checked.** Name anything unverified, simplified or left open.

## Blocked searches

A blocked search leaves the asset pending. Continue independent work and retry when possible. If still blocked before final lighting, request the asset or explicit approval for a fallback. Asking alone does not authorize creation. Record the outcome in the manifest.

## Project manifest

Keep a short, persistent `manifest.md` (or `manifest.json`) beside the `.uproject`. Use relative paths and link to catalog entries instead of copying their metadata. Update it at each milestone so another session can resume without repeating completed work.

- **State** — Current workflow (environment or character), stage, engine version, current level, latest artist edits, review views, open issues and next action.
- **Direction** — Reference priorities and sources, decisions, assumptions, constraints and any intentional departures.
- **Inventory** — Stable placement IDs, priority, status, source decisions, exact [library versions](Asset-Library.md#versioning), Blender source file for each mesh, material assignments and project-specific changes.
- **Checks** — Last inspected renders, corrections, unresolved dependencies, measured frame rate and recoverable checkpoints.

On resuming, compare the manifest with the latest level and rerun only dependent passes.

## Project conventions

- **Units and axes** — Model in Blender in meters with +Z up, −Y forward and +X toward the character’s left. Unreal uses centimeters. See the [axis table](Unreal-Guidelines.md#units-and-axes) and the [transform checks](Automation-Guidelines.md#transforms).
- **Versioning** — Save numbered levels before destructive operations (e.g. `L_Shop_v003`) and numbered Blender files for models (e.g. `scope_v002.blend`). Keep project decisions in the manifest and shared rules in their subject guides.
- **Short paths** — Keep projects and exports near the drive root (e.g. `D:\Projects\Shop`). FBX export and USD import have both failed on Windows from long folder paths.
- **References and clearance** — Keep reference boards separate from production assets. Include only resources cleared for the intended delivery. Replace real brand names and logos with invented ones.
