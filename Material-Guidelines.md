# Realistic PBR materials

[Workflow](README.md#workflow) · [Unreal](Unreal-Guidelines.md#materials) · [Designer](#substance-3d-designer) · [Painter](#substance-3d-painter) · [Photoshop](#photoshop) · [Library](Asset-Library.md) · [Decals](Decal-Guidelines.md) · [Rendering](Rendering-Guidelines.md)

## Texture sourcing

1. Begin after the model pass ([environment](README.md#environment-workflow) or [character](README.md#character-workflow)). Inventory approved resources, including maps supplied with sourced models. Group missing assets by shared requirements. Check the [local asset library](Asset-Library.md#find-and-reuse) for suitable maps, masks and decals before searching online.
2. **Search online before making or generating missing textures.** Collect real-world references along the way. Check a short list of previews against the required scale, coverage, available channels and art direction. Verify usage and redistribution terms at the source before adopting an asset.
3. Test the strongest candidate on representative geometry. Download only the maps and resolution needed. Record the source, license, attribution requirements and modifications with the asset so future work can reuse it.
4. Match suitable results to the realism, scale and condition of the scene. **When nothing fits, make tileable materials in [Substance 3D Designer](#substance-3d-designer)**, using the closest finds as reference. **Use image generation only when a completed online search yields no usable match and Designer does not suit the missing texture or decal.** Generate only what is missing. For a blocked search, follow the [exception process](README.md#blocked-searches).
5. Check generated assets for unwanted lighting, seams, scale and channel alignment on the target mesh. Apply the same review to downloaded content.
6. Match sourced props to the scene. Downloaded models that arrive clean need the same age and wear as everything around them.

### Image generation log

Keep an `image_generation_log.md` in the project folder. The artist uses it to review generated textures, so update it in the same session an image is made.

- List every generated image used for a texture, with its date, file, tool, full prompt, where it is used, later edits and review status.
- Keep each generated image as its own file.
- Log image generation only. Other textures do not go in this file. Their source and license belong in the [library catalog](Asset-Library.md#catalog).

Do not draw prop faces or labels with plain scripts. They look flat. Use Painter and Photoshop.

## Substance 3D Designer

Pointers for where materials get made and where the files go. How to build each one is up to the artist.

- **Use it for** tileable surfaces such as wood paneling, floor tile, concrete, plaster, metal and fabric. Leave one-off details such as stains, posters, large scratches and nail holes to [decals](Decal-Guidelines.md#decal-pass).
- **Search first.** Look online for textures and photo references, and compare them with the art direction. Use a good match as is. Otherwise, bring the best references into Designer.
- **Start from the latest.** Grab the newest `.sbs` from the project’s working folder, since older copies may sit elsewhere. Save open work first so nothing recent is left out.
- **Work on a copy.** Leave the original alone. When the copy is ready, put it back in the working folder as a new version (e.g. `checker_floor_v2.sbs`), without replacing anything.
- **Think in real sizes.** Decide how many meters one repeat covers and note it with the material, so it can be scaled correctly in Unreal.
- **Expose a few sliders** for what is likely to change, such as wear, dirt, color or roughness. Keep the approved look as the default.
- **Try it in a copy of the level**, under its own cameras and lights, before calling it done. The Designer preview alone can mislead.

### Graph rules

**The Pixel Processor node is banned.** Do not use it in any new graph, including graphs written by AI or scripts. If a look seems to need it, find a way with standard nodes or ask the artist.

Every graph must be:

- **Human readable.** Build with standard Designer nodes, laid out left to right. Put each part in a named frame, such as planks, paint or dirt, and add a comment where a step is not obvious.
- **Editable.** The artist can change any part in Designer by hand, using node settings and exposed sliders, without reading or writing code.
- **Reproducible.** The artist can rebuild the graph from what it shows. The `.sbs` stands on its own and never depends on a script to be understood or changed.

### Exports and checks

| Export | Use it for |
|---|---|
| `.sbs` | Editable source. Always keep it. |
| PNG maps (base color, roughness, normal, height) | Unreal. This is the tested route. 2K suits most surfaces. Use 4K for large or close ones. |
| `.sbsar` | Programs with a Substance plugin, with the sliders available. Not yet tested in Unreal here. |

- Export normals as OpenGL and follow the [map conventions](#material-application) when connecting them.
- AI and scripts can edit a copy of the `.sbs` within the [graph rules](#graph-rules), then build and render it with Designer’s `sbscooker` and `sbsrender`. Open the result in Designer before treating it as final.
- Test every slider at both ends, and a few random seeds, before calling a graph finished. Check seams by measuring across the tile edge, not by eye.
- Noise often covers a narrow range, so marks built from it can come out almost invisible. Stretch it to the full range first.

## Substance 3D Painter

Use it for props and one-off pieces. Look at every model here as well as in Blender, since it shows flipped faces and broken cutouts clearly.

1. Prepare an export copy: UVs inside 0–1, one named texture set per material, no leftover user materials.
2. Create the project, bake, **save, close and reopen it**, and only then set colors. In a project that has not been reopened, scripted colors come out too bright.
3. Build paint, metal and plastic as separate layers. Add edge wear, dirt and dust with Painter’s masks and grunge maps.
4. Keep dark plastics dark. Use hand polish and dust to change roughness more than color.
5. Export, then check one map’s color against the value that was set.

- **Worn lettering:** put an inverted grunge, set to Multiply, inside the lettering’s mask. The letters themselves wear away. Keep them readable.
- **Match wear to use.** Handles, switches and edges wear first. Dirt collects in corners. Go light on screens, displays and grilles, which clog quickly.
- **Match wear to material.** Straight scratches make galvanized metal look brushed. Painted wood wears to wood, not metal.
- When repainting a downloaded prop, keep its original normal map and any transparency used for holes. Painter’s export changes both.
- If two material slots share a texture, bake for both.
- Keep texel density similar on neighboring props, and raise it for anything seen up close.

## Photoshop

Use it for lettering, dials, labels, printed sheets and screens. Export the artwork as a mask or map for Painter.

- Keep text live and layers named, and deliver the PSD.
- Invent brand names, models and wording. Check downloaded textures for real logos in every map, including metal and roughness.
- When scripting, create each text layer with one ActionManager call and pause history. Twenty labels took 1.3 seconds this way and 12.4 with ordinary text commands. Draw all lines of a layer as one path.

## Surface response

### Material calibration

- Assemble a small representative set on geometry at the intended scale. Save matching views in Unreal under neutral and preliminary lighting. Keep exposure and the tone curve fixed during comparisons.
- Compare each material with photos of the real surface at the same scale. Tune detail frequency, roughness variation, normal strength, saturation and contrast together. Then compare materials side by side and at render size. Preserve their distinct responses.
- Save the approved settings and preview with the project. Compare each new batch against that baseline. Test changes to shared materials on representative surfaces before applying them broadly.

### Material application

- Keep directional lighting, cast shadows and reflections out of base color. Import color maps as sRGB. Import roughness, metal, mask and normal maps with sRGB off.
- Verify map conventions before tuning. Library normals are kept as **OpenGL (+Y)**. Unreal expects **DirectX (−Y)**, so flip the green channel on import. Use **Roughness** maps (invert **Glossiness** maps). Check packed channel assignments before connecting them.
- Establish base color, metallic behavior and roughness under consistent lighting. Add surface relief only where it improves the read. Use the correct normal or height conversion and check the result under moving light.
- Aim for hyperrealism. Keep the fine grain, uneven wear, dirt and restrained color of the real surface. Avoid flat color areas, hard-edged shapes, detail that repeats too evenly, oversized detail and plastic sheen. Match the level of detail across sourced and original assets.
- Check each channel in isolation when a material fails. Compare the full response from multiple angles. Keep occlusion separate and check for doubled shading.
- For environments, add [local decal layers](Decal-Guidelines.md#decal-pass) after the shared materials work together.

## Reusable shader groups

In Unreal these are material functions, master materials and parameter collections.

- Search the catalog before constructing a new one. Separate coordinate control, material blending, normal blending and decal projection so each can be tested independently.
- Share reusable controls for edge treatment, deterioration and per-instance variation. Keep project-specific masks and mapping outside the shared definition.
- Document input ranges, units, defaults, channel conventions and dependencies. Verify that zero influence returns the unchanged underlying surface. Check combined layers at grazing angles and on differently scaled meshes.
- Save a neutral preview and a stress test with each tested [library version](Asset-Library.md#versioning). Compare render cost and appearance before adopting a replacement.
