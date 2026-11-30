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
