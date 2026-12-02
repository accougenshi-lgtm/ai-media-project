# Creative log: original work and production decisions per video
(Evidence of original creative contribution for YPP review. Scripts live in episodes/, fact checks in docs/factcheck_*.md.)

| Date | Video | Original contributions | Key decisions |
|---|---|---|---|
| 2026-11-22 | EP002 Moon Facts to Fall Asleep To (82sf45vCeqM) | Original 12-chapter script (3.7K words); procedural moon/earth/eclipse paintings coded from scratch; original ambient pad synthesized; custom voice preset | Sleep format chosen from YouTube data (median 133K views); calm pacing measured against leaders |
| 2026-11-22 | EP004 The Moon Is Leaving Us (pSZKjWZYPZM) | Original script + 6 hand-coded animated scenes (laser pulse, ruler, shrinking-eclipse) | 30 s length from Shorts outlier research; loop ending; numbers derived on screen |
| 2026-11-23 | Clip: It May Rain Diamonds on Uranus and Neptune (4fpv4LcdZJ4) | Fact from our EP003 script + our narration; new procedural ice-giant painting made for the clip; captions timed by STT | Clip format test (owner suggestion); trimmed spoken label so the hook opens the Short |
| 2026-11-23 | Clip: Will Andromeda Hit the Milky Way? Maybe Not (qzlnjNx-9oU) | Same, with a galaxy painting; corrected label-trim bug caught by QA (first sentence had been cut) | QA caught STT-label mismatch three ways; fixed with script-anchored trimming |
| 2026-11-23 | Clip: The Sun's Last Lap Began With the First Dinosaurs (YdGlyoar9oo, sched 11-24 09:30) | EP003 fact 10 + our narration; procedural sun painting; custom short headline | Headline length rule (≤10 words) + UK-spelling captions added after QA |
| 2026-11-23 | Clip: Voyager 1 Is 24 Billion km Away and Still Listening (ehqacZVfdMQ, sched 11-24 15:30) | EP003 fact 35 + our narration; deep-field painting | QA found year-reading + hyphen-caption bugs, both fixed |
| 2026-11-23 | EP003 100 Quiet Facts About the Universe (-BlXAL_div4, sched 11-24 21:00) | 5.8K-word original script, 100 sourced facts, 6 new procedural scene types, original pad | Held 1 day to fix 'Fact'→'Vact' TTS defect found by blind QA (5/12 → 11/12) |
| 2026-11-24 | Clip: Why Venus Is Hotter Than Mercury (P7W93AWOSmQ, sched 11-25 09:30) | EP003 fact + our narration; new pale-yellow Venus painting | Caught wrong-colour planet in QA (blue → Venus kind) |
| 2026-11-24 | EP005v2 original: This Black Hole Has Been Humming for Millions of Years (0SmO4YZxau4, sched 11-25 15:30) | First short_v2 build: NASA image, B-flat cue tone, word-synced counter to 57, 5-stem mix | 124 MB grain-heavy encode → capped bitrate (30 MB); pipeline default fixed |
| 2026-11-24 | Clip: There's a Giant Cloud of Alcohol in Our Galaxy (DheBD0PdbKA, sched 11-26 09:30) | EP003 fact 89 + our narration; nebula painting; custom hook | Publish stalled twice on approval prompts; owner said go |
| 2026-11-25 | Clip: The Sun Loses 4 Million Tonnes Every Second (Pv9H3-ND9qc, sched 11-26 15:30) | EP003 fact 6 + our narration; sun painting; E=mc² math in description | Published when owner present (unattended publish stalls) |
| 2026-11-26 | EP006 original: Will an Asteroid Hit Earth in 2032? ☄️ (5xWsCf1yKso, sched 11-27 09:30) | short_v2, Real Question title, statement hook, loop bridge; 2024 YR4 story Earth → Moon → miss (JWST 22,900 km) | QA caught NASA PIA24101 being an orbit diagram, not Bennu → Eros photo; caption numbers split by Whisper → merged |
| 2026-11-26 | EP007 original: You're Moving 1.3 Million km/h Right Now 🌍 (k4kiK-XLHQA, sched 11-27 15:30) | short_v2, motion theme (cosmoinmotion study), statement title; spin/orbit/galaxy/CMB + why you can't feel it (0.06% g) | Dropped "2 million" (Local Group, not you); beat drift fixed via difflib alignment |
| 2026-11-26 | EP008 original: A Nearby Star Is Orbiting the Galaxy Backwards ⭐ (BPbXi4GOKks, sched 11-28 09:30) | short_v2, motion theme #2 (statement title), Kapteyn's Star 293 km/s, Moon-width in 215 yr, ω Cen theory flagged as debated | Counter missed its word when STT wrote "290" → counter matches digits too |
| 2026-11-30 | EP010 Voyager 1 one light-day (aPMhh24Ysnw, sched 11-30 09:30; moved from missed 11-28 15:30) | original Short, statement title; NASA PD images + deepfield painting | publish stalled 3× on approval, owner unblocked 11-30 |
| 2026-11-30 | EP011 They Blamed the Pigeons (p5Gk3YuB9vk, sched 11-30 15:30) | story-hook test #1; self-made CMB illustration | owner approved publish 11-30 |
| 2026-11-30 | EP012 Little Green Men (05BUmPXWf0A, sched 12-01 09:30) | story-hook test #2 | owner approved publish 11-30 |
| 2026-11-30 | EP013 Turn Voyager Around (HgB9plv1z8s, sched 12-01 15:30) | story-hook test #3 | owner approved publish 11-30 |
| 2026-12-02 | EP009 Planets That Shouldn't Exist, sleep 60.8 min (wDcqygmDoSU, sched 12-01 21:00) | slower dark_sleep voice (114 wpm), 3.2 s paragraph pauses | owner approved publish 12-02 00:07 UTC |
| 2026-12-02 | EP014 Every Human Alive Fits Inside Rhode Island (5VKzR9mUJWE, sched 12-02 09:30) | fact-first arm of the story-hook test | owner approved publish 12-02 |
| 2026-12-02 | EP015 There's a Planet Where It Rains Rock (rqiacVYvFWo, sched 12-02 15:30) | fact-first arm; rebuilt after a failed clip_short attempt | owner approved publish 12-02 |
| 2026-12-02 | EP016 She Was Told Her Discovery Was Impossible (CsxoyFpgkf0, sched 12-03 09:30) | story hook on a proven topic (Sun); agency + mystery, no stakes | owner approved publish 12-02 |
| 2026-12-02 | EP017 This Blue Planet May Rain Glass Sideways (gHRWuPzQyQM, sched 12-03 15:30) | fact-first; agency + mystery | owner approved publish 12-02 |
