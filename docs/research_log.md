# Research log (dated, sourced takeaways from the 10 AM sessions)

## 2026-11-22
- Baseline research: see docs/STRATEGY.md and docs/tiktok_creator_study.md.
- Narration study (owner's suggestion): 5 transcripts across sleep / scary / informative → docs/narration_study.md.
  Biggest finding: our pace (129 wpm) matches the leaders (131–142), but our length (28 min) is far below theirs (2–2.5 h).

## 2026-11-22: 10 AM session (vidIQ: 25 credits used; 80 left this cycle, resets 2026-12-22)
### Outliers: sleep long-form (vidIQ outliers, last 3 months, channels ≤200K subs)
- Slumber Science (3.3K subs): "100 Weird Psychology Facts to Fall Asleep to — No Adverts", 2:30:44, **221.1K views, 388× breakout**, AI-labeled.
  Same channel: "The Strange Ways Your Mind Works — Psychology for Sleep", 2:21, 15.5K (30×).
- Sleepy Mystery Channel (28.2K): "5 Hours of Mind-Bending Mysteries | Will Make You Sleep", 5:40, 339K; "Uncovering The World's Most Secretive Projects | Bedtime Documentary", 2:47, 113K.
- Stephen Dalton's Humorously Dull History for Sleep (11.2K): "History of the Bicycle is So Boring...You'll Fall Asleep", 3:00, 11.9K in 3 days, **8.2% engagement** (humour wins comments).
- Science Into Sleep (1.5K): "100 Quiet Facts About Places No Human Has Ever Seen", 2:49, 3.1K in 1 day.
- Pattern: **2–3+ hours**, "100 [adjective] facts", "to fall asleep to", humour or mystery angle. Several winners are AI-labeled, so AI narration isn't a blocker.
### Outliers: science what-if Shorts (last 3 months)
- Poly Guy 3D (3.4K): "What If Sound Moved at Walking Speed?" 0:33, **182K (106×)**.
- Technically Unwise (46 subs!): "What If 8 Billion People Jumped on One Trampoline?" 0:29, 31K (23×).
- PeanutFilms (3.1K): "8 billion people on a diving board" 0:47, 453K (41×).
- Theory of Odd (1.5K): "What If You Fell Straight Through Earth?" 0:30, 14K, 6.9% engagement.
- BioChok (7.3K): "What If Earth Spun the Other Way? New York Goes Underwater" 1:35, 1.3M (38×).
- Pattern: **26–47 s**, an absurd but concrete premise in the title, the payoff visual. Our EP001 (72 s) is too long.
### Growth lessons
- **YouTube official** (Creator Insider, "YouTube Algorithm 2026", Todd Beaupré, YouTube Growth & Discovery, rHLjxrbXmmY):
  recommendations are *pulled* per viewer, with no single magic metric (long-term satisfaction + surveys); new channels get matched via topic signals,
  "find some viewers who are interested and then build from there"; don't judge a video in the first hours, since evergreen videos can peak months later;
  long videos are often saved for **TV at night** (good for sleep content); series work on TV because they reduce decision fatigue;
  compare retention against similar-length videos; mixing Shorts and long-form on one channel is fine (the system separates audiences); don't turn off subscriber notifications.
- **Shorts retention** (Deven Seenath, KS4GuYap7gg; sells mentorship, so take with salt): two levers, the 3-second stay rate ("swipe ratio") and
  AVD ÷ length; aim for ≥100% via rewatches/loops. Cycle emotions; don't stack the same emotion twice in a row.
### Decisions
1. Shorts: target **30–40 s**, open on the absurd premise, loopable last line. Re-cut EP001 or replace it.
2. Next sleep video: "100 facts" format, ≥85 min (scaling to 2–3 h as render speed improves), a gentle-humour pass.
3. Keep both formats on one channel (official guidance says this is fine).

## 2026-11-23: 10 AM session (free sources only; 0 vidIQ credits)
- yt-dlp search "facts to fall asleep to space", uploaded this week: 8 new videos from ≥7 channels (Soft Lightyears, What A Wonderful World,
  Curious Minds Official, Space Facts to Fall Asleep To, Mustard Explains, Science Sleep Station, Starlitude Space), 43 min–8 h long, 3–292 views so far.
  → The niche is filling fast with near-identical "Space Facts to Fall Asleep To" titles; new uploads start slowly (evergreen pattern).
- Differentiators seen: **news-pegged sleep titles**, e.g. "What Artemis II Saw Behind the Moon" (292 views, best of the week) and
  "Voyager 1 Reaches One Light-Day"; distinctive series names ("Dragon Galaxy Facts"). Generic titles dominate, so a specific premise stands out.
- Decision: next sleep title gets a specific, timely or unusual premise, not "Space Facts to Fall Asleep To". Clip Shorts can ride news pegs
  (our Voyager clip already says "nearly a full day").
- "what if science shorts" this-week filter returned nothing (search filter quirk); rely on vidIQ outliers (Nov 22) for Shorts.

## 2026-11-24: owner-shared reference (different niche: ocean), "Ocean Trenches: The Abyssal Worlds Humanity Still Cannot Explain"
Underwater Earth 4K (tBjrD_BikTg), published 2026-11-21: **6,420 views, 65 likes, 9 comments at ~3 days, ~97 VPH**, 3:52:52 long (vidIQ).
Speech (speech_stats): 24.4K words, **105 wpm**, median sentence 16 words, almost no "you". Slower than our sleep pace (129).
Why it works: (1) mystery-framed title "…Humanity Still Cannot Explain" + "4K"; (2) opening = title restated → vivid image →
paradox ("These are not empty scars") → open question → welcome + like/sub CTA in minute 1; (3) **recency**: cites research "published in 2026",
named trenches/species/exact depths, which beats generic "calm facts"; (4) long SEO description: emoji bullet per segment, many hashtags, closing comment question.
Apply to space (don't copy): long-form "[Topic]: The [Worlds/Signals] Science Still Can't Explain"-style titles that stay true; a **recent-discoveries segment**
in every sleep video (JWST/2025–26 papers, sourced); slow the sleep voice toward ~110 wpm; description template with emoji chapter bullets + closing question.
- 2026-11-24 10 AM (context-limited): transcript snapshot; next sleep script (Exoplanets, 2–3 h, recent JWST findings, ~110 wpm) still to be written in a fresh-context block.
- 2026-11-25: expert research (Anthropic agent docs, 200-day faceless case study, TikTok corpus) -> docs/expert_notes.md

## 2026-11-25: "Real Questions" harvest -> research/real_questions.json (160 questions, 10 topics)
Method: Agent-Reach 1.6.1 (GitHub release, read-only) `youtube search`, 30 question-phrased queries (3 per topic), 12 results each,
keeping titles that contain "?" (Bowie songs, playlists and kids-compilation noise dropped). Wording is verbatim video titles; `how_popular` = view count
returned by the search at fetch time (null when the search didn't report it). Limits: these are **creator** titles, not viewer comments
(video pages and comments were bot-blocked from the cloud run; vidIQ comments cost 5 credits/call, not spent without owner OK). Reddit not used.
Top 10 for Shorts (biggest demand per topic, plus the strongest conspiracy hooks):
1. "Is Earth Actually Flat?" (38,752,028 views) https://www.youtube.com/watch?v=VNqNnUJVcVs
2. "The Fermi Paradox — Where Are All The Aliens? (1/2)" (35,548,607) https://www.youtube.com/watch?v=sNhhvQGsMEc
3. "What If The Sun Disappeared?" (20,882,039) https://www.youtube.com/watch?v=rltpH6ck2Kc
4. "What If You Fall into a Black Hole?" (19,342,746) https://www.youtube.com/watch?v=QqsLTNkzvaY
5. "Can Humanity Stop A Planet-Killing Asteroid?" (9,734,928) https://www.youtube.com/watch?v=dKm7T13X7n4
6. "Is Our Universe Inside a Black Hole?" (8,902,598) https://www.youtube.com/watch?v=vKeCr-MAyH4
7. "How far can Voyager 1 go before we lose contact?" (6,736,049) https://www.youtube.com/watch?v=aalfNIvQaJ4
8. "Will An Asteroid Hit Earth in 2032?" (4,276,096) https://www.youtube.com/watch?v=_-ZB2Z7VtmE
9. "Why is NASA Worried About Betelgeuse Explosion?" (1,303,277) https://www.youtube.com/watch?v=5f9Kz5GsbDE
10. "Nibiru is real  - Want to see proof?" (815,300) https://www.youtube.com/watch?v=O9na0AhFk54
Also notable: "Why Haven't We Been Back To The Moon In 52 Years?" (375,593, RJKg_moRy5w); "Could CERN Create a Black Hole and Destroy Earth?" (1CIr230a_4E, views not shown).
Next: if the owner approves, pull top viewer comments on 3–5 of these via vidIQ (or yt-dlp on the laptop) to get audience wording rather than creator wording.
- 2026-11-25 10 AM (context-limited): added 5 Real Questions ideas from research/real_questions.json to ideas DB (CERN, 2032 asteroid, universe-in-black-hole, Moon return, Nibiru).

## 2026-11-26: viewer-worded Real Questions (YouTube comments) -> research/real_questions.json (+29, now 189)
Method: no laptop was connected to the cloud session, so Agent-Reach/yt-dlp couldn't be used (YouTube bot-blocks the cloud). With owner OK we used
vidIQ `vidiq_video_comments` (order=relevance, maxResult=100, 5 credits/call) on the top-viewed video of 7 topics: 35 credits spent, 40 -> 0
(the 8th call, Planet X wy8fi77t8zU, was refused for lack of credits and not charged). 700 top-level threads plus the replies returned were filtered by
script to non-channel-owner comments containing "?" (306), then hand-picked to **genuine questions** (29). Wording is verbatim. The only edits:
HTML entities decoded, `<b>/<i>` tags removed, and a leading "@handle" of the person being replied to dropped. `how_popular` = likeCount as returned.
Reddit not used. **Short of the 60 target**: most "?" comments on these videos are jokes and memes ("Or is it?", "yesn't", Crysis, Pluto), not questions.
Per topic: mars 7 · aliens / fermi paradox 6 · flat earth 6 · voyager 4 · black holes 3 · asteroid impact 3 · sun dying 0 (all 100 threads were jokes)
· not fetched: planet x / nibiru, betelgeuse, moon landing hoax.
Top 10 viewer questions by likes:
1. "…Will we evolve to be smarter? Will we kill each other? Or will we colonize the stars?…" (4,078 likes) https://www.youtube.com/watch?v=sNhhvQGsMEc
2. "I have a question for flat earth theorists. how far down to I have to dig before I fall out of the world? 10m? 1km? 10km??" (1,662) https://www.youtube.com/watch?v=VNqNnUJVcVs
3. "\"Shouldn't the universe be teeming with spaceships?\" Perhaps it is. … how in the hell are we supposed to see a single starship?" (998) https://www.youtube.com/watch?v=sNhhvQGsMEc
4. "How is that even possible though? There's 200 billion to possibly 2 trillion galaxies… Are the odds of intelligent life just that scarce…?" (70) https://www.youtube.com/watch?v=sNhhvQGsMEc
5. "If they can produce a battery that lasts that long, why can't they make batteries that last longer than a couple of months?" (55) https://www.youtube.com/watch?v=aalfNIvQaJ4
6. "What about sealife? Is there anything in the seawater that would survive for any meaningful length of time on mars?" (51) https://www.youtube.com/watch?v=FkUNHhVbQ1Q
7. "Have you tried traveling to the South pole and keep going down there?" (51) https://www.youtube.com/watch?v=VNqNnUJVcVs
8. "What if Galaxies were spinning flat discs wait they are … What if Earth was a spinning gas planet?…" (49) https://www.youtube.com/watch?v=VNqNnUJVcVs
9. "We only have TWO rockets that can holster tungsten projectiles into a planet killing rock?…" (47) https://www.youtube.com/watch?v=dKm7T13X7n4
10. "…how in the hell is it EQUALLY terrifying that we are not alone as opposed to alone?…" (36) https://www.youtube.com/watch?v=sNhhvQGsMEc
Viewer vs creator wording: creator titles are short, clean "What if X?" / "Is X?" hooks. Viewers (a) ask **follow-ups the video skipped**, e.g. how bright an iced Mars would look,
whether white holes send you to the past, why Voyager's power source outlasts phone batteries, whether 2 trillion galaxies make loneliness impossible;
(b) argue in **concrete, physical, often wrong-but-intuitive** terms ("how do we have sea level", "so the moon just follows us?", "dig before I fall out");
(c) put the question at the end of a long ramble, with typos and "?!" stacks; (d) wrap the core question in jokes: the joke dialogue "Are we alone in the Universe?"
got 4,511 likes but isn't logged as a question. Idea: open Shorts with the viewer's concrete objection ("If the Earth is flat, how far down would you dig?"),
then do the math. Follow-up costs (vidIQ credits renew 2026-12-22, or yt-dlp on the laptop): Planet X, Betelgeuse and Moon-hoax comments.

## 2026-11-26: reference channel @cosmoinmotion_001 (owner-shared), Shorts list via yt-dlp flat list (fetched 2026-11-26, rounded public counts)
Top: "Every star you see is dragging its worlds through the galaxy in a spiral" 1.0M; "A star 13 light-years from us is going the wrong way around the Milky Way" 387K;
"Never Sitting Still" 315K; "Voyager 1 is leaving the Sun at 38,000 mph" 116K; "You live inside a giant bubble — and it's under attack right now." 66K; Cartwheel Galaxy 48K;
"How Earth Will End?" 44K; "The oldest things in our galaxy are still flying around it..." 42K; "Nibiru never came, but astronomers really are hunting a hidden planet..." 37K.
Why it works: one theme (cosmic MOTION) = recognisable series; titles are one surprising true statement aimed at "you/us", the claim IS the hook but the
"why/how" stays open; questions underperform statements on this channel (How Earth Will End? 44K vs statement titles up to 1M). Debunk-adjacent framing works
("Nibiru never came, but... real hidden-planet hunt"). Caution: the "spiral/vortex" solar-system idea is often shown wrongly; our version must show the true geometry.
Takeaways for us: (1) build a series identity (e.g. "things moving that you never feel"), (2) test statement-hook titles vs Real Questions, (3) motion visuals > static.

## 2026-11-26 10 AM research (context-limited, one web search)
- News pegs this week (web search 2026-11-26, ScienceDaily/NASA listings; verify each on the primary page before use):
  Voyager 1 nearing one light-day from Earth (NASA, Nov 2026) → added idea "Voyager 1 Is Now One Light-Day From Earth 📡" (Short; ties to the 6.7M-view
  Real Question aalfNIvQaJ4 and the 55-like viewer question about its power source); ESA Euclid's first comet discovery (images 16–24 Sep 2026);
  first of three consecutive supermoons on 24 Nov; a reported large new dwarf-planet candidate beyond Pluto (unverified, do not use until checked).
  Sources: https://www.sciencedaily.com/news/space_time/astronomy/ ; https://science.nasa.gov/solar-system/skywatching/whats-up-november-2026-skywatching-tips-from-nasa/ ;
  https://sciencedaily.com/releases/2026/11/261124055852.htm
- Sleep video is overdue (both 21:00 slots open); plan in docs/sleep_ep009_exoplanets_plan.md, script to be written in a fresh-context session.

## 2026-11-27 10 AM research (short block: Part 2 context nearly full)
- Voyager 1 peg checked (for Sat 11-28 15:30 Short). It reached **one light-day** on **18 Nov 2026, ~10:16 UTC**: ~25.9 billion km, 173.14 AU (EarthSky https://earthsky.org/space/voyager-1-1-light-day-from-earth-november-17-18-2026/ ; NASA downloads page https://science.nasa.gov/resource/voyager-one-light-day-downloads/ ; NASA SVS https://svs.gsfc.nasa.gov/15120 ; CNN 2026-11-18). A command takes 24 h each way. So the title "…Is Now One Light-Day From Earth" is still true, but the news is 9–10 days old by Saturday.
- Caution on health claims: JPL said on 2026-10-29 that Voyager 1 had a communications pause (silent ~Oct 19–20, a thruster group went offline and backups took over, fault protection). A UNN (Ukraine) report says the probe has stopped sending science data; I found no NASA confirmation. CNN says 2 of 10 instruments still run. **Do not state current instrument/science status in the Short** unless a JPL page dated after 11-14 is verified. https://science.nasa.gov/blogs/voyager/2026/10/29/nasas-voyager-1-conserves-power-resolves-brief-communications-pause/
- Voyager 2 is not expected to reach a light-day until ~2035 (Space.com via search, unverified).
- No new ideas added: this was search snippets only, with no outlier view counts.

## 2026-11-28 10 AM research
- yt-dlp/YouTube is still blocked from the server; no new view counts, so no new ideas were added.
- K2-18b status checked for the EP009 sleep video ch 10: the April 2025 DMS/DMDS hint (3σ) faced swift pushback (Science; arXiv:2501.18477, 2505.10539). A 2026 preprint (arXiv:2605.17803) still defends the ocean idea. Present it as unresolved. Details are in docs/factcheck_ep009.md.
- Publishing blocker: the EP010 vidIQ publish stalled on an approval prompt 3 times (no reply). Owner action needed.

## 2026-11-30 10 AM research
- The YouTube/yt-dlp block persists, so no outlier data and no new ideas this session.
- Used the time to close fact-check TODOs for the EP009 sleep script (details in docs/factcheck_ep009.md): 51 Peg b, hot-Jupiter rate ~1%, ~half of Sun-like stars in multiples, 55 Cnc e period 18 h.
- Note for strategy: the story-hook test (EP011–EP013) needs per-video data. It can only be scored with a Studio screenshot from the owner or after vidIQ credits return on 12-22.

## 2026-12-01 10 AM research
- YouTube is still blocked from the server, so no outlier pull and no new ideas.
- The EP009 sleep render is running in the background: ch 1–2 done (1.3 + 5.2 min). The first run died during ch 3 (process gone, likely a worker restart) and was resumed, since chapters are cached.
- ch 2 audio QA: WER 1.1%. The one "missing term" is "starlight", most likely transcribed as "star light", so the narration is fine. Gate passes on WER; I'll recheck with the full-file QA.
- 2026-12-02 02:23 UTC block: Thu shortA/shortB are covered by EP016/EP017 (they publish 08:05 UTC after the vidIQ cap reset). Sleep slots 12-02 and 12-03 stay open: no sleep video is rendered, and a new 60-min script plus render won't fit before then. Decision: skip those two sleep slots rather than rush one. Next sleep (EP018) choose title and thumbnail concept first (Paddy: ~90% concept), then write the script.

## 2026-12-03 Owner-shared recommendation (research/screenshots/owner_reco_earth2_2026-12-03.jpg)
- "We Finally Found an Exoplanet Better Than Earth? There's a 99.9% Chance It Harbors…" (channel Destiny), long-form 57:44, **143K views in about 2 weeks** (owner's YouTube home screen, 2026-12-03). It showed up in the owner's Recommended, and that is the same suggested/browse traffic our sleep videos get.
- What the packaging does: a comparison thumbnail with only 2 labels ("EARTH" small vs "EARTH 2.0" huge), one strange focal object (an AI "eye planet"), and a title that cuts off mid-sentence ("It Harbors…"). It hits STAKES (better than our home) and MYSTERY (harbors what?). Long runtime, same as our sleep format.
- Honesty problem we must not copy: "99.9% chance" of life is not a real published figure, and the eye-planet art is fantasy. Our rule: real stakes only.
- **Honest version of the same hook exists:** Schulze-Makuch, Heller & Guinan 2020, "In Search for a Planet Better than Earth" (Astrobiology 20(12):1394, doi 10.1089/ast.2019.2161) found **24 "superhabitable" candidates** among >4,000 exoplanets: older, a bit bigger, warmer and wetter than Earth, 9 orbit K stars, all >100 ly away, and none meets every criterion. The authors stress that habitable ≠ inhabited. Sources: WSU news 2020-10-09; Space.com "Superhabitable planets"; PMC7757576. Fetched 2026-12-03.
- Idea: next sleep long-form "24 Planets That May Be Better for Life Than Earth" (stakes + mystery, true). Thumbnail test: 2-label comparison (EARTH vs a superhabitable candidate, our own render, labelled illustration).

## 2026-12-03 10 AM research (short: this session is at its context limit)
- News scan (WebSearch, 2026-12-03): the Decisional Pass newsletter of 2026-11-27 (buttondown.com/thespacemechanic) mentions ESA's Hera spacecraft showing the results of the DART asteroid impact. This is a candidate Short in our proven asteroid lane (EP006 "Will an Asteroid Hit Earth in 2032?" got 1.3K in 28 d): "We Hit an Asteroid on Purpose. Now We Know What Happened". Stakes + mystery + agency. **Not verified yet:** check ESA's own Hera release before scripting. No idea row added (no outlier numbers yet).
- Nothing else fetched. The next session should do the full outlier pass and the EP020 sleep script.
- 2026-12-03 16:24 UTC, Hera/DART lead **checked (secondary sources)**: Hera's first close-ups (released 2026-11-25) show DART left a stadium-sized crater spanning Dimorphos's width, and the moonlet is now "tumbling wildly" (Kueppers, ESA). PI Patrick Michel: crater, shape change and unchanged regions, "all three at once". ESA hasn't published the exact crater size or Dimorphos's mass yet. Hera approaches to ~13 km in Dec 2026, then deploys the Juventas and Milani cubesats in Jan 2027. Sources: space.com "Hera spacecraft gets 1st up-close look at stadium-sized hole…", popsci.com, sci.news, natureworldnews 2026-11-26 (WebSearch 2026-12-03). Confirm against an esa.int page before scripting.
- Candidate for the **12-05 09:30 shortA slot (open, now inside 48 h)**: "We Punched a Hole in an Asteroid. Now It's Tumbling" (agency + mystery + stakes = planetary defence). Use no crater number until ESA publishes one.
- 2026-12-03 20:24 UTC: Hera facts **confirmed on esa.int** (WebSearch restricted to esa.int, 2026-12-03). "Hera reveals stadium-sized asteroid crater left after spacecraft impact" (esa.int/articles/…/hera-reveals-stadium-sized-asteroid-crater-left-after-spacecraft-impact). Images released 2026-11-25 in Berlin (Museum für Naturkunde). Kueppers: the impact left Dimorphos tumbling. ESA calls this the start of the investigation; mass and interior come later from Hera and its two cubesats. The draft storyboard episodes/ep020s_hera_dart_draft.json matches these points. Still to do: own visuals, render, QA, fact-check file.

## 2026-12-07 10 AM research
- YouTube is still blocked from the server, so no outlier view counts and no new idea rows (rule: evidence-backed only).
- News scan (WebSearch 2026-12-07): ESA Gaia's "largest data release" was unveiled on 2 Dec 2026 (Space.com archive headline). It's a candidate Short in our proven "huge number" lane, e.g. "We Mapped 2 Billion Stars…": verify the star count and date on esa.int before scripting. ESA PLATO was slated (Jan 2026 forecast) to launch Dec 2026 on Ariane 6: check status. https://www.space.com/archive/2026/12 · https://www.nasaspaceflight.com/2026/01/space-science-2026-preview/
- Sleep pipeline: EP025 "The Far Side of the Moon" script written + fact-checked (docs/factcheck_ep025.md) and render started for Thu 12-10 21:00. Packaging plan: 2-label thumbnail "THE SIDE WE SEE" vs "THE SIDE IT HIDES", mirroring the owner-shared EARTH vs EARTH 2.0 outlier structure.
- Drafts waiting on owner approval: EP020 sleep (Mon 21:00), EP023s (Tue 15:30), EP024s (Wed 09:30).
- 2026-12-07 16:30 UTC block: EP025 render had died in a container restart after ch 2; restarted (chapters cached). Thumbnail output/ep025_thumb.jpg made (self-made renders, 2-label split).
- 2026-12-07 18:24 UTC block: EP025 render found stopped again (worker restart); restarted, 7/21 chapters cached. Drafts EP020/EP023s/EP024s still await owner approval.
- 2026-12-08 02:23 UTC (20:23 CT) daily-summary block: no owner reply today. EP020 sleep (Mon 21:00), EP023s (Tue 15:30), EP024s (Wed 09:30) still drafts awaiting approval; EP020 will miss tonight's slot unless approved before 21:00 CT (re-plan its publishAt then). EP025 render 17/21 chapters (restarted again).
- 2026-12-08 04:20 UTC: owner approved all + Remote Control setup plan. Published: EP023s goX8-LmpJ_A (Tue 15:30), EP024s WUEnskEmx9M (Wed 09:30), EP020 sleep 6LCvxjyOAfc (moved to Tue 21:00). vidIQ cap: 3/3 used for this Pacific day. Owner PC (Dell OptiPlex 5060, Win 11) not yet serving a folder (list_computer_folders empty).
- 2026-12-08 02:40 CT: project set up on the owner's Windows PC (commit 59995e6, Windows support). EP025 render restarted there from scratch; target slot Wed 12-09 21:00 CT. Cloud blocks: skip EP025 (see docs/pending_posts.md).
- 2026-12-08 PC session: EP025 sleep done (60.3 min), owner approved the draft; uploaded via vidIQ and scheduled public Wed 12-09 21:00 CT (G-1r-gozlvY). Claim note removed from pending_posts. Video encodes now use Intel Quick Sync on the PC (commit 90587bc). vidIQ uploads today: 1 of 3 used.

## 2026-12-08 10 AM research (short block: cloud context near its limit; PC session does production)
- Gaia DR4 **verified on esa.int**: released 2 Dec 2026, covers the first 66 months (5.5 yr) of data, ~1.5 trillion observations of ~2 billion stars and other objects. Archive tables list 2,793,009,568 sources with all-sky photometry; documentation lists 27 million variable stars in 36 types, ~281 million flagged variable. Sources: https://www.cosmos.esa.int/web/gaia/dr4 · https://www.cosmos.esa.int/web/gaia/dr4-stars · https://www.esa.int/media/about-us/directorates/science/watch-live-gaia-s-biggest-data-release-yet
- Short candidate (proven "huge number" lane): "We Just Mapped 2 Billion Stars, and Saw the Milky Way Move" (agency + mystery). Needs our own visuals, or ESA imagery only if its licence allows (ESA/Gaia/DPAC images are usually CC BY-SA 3.0 IGO: check, then credit in assets/pd/credits.json). Not added as an idea row: no outlier view count yet.
- YouTube is still blocked from the server; no new outlier data.

## 2026-12-09 10 AM research (PC; ran late, 10:48 PT)
**Outlier data is back:** yt-dlp reads YouTube from this PC. 403 search rows (niche `sleep_space`: 12 queries, this-week and this-month filters) and 10 competitor-channel rows are in research/research.db, fetched 2026-12-09 18:49–18:55 UTC. Own-channel counts: see experiments.md 12-09. The old Shorts search returned almost nothing in-niche, so **there is no new Shorts outlier evidence today** beyond channel pages.

### Sleep outliers (all counts fetched 2026-12-09; views ÷ subs is the breakout measure)
| Video | Channel (subs) | Uploaded | Length | Views | ÷ subs |
|---|---|---|---|---|---|
| [The Complete History of Pangea to Fall Asleep To](https://youtu.be/aKui3akfcaE) | Quiet Science (6,450) | 10-23 | 3:09 | 897,266 | 139x |
| [Calming Theories About the Universe…](https://youtu.be/VQONIC3LSJQ) | Beyond the Starlight (53) | 12-04 | 1:02 | 4,384 | 83x |
| [8 hours of the universe's strangest mysteries](https://youtu.be/UNL8X_ICaRs) | the sleepy observatory (755) | 11-24 | 8:57 | 29,344 | 39x |
| [From Mercury to Neptune… EVERY Planet](https://youtu.be/RLO4TWPvQk8) | The Drowsy Astronaut (4,980) | 09-23 | 4:17 | 132,689 | 27x |
| [What Happens When an Alien Civilization Finds Voyager 1?](https://youtu.be/nGLB9n61Dzs) | Calm Space (120K) | 12-06 | 2:07 | 154,526 in 3 d | 1.3x |
| [What Happens If You Travel Forever in One Direction…](https://youtu.be/Gh2k-pJXmTg) | The Sleepy Scientist (218K) | 11-18 | 2:27 | 122,747 | 0.6x |

Ours for comparison: 74, 73, 16 and 8 views.

### Why they work (from the transcripts of four: Drowsy Astronaut x2, Sleepy Scientist, sleepy observatory; the reasons are our reading, not measured)
- **Hook:** two styles win. Drowsy Astronaut starts inside the scene in sentence one ("You are closer to the Sun than any human has ever been"), with the channel name only after about 1 min. Sleepy Scientist spends about 90 s settling in, then asks the title question out loud. Ours open with the welcome and no scene or question.
- **Structure:** a journey with a fixed order (planet by planet) or one open question. Not a list of unrelated facts. The sleepy observatory previews its five stops in the first minute.
- **Pacing:** 122, 127, 138 and 156 words/min. Ours is 129 (narration_study.md), so pace isn't the problem.
- **Packaging:** the outcome ("to fall asleep to") plus a complete object ("EVERY planet", "complete history"), or a what-happens question. Short titles.
- **Length:** 5 of these 6 run 2–9 h; ours run 28–61 min. But the 53-sub channel's 1:02 video got 4,384 views, and many 2–8 h uploads this week have under 400, so **length alone doesn't explain our 8–74**. Search results also favour winners, so treat this as a lead.
- **Subject:** the biggest one isn't space at all (Pangea), on a channel whose 30-video median is 26,000.

### Shorts and news
- **Voyager is very hot:** AP's one-light-day video 1.24M; BRIGHT SIDE "Why Voyager 1 Has Never Crashed Into Anything in 49 Years" 576,030 since 11-29 ([TXvdKP9KVfw](https://youtu.be/TXvdKP9KVfw)), though on a 44.5M-sub channel. Good timing for EP029/EP030s. Our own Voyager results split: 1,704 and 1,111 vs 124 and 116 for the plain "one light-day" titles.
- **Gaia DR4:** ESA's map video 962,985, Chris Pattison 470,192 in a week. Demand confirmed; still needs all-self-made visuals.
- **Avoid:** much of this week's 3I/ATLAS and "James Webb TERRIFYING" search is invented claims. High views, but against our rules.

### For the 11 AM / work-block sessions
1. Sleep test order: first EP031 (journey + question opening), then length (2 h+). One change at a time, scored on 7 d public views against EP029.
2. Scene-first opening is the cheapest change to try on every next sleep script.

### EP031 sleep (Fri 12-11 21:00 CT)
"One night on every planet", from the Drowsy Astronaut planet-tour evidence. Our angle is our own: each world's *night* (length, weight, window view), no fact list, no reused wording. About 7,600 words, 28 chapters. **Variable: journey with a scene-first opening instead of numbered facts**; same voice, paintings and channel length band. Title options for the owner: "What Is Night Like on Every Planet? 🌙 Fall Asleep Across the Solar System" / "One Quiet Night on Every Planet 🌙 Space to Fall Asleep To".

## 2026-12-09 evening: Shorts outliers (first real Shorts data; `pipeline/research_shorts.py`, free)
200 space Shorts uploaded in the last 60 days, from 18 searches; raw rows in research/shorts_outliers_2026-12-09.csv (fetched 2026-12-10 ~02 UTC). Subs are as YouTube shows them now. **Search over-represents winners: this shows what can work, not how often.**

| Pattern | Best examples (views, subs, length) |
|---|---|
| **Dated sky events** | [Astronomical Events In December 2026](https://youtu.be/ROb-cdgGzKo) 4.37M, 168 subs, 30 s · [3 Must-See Sky Events](https://youtu.be/ZKEAZOnhnx8) 3.73M, 18.8K, 29 s · [December 2026 is Crazyy](https://youtu.be/WZAdbMR9TG0) 2.84M, 132K, 26 s · [Upcoming Moon Events](https://youtu.be/iblsCkES86E) 122K, 226, 19 s |
| **One planet fact, 10-15 s** | [How fast does Jupiter spin?](https://youtu.be/kLsDD3MvOWY) 2.73M, 4.5K, 12 s · [Can Jupiter Hold All the Other Planets?](https://youtu.be/N016rMEoEsw) 238K, 282, 12 s · [How Earth Survives Solar Storms](https://youtu.be/vlTyXSrnneA) 510K, 554, 15 s |
| **Moon/Saturn comes too close** | [What If the Moon Got Too Close?](https://youtu.be/CTDUI1NuBIQ) 2.97M, 13.4K, 20 s · [What If Saturn Fell Toward Earth?](https://youtu.be/NZJBDxvWANk) 764K, 2.9K, 20 s |
| **Zoom / true scale from a real photo** | [Zooming Into Sun, Mercury...](https://youtu.be/AR0rf5_16R4) 3.84M, 50.6K, 30 s · [Zooming into Mars, real NASA photos](https://youtu.be/4QyNeAoHy0I) 47.6K, 159, 17 s |

- **Length, uploads at least 2 days old:** ≤15 s median 177K (n=12); 16-24 s 33K (20); 25-34 s 82K (22); 35-49 s 26K (14); ≥50 s 94K (11). Not a straight line and winner-biased, so it backs "try ≤15 s", not "shorter always wins".
- **Not everything posted works:** many sky-event copies uploaded 12-07 to 12-09 sit at 1-37K. The big ones went up **between mid-November and 12-03**: for a monthly calendar, publish before the month starts.
- **EP032s (Moon twice as close) is on a hot premise;** the same title posted 12-09 by a 4-sub channel has 493.
- **Do next:** (1) EP035s Geminids; (2) "January 2027 sky events" for 12-28 to 12-31 (Moon/planet dates from JPL Horizons and IMO, facts only); (3) one ≤15 s single-fact test (Jupiter's spin or size); (4) a true-scale zoom using real HiRISE/LRO photos, which fits the owner's real-footage direction.

## 2026-12-10 10 AM research (PC)
Sources: yt-dlp sleep search (10 queries x week/month; 70 biggest opened; rows in research.db, niche `sleep_space`, fetched 16:01 UTC) and `public_counts.py` (our videos, ~16:00 UTC). **YouTube then asked this IP to prove it isn't a bot, so there are no Shorts numbers and no transcripts today**; view counts in today's `shorts_space` rows came back unreadable and are stored empty. Not bypassed. Run one scan per session from now on. New tool: `pipeline/research_sleep.py`.

### Sleep outliers (fetched 2026-12-10)
| Video | Channel (subs) | Up | Length | Views | / subs |
|---|---|---|---|---|---|
| [Calming Theories About the Universe](https://youtu.be/VQONIC3LSJQ) | Beyond the Starlight (61) | 12-04 | 1.0 h | 7,451 (4,384 yesterday) | 122x |
| [100 More Oddly Satisfying Science Facts](https://youtu.be/iUPP_iNoHx8) | Science Into Sleep (161) | 11-16 | 2.8 h | 10,539 | 66x |
| [The Quiet Science of Night](https://youtu.be/EyfNomtPl50) | Universe After Dark (89) | 11-28 | 2.0 h | 5,039 | 57x |
| [Earth Was Born Without Continents...](https://youtu.be/teA84iDk9s0) | Unhurried Origins (69) | 11-17 | 1.6 h | 3,761 | 55x |
| [If You Slept for a Billion Years...](https://youtu.be/twjP_K2j9lA) | Science Into Sleep (161) | 12-04 | 2.6 h | 6,677 | 42x |
| [What Earth Was Like During the Ice Age](https://youtu.be/XpuG3GrZnic) | Quiet Science (6,550) | 11-11 | 2.4 h | 84,800 | 13x |

**Why they work (our reading of titles and numbers; none could be watched today):**
- **Earth's deep past and future wins on small channels:** continents, ice age, "a billion years", plus Pangaea (897K, yesterday). Four channels, so it isn't one channel's audience. The subject is familiar (the ground you lie on) and the scale is huge.
- **The best title puts the sleeper in the story:** "If you slept for a billion years, this is the world you'd wake to" makes the product (sleep) the premise.
- **A 1-hour video can still win:** the top row is 1.0 h on 61 subs. Length alone isn't our problem. Our sleep videos: 74 / 73 / 26 (37 h) / 12 (13 h) / 8 views.
- Caution: search favours winners, and subs are counted after the hit, so the ratios only say "can work".

### Our own channel: first two Shorts above 1,300 views within about a day
EP024s Moon's other face **1,403 at 24.5 h**; EP026s walking-speed light **1,385 at 18.5 h** (vs a 582-view 14-day median). EP027s (hole through Earth) had 37 at 0.5 h: too early. Reading: the scenario-stack what-if (EP026s) is promising, and idea #4 (sound at walking speed) is worth un-holding if EP027s/EP028s also clear the median. One or two videos prove nothing yet.

### News worth a Short
- **Roman Space Telescope first images, 12-07** (NASA, real footage, fresh): the Milky Way core mosaic holds **300 million stars** from 28 fields of view; the Carina mosaic is a billion pixels taken in 9 hours; the largest of the seven images is 10 gigapixels. [NASA page, read](https://science.nasa.gov/mission/roman-space-telescope/first-images/) · [STScI, read](https://www.stsci.edu/roman/news-and-events/roman-first-images). Credit: NASA, STScI, Caltech/IPAC. Added as an idea; it fits the owner's real-footage direction and the "huge number" lane.
- **Lead, not an idea yet:** three *candidate* moons around STORM 58, a free-floating ~8.5-Jupiter-mass world in Orion (JWST, reported 12-09; search results only, space.com refused our fetch). Must be told as unconfirmed.

### Next sleep video: EP037 "Where Will Your Bed Be in 250 Million Years?" (Sat 12-12 21:00 CT)
Script (6,644 words, 27 chapters) and fact-check written; rendering. Our own angle (the bed drifts with its plate); nothing taken from the videos above. Title options: "Where Will Your Bed Be in 250 Million Years? 🌍 Fall Asleep as the Continents Drift" / "Your Bed Is Moving Right Now 🌍 250 Million Years to Fall Asleep To".

## 2026-12-11 10 AM research (PC)
Sources: `pipeline/research_shorts.py` (17 of 18 searches returned results; the 110 most-viewed results opened; 88 rows kept in research/shorts_outliers_2026-12-11.csv, fetched ~16:00-16:10 UTC), captions of 4 winners, public thumbnail frames, `public_counts.py` (16:00 UTC), web search. vidIQ credits 0 until 12-22. **YouTube rate-limited the caption fetches (HTTP 429), so channel medians are missing;** stopped there. The scan now opens 110 pages by default, not 260. Frames and captions only; no video was watched in full.

### Small-channel Shorts winners (views / subs as YouTube shows them)
| Video | Views | Subs | Up | Length |
|---|---|---|---|---|
| [What If Earth Was Flat?](https://youtu.be/B6fXAJeZQB8) | 32,512 | 89 | 12-09 | 24 s |
| [What If Earth Became a Perfect Cube?](https://youtu.be/2pjBlEVVjaU) | 31,862 | 133 | 12-07 | 65 s |
| [What If Earth Got A New Moon Every Day?](https://youtu.be/FXgOx7gAXWw) | 21,671 | 85 | 12-09 | 59 s |
| [If You Fell Into Jupiter, You'd Never Land](https://youtu.be/WMiVGFNgLP0) | 16,958 | 71 | 12-08 | 41 s |
| [Can 3 places cover Mercury?](https://youtu.be/doFYdaLOc04) | 33,434 | 269 | 12-07 | 14 s |

### Why they work (our reading; not measured)
- **Hook:** the impossible object is on screen and named in line one (cube Earth, flat Earth). No preamble.
- **Story: what it does to YOU.** "The farther you walk, the more it feels like climbing a mountain"; "Where would you stop?"; "Which day would be your last?". A body in the scene rather than a list of facts.
- **Progress device:** a Day 2 to Day 31 counter (moons) and a depth/temperature gauge with a "?" at the bottom (Jupiter) show the viewer that more is coming. A cheap thing to copy as a technique.
- **Payoff turns back to reality:** both shape videos end with gravity squashing Earth back into a ball; the cube one adds "which is why every planet is round". The premise teaches something true.
- **Visuals are simple:** stick figures and flat 3D. High polish isn't required to win, but the premise is.
- **Short and wordless also wins:** "How fast does Jupiter spin?" had 2,732,941 on 12-10 (UTC) and 2,868,729 now (+5%), so its big run is over; EP036s isn't riding a live wave.
- **Not proof:** 24 "What If" titles uploaded 12-10/11 in this sample have a median of 1,338 views and a best of 6,968, though many are hours old and these are the most-viewed results. The premise alone doesn't carry a video.

### What it means for us
- **EP037s (fall into Jupiter) is on a proven premise,** and "you'd never land" matches its ending ("there is no ground... and you're still falling"). That supports releasing it. For a later fall video, test an on-screen depth gauge.
- **Geminids (EP035s, Sun 15:30 CT): crowded.** The 8 Geminid titles in the sample: median 14,844, range 527 to 87,545; the 112K-sub channel got 87,545 on 12-07 but 13,209 on 12-11. Keep it: the peak is that night and ours has the origin story, but a soft result says little about the sky-event topic.
- **2027 lists have started:** Kronos Space "Biggest Sky Events Of 2027" went up 12-11 (12,666 so far). Idea #32 stays at 12-28 to 12-31. Leads, not checked: Quadrantids Jan 3-4 with a thin Moon, full Moon Jan 22 ([sterngucker.de](https://www.sterngucker.de/en/?p=16503), search summary). Use Horizons/IMO.

### Our channel (16:00 UTC)
- EP026s walking-speed light 1,503 at 42.5 h; EP024s Moon 1,499 at 48.5 h: both flattening, still our best recent. EP027s hole through Earth **894 at 24.5 h**; EP028s backwards Earth 421 at 18.5 h; EP030s golden record 104 at 0.5 h.
- Recorded: EP027s 24 h 894, EP022s 72 h 1,013, EP018 7 d 620, EP017 7 d 650. Sleep: EP029 17 at 13 h; best of six is 74.
- "You, inside an impossible scene" (EP026s, EP027s) is doing better than our history or news Shorts of the same week. Small sample, but it agrees with the outside winners.

### Ideas added
Cube Earth walk (first person) and "Moon 10% closer every day" (day counter); see `ideas.py rank`. Derivations to check: an equal-volume cube has edge 6,371 x (4pi/3)^(1/3) = **10,270 km** (one site's 9,340 km is wrong for that), so corners sit about 3,760 km further out than face centres. Moon at 0.9^n x 384,400 km crosses a ~18,400 km fluid Roche limit on about day 29. Physics leads: [arXiv 1206.3857](https://arxiv.org/pdf/1206.3857).

### News
Nothing newer than Roman (12-07) found; the three-exomoon-candidates paper is still candidates only ([phys.org](https://phys.org/news/2026-12-webb-survey-unexpected-flares-young.html), search summary). EP038s Roman stays the news pick, but loses freshness each day. YouTube: no December change found; secondary blogs report original content favoured since 10-01 and first-frame view counting since August (unverified).

### Schedule check
No sleep video is due within 2 days (`schedule.py need 2` is empty): EP031 airs tonight, so under the 12-10 cadence the next is **Mon 12-14 21:00 CT = EP037** (already rendered; not Sat 12-12 as first claimed). Two Shorts are claimed for Mon 12-14 (EP036s, owner-approved, and EP038s): move EP038s to a later day.

## 2026-12-12 10 AM research (PC)
Sources: `pipeline/research_shorts.py 90` (fetched ~15:55-16:05 UTC, rows in research.db niche shorts_space), `pipeline/research_sleep.py` (fetched 2026-12-12T16:07 UTC, niche sleep_space), `public_counts.py --record` (~15:55 UTC), auto-captions of 3 winners (yt-dlp), web search. `study_video.py` failed (Gemini HTTP 400: no key on this PC), so **no video was watched**; captions and numbers only. vidIQ credits 0 until 12-22. Views / subs below are as YouTube showed them at fetch time; search over-represents winners.

### Shorts winners on tiny channels (new since 12-11)
| Video | Views | Subs | Up | Length |
|---|---|---|---|---|
| [What If Mars Crashed Into Earth?](https://youtu.be/1FzJidPi85M) (Orbiton) | 42,098 | 43 | 12-11 | 30 s |
| [He Almost Drowned in Space 😨](https://youtu.be/WRB6sIogz7o) (Sclips) | 5,908 | 12 | 12-11 | 52 s |
| [Why Astronauts Come Back Taller](https://youtu.be/VU0dL0A0HUM) (Ink and Ask) | 937 | 2 | 12-12 | 43 s |
| [What If Earth Had Rings Like Saturn?](https://youtu.be/zCvxp7ZgOFE) (Split Second What If) | 1,369 | 13 | 12-12 | 38 s |
Also: Kronos Space "Biggest Sky Events Of 2027" **1,021,713** at ~1 day (12,666 yesterday): the year-ahead list is live now, a week+ before our planned 12-28 slot for idea #32.

### Why they work (our reading of captions; not measured)
- **Drowning Short = a true survival story told as a thriller.** Line 1 is a sensation ("The water touches the back of his neck"), not a fact. Then an escalation ladder, one beat per sentence: ears → eyes → nose → sunset/darkness → radio gone → can't find the airlock → the cable saves him. The science (water clings in zero g) is the villain, not a lecture. Ends on a reframing line ("you can drown without ever seeing an ocean"). We have told true stories (Voyager plea 1,704; pulsar 1,047) but never with a ticking-danger ladder: worth testing.
- **"Taller" Short = question-in-the-title, myth-kill, then "you do this too".** "Bones don't grow, legs don't stretch, so where does it come from?" removes the obvious answers before revealing the spine discs, then turns it back on the viewer (taller in the morning). Three separate channels uploaded the same topic on 12-12; small numbers so far, likely a template wave, so we skip the topic but keep the structure.
- **What-if variety is saturated at the bottom:** ~15 "Earth stopped spinning / rings / no tilt" uploads from 12-12 sit at 200-2,600 views. The premise alone doesn't carry a video (same as 12-11). Winners add a person in danger or a payoff.

### Sleep outliers
- [We Can't Be Alone in the Universe… So Where Is Everybody](https://youtu.be/TH76wg4PbPk) (Sleepy Planet Show): **32,506 views on 131 subs**, 2.5 h, up 11-11. Captions: opens with a settling instruction, then one question "that fits in four words", then scale told in second person ("You are on a planet… you have been traveling through the dark for 4 and 1/2 billion years"), then the chain of "only a tiny fraction" factors. One question held for 2.5 h; the arithmetic is the spine. Same reading as 12-10: one big question + the listener inside it.
- [Calming Theories About the Universe to Help You Sleep](https://youtu.be/VQONIC3LSJQ) 11,733 on 77 subs (1.0 h) keeps growing (seen 12-10).
- Calm Space Voyager-aliens: 195,928 (was 154,526 on 12-09).

### Our channel (public counts ~15:55 UTC)
- **EP031s Sun dying: 1,493 at 18.5 h**, our fastest Short so far (EP026s had 1,385 at 18.5 h). EP032s Moon twice as close: 180 at 0.5 h. EP030s golden record: 585 at 24.5 h (recorded). EP028s backwards Earth: 420 at 42.5 h (weak). EP027s hole: 1,303 at 48.5 h.
- Recorded checkpoints: EP030s 24h 585, EP024s 72h 1,504, RZII9kBGjIA 7d 699, sleep 6LCvxjyOAfc 72h 32.
- Sleep: EP031 night on every planet **22 views at 13 h**; six sleep videos, best 74. The 12-11 stopping rule stands; EP037 (bed drift) airs Mon.
- Reading: the two biggest early Shorts (Sun dying, walking-speed light) both put the viewer's own world at stake. One or two data points, not proof.

### News
- **TOI-2535 b, the "disappearing planet"** (UCLA, *ApJL* 1011 L60, ScienceDaily 12-10, read): hot Jupiter ~1,000 ly away, 8.25-day orbit; TESS saw transits from Apr 2019 to Mar 2026, drifting up to 6 h early/late and shortening, then stopping; an unseen neighbour tilts its orbit; transits may return in 30 to 50 years. Added as an idea (demand unproven). [ScienceDaily](https://www.sciencedaily.com/releases/2026/12/261209060225.htm)
- YouTube: no December 2026 algorithm change found; the October 2026 reupload/originality update is the latest reported ([Android Headlines](https://www.androidheadlines.com/2026/10/youtube-cuts-reach-reuploaded-shorts-originality-push.html)).

### Ideas added
Parmitano drowning-in-space Short (true story + surface-tension physics; facts from [NASA mishap report](https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf): EVA 23 on 2013-07-16, about 1 to 1.5 L of water, clogged filter; report not opened yet, search excerpts only), Fermi-paradox sleep video with honest Drake ranges, TOI-2535 b news Short.

### Schedule check
`schedule.py need 2`: Mon 12-14 21:00 CT sleep is open; **EP037 (bed drift) is already rendered** (output/ep037_drifting_bed_sleep.mp4, 62.8 min) with docs/factcheck_ep037.md, so nothing new to write; the work block should upload/book it. Strategy session: consider moving idea #32 (2027 sky events) earlier, since the top competitor's 2027 list is already at 1M.

## 2026-12-13 10 AM research (PC)
Sources: `pipeline/research_shorts.py 90` and `pipeline/research_sleep.py` (fetched 2026-12-13 ~14:02-14:05 UTC, rows in research.db), `public_counts.py --record` (14:00 UTC), auto-captions of 6 videos (yt-dlp), web search. No video watched (`study_video.py` still has no Gemini key on this PC); vidIQ credits 0 until 12-22. Views/subs as YouTube showed them at fetch time; search over-represents winners.

### Shorts winners (new since 12-12)
| Video | Views | Subs | Up | Length |
|---|---|---|---|---|
| [STORY OF CASSINI SPACECRAFT](https://youtu.be/0cV09jtdDcI) (ApexTells) | 359,028 | 55,700 | 12-12 | 31 s |
| [What If You Were in Space Without a Spacesuit?](https://youtu.be/QctVvQKn36c) (Jacob's Clips) | 33,814 | 455 | 12-11 | 79 s |
| [Why You Can't Burp in Space](https://youtu.be/t9EsdEGJpog) (What If Bytes) | 25,640 | 261 | 12-12 | 32 s |
| [What If Earth Got A New Moon Every Day?](https://youtu.be/FXgOx7gAXWw) (Biscuit Animations) | 22,307 | 88 | 12-09 | 59 s |
| [What If You Built a Slide to Space and Rode It Down?](https://youtu.be/nEZNQPia9f0) (Nobby) | 21,771 | 329 | 12-12 | 42 s |
Follow-ups: Orbiton Mars crash 43,928 (42,098 on 12-12, so stalled); Kronos "Biggest Sky Events Of 2027" **1,169,384** (1,021,713 on 12-12). TOI-2535 b is already covered: The explainer, 1,570 on 19 subs (e2CKD2Agur4). Cube Earth competitor: "What if Earth were a cube?" 2,051 on 91 subs (a7yrGw_Ofe8).

### Why they work (our reading of captions; not measured)
- **Counter structure wins twice.** Slide: "Km 1 ... Km 3 ... Km 9 ... Km 100, now you jump ... Km 90 ... Km 50 ... Km 20", then a hard pay-off ("water hits like concrete"). New moon: "Day 2 ... Day 4 ... Day 7 ... Day 31, another moon rises." Each number is a reset that promises the next escalation, so the viewer stays for the next step; both put **you** inside (you jump, you race for a bunker). This backs idea #39 (Moon 10% closer per day, day counter) and suggests a km counter for #38 (cube Earth walk).
- **Your body in space, myth first, then a real person.** Spacesuit Short opens on the myth ("eyes pop, blood boils ... NASA says none of that happens"), then one body event per sentence, and ends on a true incident (a 1960s NASA test subject). Burp Short: one gross, relatable fact in line 1, the gravity explanation, then a named astronaut's trick (Jim Newman). Same shape as our EP040s Parmitano plan, which gains support.
- **Cassini = emotional spacecraft personification** ("all alone for 13 years", "sacrificed itself"), 99 words, plus like/comment bait we won't copy. It never says *why* NASA crashed it: to keep Saturn's moons, especially Enceladus, free of Earth microbes (planetary protection; Titan flyby kick on 2017-04-22, plunge 2017-09-15: [JPL](https://www.jpl.nasa.gov/news/nasas-cassini-spacecraft-ends-its-historic-exploration-of-saturn/), [ESA](https://www.esa.int/ESA_Multimedia/Images/2017/09/Cassini_grand_finale2), search excerpts). That missing "why" is our angle, and it fits our best format (Voyager story 1,704).

### Sleep outliers
- [Earth Was Born Without Continents… So Where Did They Come From?](https://youtu.be/teA84iDk9s0) (Unhurried Origins): **8,478 on 83 subs**, 1.6 h, up 11-17. Line 1: "Wherever you are lying tonight, there is ground somewhere beneath you", then down through the rock under the bed, then 4 billion years back, and it ends "250 million years from now, when the continents may gather together once again". **That is nearly our EP037 premise (where your bed will be in 250 My) told by a small channel that worked**; good sign for EP037 (Mon 21:00), and support for idea #27 Pangea. It also previews the people in the story (a zircon crystal, Wegener, a woman at a drafting table = Marie Tharp) before starting: a promise of characters, not facts.
- Ice World "How 100 People Sleep at -58°F Inside a Ship Frozen in the Arctic Ocean" 10,011 on 793 subs in ~1 day, 0.5 h (4Dt8SR5hO-c): a real place with people in it. Off-niche; noted only.
- the sleepy observatory: 8 h "strangest mysteries" 30,816 and 8 h "true scale" 22,715 on 938 subs: very long runtimes keep appearing among small-channel sleep winners.

### Our channel (public counts 14:00 UTC)
- EP031s Sun dying **1,524 at 40.5 h** (1,493 at 18.5 h): it flattened early, like EP026s (1,525 at 88.5 h, 72 h recorded). EP032s Moon twice as close (20 s length test) 479 at 22.5 h; EP033s black hole 491 at 16.5 h; EP030s golden record 636 at 46.5 h. Recorded: EP026s 72 h 1,525; EP025 sleep 72 h 40.
- Sleep: EP029 Voyager 90 at 59 h, **now our best sleep video ever** (old best 74, at 7 d+); EP031 34 at 35 h. The 12-11 stopping rule asks for >74 at 7 d; EP029's 7 d is 12-16/17 and is on track. EP034s/EP035s are due public today (09:30/15:30 CT) and were not public at 14:00 UTC: the work block should confirm.

### News
Nothing new found for 12-11 to 12-13 in a general search (ScienceDaily astronomy last updated 12-07). EP038s Roman stays the news pick with fading freshness.

### Ideas added
Cassini "crashed on purpose" Short (true story, real NASA images, the why the winner skipped); 90 seconds in a vacuum + the 1966 NASA test subject (topic common, only with our own numbers). See `ideas.py rank`.

### Schedule check
`schedule.py need 2` shows open sleep slots Mon 12-14 and Tue 12-15. Mon is EP037 (rendered, factchecked, still needs NASA photo swap/QA/upload). Tue is not a sleep day under the owner's every-3-days cadence (next after Mon = Thu 12-17), and the 12-11 stopping rule says no new sleep script before EP031/EP037 reach 7 d. **No sleep video written today.**
