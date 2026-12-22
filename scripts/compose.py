#!/usr/bin/env python3
"""Compose the exact set of installed skills for a task — not one skill, a team.

Scans skill folders, reads each SKILL.md frontmatter, classifies the task,
then fills every role the deliverable needs with the best installed skill for
that role. One owner per role, conflicts resolved, gaps named honestly.

Usage:
  compose.py "premium 3d explainer reel with voice and captions"
  compose.py --json "luxury perfume poster"
  compose.py --roots ~/skills,/opt/skills "landing page with 3d hero"
  compose.py --self-test
"""
import argparse, json, os, re, sys
from pathlib import Path

DEFAULT_ROOTS = ["~/workspace/custom-skills", "/opt/muse/skills",
                 "~/.claude/skills", "~/.codex/skills", "~/.muse/skills"]

# Deliverable -> ordered roles. Each role: keywords that prove a skill fits it.
ROLES = {
 "video": [
  ("direction/script", "script hook story storyboard direction open-loop narrative scene"),
  ("visual/3d", "3d three.js blender realistic graphics render scene character model"),
  ("motion/animation", "animation motion gsap easing transition kinetic movement"),
  ("voice/audio", "voice tts speech audio sound music narration whisper"),
  ("captions/typography", "caption subtitle typography text kinetic type"),
  ("edit/render", "ffmpeg edit render export encode video hyperframes remotion"),
  ("quality-check", "check verify audit quality gate review sync face lock"),
 ],
 "image": [
  ("concept/composition", "composition layout poster design concept art direction"),
  ("image-generation", "image generate generation photo picture illustration thumbnail"),
  ("typography/brand", "typography type logo brand identity lettering"),
  ("colour/finish", "colour color palette enhance upscale retouch polish premium"),
  ("quality-check", "check verify audit quality review"),
 ],
 "website": [
  ("design-system", "design system ui ux premium elegant layout typography colour"),
  ("build/framework", "react next.js frontend html css component website landing"),
  ("motion/animation", "animation motion gsap scroll micro-interaction transition"),
  ("visual/3d", "3d three.js webgl shader glass particle hero"),
  ("copy/content", "copywriting copy content headline seo writing"),
  ("verify/audit", "audit test verify accessibility performance check review"),
 ],
 "generic": [
  ("core", ""), ("support", ""), ("quality-check", "check verify audit test review"),
 ],
}
TRIGGERS = {
 "video": "video reel short explainer animation motion film clip youtube instagram thumbnail voice caption",
 "image": "image poster picture photo thumbnail wallpaper banner logo illustration pin",
 "website": "website landing page site web ui dashboard portfolio app frontend",
}
# Curated synergy: skill -> (roles it owns well, boost). Only boosts skills that
# are actually installed; unknown skills compete on description keywords alone.
CURATED = {
 "directed-animation": (["motion/animation", "direction/script"], 6),
 "gsap-official": (["motion/animation"], 6),
 "threejs-skills": (["visual/3d"], 6),
 "realistic-graphics-effects-15": (["visual/3d", "colour/finish"], 5),
 "explainer_reel_check": (["quality-check"], 7),
 "explainer-videos": (["direction/script"], 5),
 "open-loop-script": (["direction/script"], 5),
 "hyperframes": (["edit/render"], 5),
 "ffmpeg": (["edit/render"], 4),
 "frontend-design": (["design-system"], 6),
 "avoid-ai-design": (["design-system", "verify/audit"], 5),
 "webcraft-atelier": (["design-system", "build/framework"], 5),
 "impeccable": (["design-system", "verify/audit"], 4),
 "liquid-glass": (["visual/3d"], 4),
 "logo-design": (["typography/brand"], 5),
 "higgsfield-generate": (["image-generation", "visual/3d"], 4),
 "locked_reference_image_check": (["quality-check"], 5),
 "typography-explainer-reel": (["captions/typography"], 6),
 "chatterbox-tts": (["voice/audio"], 5), "fish-speech": (["voice/audio"], 5),
 "nextjs-turbopack": (["build/framework"], 5), "copywriting": (["copy/content"], 6),
 "hallmark": (["design-system"], 4), "claude-shorts": (["direction/script"], 4),
 "premium-skill-set-composer": ([], -99),  # never picks itself
 "omni-skill-router": ([], -99),
}
# One primary per conflict group; the rest may only enter via a different role.
CONFLICTS = [
 {"gsap-official", "anime-js", "motion-dev", "motion-dev-animations"},
 {"frontend-design", "webcraft-atelier", "ui-ux-pro-max", "taste-skill"},
 {"higgsfield-generate", "open-higgsfield", "comfyui"},
]
STOP = set("the a an and or with for to of in on premium professional elegant make create build need want".split())

