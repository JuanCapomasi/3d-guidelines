# Handheld Anime 3D

[Character modeling guidelines](Character-Guidelines.md) cover all 23 modeling, painting, rigging and inspection topics. [The editable rule set](art/rules.json) also covers environments, lighting, camera work and delivery.

## Visual direction

Expressive, hand-painted anime characters in intimate, lived-in spaces. Let the references guide proportions and mood. Handheld-inspired anime forms, clear jaw and chin planes, sculpted locks, modeled clothing and hardware, painted surfaces and matte lighting.

The reference collection spans two distinct moods.

- **Playful, expressive, cozy/pop craft** - chunky anime/stylized characters, charming voxel/pixel rooms, miniature props, and lush hand-painted nature dioramas (`S005`, `S006`, `S016`, `S033`, `S069`, `S070`, `S075`, `S090`, `S097`, `S101`, `S113`, `S114`, `S119`).
- **Liminal, moody, nostalgic realism** - overcast urban alleys, dim tiled underpasses, rusted industrial corridors, late-night interiors, and survival-horror portraits (`S011`-`S014`, `S021`-`S025`, `S028`-`S032`, `S035`, `S048`, `S054`, `S087`, `S094`).

One of the strongest recurring signatures is **pairing both moods together**: an expressive, crisp-silhouetted stylized character placed inside a weathered, atmospheric, or pixel-tactile world (`S016`, `S048`, `S054`, `S078`, `S084`, `S103`, `S104`).

## Production defaults

- Use metric meters and applied scale (1, 1, 1). Match the chosen character reference and nearby objects. Use +Z up, −Y forward and +X toward the character’s left.
- Use Blender EEVEE with matte Principled BSDF (roughness 0.80–0.98, Specular IOR Level 0–0.15) or Diffuse BSDF. Paint light, shadow, AO, highlights and reflections into the color map. Retain scene-light response and check for doubled shadows. Use unlit shading as a fallback.
- Use smooth painted transitions in shadows and crisp accents where useful. Select filtering to suit the art. Pixelation is optional. Use sRGB color maps, Standard color management and clean native-resolution output.
- [Section 15](Character-Guidelines.md#15--uv-mapping-and-packing) lists suggested texture sizes. Adjust each dimension as needed. Share maps where practical and prioritize faces, hands and nails.

## Character construction

Follow the artist-edited base and character references. For an unspecified humanoid, 4.5–6 heads and 1.55–1.75 m are starting references only. Adapt to chibi, armored and other designs. Distribute geometry by silhouette, facial planes, garment construction, deformation and detail. Previous estimates of 1,200–3,500 triangles for primary characters and 3,500–6,000 for deformation-heavy heroes are planning references only. Exceed them for complete masters. Reserve simplification for dedicated LODs. Small prop and diorama estimates span 40–1,200 triangles.

Give every master recessed, outward-angled white sockets, shallow irises, separate thick lashes covering the socket edges, expressive lips and a complete mouth with gums and tongue. Model one connected row per jaw with slightly protruding teeth, shallow grooves, distinct biting edges and longer pointed canines. Drive facial shape keys with armature bones and Blender Drivers. Deform lids and lashes together for blinks. Only dedicated LODs may simplify the face or use texture blinks.

Model garment construction, pockets, seams, folds, buttons, zippers, fasteners, attachment points and decorations. Reinforce them with paint. Only exceptionally small fabric details may be paint-only. Flat printed graphics belong in the texture. For hollow garment openings, recess a single fan center and map the cap to a shared black swatch. Model visible interiors where required.

Build all character limbs (arms, legs, hands, feet, and head/neck joins) as fully connected, continuously welded geometry attached cleanly to the torso and body mesh, smooth shaded across the connected form with well-defined polygonal edges. Leave a limb detached or floating ONLY when the specific character reference explicitly specifies a fully floating limb.

Design joint loops for linear skinning. Keep volume on the outside of elbows and knees and compress the inside toward the pivot. Try three outer loops and two inner loops. Align the finger folds with the knuckles, place the wrist joint just above the thumb base and use a long thumb bone.

## Environments and props

Build modular rooms and streets from shared wall, floor, doorway and fixture pieces. Share atlases across the kit. Use doors, railings, bins or furniture as familiar scale references. Build leaves, vines, grass tufts, pine boughs, chain-link fences, fan cages, and thin branches using layered cards with hard-threshold alpha clipping (`alpha clip`, proposed cutoff 0.5) and bold blocky or pixelated silhouettes. Stack cards into chunky readable volumes rather than lone flat paper planes.

Maintain a deliberate visual separation between expressive characters and atmospheric environments by keeping world surfaces quieter in chroma or anchored in unified mid-dark/overcast values while reserving cleaner color blocks, brighter face values, and crisp silhouette separation for characters. Treat Y2K high-saturation neon scenes as an explicit sub-variant where stark ink-black outlines or value silhouettes preserve legibility.

Light moody interiors and dusk/night environments using sparse, physically motivated practical fixtures (overhead fluorescents, caged amber bulbs, camp lanterns, glowing monitors, streetlamps) paired with baked or vertex ambient occlusion in corners and beneath props. Use gentle overcast ambient fill for dreary daytime exteriors, warm-key/cool-shadow sunlight for cheerful stylized outdoors, and subtle distance fog to dissolve far boundaries.

## Palette references

Use these as starting colors for painted surfaces and scene lighting. Adjust them to the supplied references.

| Role | Cozy Pixel Daylight | Retro Urban Overcast & Liminal | Y2K & Stylized Character Pop |
|---|---|---|---|
| surface neutral | `#8D928B` | `#7A7B73` | `#594F63` |
| surface shadow | `#3B444B` | `#252421` | `#262033` |
| accent warm | `#C87552` | `#8B5436` | `#E89AA4` |
| accent cool | `#6A9480` | `#5E726B` | `#6ED3E8` |
| accent signal | `#F0B954` | `#9AC86D` | `#C8F052` |
| ink dark | `#1F2328` | `#131314` | `#17141D` |
| highlight cream | `#ECE3CE` | `#E3DCC2` | `#F1DFD2` |
| atmosphere haze | `#97B8D6` | `#666C70` | `#434A72` |

## Verification

Try a four-second turntable (S077, S113, S115, S116, S119) and a 1.2-second idle weight shift (S018).

Render a neutral gray (#808080) clay view with the authored normals. Then compare the painted matte material against a default smooth Principled shader at roughness 0.5. Keep the geometry, camera and palette identical between the two material views. If automated rendering is unavailable, capture static viewport screenshots in flat-gray clay mode and textured matte mode from the same saved camera bookmark.

Check expression deformation, scale beside a familiar prop, seams and nail islands. Reopen the packed file before delivery. Preserve the artist’s original save.

## Reference index

[Source IDs and rights](inputs/sources-index.json) cover 119 unique references from 123 files. S074 could not be decoded and supplied no visual guidance. Keep third-party artwork out of the repository.
