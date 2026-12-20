# Rendering guidelines

[Overview](README.md) · [Characters](Character-Guidelines.md) · [Environments](Environment-Guidelines.md)

## 01 — Blender setup

- Use **Blender Cycles** as the target renderer and **ACES 2.0** as the Color Management view transform. Establish exposure, look, light-path bounces and viewing conditions before judging materials, and keep them fixed across comparisons.
- Use Principled BSDF for stylized PBR. Build a representative material under neutral light and check it in context before applying the approach across the scene.

- Select and benchmark a [hardware profile](Hardware-Profiles.md) before production renders.

## 02 — Surface response

Follow [texture sourcing](Material-Guidelines.md#texture-sourcing), [material calibration](Material-Guidelines.md#material-calibration) and the [decal workflow](Decal-Guidelines.md#decal-pass). Keep review lighting and color management consistent across assets.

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

Run the [visual comparison and correction loop](Validation-Guidelines.md#visual-review) at every major milestone.

## 07 — Inspection and delivery

1. Compare neutral geometry, stylized PBR under neutral light and final Cycles lighting (ACES 2.0) from the same saved views. Use viewport captures only if rendering is unavailable.
2. Inspect seams, surface response, decals (where applicable), noise/denoising artifacts and readability at final output resolution—and in motion for animated shots.
3. Keep a clean master `.blend` with optional finishing and compositor effects independently adjustable.
4. Complete the [automated checks](Validation-Guidelines.md#automated-checks) and [portable delivery test](Validation-Guidelines.md#portable-delivery). Verify resource permissions and credits.
5. Render the final outputs from the verified delivery scene. Inspect them at target resolution and record unresolved issues in the manifest.
