---
name: interfusion-chronicle
description: Estimate job capacity from past CPU and memory measurements when planning repeated work.
license: MIT
---

# Chronicle

Read [the example](example.json) and [the guide](README.md). Run `python3 plan.py` from this skill's folder in a writable copy. Use the supplied sample unless the user provides local inputs.

Expect two slots at 0.6 cores and 300 MB per job. Supply at least five comparable runs. Each cost uses the nearest-rank 75th percentile independently.

Report the actual result. Keep data local. Do not start jobs, apply decisions or upload output. On failure show the corrective step and stop.
