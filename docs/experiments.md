# Experiments & daily lessons log

Format per day: date · what changed · numbers (48h / 7d) · lesson · next change.


Older entries (2026-11-22 to 2026-12-09): docs/archive/experiments_2026-11-22_to_2026-12-09.md.
Tests started there and still open: EP026s scenario-stack format (12-07), EP032s ≤28 s length (12-09; 24 h 479 = 0.8x, 72 h pending).

## 2026-12-10 10 AM research: EP037 sleep (Sat 12-12 21:00 CT)
- **Variable: subject (Earth's deep future instead of a space tour).** Kept the same as EP031: voice, journey with a scene-first opening, ~65-70 min. **This moves yesterday's planned length test (2 h+) back one video:** today's top breakout is 1.0 h long, and changing subject and length together would teach nothing.
- Hypothesis: Earth deep time beats EP031 on 7 d public views. Confound: Saturday slot. Result: pending.

## 2026-12-10 11 AM strategy (PC)
**Data:** vidiq_user_channels ~17:06 UTC: **21 subs, 20,390 views, 35 videos** (vs 12-09 18:48 UTC, ~22 h: +3 subs, +1,136 views; the video count includes private scheduled ones). vidIQ credits 0 until 12-22, so no AVD/APV/CTR/per-video subs. Public counts at 17:06 UTC: 35 public videos sum to 22,642 (the channel counter lags). Checkpoints already filled at 16:01 UTC: EP024s 24 h 1,403; EP020s 72 h 304; EP016 7 d 432. Nothing new in window at 17:06; the remaining overdue ones were missed and stay empty.
- **14-day median: 620 views** (25 public uploads, any age), 669.5 for Shorts only (n=22), vs the ~2,000 trigger.

**Gaining traction**
- EP024s Moon's other face **1,403** (25.6 h) and EP026s walking-speed light **1,385** (19.6 h): about 2x the 14-day median. EP022s Nibiru had a second wave, 786 at 36 h → 1,004 at 48.5 h.
- EP024s had 1,367 of its 1,403 views by 10 h, so most of its run was over the same day. EP022s shows later waves happen, so keep 72 h as the scoring point.

**Underperforming**
- EP020s / EP021s / EP023s: 304 / 373 / 327 at 74 / 68 / 44 h, all flat.
- Sleep: EP020 26 views at 38 h, EP025 12 at 14 h. Five sleep videos, best 74. EP029 (tonight), EP031 and EP037 are the remaining fair tests.
- EP027s hole through Earth: 136 at 1.6 h; too early. **Length is not obviously the problem:** both new hits run 45-50 s. ≤31 s still leads at ≥24 h old (954, n=15 vs 620, n=13), but the groups differ in age and topic. EP032s remains the test.

**Weakness and fix**
- **Weakness: views don't become subscribers.** 21 subs on 20,390 views is about 1 per 970. It went 14 → 21 between 12-03 and 12-10, about 1 a day; at that pace 500 subs is ~16 months away. No Short's storyboard or the docs' Short scripts ask for a subscribe or give a reason to.
- **Fix (its own test, EP039s, not mixed into EP038s):** end one Short on a spoken, specific reason to come back ("Tomorrow: ..." or "Subscribe for the next impossible number", one line, replacing the loop line). Hypothesis: more subs per 1,000 views, with no fall in views. Needs per-video subs, so score after 12-22 or from an owner Studio screenshot.

**Next video: EP038s, idea #35 (Roman), Mon 12-14 15:30 CT shortB** (first slot no draft claims). Title: **"A Monster Is Hiding Among 300 Million Stars 🕳️ #shorts"** (true: the black hole is there but unseen; answered in the video).
- Why #35 (4.4): #31, #32, #33, #36, #29 are claimed or date-locked. It beats #34 (same score) because the news is fresh (12-07), the footage is real NASA imagery (owner's direction) and it has a huge number plus black hole, a lane that already worked (humming black hole, 1,524). #4 (sound at walking speed) stays held until EP027s/EP028s have 72 h counts (12-13); un-hold if both clear the median.
- **ONE variable: a single continuous zoom, no cuts** (control: our usual multi-cut Shorts).
  - Hypothesis: one unbroken fall from 300 million stars into one orange speck beats our multi-cut Shorts on 72 h public views.
  - Change: one shot start to end. Same voice, captions, sound design.
  - Result: pending. Compare 72 h public views with the median of EP031s, EP032s, EP034s, EP036s.
  - Conclusion: pending. ≥1.5x → repeat on idea #34; ≤1.0x → drop it. Confounds: news topic, Monday slot, n=1.
- Script draft (~65 words, ≤28 s; check after TTS):
  1. "There are three hundred million stars in this one picture." (full mosaic, frame 1; header "Real NASA photo"; impact)
  2. "NASA's new Roman telescope took it in less than a day." (zoom starts)
  3. "See that tiny orange speck? Keep falling." (thin ring on the speck, then gone; riser)
  4. "Up close, it's a sea of stars. And hiding in the middle, unseen, is a monster black hole." (NASA galactic-centre close-up; impact)
  5. "It weighs as much as four million Suns."
  6. "And this was the blurry version. NASA hadn't finished focusing yet."
- Facts, read today: 300 million stars, 28 fields, speck and unseen black hole: science.nasa.gov/missions/roman-space-telescope/nasas-roman-reveals-milky-way-heart-home-of-monster-black-hole/. Same page: "in under a day" and 10 gigapixels, and taken "before its focus was precisely tuned" (McEnery). **Still to source in docs/factcheck_ep038s.md:** four million Suns (NASA Sgr A* page). Line 6: "blurry" is our word for "bleary-eyed"; soften to "before its focus was fully tuned" if it reads as an overclaim.
- Media: downloads at science.nasa.gov/asset/roman/galactic-center/ (choose the 25-60 MB jpeg, not the GB ones) + close-up assets.science.nasa.gov/content/dam/science/missions/rst/science/first-images/galactic-center/GalaxyCenter.jpg. Credit "NASA, STScI, Caltech/IPAC" + image processors; **confirm the reuse terms before rendering**, log in assets/pd/credits.json.
- Build: pre-render one 1080x1920 zoom as a self-made clip (method: episodes/ep036s_clips.py; crop from the source at each step, then register and crossfade into the close-up so it never upscales), geometric zoom rate. short_v2 splits clips every ~2.4 s but plays on from `ss`, so give each beat the same clip with `ss` = the beat's start time, and QA that no frame jumps. No fake stars or added detail.

## 2026-12-10 EP037s first-person fall into Jupiter (owner request)
- **Hypothesis:** the showpiece style in first person beats the 14-day median at 72 h. Second showpiece after EP033s, so the pair tells us more than one video. Several things differ from older Shorts, so a win only supports the style. Result: pending.
- Tool: pipeline/storm.py renders 3D clouds, gloves and liquid metal on the PC's Intel graphics (`pip install moderngl`), about 3 s per 1080p frame, so about 90 min per Short.

## 2026-12-11 11 AM strategy (PC)
**Data (17:06 UTC):** vidiq_user_channels: **23 subs, 23,899 views, 38 videos** (24 h earlier: 21 subs, 20,390 views, so +2 subs and +3,509 views on that counter, which lags). Public counts: 38 public videos, 24,319 views. vidIQ credits 0 until 12-22, so no AVD/APV/CTR/per-video subs. No new checkpoint was in window (the 16:00 session recorded EP027s 24 h and EP022s 72 h); older "due" rows were missed and stay empty.
- **14-day median: 426.5 views** (26 uploads, any age), 635 for Shorts only (n=22), vs the ~2,000 trigger. Yesterday: 620 / 669.5. Much of the drop is today's hours-old uploads and low-view sleep videos entering the window; Shorts at least 24 h old are unchanged at 669.5 (n=20).

**Gaining traction**
- EP026s walking-speed light **1,503** (43.6 h) and EP024s Moon **1,499** (49.6 h): best recent Shorts, both nearly flat now. EP027s hole through Earth **893** at 25.6 h.
- "You, inside an impossible scene" (EP026s, EP027s) beats the same week's news and history Shorts: EP020s 309, EP021s 377, EP023s 331. Not isolated: topics, ages and lengths differ.

**Underperforming**
- EP028s backwards Earth: 421 at 19.6 h. EP030s golden record: 184 at 1.6 h (too early).
- Sleep: EP029 17 (14 h), EP025 18 (38 h), EP020 28 (62 h). Best of six ever is 74.

**Weakness and fix**
- **Weakness: sleep videos take the most work and get the fewest views**, and we can't tell whether YouTube isn't showing them (impressions) or people aren't clicking (CTR).
- **Fix: a stopping rule set before the results.** Air EP031 (tonight) and EP037 (Mon 12-14) as planned. If neither passes our best, 74 public views, at 7 d (12-18 and 12-21), recommend the owner pause sleep videos. No new sleep script until then, unless Studio impressions/CTR point to a fix. The owner's every-3-days cadence stands until the owner changes it.

**Order of Shorts (one a day):** Mon 12-14 EP036s · Tue 12-15 EP037s Jupiter if the owner clears it · Wed 12-16 **EP039s cube Earth** · Thu 12-17 EP038s Roman. Roman drops behind because impossible-scene Shorts are outrunning our news ones; cost: it gets staler. #4 (sound) stays held: EP027s clears the median but EP028s doesn't yet, recheck at 72 h on 12-13. The subscribe-line test planned as "EP039s" becomes EP040s.

### Next video: EP039s cube Earth, idea #38, Wed 12-16 09:30 CT
Title: **"Don't Walk Inland on a Cube-Shaped Earth 🧊 #shorts"**
- **Why #38 (4.2):** #32 is date-locked; #34 is the same kind of shot as EP038s; #4 is held; #39 overlaps EP032s (Moon twice as close, airs tomorrow). It suits the first-person showpiece style and the storm.py renderer. Our angle is our own: the outside hit is a climb to the corner, ours is a beach walk that ends in space.
- **ONE variable: an on-screen progress gauge** (altitude readout, next mark hidden as "?"). Control: the same showpiece style without a gauge (EP033s, EP037s).
  - Hypothesis: a visible countdown to the next mark keeps people watching, so it beats the mean of EP033s and EP037s on 72 h public views.
  - Change: thin gauge at the left edge: "SEA LEVEL → 8.8 km EVEREST → ? → 100 km SPACE". Nothing else new in style.
  - Result: pending.
  - Conclusion: pending. ≥1.25x → use it again on #39 (day counter); ≤1.0x → drop it. Confounds: topic, weekday, n=1; score APV after 12-22.
  - Built 12-13 (PC session): gauge at the left edge, square-root scale, SEA LEVEL / ? / ? marks; the "?" turns into EVEREST at 8.8 km and SPACE at 100 km as you reach them; readout "HEIGHT ABOVE SEA LEVEL" counts 7 m → 100 km. The "black sky" mark was left out (no clean altitude for it). Opening differs from the draft above: frame 1 is the cube from space, then a dive to the beach (not boots). Draft 3038805f for Wed 12-16 09:30 CT awaits owner approval.
- **Script draft (~70 words, ≤30 s; check after TTS):**
  1. "Earth is a cube now. You're on the beach." (frame 1: first-person boots, round sea behind, dead-flat plain; gauge at sea level)
  2. "The whole ocean is one round puddle on each side, eighty-five kilometres deep." (look back)
  3. "Ahead, the ground is perfectly flat. So why does it feel uphill?" (gauge starts)
  4. "Sixty-five kilometres in, you're as high as Everest." (breath fogs; gauge 8.8; impact)
  5. "Keep walking. The sky goes black." (music drop)
  6. "Six hundred kilometres in, you just walked into space." (curved shell of air behind you; gauge 100 km)
  7. "And the edge is still three thousand kilometres away." (slow reveal of the cube)
  8. "Real planets can't do this. This much rock crushes itself round." (cube slumps into Earth)
- **Numbers (`python pipeline/cube_earth.py`, exact cube gravity, matches a brute-force sum):** edge 10,270 km; ocean 85 km deep at face centre, shore 1,282 km out; Everest height (8.849 km) 65 km inland; 100 km 606 km inland; edge 3,247 km beyond that; slope feel 8° at the beach, 44° near the edge midpoint.
  - Assumptions to show on screen or in the description: same mass and volume as Earth, uniform density, smooth flat faces, not spinning, all ocean water split over six faces, and it somehow doesn't collapse. "Space" = 100 km-equivalent height by gravity. Distances run straight at an edge.
  - Still to source in docs/factcheck_ep039s.md: ocean volume (NOAA), Everest 8.849 km, the 100 km line, why large bodies go round.
- **Build:** copy the approach of episodes/ep037s_into_jupiter.py; new moderngl scene (flat plain + sea + a spherical shell of air around the planet's centre; a wide cube shot for beats 7-8). Budget ~90 min GPU. Text above the Shorts UI zone. QA: gauge values must match the voice.
- **Blocker:** no session is scheduled to build it (2-hour work block paused 12-10 at the owner's request).

**Renders:** none running and none queued; EP037 sleep still needs its NASA photos, which is production work.
**Tooling:** fixed `ideas.py` crashing on emoji in the Windows console, which hid most of the due/report/rank output.

## 2026-12-12 11 AM strategy (PC)
**Data (17:07 UTC):** vidiq_user_channels: **27 subs, 26,557 views, 41 videos** (12-11 17:06 UTC: 23 subs, 23,899, so +4 subs, +2,658 views on that lagging counter). `public_counts.py --record` at 17:07 UTC: 41 public videos sum to 27,046 views. vidIQ credits 0 until 12-22, so no AVD/APV/CTR/per-video subs. **No checkpoint was in window** (EP031s turns 24 h at ~21:30 UTC; the 10 AM session recorded EP030s 24h, EP024s 72h, RZII 7d, 6LCv 72h). Older "due" rows were missed and stay empty.
- **14-day median: 420 views** (27 uploads, any age); **602.5 for Shorts** (n=22; also 602.5 for the 20 Shorts ≥24 h old), vs the ~2,000 trigger. 12-11: 426.5 / 635.

**Gaining traction**
- **EP031s Sun dying: 1,495 at 19.6 h**, our fastest Short (35 likes, the most of any Short at that age). EP026s walking-speed light 1,512 at 67.6 h; EP027s hole through Earth 1,303 at 49.6 h.
- The three are all "your own world / your own body in an impossible situation". The 12-11 reading holds with one more data point, still not isolated (topics and lengths differ).
- Sleep: **EP029 Voyager sleep 67 views at 38 h**, best early pace of any sleep video (best ever 74, at 7 d+). The Voyager subject also carries our best story Short (1,704). Not yet a pass of the stopping rule; watch its 7 d on 12-17.

**Underperforming**
- EP028s backwards Earth 420 at 43.6 h (0.7x Shorts median). EP032s Moon twice as close: 373 at 1.6 h, too early to judge.
- EP031 sleep (night on every planet): 22 at 14 h. Stopping rule from 12-11 unchanged.

**Weakness and fix**
- **Weakness: production has stalled behind the plans.** Since the 2-hour work blocks paused on 12-10 nothing builds Shorts: the Wed 12-16 and Thu 12-17 Short slots are open and their planned videos (EP039s cube Earth, EP038s Roman) are not rendered. EP037 sleep for Mon 12-14 21:00 is rendered but not booked (`schedule.py need` shows the slot OPEN). From 12-16 on, the daily Short stops, and the plan works around our two best levers (daily cadence and the fast impossible-scene Shorts).
- **Fix:** the owner restarts one work block a day (or tells us which session may build). Without that, the 10 AM and 11 AM sessions only write plans. Order for a single build slot: (1) book EP037 sleep for Mon (rendered, only upload left), (2) EP039s cube Earth (plan done, own renderer), (3) EP040s below, (4) EP038s Roman, which keeps getting staler and should be dropped if not built by 12-18.

**Calendar recommendation for the Sunday review:** idea #32 (January 2027 sky events, slotted 12-28) has competition now: Kronos Space's "Biggest Sky Events Of 2027" is at 1,021,713 views after ~1 day (research_log 12-12). Consider a year-ahead version (2027 total eclipse of 2 Aug etc., to be sourced) around 12-19 to 12-22 rather than waiting. Not decided here: it needs a build slot that doesn't exist yet.

### Next video: EP040s Parmitano, idea #40, Fri 12-18 09:30 CT (shortA, first open Short slot after EP038s)
Title draft: **"He Started Drowning. In Space. 💧 #shorts"** (true: water filled his helmet on a spacewalk; answered in the video).
- **Why #40 (3.95), not the higher scores:** #32 (4.5) is date-locked (see above); #34 is the same shot type as EP038s; #4 is still held (EP028s 72 h comes 12-13); #38 is EP039s; #39 overlaps EP032s, which airs today. #40 is fresh evidence (Sclips 5,908 on 12 subs, 1 day), a true story with **real NASA EVA footage** (the owner's direction: real footage over 3D), and its physics is ours to explain (why water clings instead of falling).
- The subscribe-line test (planned 12-11 as "EP040s") becomes EP041s; it needs per-video subs, which come back on 12-22 anyway.
- **ONE variable: danger-ladder story structure.** Line 1 is a sensation, not a fact; then one rising danger per sentence (neck → ears → eyes → nose → dark → radio dead) before the save. Control: our earlier story Shorts, which open on the twist and explain (EP011s 130, EP012s 1,047, EP013s 1,704, EP016s 432; median 739.5).
  - Hypothesis: the ladder holds people longer, so EP040s beats the 739.5 story median and the 602.5 Shorts median at 72 h public views.
  - Change: structure only. Same voice, caption style, sound design, length band (40-50 s).
  - Result: pending (72 h = Mon 12-21).
  - Conclusion: pending. ≥1.5x story median (≥1,110) → do the ladder on the next true story; ≤1.0x → drop it. Confounds: topic is new for us, Friday slot, n=1; APV after 12-22.
- **Script draft (~95 words, ≤48 s; check after TTS):**
  1. "Something cold is touching the back of his neck. He's in space." (NASA EVA 23 still, close on the helmet; impact)
  2. "It's water. Inside his helmet." (slow push)
  3. "On Earth it would just drip down. Up here, nothing falls. So it clings." (simple self-made diagram: droplet hugging a curved surface)
  4. "It creeps over his ears. Now he can't hear well." (radio crackle drops out)
  5. "It covers his eyes. Then his nose." (darken frame edges)
  6. "And then the Sun sets. Total darkness."
  7. "He can't see the way back. So he follows the cable, by feel, to the airlock." (EVA footage of the tether / airlock)
  8. "He made it. The cause: a clogged filter in his suit's cooling system." (NASA report cover; release)
  9. "Since then, spacewalkers carry a snorkel and an absorbent pad in the helmet." (only if the report or NASA confirms; else end on beat 8. Don't reuse the competitor's "drown without an ocean" close.)
- **Facts to source in docs/factcheck_ep040s.md (none written here as confirmed):** astronaut Luca Parmitano (ESA), EVA 23 on 2013-07-16; volume of water (~1-1.5 L per search excerpts); hearing and sight impaired; sunset during the return; tether/airlock navigation; cause (inlet clog in the fan/pump/separator; check the report's exact wording); the post-incident helmet pad and snorkel fix. Primary source: NASA Suit Water Intrusion Mishap Investigation Report (PDF on nasa.gov) + Parmitano's ESA blog post. Surface-tension line: any physics text (water wets the surface; no weight to pull it off in free fall).
- **Media:** NASA EVA 23 video/photos (public domain, NASA; ESA material only if its licence allows; log in assets/pd/credits.json). The diagram is self-made. No dramatised fake footage of a drowning face.
- **Build:** short_v2.py pipeline, footage-led like EP034s; no GPU work. Estimated 1 work block.

## 2026-12-13 11 AM strategy (PC)
**Data (15:08 UTC):** vidiq_user_channels: **26 subs, 27,203 views, 42 videos** (12-12 17:07 UTC: 27 subs, 26,557). The sub count is one lower than yesterday on a lagging counter; read it as flat, not as a loss, until Studio confirms. `public_counts.py --record` at 15:08 UTC: 42 public videos sum to 27,819 views. vidIQ credits 0 until 12-22 (checked), so no AVD/APV/CTR/per-video subs. **No checkpoint was in its window at 15:08**; **Recorded at 15:36 UTC (`--record`): EP027s 72 h 1,320 (1.1x the 72 h median in `ideas.py report`); EP032s 24 h 479 (0.8x the 24 h median), with no gain since 22.5 h.** EP034s Voyager 443 hits went public on time (16 views at 0.1 h). Older "due" rows were missed and stay empty.
- **14-day median: 479 views** (27 uploads, any age); **632 for Shorts** (n=22), 647 for the 20 Shorts ≥24 h old, vs the ~2,000 trigger. 12-12: 420 / 602.5. EP034s/EP035s were not yet public at 15:08 (slots 09:30/15:30 CT).
- No background renders running or queued (the only python.exe on the PC is an unrelated script). Nothing has been built since 12-12: no EP038s/EP039s/EP040s files exist. Shorts are booked through Tue 12-15; Wed 12-16 onward is open.

**Gaining traction**
- Impossible-scene / your-body Shorts keep their lead and hold it: EP031s Sun dying 1,524 (41.6 h), EP026s light 1,525 (89.6 h), EP024s Moon 1,505 (95.6 h), EP027s hole through Earth 1,320 (71.6 h).
- **Sleep: EP029 Voyager 90 views at 60 h is our best sleep video ever** (old best 74 at 7 d+). The 12-11 stopping rule named EP031 and EP037, but EP029 is the same format: it already clears 74 before its 7 d mark (12-17). So the rule's "pause sleep" outcome is off the table unless EP029 is somehow an exception; the Voyager subject is the common thread with our best story Short (1,704).

**Underperforming**
- **The two Shorts that went up 12-12 both sit near 480:** EP032s Moon twice as close 479 at 23.6 h (20 s length test) and EP033s black-hole showpiece 491 at 17.6 h, vs EP031s 1,495 at 19.6 h. Too early to call (72 h), but EP033s is the first 3D showpiece and cost ~90 min GPU; EP037s (Tue) is the second. If both end below the Shorts median at 72 h, the showpiece style costs more and earns less than the footage-led impossible-scene Shorts.
- EP028s backwards Earth 422 at 65.6 h (420 at 43.6 h, flat). Its 72 h comes ~21:30 UTC; at this pace it misses the median, so **idea #4 (sound at walking speed) stays held** (the 12-11 rule needed both EP027s and EP028s to clear it).
- EP031 sleep 34 at 36 h; EP025 sleep 40 at 84 h.

**Weakness and fix**
- **Weakness: a hit ends where it started.** Every strong Short stops gaining by ~40 h (EP031s +29 views between 19.6 h and 41.6 h; EP024s and EP026s flat after day 2), and nothing sends those ~1,500 viewers to another of our videos. EP025 sleep (far side of the Moon) sits at 40 views while the Short on the same subject (EP024s, the Moon's hidden face) has 1,505.
- **Fix, as its own clean test:** in Studio, set EP024s's **Related video** link to EP025 sleep (one link, no other change to either video). EP025 is nearly flat, so a rise is easy to see.
  - Hypothesis: the link moves EP025 from ~0 to ≥10 new views a day.
  - Change: one Related video link on one old Short. Nothing new published.
  - Result: pending; read EP025 in `public_counts.csv` 3 and 7 days after the link goes on.
  - Conclusion: pending. Clear rise → link every hit Short to its closest long video; none → drop it.
  - Who: needs Studio (the Shorts "Related video" field); vidIQ's update tool may not expose it. For the owner or the next build session; this session does not touch videos.

**Production (unchanged problem, carried from 12-12):** the Wed 12-16 slot is three days out with nothing built. Build order if one slot appears: EP039s cube Earth (Wed) → EP040s Parmitano (Fri) → EP038s Roman (drop if not built by 12-18) → EP041s Cassini (below).

### Next video: EP041s Cassini, idea #43, Sat 12-19 09:30 CT (first open Short slot after EP040s)
Title draft: **"NASA Crashed a Working Spacecraft On Purpose 🪐 #shorts"** (true; the why is answered in the video).
- **Why #43 (4.2):** #32 is date-locked (12-12 note on moving it earlier still stands, still no build slot); #34 is the same kind of shot as EP038s; #4 is held; #38 is EP039s; #39 is a Moon-closer premise right after EP032s (479, below median), so it waits. #43 is a true spacecraft story, our best lane (Voyager story 1,704; Voyager sleep is our best sleep video), with real NASA Cassini images (owner's direction: real footage first), and fresh outside proof: ApexTells 359,028 views (12-12). Our angle is the reason the winner skipped: protect Enceladus's ocean from Earth microbes.
- **ONE variable: the why is held to the last line.** Line 1 states the puzzle ("on purpose"), and the answer (planetary protection) comes only in the final beat; every middle line raises the stakes without giving it away. Control: our story Shorts that open on the twist and explain it straight away (EP011s 130, EP012s 1,047, EP013s 1,704, EP016s 432; median 739.5). EP040s tests a different structure (danger ladder), so the two must not be scored against each other as if they were the same change.
  - Hypothesis: holding the answer keeps people to the end, so EP041s beats the 739.5 story median and the Shorts median at 72 h public views (APV after 12-22).
  - Change: structure only. Same voice, captions, sound, length band (35-45 s), footage-led like EP034s.
  - Result: pending (72 h = Tue 12-22).
  - Conclusion: pending. ≥1.5x story median (≥1,110) → hold the answer on the next true story; ≤1.0x → drop it. Confounds: Saturday slot, topic, n=1.
- **Script draft (~85 words, ≤42 s; check after TTS):**
  1. "In 2017, NASA flew a working spacecraft into Saturn. On purpose." (real Cassini grand-finale image; impact)
  2. "Cassini had spent thirteen years there. It still worked." (Saturn rings mosaic)
  3. "But it was almost out of fuel. Soon, nobody could steer it." (fuel gauge drawn by us, simple)
  4. "And drifting, it could one day hit one of Saturn's moons." (orbit diagram, self-made)
  5. "One moon especially: Enceladus. Cassini had found it spraying water into space, from an ocean under the ice." (real Enceladus plume image)
  6. "An ocean that might hold life." (slow push on the plumes)
  7. "If Earth germs riding on Cassini landed there, we'd never know if life we found was theirs or ours." (release)
  8. "So NASA burned it up in Saturn's sky, to keep that ocean clean." (final signal-loss image/graphic; end)
- **Facts to source in docs/factcheck_ep041s.md (none written here as confirmed):** plunge date 2017-09-15 and the Titan flyby that set it up (2017-04-22) per JPL/ESA search excerpts in research_log 12-13; arrival at Saturn 2004 and "thirteen years" there; fuel nearly spent as the reason the mission had to end; Enceladus plumes and subsurface ocean (Cassini findings); planetary protection as NASA's stated reason (Enceladus and Titan). Primary: NASA/JPL Cassini end-of-mission pages. Line 7 must match NASA's wording on contamination; soften if NASA only says "potentially habitable".
- **Media:** NASA/JPL-Caltech Cassini images and the end-of-mission animation if its terms allow (NASA material is generally not copyrighted; confirm per asset, log in assets/pd/credits.json). Diagrams self-made. No fake Saturn renders.
- **Build:** short_v2.py, footage-led like EP034s; no GPU. About one work block.
