# Art direction — Tactile Retro Low-Poly

## First impression

Handmade, intimate, and nostalgically tactile low-poly 3D rooted in late-1990s to mid-2000s console and handheld craft (PS1, N64, Dreamcast, PS2, DS, PSP, and `#256fes` micro-budget art). Rather than hiding low polygon counts or low-resolution textures, this style turns **chunky faceted geometry, matte diffuse-first surfaces, and visible texel or painterly grain** into its expressive language.

Across the 119 unique references analyzed (`S001`–`S119`), the emotional range spans **two tightly linked moods** that must never be averaged into generic mush:
- **Playful, expressive, cozy/pop craft** — chunky anime/stylized characters, charming voxel/pixel rooms, miniature props, and lush hand-painted nature dioramas (`S005`, `S006`, `S016`, `S033`, `S069`, `S070`, `S075`, `S090`, `S097`, `S101`, `S113`, `S114`, `S119`).
- **Liminal, moody, nostalgic realism** — overcast urban alleys, dim tiled underpasses, rusted industrial corridors, late-night interiors, and PS1-horror portraits (`S011`–`S014`, `S021`–`S025`, `S028`–`S032`, `S035`, `S048`, `S054`, `S087`, `S094`).

One of the strongest recurring signatures is **pairing both moods together**: an expressive, crisp-silhouetted stylized character placed inside a weathered, atmospheric, or pixel-tactile world (`S016`, `S048`, `S054`, `S078`, `S084`, `S103`, `S104`).

## Locked Production Defaults (Blender EEVEE, `+Z` Up)

- **Toolchain & Render Engine**: **Blender EEVEE** (assets stay in Blender for now), right-handed **`+Z` Up**, **`-Y` Front**, **`+X` character Left (viewer Right)**, metric meters (`m`), applied `(1, 1, 1)` transforms.
- **Shaders, Color Management & Render Output**: **Simple, texture-first matte shaders** (`Principled BSDF` Roughness `0.80–0.98`, Specular IOR Level `0.0–0.15`, or `Diffuse BSDF`, outlines OFF by default) with **Color Management View Transform always set to `Standard`** (never `AgX` or `Filmic`), outputting **crisp native-resolution renders with ZERO baked-in CRT/dither/bloom/vignette post-processing** so all final grading and retro effects are edited manually in post.
- **Primary Texture Mode & Density**: **Pixel (Mode T1)** locked to **`64 px/m`** baseline texel density using Blender `Closest` (nearest-neighbor) interpolation on power-of-two atlases (`64×64`–`512×512` px; e.g., a `2 m × 2 m` wall bay = `128×128` px), covering both cozy/bright scenes (`S006`, `S033`, `S090`, `S113`) and dark/gritty rusted scenes (`S014`, `S032`, `S119`).
- **Default Character Proportions & Silhouette**: **Stylized Anime/PS1** (`4.5–6.0` heads tall, ~`1.55–1.75 m`, pointed wedge chin, tapered waist, chunky hair shells and cuffs/boots). All geometry must be **sharp polygonal with very well-defined edges between major planes** (for example, a crisp edge separating the face/chin from the underside of the jaw and neck), **smooth shaded** overall with deliberate sharp edge breaks, and **all limbs fully connected (continuously welded) to the body** unless the character reference explicitly specifies a fully floating limb.
- **3D Character Face & Rigging (No Flat Faces)**: Sculpted 3D head planes with **concave meshed eyes nested inside eye socket holes turned slightly outward to the sides** (`S041`, `S044`, `S095`), plus a **recessed 3D mouth cavity containing gums, individually notched low-poly 3D upper/lower teeth (`S066` right style), and a 3D tongue** — animated via **bone-driven shape keys** (Blender armature bones driving Shape Keys via Drivers, plus jaw/tongue bones and bone-driven concave iris gaze).

## Defining relationships

1. **Silhouette & 3D facial pockets over subdivision (what survives in neutral clay)**
   Even stripped to untextured mid-gray clay (`#808080`), an asset should immediately belong to this style through:
   - Radical polygon economy paired with true 3D facial depth (concave angled eye sockets, extruded eyelid rims, and a modeled 3D mouth/teeth/tongue interior).
   - Chunky, angular silhouette wedges: sculpted hair prisms (`S016`, `S069`, `S072`, `S076`), flared cuffs/boots/skirts (`S059`, `S069`, `S073`, `S106`, `S111`), octagonal/hexagonal limbs, and slightly thickened architectural trim/pipes (`S021`, `S033`).
   - Intentional Blender normals: **smooth shaded** across sharp polygonal forms with crisp deliberate sharp edges at major anatomical and structural plane breaks (such as the face/chin meeting the underside of the jaw/neck, hair ridges, hems, and architecture), paired with clean custom/transferred or rim-creased head normals so concave eye sockets and 3D lips never produce muddy dark shading halos.
   - **Fully connected limbs**: All limbs (arms, legs, hands, feet, and head/neck) are continuously welded to the body mesh by default; floating/detached limbs are allowed **only** when explicitly specified by the character reference.

