# Selection rules, deterministic

Copyright (c) 2026 Mohammad Shafee.

This reference carries the full selection logic in plain Markdown. No code
needs to run. The AI applies these rules by reading installed skill names and
one-line descriptions only, then reads the full text of chosen skills only.

## Step 1, classify the deliverable

Count how many trigger words appear in the task, ignoring common filler words
(the, a, an, and, or, with, for, to, of, in, on, premium, professional,
elegant, make, create, build, need, want) and words of three letters or fewer.

Video triggers: video, reel, short, explainer, animation, motion, film, clip,
youtube, instagram, thumbnail, voice, caption.
Image triggers: image, poster, picture, photo, thumbnail, wallpaper, banner,
logo, illustration, pin.
Website triggers: website, landing, page, site, web, ui, dashboard, portfolio,
app, frontend.

Highest count wins. Tie or zero: generic. A named format in the task, such as
reel or poster, breaks ties toward that deliverable.

## Step 2, roles in execution order, with fit keywords

Video: direction/script (script, hook, story, storyboard, direction,
open-loop, narrative, scene), visual/3d (3d, three.js, blender, realistic,
graphics, render, scene, character, model), motion/animation (animation,
motion, gsap, easing, transition, kinetic, movement), voice/audio (voice,
tts, speech, audio, sound, music, narration, whisper), captions/typography
(caption, subtitle, typography, text, kinetic, type), edit/render (ffmpeg,
edit, render, export, encode, video, hyperframes, remotion), quality-check
(check, verify, audit, quality, gate, review, sync, face, lock).

Image: concept/composition (composition, layout, poster, design, concept,
art, direction), image-generation (image, generate, generation, photo,
picture, illustration, thumbnail), typography/brand (typography, type, logo,
brand, identity, lettering), colour/finish (colour, color, palette, enhance,
upscale, retouch, polish, premium), quality-check (check, verify, audit,
quality, review).

Website: design-system (design, system, ui, ux, premium, elegant, layout,
typography, colour), build/framework (react, next.js, frontend, html, css,
component, website, landing), motion/animation (animation, motion, gsap,
scroll, micro-interaction, transition), visual/3d (3d, three.js, webgl,
shader, glass, particle, hero), copy/content (copywriting, copy, content,
headline, seo, writing), verify/audit (audit, test, verify, accessibility,
performance, check, review).

Generic: core, support, quality-check (check, verify, audit, test, review).
Core is the most specific skill for the deliverable; support is the best
remaining helper that does not duplicate core.

## Step 3, score every installed skill per role

For each role, consider only installed skills not already chosen. Score equals
two points per task word found in the skill name or description, plus three
points per role keyword found there, plus the curated boost below when the
skill is a known owner of that role. Rolemesh and Omni Skill Router never
pick themselves. Highest score wins the role; ties break alphabetically by
skill name, so the same library and task always give the same set. A best
score under four means no honest cover: name the gap, state the closest
fallback, never invent a skill.

Curated owners and boosts: directed-animation owns motion/animation and
direction/script, boost 6. gsap-official owns motion/animation, 6.
threejs-skills owns visual/3d, 6. realistic-graphics-effects-15 owns
visual/3d and colour/finish, 5. explainer_reel_check owns quality-check, 7.
explainer-videos and open-loop-script own direction/script, 5. hyperframes
owns edit/render, 5. ffmpeg owns edit/render, 4. frontend-design owns
design-system, 6. avoid-ai-design owns design-system and verify/audit, 5.
webcraft-atelier owns design-system and build/framework, 5. impeccable owns
design-system and verify/audit, 4. liquid-glass owns visual/3d, 4. logo-design
owns typography/brand, 5. higgsfield-generate owns image-generation and
visual/3d, 4. locked_reference_image_check owns quality-check, 5.
typography-explainer-reel owns captions/typography, 6. chatterbox-tts and
fish-speech own voice/audio, 5. nextjs-turbopack owns build/framework, 5.
copywriting owns copy/content, 6. hallmark owns design-system, 4.
claude-shorts owns direction/script, 4. A curated boost applies only when
that skill is actually installed; unknown skills compete on keywords alone.


