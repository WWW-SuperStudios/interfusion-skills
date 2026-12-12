# Interfusion Cardify

Early, in progress. Review two decisions for a journal launch.

## Install

Once the repository is available, use Node.js with npx in your project.

```sh
npx skills add WWW-SuperStudios/interfusion-cardify
```

## Offline demo

From this folder with Python 3.10+ (standard library only, tested with 3.15.3), run

```sh
python3 build.py
```

Open cardify.html. Press → twice. Expect Latest story and Related story. Press Z to reconsider the second choice.

Open the generated file in a modern browser with JavaScript enabled. Use ← or 1 for the left option, → or 2 for the recommended right option. Swipe the question or use the buttons. Undo with Z. Browser storage is local to this review and may be unavailable or vary for file URLs. Clear site data to erase answers. Keep one tab per review.

To customize, work in a copy and change example.json. Keep each field under 1001 characters, up to 1000 decisions and 1 MiB total. Move the previous HTML before rebuilding a changed review. The output embeds your content, so keep it local. Developer → Inspect shows recent events by index without review text. Search or select JSON to copy it. Event links apply in the current tab.

## Check and remove

Run `python3 -B test.py`. To uninstall from your project use `npx skills remove interfusion-cardify`. Delete generated HTML separately if present.

MIT © 2026 WWW SuperStudios
