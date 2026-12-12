# Interfusion Skills

Early, in progress. Install five local skills and try a two-job overlap check.

## Install

Once the repository is available, use Node.js with npx in your project.

```sh
npx skills add WWW-SuperStudios/interfusion-skills --skill '*'
```

## Offline demo

From this folder with Python 3.10+ (standard library only, tested with 3.15.3), run

```sh
python3 example.py
```

Expect WAIT for the two menu edits.

Each folder under skills has its own guide, example and test. Run demos from this checkout or from the corresponding installed skill folder.

- [Cardify](skills/interfusion-cardify/README.md) — Review two decisions for a journal launch.
- [Pagify](skills/interfusion-pagify/README.md) — Decide whether a pinned button needs clearer copy.
- [Headroom](skills/interfusion-headroom/README.md) — Explain whether one more job fits on this computer.
- [Chronicle](skills/interfusion-chronicle/README.md) — Estimate parallel capacity from completed runs of one task.
- [Portal](skills/interfusion-portal/README.md) — Check whether two edits can run together.

## Check and remove

Run `python3 -B test.py`. To uninstall from your project use `npx skills remove interfusion-cardify interfusion-pagify interfusion-headroom interfusion-chronicle interfusion-portal`. Delete generated HTML separately if present.

MIT © 2026 WWW SuperStudios
