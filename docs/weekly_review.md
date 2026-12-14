# Weekly reviews (SOP §6C)

## Week 0 (channel launch → 2026-11-22, reviewed 2026-11-22 20:17 CT)
Data: 2 public videos (EP002 sleep 28 min, published 11-22 01:26 CT; EP004 Short 30 s, 11-22 13:00 CT).
Last real numbers: EP002 12 views / 1 like / 1 comment at ~8.5 h (vidIQ, 11-22 10 AM). Channel: 0 subscribers.
Studio analytics: 0 rows (1–2 day lag). **Every performance judgement below = insufficient data** (N far below 100 long / 1,000 Shorts views).

**STOP**
1. Uploading long-form before checking channel limits: EP002's first upload was removed (unverified 15-min cap). Now a pre-upload check.
2. Rendering long videos as one unattended background job: container restarts killed EP003 three times. Keep atomic chapters plus a restart check in every session.
3. Rounding spoken numbers differently from on-screen numbers (EP004: "twenty two thousand" vs 22,800). QA now compares them.

**START**
1. Experiment #1 (5-video batch): **Short length 30–35 s vs the old 70 s pilot style**, measured by APV and 24 h view velocity vs the Shorts median. Control = EP004.
2. New modular 3D asset: Blender "earth" planet with a proper day/night terminator (SOP §2C sun #FFF4E6 + #1E3A5F rim), used as the hook shot in the next Short.
3. New series: **"Cosmic Scale Math"** Shorts (numbered), first entry "What if all 8 billion people stood in one place?" (idea #5, top-ranked, evidence: 453K/41× and 31K at 46 subs).

**CONTINUE**
1. Daily cadence: 2 videos in day 1, both passed fact checks. (Retention: insufficient data.)
2. Evidence-first topic picks: every queued idea cites a real outlier video and its numbers.
3. Sleep pipeline: EP003 (100 facts, 46 min) passed loudness (−18.99 LUFS) and motion QA on the first try. Next sleep video targets ≥90 min (≈12K words).

**Progress toward YPP** (1,000 subs + 4,000 watch hours; after 2027-02-01: 8,000 h): **0 subs**, watch hours not yet reported by Studio.
Owner investment trigger (~2,000 median views/video): not yet measurable.

## Week ending 2026-11-29 (written 2026-11-30)
Data: vidiq_user_channels only (credits 0 until 12-22; YouTube blocked from the server). Per-video retention for this week's Shorts = **insufficient data**. `ideas.py report` has only pSZKjWZYPZM (72 h: 190 views, APV 183%) and the sleep video 82sf45vCeqM (72 h: 40 views, APV 25%, 1 sub).

**STOP**
1. Leaving publishing to an approval prompt with nobody there: the EP010 publish stalled 3×, so Sat 15:30 and all of Sunday were empty, and the worker restarted repeatedly while the prompt was pending.
2. Trusting NASA image IDs by title: 3 wrong images this week (PIA24101 diagram ≠ Bennu; PIA22924 = Voyager 2 data plot; GSFC e000125 = galaxy cluster ≠ CMB). Frame-check every render (kept as a rule).
3. Fact-checking a long sleep script across many short blocks without writing script text: EP009 has sourced ch 2–8 + 10, but there are 0 words of script and the sleep slot has been empty 6 nights. Bottom topics: insufficient data.

**START**
1. Single-variable experiment: **person-first story hook vs fact-first hook** (owner idea, 11-30). Titles stay statement-style; 2 days; EP011 pigeons → Big Bang first.
2. New modular asset: a self-made procedural sky-map/texture generator (`assets/selfmade/`, `{"file":…}` backgrounds), since public-domain CMB maps don't exist (all ESA).
3. New series: "Science Detective" story Shorts (a real person, a puzzle, then the reveal): Penzias & Wilson, Bell Burnell (LGM-1), Sagan's Pale Blue Dot.

**CONTINUE**
1. Channel views grew fastest when 3 Shorts went live within ~24 h (+2,864 views on 11-27→28 vs +847 and +1,165 on the other days; channel totals only, so no single video can be credited).
2. Fact-check files with on-screen labels for illustrations/diagrams and "debated" wording (EP008 ω Cen, K2-18b, diamond planet).
3. short_v2 QA chain (audio WER, motion, loudness at −14 LUFS); all 3 Shorts this week passed after fixes.

**Progress toward YPP** (1,000 subs + 4,000 watch hours): **12 subs** (1.2%), 10,540 lifetime views, 15 videos. Watch hours: not reported (no Studio access).

## Week ending 2026-12-06 (written 2026-12-06 evening CT)
Data: vidiq_user_channels (free) at 2026-12-07 02:20 UTC: **17 subs, 17,629 views, 26 videos**. vs 12-03 16:54 UTC: +3 subs, +2,926 views in ~3.4 days. vs 11-29 review (12 subs, 10,540 views): **+5 subs, +7,089 views in the week**. Per-video retention: insufficient data (credits 0 until 12-22); ideas.py report has no new checkpoints.

**STOP**
1. Leaving finished videos waiting on a per-post approval with nobody around: EP020s (Hera) missed Sat 09:30 and nothing at all went out 12-05 → 12-06 (6 Short slots + 3 sleep slots empty).
2. Trusting raw Whisper words for captions: EP020s v1 showed "DEMORPHOS"/"HOLE". Fixed in short_v2 (script-spelling correction); a script-as-prompt fix was rejected because it hallucinated a line.
3. Reusing generic paintings for specific objects (EP018 Mars-for-Betelgeuse, EP019 Earth reuse). Bottom topics: insufficient data.

**START**
1. Single-variable experiment: **news-hook (event < 2 weeks old) vs evergreen** Shorts, first pair = Hera crater vs next evergreen pivot; score at 72 h once per-video data exists.
2. New modular asset: `episodes/plates/` procedural plate generator (rubble-pile body, spacecraft, impact plume) reusable for asteroid/comet topics.
3. New series: **"What We Did To Space"** (human impacts: DART, Apollo seismometers, Voyager), built on the EP013 story-hook winner.

**CONTINUE**
1. Story/agency hooks on proven topics (EP013 Voyager story 1,253 views at 9 h vs same-topic fact-first 119 at 1 day).
2. Bold-but-true framing with a fact-check file per episode (EP018, EP019, EP020s all sourced).
3. Full QA chain before upload: every Short this week passed WER ≤5%, loudness and motion.

**Progress toward YPP** (1,000 subs + 4,000 watch hours): **17 subs (1.7%)**, 17,629 lifetime views. Watch hours: not reported (no Studio access).

## Week ending 2026-12-13 (written 2026-12-13 evening CT)
Data: vidiq_user_channels 12-13 15:08 UTC: **26 subs, 27,203 views, 42 videos** (the counter lags; 42 public videos summed 27,819 in `public_counts.py` at 15:08). vs 12-06 review (17 subs, 17,629): **+9 subs, +9,574 views in the week**. Per-video public views come from yt-dlp (`research/public_counts.csv`, new 12-09). Retention, CTR and per-video subs: **insufficient data** (vidIQ credits 0 until 12-22, no Studio screenshot). 14-day median 479 views (all uploads) / 632 (Shorts, n=22) vs the ~2,000 trigger.

**STOP**
1. Bottom topics: news/Real-Question and history Shorts. EP020s Hera 304 (72 h), EP021s "living in a black hole" 377 (68 h), EP023s CERN 326 (24 h), EP028s backwards Earth 422 (65.6 h), all under the 632 Shorts median. Sleep: 7 videos, best 90 views (EP029). One news idea (EP038s Roman) is still queued; drop it if it isn't built by 12-18, as already planned.
2. Recurring QA failure: placing text by eye. Text collided with the header, caption band or frame edge in **8 of the week's 17 QC rows** (EP021s, 22s, 26s, 27s, 28s ×3, 32s, 33s, 36s). Second most common: Whisper spelling/merging words, which forced a reworded line (EP022s, 24s, 32s, 34s). Each fix costs a re-render.
3. Wasted work pattern: **plans with no build slot**. Since the work blocks paused 12-10, the 11 AM sessions planned EP038s, EP039s, EP040s and EP041s; **0 of them rendered**, and Wed 12-16 onward has no Short. Also watch the 3D showpiece cost (~90 min GPU each): EP033s had 491 views at 17.6 h, below the Shorts median. That's n=1 and too early (72 h pending; EP037s is the second test).

**START**
1. Single-variable experiment: **Related-video link** from EP024s (Moon's hidden face, 1,505) to EP025 sleep (same subject, 40 views). One Studio field, nothing new published; read EP025 at 3 d and 7 d (plan in experiments.md 12-13). It needs the owner's Studio access, or a tool that exposes the field.
2. New modular asset: a **text safe-zone guard**. A shared layout module that every plate/label/chart drawer calls, which rejects any text box overlapping the header band, caption band or Shorts UI zone before rendering. It goes after STOP #2.
3. New series: **"Spacecraft stories"** (true missions with real NASA footage): Voyager is our best story Short (EP013, 1,704) and best sleep video (EP029, 90). Next: Cassini (EP041s plan) and Parmitano (EP040s plan).

**CONTINUE**
1. "You / your world in an impossible scene" Shorts: EP026s light at walking speed 1,525 (72 h), EP024s Moon 1,504 (72 h), EP031s Sun dying 1,524 (41.6 h), EP027s hole through Earth 1,320 (72 h): about 2.1-2.4x the Shorts median. Not isolated (topics and lengths differ). Velocity: they reach ~90% of their views by ~20 h, then stay flat.
2. Daily uploads. Channel views fell to ~25/day with no new public video (12-05 → 12-07) and came back to +1,100 to +3,500/day on the lagging counter once Shorts went up daily. Channel totals only: correlation.
3. Real footage plus a fact-check per video and the full QA chain: every Short this week passed WER ≤5%, loudness and motion before upload.

Insufficient data this week: retention patterns (no APV), the EP032s ≤28 s length test (479 at 24 h = 0.8x; 72 h pending), and the showpiece-style test (EP033s/EP037s).

**Progress toward YPP** (1,000 subs + 4,000 watch hours): **26 subs (2.6%)**, 27,203 lifetime views (counter). Watch hours: not reported (no Studio access; Shorts views don't count toward the 4,000 anyway). Pace: ~9 subs/week, so ~2 years to 1,000 at this rate; the subs-per-view weakness (12-10) is the gap to close.