2. **Diffuse-first matte pixel storytelling (what depends on surface, light, and atmosphere)**
   Material identity, ambient occlusion in corners, cloth folds, grime, signage, and iris/blush pixels live inside compact power-of-two pixel diffuse atlases (`64×64` to `512×512` px, Blender `Closest` interpolation), keeping real-time materials **dry and matte** (roughness ~`0.80–0.98`, specular ~`0.0–0.15`). Lighting, vertex AO, practical light pools (fluorescents, caged bulbs, lanterns, CRT screens), distance fog, and optional retro dithering/CRT framing carry mood without glossy plastic highlights.

3. **Texture Modes — Pixel Primary, Explicit Exceptions Only**
   | Mode | Status | Texture Grammar & Blender Filtering | Best Fit & Reference Anchors |
   | :--- | :--- | :--- | :--- |
   | **T1 — Pixel-Texel** | **PRIMARY DEFAULT** | Crisp pixel art snapped to polygon edges; `Closest` (nearest-neighbor), `64×64`–`512×512` px; handles both cozy and dark gritty moods | All default characters, props, foliage, cozy rooms, and gritty corridors (`S001`, `S006`, `S014`, `S016`, `S032`, `S033`, `S072`, `S075`, `S076`, `S090`, `S113`, `S119`) |
   | **T2 — Retro Photo-Grit** | Opt-in exception | Downsampled weathered architectural/urban photos (`128×128`–`512×512` px) | Only if explicitly chosen over gritty pixel art for PS1/PS2 urban environments (`S021`–`S025`, `S028`–`S031`, `S087`) |
   | **T3 — Chunky Hand-Painted / Gradient** | Opt-in exception | Broad brushwork or UV gradient ramps | Only if explicitly chosen for organic dioramas or gradient-ramp studies (`S005`, `S008`, `S042`, `S073`, `S114`) |

4. **Character budgets, face mechanics & rigging consistency**
   - **Primary Stylized Anime/PS1 Character (`1,200–3,500 tris`, `4.5–6.0` heads, `1.55–1.75 m`)**: Reserves ~`250–450 tris` specifically for concave outward-angled eye sockets, eyelids, mouth cavity, individually notched 3D teeth (`S066` right style), gums, and 3D tongue so low-poly economy never forces flat faces.
   - **High-Deformation Hero Quad Character (`3,500–6,000 tris`)**: Full linear-blend friendly joints—collapsed inner elbow/knee pivot with 3 outer / 2 inner loops (`S002`, `S099`, `S107`), aligned finger folds (`S067`), wrist above thumb base with long thumb bone (`S068`), and clean clothing fold quads (`S062`–`S065`).
   - **Bone-Driven Shape Keys & Concave Eye Gaze**: Drive eyelid blinks, brows, mouth/lip poses, and expressions through **armature bones driving Shape Keys via Blender Drivers** (plus jaw and tongue bones) so every keyframe lives in the Armature Action. Because the eye is **concave inside a socket hole** rather than a convex sphere, drive gaze via a bone-controlled **UV-offset iris slide** (`S043`) or a **conforming floating iris/pupil mesh** inside the concave bowl—never rotate a spherical eyeball that clips through the socket.
   - **Background NPC / Tiny Creature Tier (`250–700 tris`)**: Reserved strictly for distant crowd figures or small ambient creatures where interior 3D mouths and individual tooth notches are omitted.

## What breaks the illusion

- **Flat painted-only faces**: Painting 2D eyes or mouths onto a flat head plane breaks the locked 3D sculptural face language (concave outward-angled eye sockets + 3D mouth, teeth, and tongue).
- **Convex sphere eyeballs clipping concave sockets**: Rotating a spherical eye inside a concave socket breaks geometry; use UV-offset tracking or a conforming floating iris inside the concave bowl.
- **Glossy PBR plastic sheen**: Default Blender `Principled BSDF` at `0.5` roughness and bright specular rim highlights instantly make low-poly meshes look like cheap smooth plastic toys instead of tactile retro craft.
- **Blurry `Linear` filtering on pixel textures**: Leaving Blender Image Texture nodes on `Linear` instead of `Closest` smudges crisp pixel texels into mud.
- **`AgX` or `Filmic` Color Management**: Leaving Blender's View Transform on `AgX` or `Filmic` desaturates and shifts authored pixel-art colors; always keep Color Management View Transform set to **`Standard`**.
- **Unintentional smoothing blobs or undefined plane breaks**: Uncreased blanket `Shade Smooth` blurs the face/chin into the underside of the jaw/neck, softens planar hair wedges, boxy architecture, and crisp garment hems, and creates dark shading bands around recessed eye sockets and 3D lips. Keep surfaces **smooth shaded**, but mark deliberate sharp edges at major plane transitions.
- **Unrequested floating or disconnected limbs**: Leaving arms, legs, hands, or feet detached or loosely floating breaks anatomical continuity—all limbs must be fully connected to the body unless the reference explicitly specifies a fully floating limb.
- **Starved face UVs**: Giving a character's head, concave eyes, and mouth the same tiny UV scale as shoes destroys pixel iris clarity and personality.
- **Subdivided/wispy realism creep**: Adding Subdivision Surface smoothing, realistic thin alpha hair cards (outside explicit exceptions like `S010`), or 4K photo-scanned normal maps breaks the silhouette-and-texel unity.
- **Over-lit, ungrounded environments**: Flat shadowless lighting without corner AO or motivated practical fixtures flattens spatial depth and ruins figure-ground separation.

