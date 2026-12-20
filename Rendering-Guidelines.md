# Rendering guidelines

[Overview](README.md) · [Characters](Character-Guidelines.md) · [Environments](Environment-Guidelines.md)

## 01 — Blender setup

- Use Blender EEVEE and native Blender tools. Set the view transform to **Standard**, the look to **None**, and color textures to **sRGB**.
- Start with a matte Principled BSDF or Diffuse BSDF. Paint the dominant light, shadow, ambient occlusion, highlights and reflections into the color map. Let scene lights respond to the modeled forms.
- Choose filtering per texture. Check that gradients stay smooth, lettering stays legible and fine highlights survive at gameplay distance. Use Closest when individual texels are part of the design.
- Keep exposure steady. Preserve readable midtones while allowing small light sources to approach white.

## 02 — Surface response

| Surface | Starting settings | What to paint or check |
|---|---|---|
| Skin, hair, cloth, wood and plaster | Roughness 0.80–0.98, Specular IOR Level 0–0.15, Metallic 0 | Paint skin warmth, hair bands, fabric folds and edge highlights. Leave subsurface scattering off by default. |
| Matte hardware and painted metal | Metallic 0 | Describe the metal with painted value ramps, edge glints and wear. |
| Dark steel and vehicles with metallic shading | Roughness 0.55–0.80 | Keep live reflections broad. Use restrained normal detail only where useful. |
| Water, glass, CRT screens and isolated wet accents | Roughness 0.15–0.35 where reflection is needed | Try painted glass, a simple translucent pane or a low-resolution planar reflection. Keep nearby surfaces matte. |

- Model important plane changes and silhouettes directly. Reserve light normal detail for vehicles or architecture where the surface needs it.
- Use emission for visible sources such as lamps, signs, screens and embers. Keep surrounding painted surfaces responsive to light.
- Rotate a directional light through 360°. Watch for doubled shadows, moving plastic sheen and highlights that obscure the painted forms. Adjust the light or material first. Use unlit shading with painted occlusion as a fallback.

## 03 — Palette references

Choose a palette for the scene’s mood. Treat the swatches as starting colors for the painted surfaces and lighting.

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

- For daylight, pair warm edges with cool shadows and open sky. For overcast streets, keep the architecture near the middle of the value range and reserve brighter accents for signs and focal points.
- For character-focused scenes, frame vivid pink, cyan, crimson or lime with deep neutral shapes. Keep the background quieter around the eyes and hair.
- In a two-to-five-tone study, give the head, torso, limbs and ground distinct values. Check the silhouette in grayscale.
- Tint ordinary shadows toward cool violet or teal. Keep the dedicated black swatch for recessed caps and the pure white eye sockets specified in the character guide.

## 04 — Lighting and atmosphere

- Use a broad directional key for sunny afternoons, soft sky fill for overcast streets and localized pools of light for night scenes. Place each pool near a visible fixture or opening.
- Add restrained cool fill to keep the face readable. Use rim light only where moonlight, a window, a streetlamp or a screen could produce it.
- Use a simple painted sky dome or tinted ambient light. Paint or bake reflected color from nearby surfaces, such as amber spill on a tent or fluorescent green on tile.
- Ground objects with projected shadows, shadow maps or baked occlusion. Start optional vertex occlusion at 0.2–0.6 strength and reduce it if the texture already contains deep shadow.
- Introduce linear or gentle exponential fog around the middle distance. Let far values converge toward the sky while the foreground stays clear.
- Toggle lights individually. In a fully unlit fallback, bake the necessary light pools and contact shading into vertex colors or the atlas.

## 05 — Camera and framing

- Use perspective near human eye level for streets, rooms and gameplay. Try 35–50 mm equivalent for exploration and candid portraits.
- Use 50–85 mm equivalent for turnarounds and small dioramas. Use orthographic views for proportions, wireframes and modular alignment.
- Frame portraits from the front, three-quarter view and profile. For miniature scenes, raise the camera enough to reveal the floor plan and prop spacing.
- Leave depth of field off by default. Use distance haze to separate planes. Keep camera movement steady during inspection.

## 06 — Motion review

- Start with a four-second linear turntable. Inspect the silhouette without easing or camera shake.
- Try a 1.2-second weight shift with eased breathing. Sample stylized idle or mechanical cycles at 12–24 fps where stepped timing suits the design.
- Check transitions at the loop boundary. Pause the action to verify that the pose, lighting and composition remain readable.
- Follow the [facial animation rules](Character-Guidelines.md#20--facial-expressions-and-shape-keys) for blinks and expressions. Establish locomotion, lip sync and combat timing from the specific project’s references.

## 07 — Inspection and delivery

1. Render a neutral gray clay pass (`#808080`) with the authored normals. Check the jaw, socket borders, hair ridges, garment edges and structural corners under a moving light.
2. Compare the painted matte material with smooth Principled shading at roughness 0.5. Keep the camera, palette and mesh identical. If rendering is unavailable, take clay and textured viewport captures from the same saved camera.
3. Examine the native-resolution frame at close range and at the intended display size. Check texture seams, detail, reflections, silhouette and ground contact.
4. Bypass temporary compositor effects for delivery. Leave bloom, lens distortion, vignette, chromatic aberration, dithering and CRT overlays for a separate post-production pass.
5. Pack required production resources, reopen the file and check for missing dependencies. Verify axes, dimensions and facial driver support when exporting. Record unresolved issues.
