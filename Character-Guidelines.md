# Character modeling guidelines

[Overview](README.md) · [Environments](Environment-Guidelines.md) · [Rendering](Rendering-Guidelines.md)

Use the latest artist-edited base. These 23 guidelines apply to character masters. Simplified versions belong in separate levels of detail (LODs). The texture and shading defaults also apply to props and environments.

## 01 — Fake depth and end caps

- For hollow garment and accessory openings, avoid unnecessary modeled thickness and interior geometry.
- Close each opening with a triangle fan converging on a single central vertex.
- Push that vertex inward to create the illusion of depth.
- Map all interior cap faces to a shared pitch-black region of the texture atlas.
- Allow intentional UV stacking for these faces.
- Use actual interior geometry only when the interior requires visible detail.

## 02 — General art direction

- Follow a stylized anime aesthetic inspired by handheld 3D games.
- Use deliberate geometric forms and hand-painted textures.
- Prioritize expressive silhouettes and recognizable features.
- Model fabric seams, wrinkles and surface decorations. Reinforce these forms with painted highlights. Only exceptionally small fabric details may be painted alone.
- Maintain intentional polygonal forms without excessive smoothing or subdivision.
- Preserve the characteristic anime proportions and facial stylization established in the references.

## 03 — Facial structure and proportions

- Maintain a distinctly anime-style face with a relatively flat frontal plane, inspired by Guilty Gear.
- Keep the cheeks relatively flat with a clearly defined transition toward the sides of the head.
- Maintain a sharp, well-defined jawline that tapers into a small, pointed chin.
- Clearly distinguish the underside of the jaw from the neck.
- Give the nose a defined bridge, tip and underside while maintaining stylized proportions.
- Establish the brow, nose tip, lips and chin in profile before refining the socket loops. Check the jaw from below with the head tilted back.
- Avoid protruding cheeks and exaggerated anatomical realism.
- Preserve the artist-edited facial proportions of the current working base.

## 04 — Facial topology and edge flow

- Use clean, continuous edge loops around the eyes, mouth, nose and jaw.
- Use double edge loops to define transitions between facial planes, following the Guilty Gear references.
- Maintain concentric loops around the lips, extending naturally into the surrounding facial topology.
- Allocate sufficient geometry to the nose, lips and chin to properly define their shapes.
- Keep ear topology relatively simple, focusing on recognizable anatomical forms.
- Prefer quads, but **triangles are completely acceptable and encouraged wherever beneficial.** Use them freely to redirect edge flow, terminate loops, define shapes, reduce unnecessary geometry or resolve complex topology. Never force quads at the expense of the model's quality.
- Avoid jagged topology, irregular spacing, unnecessary poles and intersecting faces.
- Maintain topology suitable for facial expressions and deformation.
- Keep shading smooth across the cheeks. Mark the socket and lip rims sharp where needed, or transfer normals from a smooth proxy head to remove pinching.

## 05 — Eyes and eye sockets

- Model recessed eye sockets directly into the facial mesh.
- Extend the eyelid opening inward through supporting edge loops, closing the socket internally.
- Use shallow, independently modeled iris surfaces with slight curvature.
- Avoid full spherical eyeballs unless specifically required.
- Allow the iris geometry to extend behind the eyelids so the eyelids naturally control its visible shape.
- Maintain clean, continuous eyelid contours with sufficient geometry for blinking and expressions.
- Incorporate detailed iris textures, distinct pupils, dark outer rims, color gradients and highlights.
- Compare both eyes at display size. Leave enough of each pupil visible around the catchlight. Let the lid occlude the highlight along with the iris so it never lands on the skin.
- Check eye placement from frontal, three-quarter and profile views to prevent clipping, floating geometry and excessive protrusion.
- Angle each socket slightly outward. Check the iris against the socket bowl from the front, at 45° and in profile.

## 06 — Eyelashes and eyebrows