## Translation to a scene, object or interface

### Creating a Consistent Character in Blender EEVEE (`+Z Up`, `-Y Front`, `64 px/m`)
1. **Block Stylized Anime/PS1 silhouette, sharp planes & 3D face first**: Model at `4.5–6.0` heads tall (`1.55–1.75 m`) with sharp polygonal geometry and very well-defined edges between major planes (e.g., face/chin to bottom of jaw/neck), **all limbs fully connected to the body** (unless the reference specifies a fully floating limb), chunky angular hair shells, tapered limbs, flared cuffs/boots/skirts, linear-blend joint loops (`S002`, `S068`, `S099`, `S107`), **recessed eye socket holes turned slightly outward to the sides with concave meshed eyes inside** (`S041`, `S044`, `S095`), and a **3D mouth cavity with gums, individually notched 3D teeth (`S066` right), and a 3D tongue**. Verify in neutral clay + open-mouth view before UVing.
2. **Author smooth shading, sharp edges & bone-driven shape keys**: Keep the mesh **smooth shaded** overall while marking crisp sharp edges at major plane breaks (face/chin to underside of jaw/neck, hems, hair ridges, socket rims, and lip edges; use Data Transfer custom normals on the head if cheek shading fights concave sockets); wire facial Shape Keys and concave gaze controls to armature bones via Blender Drivers.
3. **Unwrap at `64 px/m` pixel density**: Pack body/garments at `64 px/m` into a compact `256×256`–`512×512` pixel atlas with `20–35%` reserved for the head/eyes/mouth; align islands to pixel rows/columns and set Image Texture interpolation to **`Closest`**.
4. **Paint diffuse-first & keep shaders simple**: Bake/paint crevice AO, cheek blush, pixel irises, clothing folds, and edge highlights into the albedo; use a simple matte EEVEE shader (Roughness `0.80–0.98`, Specular IOR Level `0.0–0.15`, outlines off) and render crisp at native resolution with zero baked-in post-processing.

### Creating a Consistent Environment or Prop in Blender EEVEE (`+Z Up`, `64 px/m`)
1. **Use Pixel Mode T1 at `64 px/m`**: Author crisp pixel textures (`Closest` interpolation; e.g., `128×128` px per `2 m × 2 m` wall bay) for both cozy daylight (`E1`: `S006`, `S033`, `S090`, `S119`) and gritty/liminal urban moods (`E2`-in-pixel: `S032`, `S119`).
2. **Build modularly in meters**: Create planar wall bays, floor grids, door frames, curbs, and thickened trim (`≥ 2–4 cm`) sharing 1–3 compact `128×128`–`512×512` pixel atlases; build foliage and grates as layered `Alpha Clip` cards (`S005`, `S006`, `S090`, `S115`).
3. **Anchor scale & light cleanly**: Cluster mundane storytelling props (`S033`, `S097`, `S119`), ground corners with baked/vertex AO, light via sparse motivated practicals or clean sky/overcast fill, and output crisp un-blurred EEVEE frames ready for manual post-editing.

### Controlled Verification Test
Run one **Neutral Clay check** (`#808080`, authored normals, zero textures/post, including open-mouth notched-teeth + 3/4 profile view) plus one **Same-Mesh A/B comparison** (identical mesh, camera, and palette: authored simple matte EEVEE + `Closest` `64 px/m` shader vs. Blender's default smooth `0.5`-roughness `Linear` Principled BSDF) before locking any asset.

## Evidence and open questions

- **Evidence corpus**: 123 downloaded reference files from the local 3D reference board deduplicated by SHA-256 into **119 unique sources** (`S001`–`S119`; 4 exact duplicates logged in `inputs/sources-index.json`), spanning 84 JPGs, 22 PNGs, 12 GIFs (key frames inspected), and 1 HEIC.
- **Unreadable source**: `S074` (`pinterest_287034176247871355.heic`, 288×288) could not be decoded visually; only its metadata caption was available and it was excluded from driving visual rules.
- **Remaining open areas (outside current reference corpus)**:
  1. Full character locomotion, lip-sync/speech cadence, and combat impact animation timing (can be authored as assets are rigged).
  2. Interactive UI states, audio, and combat/magic VFX rules (add only if needed for a specific scene or future game export).
