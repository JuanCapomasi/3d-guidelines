# Validation and portable delivery

[Workflow](README.md#workflow) · [Rendering](Rendering-Guidelines.md) · [Recovery](Automation-Guidelines.md#recovery)

## Visual review

After each major stage, render the saved views with [Movie Render Queue](Rendering-Guidelines.md#movie-render-queue) and inspect the images. During modeling, use quick neutral renders from Blender. Mark the stage visually unverified if neither is available.

1. Compare the reference, current baseline and previous checkpoint at matching framing and scale. During blockout, evaluate only composition, perspective, silhouette, proportions and spatial density.
2. As the scene develops, compare value distribution, color relationships, material response, surface complexity, lighting, atmospheric depth and overall cohesion.
3. Address the most visible mismatch first. Isolate the responsible layer, correct it and recheck the same view. Inspect the full frame for regressions after local changes.
4. Save the comparison, result and remaining differences in the manifest. Repeat until the stage objectives are met or a specific issue prevents verification.

## Automated checks

Run relevant checks on the working copy after integration and on the delivery copy before final rendering. Report each check as passed, failed, requiring review or untested. Include the affected data, evidence, severity and corrective action.

- Resolve dependencies and flag missing textures, libraries and caches. Compare map color spaces with known channel metadata.
- Run the [model checks](Environment-Guidelines.md#model-checks) on every mesh.
- Compare the level with the last version: list what was added, changed, moved or removed. Anything not intended is a fault.
- Search the Unreal log for missing assets, material errors and shader failures.
- Measure the frame rate from the review cameras. See [performance](Unreal-Guidelines.md#performance).
- Check mesh validity and degenerate geometry. Report duplicate material candidates, unused resources and unexpectedly dense geometry for review.
- Flag potential UV conflicts, unsupported objects, intersections and material inconsistencies. Confirm intent visually before making changes. Shared UVs, intentional overlaps and similar materials can be valid.
- Correct confirmed defects and rerun affected checks. Store a concise report with the project. Keep skipped tests visible.

## Portable delivery

1. Save a separate delivery copy. Inventory direct and nested dependencies, verify redistribution terms and include required credits.
2. Keep everything the level uses inside the project’s `Content` folder, and deliver it with the `.uproject` and the `Config` folder. Gather the editable `.blend`, `.sbs`, `.spp` and `.psd` sources beside the project. Leave out `Saved`, `Intermediate` and `DerivedDataCache`, which Unreal makes again, after moving any renders out of `Saved`.
3. Move a copy of the package to a separate test location. Open it in Unreal without access to the working library. Audit resolved paths for accidental links outside the package, including absolute paths that still work on the production machine.
4. Check missing files and render representative views or frames. Compare with the verified master and test requested exports. Correct failures and repeat the test.
5. Document required software and any dependency that cannot be bundled. If independent reopening was not tested or still requires missing resources, mark portability unverified or incomplete in the delivery report.