- Model eyelashes and eyebrows as separate geometry.
- Follow the curvature of the face and eyelids closely.
- Give upper eyelashes a bold, tapered silhouette with distinct, stylized outer flicks.
- Use thinner, more subtle geometry for lower eyelashes and eyelid creases.
- Give eyelashes actual thickness using a Solidify modifier or equivalent geometry.
- Keep eyebrows expressive, with deliberate curvature and tapered ends.
- Allow intentional UV stacking between symmetrical eyelashes and eyebrows.
- Ensure eyelashes conform to the eyelids during blinking and facial expressions.
- Scrub the blink slowly, especially near half closure. Keep the outer flick intact and check for gaps at both corners. In a squint, keep the brow, lash and fringe distinguishable.
- Check for clipping and floating geometry from multiple viewing angles.
- The eye socket must be textured pure white (#FFFFFF).
- Eyelashes must cover the edges of the eye socket, concealing the transition between the pure white socket and the surrounding skin texture.

## 07 — Mouth and oral cavity

- Build a complete face on every character master, including background characters. Only dedicated LODs may simplify the facial geometry or omit the oral cavity.
- Model a functional mouth opening with continuous lip loops.
- Give the lips clearly defined geometry and pronounced volume.
- Extend the mouth inward into a closed oral cavity with sufficient space for facial expressions.
- Model separate upper and lower teeth, gums and tongue.
- Fit both dental arches in the closed bite before shaping individual crowns. Check their overlap from the side and leave room for the tongue.
- Construct each row of teeth as a single continuous mesh. Give every tooth a slight outward protrusion, with shallow grooves separating adjacent teeth and individually shaped biting edges.
- Give the canine teeth distinctly longer, pointed protrusions to create recognizable fangs.
- Test each fang in a one-sided grin, with the tongue extended and as the lips close. Check that the tip clears the moving lip and the opposing teeth.
- Give the tongue sufficient geometry for independent deformation.
- Texture the oral cavity with dark, warm colors to create depth.
- Darken the rows gradually toward the molars. Keep the sculpted biting edges readable in a wide smile.
- Ensure the teeth and tongue remain properly positioned during mouth opening and closing.

## 08 — Body structure and proportions

- Follow stylized anime anatomy while maintaining believable underlying skeletal and muscular structure.
- Adapt body proportions to the individual character and supplied references.
- Define anatomical landmarks such as the clavicles, rib cage, sternum, pelvis, knees, elbows and ankles through geometry.
- Maintain deliberate transitions between anatomical forms.
- Model the chest with natural volume, a defined underside and a gradual transition into the upper torso and underarms.
- Keep the head, neck and limbs welded to the body unless the reference explicitly shows detached parts.
- Preserve the complete underlying body when creating clothing.
- Maintain consistent anatomical proportions from all viewing angles.
- If the design leaves humanoid proportions open, try 4.5–6 heads tall and 1.55–1.75 m. Let the reference take precedence. For deliberately floating limbs, close both exposed ends cleanly.

### Animals and nonhuman anatomy

- Establish species through silhouette before painting markings. Check the muzzle or beak, ear shape, proportions, feet, fins and tail in profile.
- Give wings, tails and horns clear roots. Test folded wings against the ribs, long ears in head turns and tail tips against the legs and ground. Keep forked tips and gaps between branches readable.
- Check weight-bearing contact in standing and resting poses. Separate the planted hoof from overhanging hair. For a reclining animal, check the chest, hip and folded paws against the ground together.
- For detached paws or limbs, maintain the intended spacing and orientation of paired markings throughout the idle cycle.

## 09 — Body topology and deformation

- Follow the natural flow of muscles and anatomical structures when distributing edge loops.
- For quadrupeds, route loops from the trunk into the shoulder and haunch. Test foreleg reach and hind-leg flexion independently before mirroring weights. Adapt the loops at wing and tail roots to their range of motion.
- Use continuous loops around the shoulders, chest, waist, hips and limbs.
- Provide sufficient supporting loops around the elbows, knees, wrists, ankles and finger joints for proper deformation.
- Give elbows and knees a slight bend in the resting mesh and match the bone chain to it. Check the elbow from above and the knee from the side. Extend each chain slowly to catch flips.
- Trace each support ring around the limb and tilt it to follow the joint crease. Redirect loops and place terminations outside the compression zone. Let the forearm tuck under the biceps while the elbow point retains its shape.
- Maintain dedicated topology around the underarms, groin and buttocks to accommodate complex movements.
- Check the outer hip contour during a high step and the inner thigh junction in a wide stance.
- Use concentric and directional edge loops around the breasts, following their natural volume and connection to the torso.
- Distribute geometry according to deformation requirements and anatomical complexity.
- Prefer quads while freely using triangles wherever they improve topology, shape definition or edge flow.
- Avoid unnecessary subdivision and forced quad layouts.
- Test linear skinning with three loops on the outside of a knee or elbow and two inside. Compress the inner crease toward the pivot and retain the outer volume. Try a diamond pattern behind the knee. Six or eight sides can work for the initial limb cross-section.
- Compare candidate loop layouts and weights at the same bend angle using the target engine’s skinning method. Check both the compressed inside and the stretched outer arc.

## 10 — Hands and fingers

- Model all five fingers individually, respecting their relative lengths, thicknesses and natural curvature.
- Maintain a relaxed finger spread with a slight natural curl.
- Define the knuckles, finger joints, palm and base of the thumb through geometry.
- Give the thumb its own anatomical edge flow and sufficient mobility.
- Gradually taper each finger toward its tip.
- Integrate fingernails directly into the finger mesh with dedicated geometry and separate UV islands.
- Maintain a smooth anatomical transition between the forearm, wrist and hand.
- Provide sufficient edge loops for individual finger articulation.
- Place support loops while testing a full curl. Preserve the outer knuckle arc and let the inner crease fold without pinching. Touch the thumb pad to the little finger and inspect the webbing.
- Align finger folds with the knuckles. Place the wrist joint slightly above the thumb base and use a long thumb bone.
- Fit each finger and the palm to the actual prop. Test a thin edge, a cylindrical handle and a two-handed grip. For a book, place the thumb over the cover and support the underside with the other fingers. Check contact from the hidden side.

## 11 — Feet and toes

- Model all five toes individually, respecting their relative lengths, thicknesses and natural arrangement.
- Define the heel, arch, instep, ball of the foot and ankle bones through geometry.
- Maintain a rounded heel and a natural transition from the lower leg into the ankle.
- Give the big toe distinct volume and anatomical structure.
- Integrate toenails directly into the toe mesh with dedicated geometry and separate UV islands.
- Maintain natural forward foot alignment relative to the legs.
- Provide sufficient topology for ankle movement, toe articulation and bending at the ball of the foot.
- Ensure proper ground contact across the heel and forefoot.
- For heels and platforms, check the heel and forefoot contact in the shod pose. Align the shoe’s flex point with the ball of the foot.

## 12 — Hair modeling

- Construct hair using individually modeled, stylized locks with deliberate shapes and curvature.
- Establish a coherent hair volume around the skull, following the natural direction of hair growth.
- Give individual locks varying widths, thicknesses, lengths and tapered ends.
- Use overlapping layers to create depth and visual complexity.
- Design the gaps between large locks, spikes and neighboring limbs. Inspect curls in silhouette from oblique views and keep their openings readable in motion. Check long tails of hair against the boots in the idle pose.
- Incorporate intentional asymmetry to avoid an overly uniform appearance.
- Model prominent strands, bangs, curls, spikes and flyaways directly into the geometry.
- Build beards and moustaches from the same tapered masses. Check their shape in clay and leave clearance for the moving jaw.
- Use longitudinal edge loops that follow the curvature of each lock.
- Maintain enough geometry to support smooth curvature and hair movement during animation.
- Check the fringe against the eyes through a head turn, including intentional one-eye coverage. Fit hair around ears, horns, hats, hoods and shoulders. In seated or reclining poses, let locks spread over the chair or pillow without sinking into it.
- Use hand-painted textures to reinforce strand direction, shadows and highlights.
- Group solid wedges and tapered prisms into distinct masses. At 25% preview size, check that the fringe and side locks still separate from the neck. Simplify the cap before removing distinctive tips.

## 13 — Clothing and fabric

- Model clothing as separate geometry fitted over the underlying body.
- Account for fabric thickness, weight, tension and gravity when shaping garments.
- Model folds and wrinkles directly into the mesh, particularly around joints, compression points and areas of gathered fabric.
- Gather fabric above fixed cuffs and along waistbands. Vary the angle, length, spacing and depth of the folds, then taper them into the surrounding cloth. Keep the band edge clean and anchor it to the moving joint.
- Incorporate seams, hems, cuffs, collars, pockets and other garment construction details into the geometry.
- Follow the natural direction of fabric tension when distributing edge loops.
- Allow loose garments to maintain their own volume independently of the underlying anatomy.
- Offset overlapping hems and stagger ruffle peaks so each layer keeps its own outline as it swings. When sleeves press together, compress the contact area and preserve the outer volume.
- Use the approved fake-depth technique for hollow garment openings.
- Maintain sufficient clearance between clothing layers and the body to accommodate deformation.
- Compare the bind pose with crossed arms, hands on hips and a two-handed reach. Check cuff drift, wrist flexion and sleeve compression. Tilt the head back to check the hood.
- For armor, decide which rigid plate slides over its neighbor. Raise the arms and reach forward to check shoulder clearance and coverage across the back.
- Reinforce geometric details with hand-painted shadows, highlights and fabric textures.
- Exceptionally small fabric details such as individual stitch threads and minute weave imperfections may be texture-only. Model hardware as specified in section 14.

## 14 — Accessories and decorative details

- Model accessories such as belts, buckles, buttons, zippers, straps, jewelry and hair ornaments as actual geometry.
- Give decorative elements recognizable shapes, appropriate thickness and clearly defined edges.
- Use bevels and supporting edges where beneficial to define forms and catch highlights.
- Model attachment points, fasteners and connections between accessories and clothing.
- Fit headwear to the skull and show how horns and ears emerge. Anchor ornaments to their band or hair lock. Check the headset, earrings, collar and raised cuffs together as the head turns.
- Let suspended hardware pull on its support. Run taut straps toward their anchors, sag unloaded spans and place the low point of a hanging chain at its pendant.
- Allow intentional intersections when attaching decorative elements to underlying surfaces.
- Keep movable accessories separate to accommodate independent animation.
- Test worn, carried, stowed and deployed positions and the motion between them. Check backpack clearance in a stride, guards against the opposite forearm and long tools against the ground.
- Size handles to the closed hand. For a heavy prop, set the grip spacing first and shift the shoulders, hips and stance to counterbalance its weight. Check the thighs through a turn.
- Use hand-painted textures to reinforce material differences, reflections, shadows and fine decorative details.
- Apply the approved fake-depth technique where appropriate.

## 15 — UV mapping and packing

- Create clean, manually considered UV layouts following the geometry and natural boundaries of each object.
- Place seams along concealed areas, natural creases, material boundaries and changes in surface direction.
- Preserve recognizable UV island shapes to facilitate hand painting.
- Maintain consistent texel density, allocating additional resolution to the face, eyes, hands, nails and other detail-intensive areas.
- Straighten UV islands where beneficial, particularly for clothing trims, straps and repeating patterns.
- Allow intentional UV stacking for symmetrical elements, repeating details and surfaces sharing identical textures.
- Reserve unique UV space for asymmetric decorations, readable text and directional marks. Center pointed or mirrored motifs on the garment centerline and check both front and back.
- Pack UV islands tightly to maximize texture utilization while maintaining sufficient padding to prevent bleeding.
- Avoid unintended overlaps, excessive stretching, distortion and reversed UV orientation.
- Minimize unnecessary UV fragmentation.
- Use shared texture atlases wherever practical. Allow non-square textures when useful. Allocate space by detail and viewing distance without fixed atlas percentages or a universal pixels-per-meter target.
- Group atlas regions by parts that appear or change together. Share painted gradient strips across compatible surfaces such as matching gold fittings. Position each island along the ramp to place its highlight on the intended plane.

### Recommended texture sizes

These ranges are starting points. Adjust either dimension for the asset and its intended use.

| Asset | Suggested range in pixels |
|---|---|
| Small props and accessories | 128 × 128 – 512 × 512 |
| Standard props | 256 × 256 – 1024 × 1024 |
| Large props and vehicles | 512 × 512 – 2048 × 2048 |
| Background characters | 512 × 512 – 1024 × 1024 |
| Standard characters | 1024 × 1024 – 2048 × 2048 |
| Highly detailed main characters | 2048 × 2048 – 4096 × 4096 |
| Modular environment assets | 512 × 512 – 2048 × 2048 |
| Large shared environment atlases | 2048 × 2048 – 4096 × 4096 |

## 16 — Texture painting and shading

- Use hand-painted textures with a stylized anime aesthetic.
- Paint shadows, ambient occlusion, highlights and material reflections directly into the textures.
- Use soft, controlled transitions between light and shadow while retaining clearly defined forms.
- Follow the underlying geometry when painting highlights and shadows.
- Reinforce anatomical landmarks, fabric folds, seams and surface details through texture painting.
- Maintain visual continuity across UV seams.
- Use subtle color variations to distinguish materials and add depth.
- Maintain crisp, clearly defined painted details where appropriate, while allowing surrounding shading to remain soft.
- Ensure textures remain visually coherent from every viewing angle.
- Use Blender EEVEE with matte Principled BSDF or Diffuse BSDF. For Principled, start with roughness 0.80–0.98 and minimal specular response (Specular IOR Level 0–0.15).
- Paint lighting directly into the texture. Test under moving lights to keep painted shadows readable and avoid doubled shadows. Retain unlit shading as a fallback.
- Choose texture filtering for the artwork. Pixelation and nearest-neighbor filtering are optional.
- Use sRGB for color textures and Standard color management. Keep the native-resolution render free of baked post-processing.

## 17 — Skin and anatomical texturing

- Use a cohesive skin palette with natural variations in hue and saturation.
- Paint subtle warmth around the elbows, knees, knuckles, fingertips, toes and other joints.
- Define anatomical forms through controlled highlights and soft shadows.
- Incorporate ambient occlusion beneath the jaw, around the ears, between fingers and toes, and within anatomical creases.
- On creatures, carry characteristic markings across seams and around moving forms. Follow the folded wing boundary with feather groups and check continuity as the wing opens.
- Maintain relatively flat facial shading to reinforce the anime aesthetic.
- Use blush, makeup and other facial coloration according to the character's design.
- Texture fingernails and toenails individually using their dedicated UV islands.
- Give nails distinct coloration, gradients and reflective highlights.
- Maintain seamless skin coloration across the head, neck, torso and extremities.

## 18 — Hair texturing

- Follow the direction and curvature of individual hair locks when painting textures.
- Paint distinct highlight bands that follow the overall volume of the hairstyle.
- Vary the shape, width and intensity of highlights between individual locks.
- Incorporate darker tones near the roots, beneath overlapping layers and within recessed areas.
- Use gradients and secondary highlights to reinforce depth and curvature.
- Maintain visual continuity between adjacent locks while preserving their individual definition.
- Adapt the color palette and reflective properties to the character's hair type and design.

## 19 — Clothing and material texturing

- Adapt shading, highlights and color variation to the physical properties of each material.
- Paint fabric folds, wrinkles and compression shadows in accordance with the underlying geometry.
- Paint the underside of transverse folds darker and run shadows down the valleys of vertical pleats. When using a gradient strip, map ridge edges toward the light end and recessed faces toward the dark end. Match the transition to the modeled fold.
- Reinforce seams, stitching, hems, pockets and garment construction details through texture painting.
- Use broad, soft highlights for matte fabrics and sharper highlights for glossy materials.
- Paint metallic reflections, edge highlights and recessed shadows on hardware and accessories.
- Incorporate patterns, prints, logos and decorative elements according to the character's design.
- Maintain consistent pattern alignment across UV seams and connected garment panels.
- Carry stripes through folds and keep decorative borders a consistent width around faceted corners. Check chevron points and paired ornaments with the garment seated, lifted and in motion.
- Inspect fine repeats on bending and tapering limbs at gameplay distance. Adjust spacing or filtering if rows break or shimmer. Leave quieter areas where patterned arms cross a patterned torso.
- Incorporate wear, imperfections and surface variation where appropriate to the character's design.

## 20 — Facial expressions and shape keys

- Control facial shape keys through armature bones and Blender Drivers. Keep facial keyframes in the armature action.
- Animate blinks by deforming the actual eyelids. Only dedicated LODs may blink with texture swaps.
- Give a smiling closed eye its own arc. Compare it with a neutral blink and a half-lidded expression on a tilted head. Let the lids cover the iris without stretching or flattening it.
- Use jaw and tongue bones. Drive gaze with an iris surface conforming to the socket or a bone-controlled UV offset.
- Sweep a gaze target through all four diagonal extremes and blink at each limit. Clamp UV travel to the padded iris region to prevent wrapping or sampling neighboring artwork.
- Include independent controls for blinking, squinting, eyebrow movement, mouth opening, smiling and frowning.
- Support asymmetric expressions through independent left and right controls.
- Ensure eyelashes follow eyelid deformation during expressions.
- Maintain the characteristic facial structure and stylization throughout deformation.
- Allow exaggerated expressions where appropriate to the character's design.
- Coordinate jaw movement with the lower teeth, gums and tongue.
- Test combinations of shape keys to identify clipping, distortion and unintended deformation.
- Combine side gaze, a raised mouth corner and tongue movement. Hide any expression symbols and check that the brows, lids and mouth still communicate the intended emotion.
- Preserve a clean, neutral Basis shape.

## 21 — General topology and mesh optimization

- Distribute geometry according to silhouette, anatomical complexity, deformation and visual importance.
- Prefer quads, but use triangles freely wherever they improve the model.
- Avoid unnecessary edge loops that contribute nothing to the shape or deformation.
- Allow intentional geometric intersections between separate components.
- Avoid accidental duplicate vertices, internal faces, loose geometry and overlapping surfaces that cause rendering artifacts.
- Use smooth shading, sharp edges and custom normals deliberately to control surface appearance.
- Preserve intentional planar transitions and angular features.
- Use symmetry where beneficial while allowing deliberate asymmetry.
- Avoid subdivision modifiers as a substitute for properly constructed geometry.
- Evaluate mesh quality from multiple angles in both solid and textured views.
- Earlier planning estimates were 1,200–3,500 triangles for primary characters and 3,500–6,000 for deformation-heavy heroes. Exceed these estimates when needed for complete masters. Remove redundant planar loops first and simplify only dedicated LODs.

## 22 — Scene organization and workflow

- Use clear, descriptive names for objects, meshes, materials, textures, vertex groups and shape keys.
- Organize related objects into logical collections.
- Keep independently movable components separate.
- Preserve editable modifiers where beneficial.
- Use metric meters, +Z up, −Y forward and +X toward the character’s left. Keep origins consistent. Check transforms before rigging or export.
- Use the latest artist-edited file as the working base.
- Preserve manual artist modifications unless explicitly instructed otherwise.
- Save revisions separately to maintain recoverable working versions.
- Pack required production textures and external resources into the Blender file. Keep third-party reference boards outside the delivered asset.
- Keep the working scene clean and free of obsolete objects, materials and unused data.

## 23 — Quality assurance and final validation

- Inspect the model from frontal, rear, profile, three-quarter, overhead and underside views.
- Evaluate the model in solid, wireframe and textured views.
- Render neutral gray clay (#808080) with authored normals. Compare the painted matte result against a default Principled material at roughness 0.5 using the same geometry, camera and palette.
- Check a native-resolution turntable, a scale reference and the facial controls through blinking, side gaze and a wide-open mouth.
- Compare the finished model against the supplied references and approved artistic direction.
- Check for unintended clipping, floating geometry, shading artifacts and inconsistent normals.
- Inspect UV layouts for unintended overlaps, distortion, insufficient padding and texture bleeding.
- Verify that intentional UV stacking and fake-depth geometry remain intact.
- Test facial expressions and joint deformation where applicable.
- Inspect textures at both close range and typical gameplay distances.
- Verify that all required resources are present after saving and reopening the Blender file.
- Document significant modifications and any unresolved issues.
- Raise the arms, curl the fingers and bend the elbows and knees through 90–120°. Check joint volume and gaps. Test a full blink, side gaze and wide-open mouth from several angles. Finish with the [render checks](Rendering-Guidelines.md#07--inspection-and-delivery).
