# Blender reference rating — rubric

Context: each entry is a 6-second (144 frames, 24 fps, 1024×576) style film rendered by hand-written C++ (no footage, no AI video model). The owner is a 3D artist who wants to RECREATE shots in Blender 5.x (Cycles/EEVEE, geometry nodes, simulations, compositor) using THEIR OWN models/assets. Rate how useful each style is as a reference for that.

For every entry output exactly one JSON object per line (JSON Lines), no other text:

{"n": 503, "rating": "good", "method": "3d", "difficulty": 2, "learn": ["camera","lighting"], "blender": "...", "why": "..."}

## rating
- **good** — a real 3D scene (objects, space, camera, lights) whose camera move, lighting and timing translate directly to Blender; the owner could swap in their own assets and learn something concrete (a camera move, a lighting set-up, an animation beat, a material). Effects needed exist in Blender without heroic work.
- **okay** — usable but with a catch: the look depends on a stylised shader / NPR / 2D treatment that needs real work to match (watercolour, engraving, print, false colour), or the shot is mostly a material or simulation study rather than a staged shot, or the camera/timing are generic.
- **poor** — not a useful Blender shot reference: essentially a flat 2D graphic, typography or optical-illusion piece; a microscopic/cosmic/scientific visualisation with no transferable staging; or the effect is something Blender does very differently (e.g. a pure image-processing trick) so copying it teaches little.

The owner supplies the models, characters and rigs, so do NOT rate down because an asset (a bird, a creature, a face) would be hard to build; judge the staging, camera, lighting, timing and look around it.

Be strict and consistent: expect roughly 35–50 % good, 30–40 % okay, 15–25 % poor. Don't rate down just because it's hard — rate down when the hard part is NOT transferable or not 3D.

## method (pick one)
- `3d` — conventional 3D scene: modelling, lights, camera.
- `3d-shader` — 3D scene whose identity is a special shader/material (glass, caustics, satin, fur, wet surfaces, iridescence).
- `npr` — 3D but stylised to look painted / drawn / printed / cel (needs NPR shading or compositing).
- `sim` — the point is a simulation (fluid, cloth, fracture, particles, growth, erosion).
- `2d` — flat graphic, type, pattern or illusion.

## difficulty (Blender effort for a competent artist, given their own assets)
1 = an afternoon · 2 = a day or two · 3 = big job (complex sims, many custom shaders, hard NPR).

## learn — 1–3 of: camera, lighting, timing, material, composition, simulation, character, npr

## blender — max ~18 words: HOW to do it in Blender (engine, key lights, key node/modifier/sim, camera move with numbers if the text gives them).
## why — max ~14 words: the main reason for the rating.

Use plain words. Do not invent numbers that aren't in the text.