27 Dec 2026 curated additions, tested on six tasks: reelforge-studio owns
direction/script for batch video work, 6. castlock-sixty owns direction for
character-consistent shorts, 6. xafam-viral-hooks owns hook/script for XAFAM,
5. faster-whisper owns captions/typography timing, 6. piper-tts is backup
voice/audio only, 3, never final voice when a fluent voice skill exists.
stage-type-motion and orbital-codex-motion own motion for faceless explainers,
5 each, one primary only. remotion-skills owns edit/render discipline, 5.
immersed_logo_batch_check owns quality-check for Pinterest pin batches, 7.
mirrorline owns copy/content hooks, 6. job_application_mail_integrity owns core
for job application mail, 8, with career-ops support 5 and email-management
support 4; never invent skills, never mail without approval. skill-spector
owns quality-check for skill upload safety, 7. shipshape-32 and
prelaunch-security-audit own verify/audit for sites and apps, 6 each.
stock-analysis owns core for trading analysis, 6, trader-risk owns
quality-check/risk, 6; analysis only, never guaranteed tips.

Generic role tables by deliverable, one owner each: Pinterest/image batch:
concept -> generation -> typography/brand -> colour/finish -> batch-check.
Career/mail: core integrity -> resume/document -> copy -> send-check, approval
before sending. Code/repo upload: core build -> docs/README -> safety/quality
check -> verify-live, approval before upload. Trading: data/analysis ->
chart/visual -> risk check -> report, no trade execution without the user.

## Step 4, conflicts, one primary only

Motion engines gsap-official, anime-js, motion-dev, motion-dev-animations:
one primary. Design systems frontend-design, webcraft-atelier, ui-ux-pro-max,
taste-skill: one primary. Generators higgsfield-generate, open-higgsfield,
comfyui: one primary. If a role winner conflicts with an earlier pick, reject
it for that role, record the reason, and either take the next honest
non-conflicting candidate or name the gap. Two motion engines, frameworks,
generators or design systems never both lead.

## Step 5, rejected near-misses and sanity swap

Record the next two candidates per role with their scores as rejected
near-misses, same role, weaker fit. Then sanity-check each pick against its
one-line description: a pick that clearly belongs to another role is swapped
for the best rejected near-miss for that role, reason stated in one line.
Exact set, not biggest set: five to eight skills for visual work, fewer when
roles genuinely merge, never padded. User-named skills always enter the set;
selection fills around them.

## Modes

Auto: apply the rules, show the set before work, no questions unless a
missing fact changes the result.
Guided: ask only the questions that change the set, then re-apply the rules
with the answers added to the task. Video: format and length; style; voice;
character on screen; where it will post. Image: format; style; exact text;
locked brand or colours. Website: type; style; motion level; real content
ready or placeholder. Generic: what exists when done; locked style or format;
deadline or quality first.
Options: Set A best fit, the winners. Set B alternative picks, second-ranked
candidate per role where one honestly exists. Set C lean and fast, first four
roles only. The user replies A, B, C or a mix, and only the chosen set is
used. Plain text options; where option lists are banned, show the single auto
set as plain lines.

## Self-check examples

Premium 3d explainer reel with voice and captions classifies as video and
fills direction, visual, motion, voice, captions, edit and check roles.
Luxury perfume poster with bold typography classifies as image. Elegant
landing page with 3d hero and scroll animation classifies as website. If a
check example classifies wrong, re-read the task words before selecting.

## Best-of-similar precedence, aligned with Omni

When two skills fit the same role, never score them as equals. Apply Omni references/12-best-of-similar.md precedence first: the listed primary best owns the role; fallback/support skills enter only if primary is unavailable, fails verification, the role is exactly their narrow specialty, or the user names them. Curated boosts must not overturn a precedence primary for the same role. Key primaries: video-generation, explainer-videos, explainer_reel_check, reelforge-studio, gsap-official, webcraft-atelier, impeccable, threejs-skills, higgsfield-generate, locked_reference_image_check, chatterbox-tts, faster-whisper, ffmpeg, wide-research, documents, job_application_mail_integrity, stock-analysis, social-publishing, immersed_logo_batch_check, prelaunch-security-audit, shipshape-32, ponytail.
