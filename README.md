# C++ 3D Styles Viewer

**Open the viewer:** https://chinoraynon.github.io/cpp-3d-styles-viewer/

A searchable, iPad-friendly viewer for [C++ 3D Styles](https://github.com/petergpt/cpp-3d-styles) by Peter Gostev: 630 six-second style films and 15 longer films. It's built as a study tool for recreating shots in Blender.

- **Filter** by collection, family, camera move, movement, light, mood, scale and colour, or by tag. Search covers titles, actions, tags and style aliases.
- **Frame-accurate player:** step one frame at a time (`,` `.` or ← →), play at ¼× or ½×, see frame number and timecode, jump to the poster frame and save any frame as a PNG.
- **Frame notes:** pause on a beat (a camera move starts, a light changes) and press **M**. Notes show on the timeline and are kept in your browser.
- **Copy Blender brief:** copies camera, movement, light, form, surface, optics, timing, palette, your frame notes and where it sits in the C++ source as Markdown, ready to hand to Claude for a Blender recreation.
- **Films tab:** the 13 Night Shift shorts stream from the author's GitHub release with their full shot lists (tap a shot to jump to it). *Twelve Steps from the Sea* and *Parkour* are released as source only, so you get their shot lists and a link to the source.
- Data saver is on by default: films only load when you press play. Saved styles and notes are kept in the browser on each device.

## What's in this repository

| Path | What |
| --- | --- |
| `docs/` | The viewer (GitHub Pages). `data.js` is the index; `films/` and `stills/` are the 630 style films (H.264, 1024×576, 24 fps, 144 frames) and posters, plus 16 alternate takes. |
| `tools/` | Scripts that rebuild it from the `cpp-3d-styles.zip` release asset: `extract_films.py`, `fetch_recipes.py`, `build_data.py`. |

## Credit and licence

All films, stills, recipes and source belong to Peter Gostev and contributors and are used under the MIT licence of [petergpt/cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles) (copied in [LICENSE](LICENSE)), which covers the 630 style films and the Night Shift films. The viewer itself is also MIT.
