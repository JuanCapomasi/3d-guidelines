# Unreal Engine 5

[Workflow](README.md#workflow) · [Rendering](Rendering-Guidelines.md) · [Materials](Material-Guidelines.md) · [Automation](Automation-Guidelines.md) · [Hardware](Hardware-Profiles.md)

The scene lives here from the moment the blockout is handed back. Notes marked **(5.9)** were measured in Unreal 5.9 on a finished interior. Check them again after an engine upgrade.

## Why there is no port

The first full environment was finished in Blender and then moved to Unreal. Everything except the meshes and texture files had to be made a second time: materials, decal layers, lights, exposure, glass and cameras. Building in Unreal from the start avoids that. In practice:

- Do not build node materials, lights, cameras or compositing in Blender for later transfer.
- Do not judge a look in Blender. Judge it in the level, under its lights and tone curve.
- Send models over one at a time as they are finished, not as a scene export.

## Project setup

Start from an empty project with these settings, and record any change in the manifest.

| Setting | Value |
|---|---|
| Graphics | DirectX 12, Shader Model 6 |
| Global illumination and reflections | Lumen, hardware ray tracing on |
| Shadows | [MegaLights](#lights), with Virtual Shadow Maps on |
| Geometry | Nanite on |
| Decals | DBuffer decals on |
| Tone curve | Standard ACES, kept fixed for the whole project |
| Auto exposure | Off. Set exposure by hand |
| Motion blur | Off by default. Turn it on per shot |
| Plugins | Python Editor Script Plugin, Editor Scripting Utilities, Movie Render Queue |

Folders: `Maps`, `Meshes`, `Materials` (with `Instances`), `Textures`, `Shots`. Prefixes: `L_` level, `SM_` mesh, `M_` master material, `MI_` instance, `T_` texture, `SEQ_` sequence. Put actors in outliner folders by purpose, such as structure, props, decals, lights and cameras.

## Units and axes

| Blender | Unreal |
|---|---|
| 1 m | 100 cm |
| (x, y, z) | (100x, −100y, 100z) |
| Front faces −Y | Front faces +Y |
| Up +Z | Up +Z |

This matched to within 1 cm across 288 objects. Check one asymmetrical object first, so a mirrored axis shows up straight away.

## From blockout to level

1. Export the returned blockout with one mesh per placeholder. Keep the names.
2. Place each one as its own actor and compare its size and position with Blender. Correct anything more than 1 cm off.
3. Give the placeholders a plain gray material. Save the review cameras in the level.
4. Tell the artist the layout now lives in Unreal. Do not import the blockout again over their edits.

Replace a placeholder by changing the mesh on the same actor, so its name, position and folder stay. This works cleanly only if the pivot and front direction match, so agree on those in the blockout.

## Bringing in models

Export from Blender as FBX, one file per mesh:

- Forward −Y, up Z, scale 1.0, unit scale applied, smoothing by face. No animation, no leaf bones.
- Apply modifiers on the export copy only. Keep the editable model.
- Keep vertex colors between 0 and 1. Values above 1 are cut off. Halve them on export and double them in the material.
- Keep material slot names. They are how materials get assigned on import.

On import:

- Import the normals from the file. Skip materials and textures, and assign project materials instead.
- Turn **Nanite on** for opaque meshes and **off** for glass and decal cards.
- Lightmap UVs are not needed with Lumen. Add collision only where something will touch the object.
- Color textures: sRGB on. Roughness, metal and masks: sRGB off, Masks compression. Normals: Normal Map compression, and flip the green channel for OpenGL maps.
- Pack occlusion, roughness and metal into one ORM texture. If there is no occlusion map, fill its channel with white.

## Materials

- **A few masters, many instances.** One finished interior needed three main masters: opaque surfaces, decal cards and glass. A sky and a screen were special cases. Use switches for optional maps.
- **Rebuild, do not bake.** Tint, saturation, roughness and wear stay as parameters. This keeps them sharp and adjustable.
- **Scene-wide sliders.** Put shared controls, such as the strength of each decal pass and the glow of lamps, in one Material Parameter Collection. Test that each slider changes the picture.
- **Real-size mapping.** For large tileable surfaces, project in world space and state how many meters one repeat covers. Neighboring pieces then line up without matching UVs.
- **Glass.** Use the Thin Translucent shading model with per-pixel surface lighting. Turn off its shadow. Turn on front-layer translucency reflections in Lumen.
- **Cutout textures** such as labels need their color extended under the transparent area, or a pale outline appears.
- Update materials in place. Deleting and remaking one breaks its links to the meshes.

## Lights

- **Exposure first.** Use one unbound post process volume with manual exposure. Every light, glowing surface and material judgment depends on it. Changing it later means redoing them.
- **Use MegaLights.** Shadow maps drew a hard dark blob on a wall from long fluorescent tubes. MegaLights gave the correct soft shadow. **(5.9)**
- **Match the source.** Use rect lights for tubes and panels, sized like the visible fixture, and spot lights for shaded lamps. The fixture mesh and its light are separate actors.
- **Glow and light are separate.** A glowing material makes the bulb look lit. The light actor does the lighting. Adjust them together.
- **Rect lights give twice their candela value (5.9).** Enter half when working from real-world numbers.
- **Standard ACES brightens the picture by 1.5× (5.9).** Correct it once, in the exposure setting.
- **Color** comes from both the light color and the temperature. Using only one of them made warm lamps white.
- **Lighting channels** keep exterior lights out of the interior and the reverse. Put window frames and door hardware on both.
- **Bounce helpers.** Set specular to 0 on fill lights so they do not appear in reflections.
- A window needs something behind it. A simple, dim exterior is enough to avoid a black void.

## Performance

- Measure the frame rate in the level with `stat unit` from every review camera, after materials and again after lighting. Record it with the resolution and settings.
- Do not call a scene “real-time” in public until that is done. Movie Render Queue output does not prove it.
- Keep the higher-quality settings in the render job, not in the project, so the editor stays responsive.

## Scripts and the editor

See [Unreal automation](Automation-Guidelines.md#unreal). The most important rule: **the level belongs to the artist, so scripts must not rebuild it.**