def load_skills(roots):
    skills = {}
    for root in roots:
        p = Path(os.path.expanduser(root))
        if not p.is_dir():
            continue
        for d in sorted(p.iterdir()):
            f = d / "SKILL.md"
            if not d.is_dir() or not f.is_file():
                continue
            text = f.read_text(errors="ignore")[:4000]
            name = d.name
            m = re.search(r"^name:\s*(.+)$", text, re.M)
            if m: name = m.group(1).strip().strip("'\"")
            m = re.search(r"^description:\s*(.+)$", text, re.M)
            desc = m.group(1).strip() if m else ""
            if not desc:
                lines = [l.strip("# ").strip() for l in text.splitlines() if l.strip()]
                desc = " ".join(lines[:3])
            skills.setdefault(name, {"name": name, "desc": desc, "path": str(f)})
    return list(skills.values())

def words(s):
    return {w for w in re.findall(r"[a-z0-9.+#-]+", s.lower()) if w not in STOP and len(w) > 2}

def classify(task):
    tw = words(task)
    best, score = "generic", 0
    for kind, trig in TRIGGERS.items():
        s = len(tw & words(trig))
        if s > score:
            best, score = kind, s
    return best

def compose(task, skills, max_set=8, rank=0):
    kind = classify(task)
    tw = words(task)
    chosen, used, rejected = [], set(), []
    for role, role_kw in ROLES[kind]:
        rk = words(role_kw)
        scored = []
        for sk in skills:
            if sk["name"] in used:
                continue
            hay = words(sk["name"].replace("-", " ") + " " + sk["desc"])
            score = 2 * len(tw & hay) + 3 * len(rk & hay)
            roles, boost = CURATED.get(sk["name"], ([], 0))
            if role in roles:
                score += boost
            elif boost < 0:
                score += boost
            if score > 0:
                scored.append((score, sk))
        scored.sort(key=lambda x: (-x[0], x[1]["name"]))
        if not scored or scored[0][0] < 4:
            chosen.append({"role": role, "skill": None,
                           "why": "no installed skill covers this role — name the gap, use closest fallback"})
            continue
        score, pick = scored[min(rank, len(scored)-1)]
        for group in CONFLICTS:
            if pick["name"] in group:
                for c in chosen:
                    if c["skill"] in group:
                        rejected.append({"skill": pick["name"], "role": role,
                                         "why": f"conflicts with {c['skill']} (same job) — one primary only"})
                        pick = None
                        break
            if pick is None:
                break
        if pick is None:
            chosen.append({"role": role, "skill": None,
                           "why": "best match conflicted with an earlier pick — see rejected"})
            continue
        used.add(pick["name"])
        why = f"score {score}: matches " + ", ".join(sorted((tw | rk) & words(pick['name'].replace('-',' ') + ' ' + pick['desc']))[:6])
        chosen.append({"role": role, "skill": pick["name"], "why": why, "path": pick["path"]})
        for s2, alt in scored[1:3]:
            if alt["name"] not in used:
                rejected.append({"skill": alt["name"], "role": role,
                                 "why": f"near miss, score {s2} vs {score} — same role, weaker fit"})
    picked = [c for c in chosen if c["skill"]][:max_set]
    return {"task": task, "deliverable": kind, "set": chosen,
            "picked": [c["skill"] for c in picked], "rejected": rejected[:8],
            "skills_scanned": len(skills)}


