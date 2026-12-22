# Rolemesh — the right skills, meshed by role

By **Mohammad Shafee**. For anyone whose AI has many skills installed and
still picks the wrong one — or only one.

Normal work comes from one skill. Premium, professional, elegant work comes
from the exact set: direction, visual/3D, motion, voice, captions, render and
a quality check for a reel; design system, build, motion, 3D, copy and audit
for a website; composition, generation, typography, colour and check for a
poster. This skill scans your installed skills, fills every role with the best
one for that job, resolves conflicts (one motion engine, one framework, one
generator), names missing roles honestly, and fixes the execution order.

## Use it

```bash
python3 scripts/compose.py "premium 3d explainer reel with voice and captions"
python3 scripts/compose.py --json "luxury perfume poster, bold typography"
python3 scripts/compose.py --self-test
```

Or just install the folder in your AI's skills directory and ask for the work;
SKILL.md makes the AI compose the set first, read only the chosen skills, and
build in role order. Works in any AI: plain Markdown plus one dependency-free
Python script. No code execution? SKILL.md carries the role tables for doing
the same selection by hand.

## Install

Copy this folder into your skills directory (`~/.claude/skills/`,
`~/workspace/custom-skills/`, or your tool's equivalent). The composer scans
common skill folders automatically; pass `--roots a,b,c` for custom locations.

## Version

1.2.0, 22 December 2026. Renamed to Rolemesh — small, simple, unique. Same engine.

1.1.0, 22 December 2026. Three modes: Auto (best set shown before work, default), Guided (questions first, set from answers), Options (A/B/C candidate sets to choose).

1.0.0, 22 December 2026. First release: role tables for video/image/website,
deterministic composer script with conflict and gap handling, self-test.

## Licence

Copyright (c) 2026 Mohammad Shafee. All rights reserved. Personal install and
use with any AI is permitted. Copying, modifying, redistributing or commercial
use needs prior written permission. See LICENSE.

Pairs with [Omni Skill Router](https://github.com/shafee05/omni-skill-router): Omni routes the task, Composer builds the exact skill set.
