---
name: interfusion-headroom
description: Explain whether another job fits using read-only local CPU and memory estimates or supplied signals.
license: MIT
---

# Headroom

Read [the example](example.json) and [the guide](README.md). Run `python3 plan.py` from this skill's folder in a writable copy. Use the supplied sample unless the user provides local inputs.

Expect WAIT because only 15% of CPU is idle. Change idle to 0.45 for two slots.

Report the actual result. Keep data local. Do not start jobs, apply decisions or upload output. On failure show the corrective step and stop.
