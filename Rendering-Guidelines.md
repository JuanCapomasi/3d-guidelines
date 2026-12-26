# Rendering guidelines

[Overview](README.md) · [Unreal](Unreal-Guidelines.md) · [Characters](Character-Guidelines.md) · [Environments](Environment-Guidelines.md) · [Portfolio](Portfolio-Guidelines.md)

## 01 — Setup

- **Unreal Engine 5** with Lumen is the target renderer. Use the [project settings](Unreal-Guidelines.md#project-setup) and keep the tone curve and exposure fixed across comparisons.
- Judge the look from **Movie Render Queue** images. The viewport and high-resolution screenshots differ in noise and edge smoothing.
- Use Blender only for quick neutral or wireframe pictures of a model.
- Select and benchmark a [hardware profile](Hardware-Profiles.md) before production renders.

## 02 — Surface response

Follow [texture sourcing](Material-Guidelines.md#texture-sourcing), [material calibration](Material-Guidelines.md#material-calibration) and the [decal workflow](Decal-Guidelines.md#decal-pass). Keep review lighting and color management consistent across assets.

## 03 — Palette references

- Derive the palette and value hierarchy from the project references. Measure average colors of the large surfaces in the reference and compare them with the same surfaces in the render.
- Check the hierarchy in grayscale and in color. Adjust the material under neutral light before compensating through scene lighting.

## 04 — Lighting and atmosphere

- Set [exposure](Unreal-Guidelines.md#lights) first. Then establish the main light direction and contrast. Add local sources in stages, checking each contribution on its own.
- Check that important forms remain distinguishable. Preserve deliberate darkness. Diagnose visibility under neutral light before changing texture contrast.
- Look at walls and floors for shadow shapes with no visible cause. Trace each one to its light before accepting it.
- Evaluate atmosphere, volumetrics and post effects separately. Keep only changes that support the intended depth and focus.

## 05 — Cameras, stills and video

### Cameras

- Establish viewpoint and perspective from the reference or intended composition. Refine framing before adjusting detail density.
- Keep the review cameras in the level (hero and overview for environments; front, side and 3/4 for characters). Give each extra still its own sequence, with a camera that exists only in that sequence, so the level stays unchanged.
- Use a cine camera with a 36 mm wide sensor. For portrait stills, change the sensor shape to match the picture instead of cropping.
- Focus by hand on the subject. Around f/4 suits close-ups and f/5.6 suits wider views.

### Movie Render Queue

| Setting | Review | 4K still | 4K video |
|---|---|---|---|
| Temporal samples | 8–16 | 64 | 16 |
| Spatial samples | 1 | 1 | 1 |
| Anti-aliasing | Overridden to None, samples do the work | same | same |
| Warm-up frames | 48 | 48 | 48 |

Set these in the job’s console variables. They gave clean stills and video **(5.9)**:

| Variable | Value |
|---|---|
| `r.TextureStreaming` | 0 |
| `r.MegaLights.EnableForProject` | 1 |
| `r.MegaLights.NumSamplesPerPixel` | 16 |
| `r.MegaLights.DownsampleMode` | 0 |
| `r.RayTracing.Nanite.Mode` | 1 |
| `r.Lumen.ScreenProbeGather.DownsampleFactor` | 8 |
| `r.Lumen.ScreenProbeGather.TracingOctahedronResolution` | 16 |
| `r.Lumen.Reflections.DownsampleFactor` | 1 |

Save PNG for review and web. Save linear EXR as well when the images will be graded.

### Fly-throughs

- Plan a few key positions with a time, a position and a look-at point. Join them with a smooth curve. End slowly on the hero prop.
- Test the path before rendering: keep it at least 25 cm from any object and turn at about 20° per second or less.
- Preview one frame per second at low resolution. Get the move approved at 1080p before rendering 4K.
- Render frames as PNG, then encode. Never render straight to video, so a stopped render can continue.
- Confirm the frame count, then check the finished video for sudden brightness changes and flicker. Look at any flagged frames. Watch it once at full speed.

## Visual review loop

Run the [visual comparison and correction loop](Validation-Guidelines.md#visual-review) at every major milestone.

## 06 — Motion review

- For animated shots, review representative motion at playback speed and at its extremes. Check silhouette, contact, reflections and texture stability. Check loop boundaries where applicable.
- Isolate camera, lighting and object motion to identify the source of artifacts.

## 07 — Inspection and delivery

1. Compare neutral geometry, materials under neutral light and final lighting from the same saved views, all from Movie Render Queue.
2. Inspect seams, surface response, decals (where applicable), noise and readability at final output resolution, and in motion for animated shots.
3. Keep a clean master level with post effects independently adjustable.
4. Complete the [automated checks](Validation-Guidelines.md#automated-checks) and [portable delivery test](Validation-Guidelines.md#portable-delivery). Verify resource permissions and credits.
5. Render the final outputs from the verified level. Inspect them at target resolution and record unresolved issues in the manifest. If a fix changes shared settings, render every final image again so the set matches.
