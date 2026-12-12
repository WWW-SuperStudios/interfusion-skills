# Interfusion Pagify

Early, in progress. Decide whether a pinned button needs clearer copy.

## Install

Once the repository is available, use Node.js with npx in your project.

```sh
npx skills add WWW-SuperStudios/interfusion-pagify
```

## Offline demo

From this folder with Python 3.10+ (standard library only, tested with 3.15.3), run

```sh
python3 build.py
```

Open pagify.html. Find pin 1 on Explore. Press → to choose Read story. Expect that choice in the summary.

Open the generated file in a modern browser with JavaScript enabled. Use ← or 1 for the left option, → or 2 for the recommended right option. Swipe the question or use the buttons. Undo with Z. Browser storage is local to this review and may be unavailable or vary for file URLs. Clear site data to erase answers. Keep one tab per review.

To customize, work in a copy and change example.json. Keep each field under 1001 characters, up to 1000 decisions and 1 MiB total. Move the previous HTML before rebuilding a changed review. The output embeds your content, so keep it local. Developer → Inspect shows recent events by index without review text. Search or select JSON to copy it. Event links apply in the current tab.

Replace page.png with a trusted PNG up to 8 MiB. Pin coordinates are percentages from the left and top. The included screenshot is a fictional journal.

## Check and remove

Run `python3 -B test.py`. To uninstall from your project use `npx skills remove interfusion-pagify`. Delete generated HTML separately if present.

MIT © 2026 WWW SuperStudios
