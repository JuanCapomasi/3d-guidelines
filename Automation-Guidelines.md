# Automation

[Workflow](README.md#workflow) · [Unreal](Unreal-Guidelines.md) · [Hardware](Hardware-Profiles.md) · [Validation](Validation-Guidelines.md)

## Preflight

Before changing a level or model, inspect the active file and available project records. Record relevant findings in the [manifest](README.md#project-manifest).

- Confirm the Unreal and Blender versions, [project settings](Unreal-Guidelines.md#project-setup), graphics card, free memory and render settings against the [hardware profile](Hardware-Profiles.md).
- Check whether the artist has any of the programs open, and whether files changed since the last recorded save.
- In Unreal, inspect level organization, actors, materials, lights, exposure, cameras and sequences. In Blender, inspect geometry, transforms, modifiers, armatures, shape keys and external dependencies.
- Locate the manifest and catalog. Check paths, missing resources, working revision and output destination. Defer asset searches until the blockout has been returned.

## Transforms

Inspect rotation, scale, origin and parent relationships before normal editing or shading. Apply only the transforms needed for the operation. Test on a copy when animation, constraints, shared data, modifiers or local coordinates depend on them. Compare the result in context before continuing.

## Unreal

Python inside the editor can import assets, build materials, place actors, set up lights and run renders.

- **Never rebuild the level from a script.** It wipes out hand edits. Scripts may add new items or change items they made themselves. Name and folder those clearly.
- Delete by exact type and name, never by folder alone. A light script once removed the lamp models that shared a folder with the lights.
- Imports and material edits can run headless. Movie Render Queue needs the full editor. Start it with the script, let it finish, and have the script close it.
- Keep the render queue objects in global variables. Otherwise Python can discard them, and the editor never reports that it finished.
- Settings read from an object, such as post process settings, are copies. Set the changed copy back on the object, then read it again to confirm.
- Write a short log line with a fixed prefix for each result, and search the log for it.
- Make steps repeatable: skip what already exists and update materials in place.

## Other programs

- **Blender** runs without a window for exports and checks. Use absolute output paths.
- **Designer** graphs can be edited as files, then built with `sbscooker` and `sbsrender`. Follow the [graph rules](Material-Guidelines.md#graph-rules): no Pixel Processor, and every graph stays readable and editable by hand.
- **Painter** takes Python commands when started with `--enable-remote-scripting`. Start it with a color-managed (OCIO) configuration, or scripts cannot set colors.
- **Photoshop** runs scripts through Windows automation. A file with the wrong extension, such as an EXR named `.png`, can crash it.
- Close only programs you started, by their process ID.
- Leave sign-ins, license agreements and administrator prompts to the user.

## Efficient execution

- Read metadata first. Query only relevant catalog entries, inspect previews and consult previous search decisions before downloading or generating anything.
- Reuse tested scripts. Extend the smallest relevant operation and cache validated intermediate results with their inputs and tool versions. Recompute when those inputs change.
- Use small, low-sample renders for local adjustments and full views for milestone checks. Remove old test images first so a stale one is not reviewed by mistake. Keep concise logs of successful settings, reusable solutions and outstanding failures.

## Recovery

1. Save a recoverable checkpoint before a destructive operation. Define what should change and how to verify it.
2. Inspect results after significant operations. On failure, capture the error, inputs and affected data. Isolate the cause before retrying.
3. Revert the failed operation or reload the last verified checkpoint. Retain successful independent work. Change the approach before retrying and rerun affected checks.
4. Record remaining failures and the last verified state. Continue independent work where possible.
