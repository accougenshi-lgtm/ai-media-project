# Quality standard & QC gate (adopted 2026-11-22 from the owner's animation brief)

Every video is inspected **after rendering**: contact-sheet frames at every scene change, the first 3 s and last 3 s,
loudness (`volumedetect`), duration/format (`ffprobe`), and a read-through of captions against the fact check.
Score 1–10 and log it in `docs/qc_log.md`.

| Category | What "8+" means for us |
|---|---|
| Visual quality | Looks deliberate and premium on a phone; no flat placeholder art |
| Animation | Real motion (camera moves, parallax, 3D); never a still image with a zoom |
| Consistency | Same objects/characters keep their look and proportions across shots |
| Storytelling | Hook → escalation → payoff; understandable on first watch |
| Retention | No dead stretch > 3 s (Shorts) / no repetitive module (sleep) |
| Audio | Clear voice, consistent level (Shorts −14 LUFS, sleep −20), no clipping |
| Editing | Cuts/transitions on purpose, pacing matches the narration |
| Originality | Script, math and visuals are ours; not interchangeable with other channels |
| Technical | Correct resolution/aspect, no artefacts, full length, captions in sync |
| Policy & copyright | Licensed/self-made assets only, facts sourced, advertiser-friendly |

## Gate
- **Hard blockers (any failure = do not publish):** copyright, factual error, technical defect, policy/safety.
- **Craft categories:** target **8+**. Publishing floor **6** while the animation pipeline is being upgraded, because the owner's
  "post once a day" rule comes first. The floor rises to 7 once Blender hero shots are routine, and to 8 when every category
  reaches 8 on 5 consecutive videos.
- Fix loop: name the defect → smallest fix → re-inspect that section → one final full check. **Max 2 fix attempts per defective shot.**
- If a video can't pass, try one alternative concept; if that fails, report the blocker to the owner rather than posting filler.

## Honest baseline (videos already published)
| Video | Visual | Anim | Consist. | Story | Retention | Audio | Editing | Orig. | Tech | Policy |
|---|---|---|---|---|---|---|---|---|---|---|
| EP002 Moon sleep | 6 | 4 (slow pan on stills) | 8 | 7 | 7 | 7 | 6 | 8 | 8 | 9 |
| EP004 Moon leaving (Short) | 5 | 5 (2D motion graphics) | 8 | 7 | 7 | 6 (no music/SFX) | 6 | 7 | 8 | 9 |
Weakest areas: **animation and visual quality**, then **audio** (no SFX/music in Shorts).

## Owner direction on visuals (2026-12-08)
- Simple or cartoonish visuals are fine **as long as real footage is cut in between** (NASA/ESA-PD photos and video, mission imagery), plus standard editing craft (motion, cuts on purpose, captions, sound design).
- No graphics card / paid render power until growth makes visuals the actual bottleneck. Production now runs on the owner's PC (i5-10500, Intel UHD 630 Quick Sync): a 60-min sleep video renders in ~35 min, so Blender shots are affordable in time, not just money.
- Priority order for visual upgrades: more real footage per video > editing tricks/pacing > 3D hero shots.

### 2.5D parallax shots (built 2026-12-08, `pipeline/parallax.py`)
A still PD/self-made painting is cut into depth layers (circle/ellipse/polygon/mask-file cut-outs, background holes filled),
then a virtual camera pushes/drifts through them with sun glow, two haze layers, foreground dust, grain and vignette.
- One JSON spec per image in `assets/parallax/` (example: `red_sun.json`, NASA PIA13994). Layers are cut once and cached.
- In a Shorts storyboard: `"bg": {"parallax": "assets/parallax/red_sun.json"}`. short_v2 keeps the ≤2.4 s cut rhythm with alternating push-in/pull-out.
- Standalone: `python pipeline/parallax.py assets/parallax/red_sun.json out.mp4 [--size 1080x1920] [--dur 12]`.
- Speed on the PC: ≈2.5 s of render per 1 s of 1080p video (12 s shot ≈ 30 s), CPU only, parallel chunks.
- Craft rules: move little and slowly (fg ≤ ~70 px per shot); pick images with clear depth (round bodies, horizon, foreground object);
  check the cut edges at full res; it's a seasoning between real footage, not a replacement for it.

### Real NASA video shots (built 2026-12-09, `pipeline/short_v2.py`)
- Storyboard: `"bg": {"video": "<images.nasa.gov video id>", "ss": 23, "x": 0.8, "fit": 1.18}`. `ss` = start second, `x` = crop position (0 left, 1 right), `fit` < 1 shrinks the clip onto black, > 1 zooms in (hides letterbox bars).
- Downloads the ~large.mp4 to assets/cache (large files: don't commit). Check a contact sheet first for burned-in text and title cards, and credit each clip in assets/pd/credits.json.

## Upgrade roadmap (free tools only)
1. **Blender 3D hero shots** (installed 2026-11-22, `pipeline/blender/space_shot.py`): Cycles on CPU ≈ 12 s/frame at 540×960
   while sharing the CPU → a 4 s shot ≈ 20 min. Plan 1–2 hero shots per Short, rendered ahead in the 10 AM session.
   Next: a proper day/night terminator, a moon variant, camera paths (orbit, flyby, push-in).
2. **2D engine upgrades:** parallax star layers, eased camera moves, whip/crossfade transitions, kinetic typography.
3. **Sound design:** synthesized whooshes, impact hits, a subtle music bed for Shorts (original, generated with ffmpeg).
4. **Brand element:** one recurring visual signature (an "amber measuring line" that draws the key number every video).
5. Paid AI video (Higgsfield has 8 free credits ≈ 1 clip): only with the owner's OK, and only if a test clip clearly beats Blender.
- Drip-feed (Paddy Galloway study, 12-02): each Short beat carries one idea in ≤ ~20 spoken words; split longer beats. Titles use our real, non-round derived numbers where possible.