QUESTIONS = {
 "video": ["Format and length? (reel/short/long, seconds)",
           "Style? (3D cinematic, explainer, stickman, realistic, motion graphics)",
           "Voice? (own voice, AI voice, music only, silent captions)",
           "Character/model on screen? (locked face, new character, none)",
           "Where will it post? (Instagram, YouTube, both)"],
 "image": ["Format? (poster, thumbnail, pin, wallpaper, size)",
           "Style? (luxury, minimal, bold, realistic, illustrated)",
           "Text on it? (exact words, typography-led or image-led)",
           "Brand/colours locked? (which palette or logo)"],
 "website": ["What is it? (landing, portfolio, dashboard, store)",
             "Style? (premium minimal, 3D hero, glass, dark/light)",
             "Motion level? (subtle, scroll animation, full cinematic)",
             "Real content ready? (copy, images, logo) or placeholder"],
 "generic": ["What exactly exists when done?", "Any style/format locked?",
             "Deadline or quality first?"],
}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("task", nargs="*")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--roots", default=",".join(DEFAULT_ROOTS))
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--mode", choices=["auto", "guided", "options"], default="auto",
                    help="auto: best set now. guided: print questions first. options: 3 candidate sets to choose from")
    a = ap.parse_args()
    skills = load_skills(a.roots.split(","))
    if a.self_test:
        cases = {
         "premium 3d explainer reel with voice captions": "video",
         "luxury perfume poster with bold typography": "image",
         "elegant landing page with 3d hero and scroll animation": "website",
        }
        ok = True
        for task, kind in cases.items():
            r = compose(task, skills)
            good = r["deliverable"] == kind and len(r["picked"]) >= 4 \
                and "premium-skill-set-composer" not in r["picked"]
            ok &= good
            print(("PASS" if good else "FAIL"), task, "->", r["deliverable"], r["picked"])
        print(f"scanned {len(skills)} installed skills")
        sys.exit(0 if ok else 1)
    task = " ".join(a.task).strip()
    if not task:
        ap.error("give the task, e.g. compose.py 'premium 3d reel'")
    if a.mode == "guided":
        kind = classify(task)
        print(f"Guided mode — answer these, then re-run with answers added to the task:")
        for i, q in enumerate(QUESTIONS[kind], 1):
            print(f"{i}. {q}")
        print(f'Example: compose.py "{task} — <your answers>"')
        return
    if a.mode == "options":
        labels = ["Set A — best fit (recommended)", "Set B — alternative picks", "Set C — lean/fast"]
        for rank, label in enumerate(labels):
            r = compose(task, skills, rank=0 if rank == 2 else rank)
            picks = r["picked"][:4] if rank == 2 else r["picked"]
            print(f"{label}: " + ", ".join(picks))
        print("Reply A, B or C (or mix: e.g. A but swap motion skill).")
        return
    r = compose(task, skills)
    if a.json:
        print(json.dumps(r, indent=2)); return
    print(f"Task: {task}\nDeliverable: {r['deliverable']}  (scanned {r['skills_scanned']} installed skills)\n")
    print("Exact set — one owner per role, in execution order:")
    for i, c in enumerate(r["set"], 1):
        print(f"{i}. [{c['role']}] {c['skill'] or 'GAP'} — {c['why']}")
    if r["rejected"]:
        print("\nRejected near-misses:")
        for x in r["rejected"]:
            print(f"- {x['skill']} ({x['role']}): {x['why']}")

if __name__ == "__main__":
    main()
