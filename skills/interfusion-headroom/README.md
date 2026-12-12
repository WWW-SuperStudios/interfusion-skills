# Interfusion Headroom

Early, in progress. Explain whether one more job fits on this computer.

## Install

Once the repository is available, use Node.js with npx in your project.

```sh
npx skills add WWW-SuperStudios/interfusion-headroom
```

## Offline demo

From this folder with Python 3.10+ (standard library only, tested with 3.15.3), run

```sh
python3 plan.py
```

Expect WAIT because only 15% of CPU is idle. Change idle to 0.45 for two slots.

Use decimal MB and CPU cores. Idle is a fraction from 0 to 1. The estimate leaves 20% of CPU and the larger of 20% or 3000 MB of memory free. Pressure set to true stops new work. Use positive job sizes (at least 0.001 core and 1 MB).

For a read-only macOS or Linux estimate run `python3 plan.py --live`. This replaces the sample signals using one-minute load per logical core as a rough busy fraction and available memory (free plus inactive on Mac). Pressure is unknown in this mode. Disk, thermal state, containers and competing jobs can change the answer. No leases or process control.

Pass a local JSON file up to 1 MiB as the first argument to replace example.json. Use --developer for timing or --inspect for a JSON event. Add a search term after --inspect to filter the line by content or trace ID. Paths are omitted. Invalid input exits with status 2.

## Check and remove

Run `python3 -B test.py`. To uninstall from your project use `npx skills remove interfusion-headroom`. Delete generated HTML separately if present.

MIT © 2026 WWW SuperStudios
