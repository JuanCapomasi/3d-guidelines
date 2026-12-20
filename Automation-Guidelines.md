# Blender automation

[Workflow](README.md#workflow) · [Hardware](Hardware-Profiles.md) · [Validation](Validation-Guidelines.md)

## Preflight

Before changing a scene, inspect the active file and available project records. Record relevant findings in the [manifest](README.md#project-manifest).

- Confirm Blender version, renderer, color configuration, available devices, memory and current render settings against the [hardware profile](Hardware-Profiles.md).
- Inspect scene organization, collections, geometry, transforms, modifiers, existing armatures, shape keys, materials, custom properties, cameras and external dependencies.
- Locate the manifest and catalog. Check paths, missing resources, working revision and output destination. Defer asset searches until the blockout has been returned.

## Transforms

Inspect rotation, scale, origin and parent relationships before normal editing or shading. Apply only the transforms needed for the operation. Test on a copy when animation, constraints, shared data, modifiers or local coordinates depend on them. Compare the result in context before continuing.

## Efficient execution

- Read metadata first. Query only relevant catalog entries, inspect previews and consult previous search decisions before downloading or generating anything.
- Reuse tested Blender Python utilities. Extend the smallest relevant operation and cache validated intermediate results with their inputs and tool versions. Recompute when those inputs change.
- Use region renders for local adjustments and full views for milestone checks. Keep concise logs of successful settings, reusable solutions and outstanding failures.

## Recovery

1. Save a recoverable checkpoint before a destructive operation. Define what should change and how to verify it.
2. Inspect results after significant operations. On failure, capture the error, inputs and affected data. Isolate the cause before retrying.
3. Revert the failed operation or reload the last verified checkpoint. Retain successful independent work. Change the approach before retrying and rerun affected checks.
4. Record remaining failures and the last verified state. Continue independent work where possible.
