# Character modeling guidelines

[Overview](README.md) · [Environments](Environment-Guidelines.md) · [Rendering](Rendering-Guidelines.md)

Apply detailed modeling steps after the [artist handoff and model search](README.md#workflow). Use the sections relevant to the design. Keep the character master editable and build levels of detail separately.

## 01 — Fake depth and end caps

- Decide how much interior depth is visible across the required views and poses. Use a recessed closure where the interior stays obscured. Model visible structure where depth affects the result.
- Check the opening in motion for exposed edges, shading breaks and unintended gaps.

## 02 — General art direction

- Identify the proportions, silhouette and graphic shapes that establish identity. Resolve them in neutral shading before refining surfaces.
- Use [stylized PBR](Rendering-Guidelines.md#02--surface-response) consistently across the character and environment.

## 03 — Facial structure and proportions

- Establish facial landmarks and their depth relationships from the references. Compare the front, profile and intermediate views before adding detail.
- Check the face at the intended viewing distance and preserve deliberate asymmetry.

## 04 — Facial topology and edge flow

- Route loops around deforming features. Match density to curvature and expression range. Use triangles where they improve flow without disrupting deformation.
- Test the neutral mesh and expression extremes under moving light. Resolve pinching in the geometry before adjusting normals.

## 05 — Eyes and eye sockets

- Construct the socket and visible eye surfaces together. Fit the lids to the eye and maintain continuous contact through motion.
- Check gaze, lid coverage and highlights from the intended views. Verify that moving surfaces stay within their mapped regions.

## 06 — Eyelashes and eyebrows

- Define the shapes from the expression design. Fit them to the facial surface and bind them to the relevant controls.
- Check their silhouette and separation through the full expression range.

## 07 — Mouth and oral cavity

- Build the oral cavity and its moving parts in the master. Fit the dental arches together before refining individual forms.
- Check closure, bite alignment and tongue clearance through the required poses. Inspect the interior from every view exposed by animation.

## 08 — Body structure and proportions

- Establish proportions and weight distribution before adding anatomical detail. Compare landmarks across views and verify balance in the intended poses.

### Animals and nonhuman anatomy

- Derive structure and movement from the subject reference. Check attachments, articulation and weight-bearing contact across the pose range.

## 09 — Body topology and deformation

- Route loops with the underlying volumes and joint motion. Allocate geometry according to compression, stretch and the required silhouette.
- Compare topology and weights under the same poses using the target skinning method. Correct volume loss and intersections before refining detail.

## 10 — Hands and fingers

- Block out the palm and finger proportions together. Establish joint placement and bending direction before refining surface features.
- Test articulation and contact with the actual interaction geometry. Inspect occluded contact areas as well as the visible silhouette.

## 11 — Feet and toes

- Establish support, proportions and joint placement. Refine the visible anatomy after verifying contact and balance.
- Check the fit of any surrounding geometry through the full range of motion.

## 12 — Hair modeling

- Block out the overall volume and directional flow. Divide it into readable masses before refining individual locks.
- Preserve separation and curvature at delivery size. Test movement against the surrounding geometry.

## 13 — Clothing and fabric

- Fit separate garment layers over the body. Establish construction, thickness and clearance before adding folds.
- Trace tension, compression and gravity through the underlying pose. Model folds that change the silhouette or depth. Check layering and contact during deformation.

## 14 — Accessories and decorative details

- Establish attachment, scale and function before adding detail. Separate moving parts and test their pivots, reach and clearance.
- Check contact and weight in the intended poses. Allocate geometry according to silhouette and interaction.

## 15 — UV mapping and packing

- Place seams along natural boundaries and account for deformation. Check distortion, orientation and continuity before packing.
- Share atlas space and stack islands only where surface information can be shared. Keep unique regions independently editable. Validate padding and filtering at delivery size.

### Texture resolution

- Allocate resolution by projected size, visible detail and target performance. Test on the assembled character and increase resolution only where it improves the result.

## 16 — Stylized PBR and shading

- Follow the shared [sourcing workflow](Rendering-Guidelines.md#texture-sourcing) and [surface response guidelines](Rendering-Guidelines.md#02--surface-response).
- Preserve the character’s graphic shapes through controlled material variation. Check the result under changing light and across poses. Keep surface detail subordinate to the expression and silhouette.

## 17 — Skin and anatomical texturing

- Establish coherent coloration across connected surfaces. Align local variations with the design and underlying forms.
- Check that shading preserves the intended facial planes. Inspect seams and markings under deformation and across lighting changes.

## 18 — Hair texturing

- Align mapping and surface direction with the modeled flow. Group reflections across the main volumes and tune roughness to preserve their separation.
- Move the light and camera independently to check that highlights follow the form without breaking into distracting detail.

## 19 — Clothing and material texturing

- Establish distinct material responses before layering patterns and wear. Fit texture direction to construction and deformation.
- Check continuity, scale and filtering across moving panels. Reduce detail where overlapping patterns obscure the pose.

## 20 — Facial expressions and shape keys

- Preserve a neutral Basis. Organize shape keys through rig controls and Blender drivers. Keep animation in the armature action.
- Support independent and combined expressions. Coordinate related facial structures and allow intentional asymmetry.
- Test the full control range and combined poses for clipping, volume loss and changes in identity.

## 21 — General topology and mesh optimization

- Prioritize silhouette, curvature and deformation. Remove redundant geometry and unintended internal surfaces. Check normals, smoothing and mesh integrity.
- Create simplified versions separately. Compare them against the master at intended viewing distances and through transitions.

## 22 — Scene organization and workflow

- Use the latest artist-edited base and save recoverable revisions. Preserve manual edits and keep modifiers editable where practical.
- Name and group related data consistently. Verify transforms, origins and dependencies before rigging or export.
- Track the character master, linked resources and local overrides in the [project manifest](README.md#project-manifest). Test replacements on a copy with the existing rig and representative poses before propagating changes.

## 23 — Quality assurance and final validation

- Compare the character against the references in neutral, wireframe and shaded views. Verify silhouette, UVs, normals and material continuity.
- Test the rig, expressions, contacts and simplified versions in the target viewing conditions. Finish with the [render and delivery checks](Rendering-Guidelines.md#07--inspection-and-delivery).
