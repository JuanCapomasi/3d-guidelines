# Rendering guidelines

[Overview](README.md) · [Characters](Character-Guidelines.md) · [Environments](Environment-Guidelines.md)

## 01 — Blender setup

- Use **Blender Cycles** as the target renderer and **ACES 2.0** as the Color Management view transform. Establish exposure, look, light-path bounces and viewing conditions before judging materials, and keep them fixed across comparisons.
- Use Principled BSDF for stylized PBR. Build a representative material under neutral light and check it in context before applying the approach across the scene.

### Cycles optimization and denoising (RTX 3090 + i5-11400F)

- **Render device:** Set `Preferences > System > Cycles Render Devices` to **OptiX** with **only the RTX 3090** enabled (leave the i5-11400F unchecked to avoid CPU stalls in hybrid rendering). Set `Render Properties > Device` to **GPU Compute**.
- **VRAM and CPU prep:**
  - Disable **Use Tiling** (or use a large tile size such as `2048`) while the scene fits comfortably inside the 3090’s 24 GB VRAM; re-enable tiling only for very high-resolution or VRAM-heavy renders.
  - Enable `Performance > Final Render > Persistent Data` for multi-camera review batches and animations so meshes and BVH data stay resident in VRAM instead of rebuilding on the i5-11400F every frame.
  - Instance repeated geometry (`Alt+D` / collection instances) and use **Simplify** subdivision limits during look-dev to minimize CPU scene-preparation time before GPU handoff.
- **Denoising:**
  - **Viewport:** Use **OptiX** denoising (Albedo + Normal passes) for fastest interactive feedback.
  - **Final renders (stills and animations):** Use **OpenImageDenoise (OIDN)** with **GPU acceleration** enabled (runs on the RTX 3090), **Albedo and Normal** passes, and **Accurate** prefilter (`Fast` is acceptable for quick intermediate reviews) to preserve fine textures, normal maps and sharp stylized edges.
  - **Animations:** Enable **Animated Seed** so noise patterns vary cleanly across frames rather than creating static blotches.
- **Adaptive sampling:**
  - **Intermediate visual reviews:** Noise Threshold `0.03–0.05`, Max Samples `128–256`, Min Samples `16–32`.
  - **Final stills:** Noise Threshold `0.01–0.015`, Max Samples `512–1024`, Min Samples `32–64`.
  - **Final animations:** Noise Threshold `0.02–0.03`, Max Samples `256–512`, Min Samples `64` to prevent premature cutoff and temporal flicker in dark areas.
- **Light paths and sampling:**
  - Keep **Light Tree** enabled for scenes with multiple lights or emissive surfaces.
  - Cap **Max Bounces** to what the scene needs (baseline: Total `8–12`, Diffuse `4`, Glossy `4`, Transmission `6–8`, Volume `0` unless volumetrics are used, and **Transparent `8–16`** for layered foliage or mesh-card decals).
  - Disable **Reflective/Refractive Caustics** unless required, and set **Indirect Light Clamping** (e.g. `10.0`, leaving Direct at `0`) to suppress fireflies without crushing highlights.

### Texture sourcing

