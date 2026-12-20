# Handheld Anime 3D

Build stylized characters and environments in Blender using physically based rendering (PBR). Let the project references determine the visual choices. Preserve the artist’s latest edits.

## Workflow

1. Define the intended view, output, interactions and performance requirements. Identify which qualities of the reference must survive at delivery size.
2. Block out scale, composition and movement in neutral shading. Resolve silhouette and contact before adding detail.
3. Follow the [character](Character-Guidelines.md) and [environment](Environment-Guidelines.md) workflows as needed. Keep the working master editable.
4. [Source textures before generating them](Rendering-Guidelines.md#texture-sourcing). Establish a shared material response, then use a [decal pass](Environment-Guidelines.md#decal-pass) for local variation.
5. [Inspect and deliver](Rendering-Guidelines.md#07--inspection-and-delivery) under the intended viewing conditions. Revise the earliest stage responsible for any mismatch.

## Project conventions

- Use meters with +Z up, −Y forward and +X toward the character’s left. Check transforms before rigging, normal editing and export.
- Keep project-specific choices with the project. Maintain each shared rule in its subject guide and link to it elsewhere.
- Keep reference boards separate from production assets. Include only resources cleared for the intended delivery.
