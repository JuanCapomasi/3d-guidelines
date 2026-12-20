# Stylized PBR materials

[Workflow](README.md#workflow) · [Library](Asset-Library.md) · [Decals](Decal-Guidelines.md) · [Rendering](Rendering-Guidelines.md)

## Texture sourcing

1. Begin after the model pass ([environment](README.md#environment-workflow) or [character](README.md#character-workflow)). Inventory approved resources, including maps supplied with sourced models. Group missing assets by shared requirements. Check the [local asset library](Asset-Library.md#find-and-reuse) for suitable maps, masks and decals before searching online.
2. **Search online before generating missing textures.** Check a short list of previews against the required scale, coverage, available channels and art direction. Verify usage and redistribution terms at the source before adopting an asset.
3. Test the strongest candidate on representative geometry. Download only the maps and resolution needed. Record the source, license, attribution requirements and modifications with the asset so future work can reuse it.
4. Adapt suitable results to the shared style. **Use image generation only when a completed online search yields no usable match for a missing texture or decal.** Generate only what is missing. For a blocked search, follow the [exception process](README.md#blocked-searches).
5. Check generated assets for unwanted lighting, seams, scale and channel alignment on the target mesh. Apply the same review to downloaded content.

## Surface response

### Material calibration

- Assemble a small representative set on geometry at the intended scale. Save matching views under neutral and preliminary lighting. Keep exposure and the ACES 2.0 view transform fixed during comparisons.
- Tune stylization, detail frequency, roughness variation, normal strength, saturation and contrast together. Compare materials side by side and at render size. Preserve their distinct responses.
- Save the approved settings and preview with the project. Compare each new batch against that baseline. Test changes to shared materials on representative surfaces before applying them broadly.

### Material application

- Keep directional lighting, cast shadows and reflections out of base color. Interpret color maps in their source color space and scalar and normal data as Non-Color.
- Verify map conventions before tuning: Blender expects **OpenGL (+Y)** normal maps (invert the green channel on **DirectX (−Y)** normal maps) and **Roughness** maps (invert **Glossiness** maps). Check packed channel assignments before connecting them.
- Establish base color, metallic behavior and roughness under consistent lighting. Add surface relief only where it improves the read. Use the correct normal or height conversion and check the result under moving light.
- Stylize by simplifying color groups, controlling highlight width and reducing distracting surface frequencies. Preserve the differences that make materials recognizable. Match the level of detail across sourced and original assets.
- Check each channel in isolation when a material fails. Compare the full response from multiple angles. Keep occlusion separate and check for doubled shading.
- For environments, add [local decal layers](Decal-Guidelines.md#decal-pass) after the shared materials work together.

## Reusable shader groups

- Search the catalog before constructing a new group. Separate coordinate control, material blending, normal blending, decal projection and stylization so each can be tested independently.
- Share reusable controls for edge treatment, deterioration and per-instance variation. Keep project-specific masks and mapping outside the shared definition.
- Document input ranges, units, defaults, channel conventions and dependencies. Verify that zero influence returns the unchanged underlying surface. Check combined layers at grazing angles and on differently scaled meshes.
- Save a neutral preview and a stress test with each tested [library version](Asset-Library.md#versioning). Compare render cost and appearance before adopting a replacement.
