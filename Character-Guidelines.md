# Character modeling guidelines

[Overview](README.md) · [Character workflow](README.md#character-workflow) · [Environments](Environment-Guidelines.md) · [Unreal](Unreal-Guidelines.md) · [Rendering](Rendering-Guidelines.md)

Apply detailed modeling steps after the [artist handoff and reusable-part search](README.md#character-workflow). Use the sections relevant to the design. Model in Blender and finish materials, lighting and renders in Unreal. Keep the character master editable and finalize topology before UV mapping, texturing or shape keys.

## 01 — General art direction

- Identify the real proportions, silhouette and anatomy that establish identity. Resolve them in neutral shading before refining surfaces.
- Aim for hyperrealism. Work from photos of real people, animals and clothing.
- Use [realistic PBR](Material-Guidelines.md#surface-response) consistently across the character and environment.

## 02 — Facial structure and proportions

- Establish facial landmarks and their depth relationships from the references. Compare the front, profile and intermediate views before adding detail.
- Check the face at the intended viewing distance and preserve deliberate asymmetry.

## 03 — Facial topology and edge flow

- Route loops around facial features. Match density to curvature and expression range. Use triangles where they improve flow without distorting the surface.
- Test the neutral mesh and expression extremes under moving light. Resolve pinching in the geometry before adjusting normals.

## 04 — Eyes and eye sockets

- Construct the socket and visible eye surfaces together. Fit the lids to the eye and maintain continuous contact through motion.
- Check gaze, lid coverage and highlights from the intended views. Verify that moving surfaces stay within their mapped regions.

## 05 — Eyelashes and eyebrows

- Define the shapes from the expression design. Fit them to the facial surface and keep their transforms and attachments clean.
- Check their silhouette and separation through the full expression range.

## 06 — Mouth and oral cavity

- Build the oral cavity and its moving parts in the master. Fit the dental arches together before refining individual forms.
- Check closure, bite alignment and tongue clearance through the required poses. Inspect the interior from every view exposed by animation or expressions.

## 07 — Body structure and proportions

- Establish proportions and weight distribution before adding anatomical detail. Compare landmarks across views and verify balance in the intended poses.

### Animals and nonhuman anatomy

- Derive structure and movement from the subject reference. Check attachments, articulation and weight-bearing contact across the pose range.

## 08 — Body topology

- Route loops with the underlying volumes. Allocate geometry according to curvature and silhouette.
- Correct volume loss and intersections before refining surface detail.

## 09 — Hands and fingers

- Block out the palm and finger proportions together. Establish joint placement and bending direction before refining surface features.
- Test articulation and contact with any interaction geometry. Inspect occluded contact areas as well as the visible silhouette.

## 10 — Feet and toes

- Establish support, proportions and joint placement. Refine the visible anatomy after verifying contact and balance.
- Check the fit of any surrounding geometry through the full range of motion.

## 11 — Hair modeling

- Block out the overall volume and directional flow. Divide it into readable masses before refining individual locks.
- Preserve separation and curvature at render size. Check clearance against the surrounding geometry.

## 12 — Clothing and fabric

- Fit separate garment layers over the body. Establish construction, thickness and clearance before adding folds.
- Trace tension, compression and gravity through the underlying pose. Model folds that change the silhouette or depth. Check layering and contact.

## 13 — Accessories and decorative details

- Establish attachment, scale and function before adding detail. Separate moving parts and test their pivots, reach and clearance.
- Check contact and weight in the intended poses. Allocate geometry according to silhouette and interaction.

## 14 — Fake depth and end caps

- Decide how much interior depth is visible across the required views and poses. Use a recessed closure where the interior stays obscured. Model visible structure where depth affects the result.
- Check openings for exposed edges, shading breaks and unintended gaps.

## 15 — General topology and mesh cleanup

- Finalize master topology **before** UV unwrapping, texturing or shape keys so downstream data is not invalidated.
- Prioritize silhouette and curvature. Remove redundant geometry and unintended internal surfaces. Check normals, smoothing and mesh integrity with the [model checks](Environment-Guidelines.md#model-checks).
- If simplified versions are needed later, create them on a separate copy after the master is complete and compare them against the master at intended viewing distances.

## 16 — UV mapping and packing

- Place seams along natural boundaries. Check distortion, orientation and continuity before packing.
- Share atlas space and stack islands only where surface information can be shared. Keep unique regions independently editable. Validate padding and filtering at render size.

### Texture resolution

- Allocate resolution by projected size, visible detail and render quality. Test on the assembled character and increase resolution only where it improves the result.

## 17 — Realistic PBR and shading

- Follow the shared [sourcing workflow](Material-Guidelines.md#texture-sourcing) and [surface response guidelines](Material-Guidelines.md#surface-response).
- Give each surface the fine detail and natural variation seen in photos. Check the result under changing light and across poses, at close and wide views.

## 18 — Skin and anatomical texturing

- Establish coherent coloration across connected surfaces. Align local variations with the design and underlying forms.
- Check that shading preserves the intended facial planes. Inspect seams and markings across lighting changes.

## 19 — Hair texturing

- Align mapping and surface direction with the modeled flow. Group reflections across the main volumes and tune roughness to preserve their separation.
- Move the light and camera independently to check that highlights follow the form without breaking into distracting detail.

## 20 — Clothing and material texturing

- Establish distinct material responses before layering patterns and wear. Fit texture direction to garment construction.
- Check continuity, scale and filtering across panels. Reduce detail where overlapping patterns obscure the pose.

## 21 — Facial expressions and shape keys

- Build shape keys only after master topology is finalized. Preserve a neutral Basis.
- Support independent and combined expressions. Coordinate related facial structures and allow intentional asymmetry.
- Test the full control range and combined expressions for clipping, volume loss and changes in identity.
- Import shape keys into Unreal as morph targets and compare each one with Blender.

## 22 — Scene organization and workflow

- Save recoverable revisions before major changes and keep modifiers editable where practical.
- Name and group related data consistently. [Check transforms](Automation-Guidelines.md#transforms) and verify dependencies before final rendering.
- Track the character master, linked resources and local overrides in the [project manifest](README.md#project-manifest).

## 23 — Quality assurance and final validation

- Compare the character against the references in neutral, wireframe and shaded turnaround views. Verify silhouette, UVs, normals and material continuity.
- Test expressions, contacts and framing in the target lighting conditions. Finish with the [render and delivery checks](Rendering-Guidelines.md#07--inspection-and-delivery).
