# Rendering guidelines

[Overview](README.md) · [Characters](Character-Guidelines.md) · [Environments](Environment-Guidelines.md)

## 01 — Blender setup

- Start in Blender EEVEE. Establish the delivery renderer, color management and viewing conditions before judging materials. Keep them consistent across comparisons.
- Use Principled BSDF for stylized PBR. Build a representative material under neutral light and check it in context before applying the approach across the scene.

### Texture sourcing

1. Begin after the [model pass](README.md#model-sourcing). Inventory approved resources, including maps supplied with sourced models. Group missing assets by shared requirements. Check the [local asset library](Asset-Library.md#find-and-reuse) for suitable maps, masks and decals before searching online.
2. **Search online before generating missing textures.** Check a short list of previews against the required scale, coverage, available channels and art direction. Verify usage and redistribution terms at the source before adopting an asset.
3. Test the strongest candidate on representative geometry. Download only the maps and resolution needed. Record the source, license, attribution requirements and modifications with the asset so future work can reuse it.
4. Adapt suitable results to the shared style. **Use image generation only when a completed online search yields no usable match for a missing texture or decal.** Generate only what is missing. A blocked search leaves the item pending.
5. Check generated assets for unwanted lighting, seams, scale and channel alignment on the target mesh. Apply the same review to downloaded content.

## 02 — Surface response

### Material calibration

- Assemble a small representative set on geometry at the intended scale. Save matching views under neutral and preliminary lighting. Keep exposure and color management fixed during comparisons.
- Tune stylization, detail frequency, roughness variation, normal strength, saturation and contrast together. Compare materials side by side and at delivery size. Preserve their distinct responses.
- Save the approved settings and preview with the project. Compare each new batch against that baseline. Test changes to shared materials on representative users before applying them broadly.

### Material application

- Keep directional lighting, cast shadows and reflections out of base color. Interpret color maps in their source color space and scalar and normal data as Non-Color. Check packed channels and normal orientation before tuning.
- Establish base color, metallic behavior and roughness under consistent lighting. Add surface relief only where it improves the read. Use the correct normal or height conversion and check the result under moving light.
- Stylize by simplifying color groups, controlling highlight width and reducing distracting surface frequencies. Preserve the differences that make materials recognizable. Match the level of detail across sourced and original assets.
- Check each channel in isolation when a material fails. Compare the full response from multiple angles. Keep occlusion separate and check for doubled shading.
- Add [local decal layers](Environment-Guidelines.md#decal-pass) after the shared materials work together.

## 03 — Palette references

- Derive the palette and value hierarchy from the project references. Compare large color groups at display size before refining local variation.
- Check the hierarchy in grayscale and in color. Adjust the material under neutral light before compensating through scene lighting.

## 04 — Lighting and atmosphere

- Establish the main light direction and contrast. Add indirect illumination and local sources in stages, checking each contribution independently.
- Check that important forms remain distinguishable across the intended exposure range. Preserve deliberate darkness. Diagnose visibility under neutral light before changing texture contrast.
- Evaluate atmosphere and effects separately. Keep only changes that support the intended depth and focus.

## 05 — Camera and framing

- Establish viewpoint and perspective from the reference or intended interaction. Refine framing before adjusting detail density.
- Save consistent review views. Check near and distant forms at output size and across the required camera range.

## 06 — Motion review

- Review representative motion at playback speed and at its extremes. Check silhouette, contact, reflections and texture stability. Check loop boundaries where applicable.
- Isolate camera, lighting and object motion to identify the source of artifacts.

## Visual review loop

After each major stage, render the relevant saved views and **inspect the images**. Successful script execution alone cannot establish visual quality.

1. Compare the overall frame and affected details with the artist’s baseline, the reference and the previous checkpoint. During blockout, judge layout alone.
2. Identify the largest remaining mismatch. Isolate its cause by toggling the relevant layer or comparing neutral and final lighting.
3. Correct the responsible layer, render again from the same view and check for regressions elsewhere. Repeat until the stage meets its objectives.
4. Save the reviewed result and update the [manifest](README.md#project-manifest). If rendering fails, inspect viewport captures. If neither is available, flag the stage as visually unverified.

## 07 — Inspection and delivery

1. Compare neutral geometry, stylized PBR under neutral light and final lighting from the same saved view. Use viewport captures if rendering is unavailable.
2. Inspect seams, surface response, decals and readability at delivery size and in motion. Test performance on the target hardware when available.
3. Keep a clean master with optional finishing effects independently adjustable.
4. Compare performance and image quality before and after optimization on the same views. Retain changes that solve a measured problem without losing important detail.
5. Verify resource permissions and credits. Pack permitted dependencies. Reopen the delivery copy without relying on the working library, check for missing resources and test required exports. Document external requirements and unresolved issues.
