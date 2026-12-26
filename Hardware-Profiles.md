# Hardware profiles

[Preflight](Automation-Guidelines.md#preflight) · [Rendering](Rendering-Guidelines.md)

## Select a profile

- Target Unreal Engine 5.9 or later with DirectX 12, Shader Model 6 and hardware ray tracing. Inspect the actual engine version, driver, graphics card and free memory. Report missing capabilities before comparing results across machines.
- If hardware ray tracing is unavailable, use Lumen’s software tracing for inspection and record the difference.
- Time a representative still and a short frame range. Record load time, render time, peak memory and visible artifacts. Change one setting at a time. Compare identical views at output resolution and adjacent frames for motion.

## RTX 3090 (24 GB), i5-11400F, 32 GB RAM

Measured on a finished interior of 288 objects with mostly 2K and 4K textures, using the [render settings](Rendering-Guidelines.md#movie-render-queue):

| Job | Time |
|---|---|
| Four stills, 1600 × 900, 32 samples | Under 1 minute |
| Ten stills, 3840 × 2160, 64 samples | About 3.5 minutes, including two editor starts |
| 600 video frames, 3840 × 2160, 16 samples | About 15 minutes |

600 frames at 4K take about 6 GB as PNG.

## Sharing the graphics card

- **One heavy job at a time.** Do not run Unreal, a Blender GPU render and an open Painter project together. Two at once filled 24 GB and stalled the machine.
- Close the Painter project before rendering. A render took 3 seconds with it closed and 46 with it open.
- Photoshop work, file preparation and CPU jobs can run beside a render. Limit their threads so the machine stays usable.
- Check whether the artist has programs open first. Never close them.
