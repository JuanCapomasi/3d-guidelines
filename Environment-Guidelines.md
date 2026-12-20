# Environment and prop guidelines

[Overview](README.md) · [Characters](Character-Guidelines.md) · [Rendering](Rendering-Guidelines.md)

## 01 — Setting and composition

- Establish the scene’s mood with a few recognizable forms. For a cozy clearing, start with a tent, folding chair and lantern. For an urban underpass, use repeating tiled bays, railings and fluorescent fixtures.
- Give a long route a visible destination. Frame a second landmark through an arch, recess one storefront to reveal a side street or lead the eye toward a pool with a sequence of sunlit stones.
- Alternate broad, quiet surfaces with small groups of related objects. A row of lockers can frame a bench, a bag and a drink can. Leave open space along the character’s route.
- Group objects by activity within reach of the user. Match their state to the action, such as an opened can beside a used ashtray. Keep approaches to seats and controls clear.
- Check stairs from both levels. On approach, make the first step, handrail and next landing or light easy to locate.
- Frame the face and upper body against a simpler shape such as a doorway or a stretch of wall. Check the composition from the gameplay camera.
- In a highly saturated neon scene, use dark silhouettes or an ink-colored edge where the figure merges with the background.

## 02 — Scale and modular construction

- Block out a doorway, floor bay and wall panel before building the full kit. Set shared dimensions and consistent origins so neighboring pieces snap together.
- Test a connected run with a corner, threshold, transition and end piece. Include curved curb sections where needed. For additions to a building, show how the lower roof meets the existing wall.
- Test a 1.65 m stand-in beside doors, lockers, railings, sidewalks and furniture. Check against the actual character before finalizing clearances.
- At monumental scale, place familiar repeated elements such as supports or railings near the base. In miniature scenes, include a recognizable object that makes the intended scale clear.
- Instance repeated walls, floors, curb sections, streetlights, trees and fixtures. Use distinctive wear or props to break up repetition.
- Space roadside posts by distance along the curve. Keep lane markings a consistent width through bends.
- Give window frames, pipes, rails and trim enough thickness to stay visible at game distance. Try 2–4 cm for narrow architectural trim, then inspect it in motion.
- Keep structural corners sharp. Use a single chamfer where the edge needs to catch light. Mark sharp edges or adjust normals so smooth shading preserves the main planes.

## 03 — Props and detail

- Start with the outer profile, functional parts and attachment points. Model projecting handles, hinges, straps, brackets and hardware. Separate parts that need to move.
- Place pivots on the physical hinge, axle or shaft. Sweep moving parts through their full travel. Inspect the jambs, undersides, rims and compartments revealed by open doors, lids and hatches.
- Check blades against their guard through a revolution, tires against the fork at full steering lock and folding mirrors through the path between stored and deployed positions.
- Fit the operator and controls together during blockout. Check seated elbow clearance, handle reach, footrests and ground reach. Test furniture and aisles with a person using the equipment and adjacent doors open.
- For a hollow opening with a dark interior, use the [recessed cap technique](Character-Guidelines.md#01--fake-depth-and-end-caps). Model the interior when the camera needs to see inside.
- For filled containers, keep the liquid level and check utensils against the rim from both sides. Vary the footprints of stacked ingredients so each layer remains recognizable in profile.
- Use the earlier 40–1,200 triangle range for small props through miniature dioramas as a planning estimate. Spend geometry on silhouette, articulation and visible changes of plane.
- Remove redundant loops on flat surfaces first. Build simplified versions separately and inspect transitions at the expected viewing distance.

## 04 — Atlases, markings and wear

- Share trim sheets and atlases across a kit. A 512 × 512 trim sheet with vertex shading can carry an early room blockout. Consult the [texture size table](Character-Guidelines.md#recommended-texture-sizes) for finished assets.
- Give recognizable ingredient bands and package fronts enough space to read together. Check packed panels in the assembled, lit prop, especially where light spans several islands.
- Match texel density and pattern alignment across adjacent panels. Test seams on a repeated wall section, including corners and rotated pieces.
- Continue the floor grid through doorways unless a threshold marks a change. Run a wall stripe across a straight bay, corner and doorway to catch offsets. Follow curved trim around the hull of a boat and inspect the bow seam head-on.
- Paint chipped edges on frequently handled surfaces, water streaks below ledges, rust around fasteners and grime where surfaces meet. Let sheltered areas retain more of their original finish.
- Use legible lettering, stenciled numbers and pictograms on doors, controls and street signs. Paint graphics into the atlas or use cutout decals for posters, graffiti and litter. Match nearby surfaces in scale.
- Check both sides of vehicles and signs for reversed lettering, numbers and directional symbols.
- Check that props meet the ground and use contact shading beneath furniture and along wall bases.

## 05 — Foliage and openwork

- Build leaves, vines, grass, pine boughs, fences and grilles from layered cutout cards. Cross or stagger cards to give them volume from several angles.
- Carry moss or ground cover onto the painted host surface and break its outline with a few tufts. Leave a clear opening around lantern panes and other focal details.
- Start with an alpha clip threshold of 0.5. Rotate the view in 45° steps and check for edge-on gaps, pale fringes and sorting flicker.
- Check fences and grilles in motion at the intended distance, especially behind a face or in front of moving blades. Adjust spacing or filtering if the pattern crawls.
- Use faceted canopy masses or silhouette cards for distant trees. Fade distant trees and buildings into the sky with gentle fog where appropriate.
- Tie particles to a visible cause. Try 4–12 active sparks near a fire, a few wisps above a vent or isolated fireflies in a clearing.

## 06 — Scene inspection

- Check scale, modular seams, repeated patterns and object contact from eye level and from the gameplay camera.
- Desaturate a preview and blur it slightly. If the head and torso disappear, simplify the shapes behind them, adjust background values or add a little distance haze.
- Pause motion and lighting effects. The arrangement and mood should still read clearly.
- Run the [render and delivery checks](Rendering-Guidelines.md#07--inspection-and-delivery).
