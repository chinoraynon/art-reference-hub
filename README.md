# Art Reference Hub + C++ 3D Styles Viewer

**Open the Art Reference Hub (everything, by category):** https://chinoraynon.github.io/art-reference-hub/

**Open the 3D styles viewer (frame player, Blender briefs, boards):** https://chinoraynon.github.io/art-reference-hub/viewer.html

Since 2026-12-16 the home page of this site is the **Art Reference Hub**: one searchable directory of 6,585 entries from six collections
(ui-catalogue, cpp-3d-styles, video-shotcraft, lemo-opuscar, Spark, librosa) in nine categories. The hub is `docs/index.html` + `docs/hub.js`,
built by `tools/build.mjs` in the separate local `reference-hub` project. The original viewer moved to `docs/viewer.html`; old links to it still work.

A searchable, iPad-friendly viewer for [C++ 3D Styles](https://github.com/petergpt/cpp-3d-styles) by Peter Gostev: 630 six-second style films and 15 longer films. It's built as a study tool for recreating shots in Blender.

- **Blender reference rating** for every style (Good 253 · Okay 260 · Poor 117): how it's made (3D scene, special shader, stylised/NPR, simulation, 2D), effort, what it teaches, and a one-line Blender approach. Sort by *Best for Blender*. Ratings are a judgment call made from each style's recipe (rubric in `tools/RATING_RUBRIC.md`).
- **Same scene:** the 630 styles come from 158 C++ scene programs, each reused for 4 looks (a–d). Every style shows its siblings, and *One per scene* keeps only the best-rated look of each.
- **Look families:** 27 clusters of similar-looking styles (e.g. *Night, reflections & chiaroscuro*, *Glass & refraction*, *Puppets & stop motion*), built from the author's own similarity lists.
- **Derivative flag:** the 100 styles made "after" a named tradition (Bauhaus, De Stijl, …) are marked.
- **Filter** by collection, family, camera move, movement, light, mood, scale and colour, or by tag. Search covers titles, actions, tags and style aliases.
- **Frame-accurate player:** step one frame at a time (`,` `.` or ← →), play at ¼× or ½×, see frame number and timecode, jump to the poster frame and save any frame as a PNG.
- **Frame notes:** pause on a beat (a camera move starts, a light changes) and press **M**. Notes show on the timeline and are kept in your browser.
- **Copy Blender brief:** copies camera, movement, light, form, surface, optics, timing, palette, your frame notes and where it sits in the C++ source as Markdown, ready to hand to Claude for a Blender recreation.
- **Films tab:** the 13 Night Shift shorts stream from the author's GitHub release with their full shot lists (tap a shot to jump to it). *Twelve Steps from the Sea* and *Parkour* are released as source only, so you get their shot lists and a link to the source.
- **Boards:** ♥ adds to *Saved*, **＋** adds to any named board (e.g. "Client X ad"). Write a note on each item, copy the list, download a contact-sheet PNG, or **Send to BoardCraft**: give each item a section (*For:* Mood, Lighting, Colour, Camera & composition, Motion & timing, Materials & texture, Typography, Layout & UI, Characters, Props & set, or your own), tick the ones to send, and pick a new or existing BoardCraft project. Each section becomes a heading with its pictures under it; existing headings are reused, new ones go to the right of what is there, and references already on the board are skipped (works through BoardCraft's sync repository; uses BoardCraft's sync settings on the same device, or asks once for the repository and token).
- **Links remember the view:** filters, sort, search and the open item live in the address, so a bookmark or the **🔗 Link** button reopens exactly that view.
- **iPad / touch:** filters open as a pull-up sheet with a live count, buttons are finger-sized, swipe left/right between items (down to close), and long-press a card to preview its video in place.
- Data saver is on by default: films only load when you press play. Boards and notes are kept in the browser on each device.

## What's in this repository

| Path | What |
| --- | --- |
| `docs/` | The viewer (GitHub Pages). `data.js` is the index; `films/` and `stills/` are the 630 style films (H.264, 1024×576, 24 fps, 144 frames) and posters, plus 16 alternate takes. |
| `tools/` | Scripts that rebuild it from the `cpp-3d-styles.zip` release asset: `extract_films.py`, `fetch_recipes.py`, `build_groups.py`, `make_batches.py`, `build_data.py`; `ratings.jsonl` holds the Blender ratings. |

## Credit and licence

All films, stills, recipes and source belong to Peter Gostev and contributors and are used under the MIT licence of [petergpt/cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles) (copied in [LICENSE](LICENSE)), which covers the 630 style films and the Night Shift films. The viewer itself is also MIT.
