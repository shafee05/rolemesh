---
name: rolemesh
description: Find the exact set of installed skills a task needs — never one skill, a team with one owner per role — so normal work becomes premium, professional, elegant output. Use before any video, reel, image, poster, 3D graphics, animation, motion graphics or website task, whenever many skills are installed and the AI might pick the wrong one or only one, and when the user says use the best skills, pick the right skills, premium set, or Shadow auto/swarm for visual work.
---

Copyright (c) 2026 Mohammad Shafee. This skill is an original work by Mohammad Shafee.

# Rolemesh

One skill makes normal work. The right set makes premium work. A reel is not
"a video skill": it is direction + visual/3D + motion + voice + captions +
render + a quality check, each owned by the best installed skill for that job.
This skill finds that exact set from whatever skills are actually installed,
in any AI, then the AI reads only the chosen skills and builds in role order.

## Difference from a router (e.g. Omni Skill Router)

A router classifies the task and picks the single most specific skill/domain.
This composer goes one level deeper: it decomposes the deliverable into roles,
fills every role from the installed library, resolves conflicts between skills
that want the same job, names missing roles honestly, and fixes the execution
order. Router first if you have one, composer always for visual/premium work.

## Standing rule and three modes

Default for every video, image, poster, 3D, animation, motion or website
task: compose the set FIRST, show the user the set (role → skill, one line
each, only skills that are really useful), then build with exactly those
skills and report them again with the result. Never silently use other
skills; a swap mid-work is announced with its reason.

Mode 1, Auto (default): apply references/selection-rules.md to the task —
best set immediately, shown before work starts, no questions unless a
missing fact changes the result.
Mode 2, Guided: ask the few questions that change the set (format, style,
voice, character, platform, listed in references/selection-rules.md), add
the answers to the task text, then apply the selection rules; the final set
is delivered alongside the actual work. Use when the user asks for
questions, or the task is too vague to pick honestly.
Mode 3, Options: three candidate sets from the selection rules
(A best fit, B alternative picks, C lean/fast); the user replies A, B, C or a
mix, and only the chosen set is used. Present as plain text options; respect
any chat where the user banned option lists/widgets — there, show the single
auto set as plain lines instead.

## Protocol, every task

1. State the deliverable in one line: what exists when done, format, audience.
2. Apply references/selection-rules.md: classify the deliverable, score
   installed skills by name and one-line description for each role in order,
   apply curated boosts and conflict rules, record rejected near-misses and
   gaps. Read-only: names and descriptions only, no code runs.
3. Sanity-swap: read the one-line description of each pick. If a pick clearly
   belongs to another role (keyword accidents happen), swap in the best
   rejected near-miss for that role and say why in one line. Never keep a
   misfit just because it scored highest.
4. Read the full SKILL.md of chosen skills only. Do not load the whole library.
5. Assign ownership: one skill owns each decision. Motion engine, framework,
   image generator, colour system — exactly one primary each; other skills
   advise inside their role, they do not override the owner.
6. Build in role order (direction before motion, design system before build,
   composition before generation, check last). Preview first for visual work:
   screenshot/render, approval, then final build; deploy or post only on explicit approval.
7. Verify with the quality-check pick before calling it done. Report short:
   the set used (role → skill), what was made, what was verified, any gap.

## Role tables

Video / reel / motion graphics: direction/script → visual/3D →
motion/animation → voice/audio → captions/typography → edit/render →
quality-check. Premium means: hook in the first seconds, real movement never
sliding stills, eased motion never linear, one fluent voice, captions synced
word by word, face/identity locked when a model appears, frame check before
sharing.

Image / poster / thumbnail: concept/composition → image-generation →
typography/brand → colour/finish → quality-check. Premium means: one focal
idea readable at thumbnail size, type hierarchy with real contrast, limited
palette with one accent, no AI-slop gradients or random decoration.

Website: design-system → build/framework → motion/animation → visual/3D →
copy/content → verify/audit. Premium means: depth, shadow, light and
reflection where visual; compact pages; mobile and desktop both checked with
real screenshots; accessibility and performance verified, not assumed.

Anything else: core skill → support skill → quality-check. Still a set, still
one owner per role.

## Selection rules

- Exact set, not biggest set: 5–8 skills for visual work, fewer when roles
  genuinely merge. Never pad the set to look thorough.
- Installed only: never invent a skill. A role with no installed cover is a
  named gap with the closest fallback stated — that honesty is part of premium.
- Conflicts: two motion engines, two frameworks, two generators or two design
  systems never both lead. Pick the primary by task fit, demote or drop the
  other, and record the rejection reason.
- Synergy over fame: prefer combinations that hand off cleanly (script skill
  whose output the caption skill consumes, 3D skill whose renders the motion
  skill animates) over individually famous skills that fight.
- User-named skill or tool always enters the set; selection fills around it.
- Learn corrections: when the owner corrects a pick or an output, that class
  of mistake never repeats; the next similar task starts from the corrected
  set and standard, final product first, not a fresh draft.

## Safety, permission first

This skill is guidance text only. It contains no executable code and grants no permissions by itself. Read-only by default: selecting skills, planning and drafting need no extra approval. Before installing anything, downloading files, running code, uploading, publishing, posting, sending messages, deleting data or spending money, explain the exact action and get the user's explicit approval for that action, unless the user already clearly requested that exact action in this conversation. Never ask for, accept, store or repeat passwords, codes or private keys in chat; sign-in happens through the official sign-in page or a secure vault. Respect platform rules and licences; never help bypass access controls, safety checks or payment requirements.

## Premium quality gate

Nothing normal, simple or basic ships. Every deliverable is professional,
premium and elegant: real depth/light/reflection where visual, exact words and
numbers where written, verified before it is shown as done. If verification
cannot run, say exactly what remains unchecked. Install, download, run code, upload, publish, post, send, spend or
delete only on the user's explicit approval for that exact action. Original work
only — learn methods from references, never copy assets, text or branding.
