# Yi Gu — Academic homepage

Hosted via GitHub Pages at https://ustgrain.github.io.

The static site is in `docs/`; configure GitHub Pages to publish from the `main` branch, `/docs` folder.

- Update the biography, experience, education, or contact in `docs/index.html`.
- Update publications in `source/publications.json`, then run `python3 source/update_publications.py` (and adjust the visible category counts if the number of works changes).
- Publication thumbnails live in `docs/assets/publications/`; `source/thumbnail_sources.json` documents their primary sources.
- Style and interactions are in `docs/assets/style.css` and `docs/assets/site.js`.

Only public-facing static website files and publication metadata are included.
