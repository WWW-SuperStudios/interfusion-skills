# Interfusion Chronicle

Early, in progress. Estimate parallel capacity from completed runs of one task.

## Install

Once the repository is available, use Node.js with npx in your project.

```sh
npx skills add WWW-SuperStudios/interfusion-chronicle
```

## Offline demo

From this folder with Python 3.10+ (standard library only, tested with 3.15.3), run

```sh
python3 plan.py
```

Expect two slots at 0.6 cores and 300 MB per job. Supply at least five comparable runs. Each cost uses the nearest-rank 75th percentile independently.

Use decimal MB and CPU cores. Idle is a fraction from 0 to 1. The estimate leaves 20% of CPU and the larger of 20% or 3000 MB of memory free. Pressure set to true stops new work. Use positive job sizes (at least 0.001 core and 1 MB).

For a read-only macOS or Linux estimate run `python3 plan.py --live`. This replaces the sample signals using one-minute load per logical core as a rough busy fraction and available memory (free plus inactive on Mac). Pressure is unknown in this mode. Disk, thermal state, containers and competing jobs can change the answer. No leases or process control.

Pass a local JSON file up to 1 MiB as the first argument to replace example.json. Use --developer for timing or --inspect for a JSON event. Add a search term after --inspect to filter the line by content or trace ID. Paths are omitted. Invalid input exits with status 2.

## Check and remove

Run `python3 -B test.py`. To uninstall from your project use `npx skills remove interfusion-chronicle`. Delete generated HTML separately if present.

MIT © 2026 WWW SuperStudios