1. Begin after the model pass ([environment](README.md#environment-workflow) or [character](README.md#character-workflow)). Inventory approved resources, including maps supplied with sourced models. Group missing assets by shared requirements. Check the [local asset library](Asset-Library.md#find-and-reuse) for suitable maps, masks and decals before searching online.
2. **Search online before generating missing textures.** Check a short list of previews against the required scale, coverage, available channels and art direction. Verify usage and redistribution terms at the source before adopting an asset.
3. Test the strongest candidate on representative geometry. Download only the maps and resolution needed. Record the source, license, attribution requirements and modifications with the asset so future work can reuse it.
4. Adapt suitable results to the shared style. **Use image generation only when a completed online search yields no usable match for a missing texture or decal.** Generate only what is missing. If a search is blocked, mark the item pending and escalate before final lighting if it remains unresolved.
5. Check generated assets for unwanted lighting, seams, scale and channel alignment on the target mesh. Apply the same review to downloaded content.

## 02 — Surface response

### Material calibration

- Assemble a small representative set on geometry at the intended scale. Save matching views under neutral and preliminary lighting. Keep exposure and the ACES 2.0 view transform fixed during comparisons.
- Tune stylization, detail frequency, roughness variation, normal strength, saturation and contrast together. Compare materials side by side and at render size. Preserve their distinct responses.
- Save the approved settings and preview with the project. Compare each new batch against that baseline. Test changes to shared materials on representative users before applying them broadly.

### Material application

- Keep directional lighting, cast shadows and reflections out of base color. Interpret color maps in their source color space and scalar and normal data as Non-Color.
- Verify map conventions before tuning: Blender expects **OpenGL (+Y)** normal maps (invert the green channel on **DirectX (−Y)** normal maps) and **Roughness** maps (invert **Glossiness** maps). Check packed channel assignments before connecting them.
- Establish base color, metallic behavior and roughness under consistent lighting. Add surface relief only where it improves the read. Use the correct normal or height conversion and check the result under moving light.
- Stylize by simplifying color groups, controlling highlight width and reducing distracting surface frequencies. Preserve the differences that make materials recognizable. Match the level of detail across sourced and original assets.
- Check each channel in isolation when a material fails. Compare the full response from multiple angles. Keep occlusion separate and check for doubled shading.
- For environments, add [local decal layers](Environment-Guidelines.md#decal-pass) after the shared materials work together.

## 03 — Palette references

- Derive the palette and value hierarchy from the project references. Compare large color groups at display size under ACES 2.0 before refining local variation.
- Check the hierarchy in grayscale and in color. Adjust the material under neutral light before compensating through scene lighting.

## 04 — Lighting and atmosphere

- Establish the main light direction and contrast in Cycles. Add indirect illumination and local sources in stages, checking each contribution independently.
- Check that important forms remain distinguishable across the intended exposure range. Preserve deliberate darkness. Diagnose visibility under neutral light before changing texture contrast.
- Evaluate atmosphere, volumetrics and compositor/post effects separately. Verify light-path bounces (especially transparent bounces for layered foliage and decals) and denoising stability. Keep only changes that support the intended depth and focus.

## 05 — Camera and framing

- Establish viewpoint and perspective from the reference or intended composition. Refine framing before adjusting detail density.
- Save consistent review views (hero/overview cameras for environments; front, side and 3/4 turnaround cameras for characters). Check near and distant forms at output size and across the required camera range.

## 06 — Motion review

- For animated shots, review representative motion at playback speed and at its extremes. Check silhouette, contact, reflections and texture stability. Check loop boundaries where applicable.
- Isolate camera, lighting and object motion to identify the source of artifacts.

## Visual review loop

After each major stage, render the relevant saved views in Cycles and **inspect the images**. Successful script execution alone cannot establish visual quality.

1. Compare the overall frame and affected details with the baseline, the reference and the previous checkpoint. During blockout, judge layout alone.
2. Identify the largest remaining mismatch. Isolate its cause by toggling the relevant layer or comparing neutral and final lighting.
3. Correct the responsible layer, render again from the same view and check for regressions elsewhere. Repeat until the stage meets its objectives.
4. Save the reviewed result and update the [manifest](README.md#project-manifest). If rendering fails, inspect viewport captures. If neither is available, flag the stage as visually unverified.

## 07 — Inspection and delivery

1. Compare neutral geometry, stylized PBR under neutral light and final Cycles lighting (ACES 2.0) from the same saved views. Use viewport captures only if rendering is unavailable.
2. Inspect seams, surface response, decals (where applicable), noise/denoising artifacts and readability at final output resolution—and in motion for animated shots.
3. Keep a clean master `.blend` with optional finishing and compositor effects independently adjustable.
4. Verify resource permissions, credits and that no external textures or linked assets are missing in the final render.
5. Render final outputs to the target resolution and format, inspect the delivered images/sequences, and document any unresolved issues in the manifest.
