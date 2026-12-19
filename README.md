# Theme Starter

Give Gemini GEMINI.md, art/rules.json, templates/rule.json and the reference material you choose. Ask for the updated JSON. Save it as art/rules.json. This works for one object, a whole world or a user interface. Leave irrelevant fields empty.

## The short route for 3D work

Open a terminal in the extracted Theme-Starter folder. Use Python 3.9 or later. On Windows use py -3 in place of python3. No packages, app, model account or internet access are needed to run these commands.

    python3 theme.py check
    python3 theme.py build
    python3 theme.py check

Start with check on the untouched folder. After edits, build regenerates the two Hex files and check catches stale output. Edit the JSON, never the generated files. A blank kit passes with zero authored entries. For a rules-only project, stop here.

Each nonempty field becomes one tagged direction. Use the rules array for decisions needing a condition, exception, evidence or test. Copy templates/rule.json once per decision. Use unique titles, positive tags, and blank strings for unknown details. Give quantities units and a working range. Keep renderer-specific assumptions in delivery. Preserve source IDs in evidence.

## What to give another person or model

- hexes/general/theme.yaml contains readable General Hex records with title, tags and body. Filter by custom, direction or foundation. The first two carry your work. The shared foundation covers usability, evidence, motion and provenance.
- hexes/contract.yaml is a workspace contract for Open Clank v2. Its built-in required_files check targets the extracted kit root. Human review rules cover art and theme. Both files use JSON syntax, valid YAML. Review and remap paths before adopting rules in a different project. Nothing installs or activates itself. No executable hooks.
- The foundation profile and guidance are shared defaults, separate from your art. The checked-in foundation companion is static. Changing those defaults is outside the authoring tool.
- Review the outputs before sharing. Exclude private inputs. A model can read the General Hex file as text. For Open Clank use the extracted root and run openclank hex explain --config hexes/contract.yaml art/rules.json to inspect scope.

## Optional full universal theme

Only do this if you want a finished Theme Engine data definition. art/rules.json is an independent authoring extension. Transfer accepted decisions into theme/design.md and theme/definition.json deliberately. There is no automatic conversion from prose to assets, materials, executable shaders or a renderer.

1. Fill identity, design intent and provenance. Keep status draft. templates/entries.json gives empty array item shapes by field path. Keep the universal fields separate from 3D extensions.
2. Define semantic roles and palettes with unique pigment IDs and #RRGGBB swatches. Light and dark are separate from full, 5, 3, 2 or monochrome base counts. Derived shading is allowed. Use one palette across modes. Record scale and geometry units. Include licenses with any local fonts.
3. Describe timing in milliseconds, normalized progress, easing names, motion subjects, interruption and a reduced fallback. Put optional shader intent, scope and limits in effects. The reference field is a 2D measurement space independent of scene coordinates.
4. Fill 24 surface studies, 10 glyphs and 6 expressions at the listed relative SVG paths. Use 64 × 64 material samples. They need not tile. Keep symbols out of material samples. All artwork is illustrative and optional in final scenes.
5. Run python3 theme.py finish to check the core data and local file presence and write theme/definition.built.json beside the draft. Move an earlier output before repeating. This is a definition, not an installed theme. No browser adapter or 3D runtime is bundled.

Schemas include the original v1 theme, appearance mode, export profile, color contracts and foundation, plus the separate art schema. The checker covers the draft, key semantic links and Hex reproduction. It does not validate optional request templates, inspect artwork, test performance, certify licenses or prove visual fidelity. Review actual renders under fixed camera and lighting before accepting a rule.

