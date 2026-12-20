# Hardware profiles

[Preflight](Automation-Guidelines.md#preflight) · [Rendering](Rendering-Guidelines.md)

## Select a profile

- Target Blender 5.0 or later with Cycles and the ACES 2.0 view available. Inspect the actual build, color configuration, devices and available memory. Report missing capabilities before making comparisons across configurations.
- Choose a supported device. If GPU rendering is unavailable, use a supported alternative for inspection and record the difference. Keep experiments session-local and leave saved Blender preferences unchanged.
- Time a representative render and a repeat render. Record scene preparation time, render time, peak memory and visible artifacts. Change one setting at a time. Compare identical views at output resolution and adjacent frames for motion.

## RTX 3090 and i5-11400F

Use these as starting points. Retain settings that improve the measured result within the memory budget.

- Start with OptiX, GPU Compute and the RTX 3090 alone. Benchmark hybrid rendering separately if useful.
- Use instances and temporary subdivision limits during development. Restore the intended detail for final inspection. Start without tiling when memory allows. Compare tiling under memory pressure.
- Test Persistent Data for repeated views or frames. Disable it if retained data reduces memory headroom or offers little speedup.
- Try OptiX for viewport denoising and GPU OpenImageDenoise where supported for final output. Compare albedo and normal inputs with Accurate prefiltering against undenoised crops. Test animated seed on consecutive frames before adopting it.

| Pass | Noise threshold | Maximum samples | Minimum samples |
|---|---|---|---|
| Review | 0.03–0.05 | 128–256 | 16–32 |
| Still | 0.01–0.015 | 512–1024 | 32–64 |
| Animation | 0.02–0.03 | 256–512 | 64 |

Test Light Tree for complex lighting. Start with 8–12 total bounces, 4 diffuse, 4 glossy, 6–8 transmission and 8–16 transparent. Set volume depth according to the scene. Check layered transparency and indirect light against a higher-depth sample. Compare changes to caustics and indirect clamping against an unclamped reference for lost energy or highlights.
