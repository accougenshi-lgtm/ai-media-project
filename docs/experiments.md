# Experiments & daily lessons log

Format per day: date · what changed · numbers (48h / 7d) · lesson · next change.

## 2026-11-22: Day 1
- Published EP002 (sleep, 28 min, soft dark voice, procedural visuals, original ambient pad).
- Baseline: brand-new channel, 0 subs. Hypothesis: sleep long-form drives watch hours; Shorts drive discovery.
- Lesson learned today: uploads via vidIQ work end to end (video + thumbnail). Wikimedia blocks this server,
  so original procedural visuals are the default asset source.
- Next change: start daily Shorts so the channel has a discovery engine; make sleep videos ≥60 min.
- Incident: first upload (vPvEdJxbaEA) was removed by YouTube "because it was too long": channel was unverified (15-min cap).
  Owner verified the channel; re-posted same video. Lesson: always check verification/limits before long uploads.

## 2026-11-22 10 AM stats (vidIQ)
- 82sf45vCeqM Moon sleep (28:22): **12 views, 1 like, 1 comment** ~8.5 h after publishing. Too early to judge (official guidance: evergreen videos grow over weeks).
- Lesson (writing): 100 facts at ~55 words each = 5.8K words ≈ 50 min. For a 2-hour sleep video, write ~120 words per fact (~12K words).

## 2026-11-22 12 PM create
- Published EP004 Short "The Moon Is Leaving Us (We Measure It With Lasers)", **30.4 s** (first test of the 30–40 s rule), voice `dark`, loop ending.
  Hypothesis: a short, absurd-but-true premise + loop → higher stay rate and AVD/length than a 70 s Short. Compare at 48 h / 7 d.
- Ops lesson: worker restarts kill background renders. Chapter writes are now atomic (.part → rename); the 10 AM/12 PM sessions must check and restart jobs.
- Tool: pipeline/vidiq_upload.sh (resumable upload) replaces pasting vidIQ's long command.
- 2026-11-22 ~13:15 CT: first vidiq_channel_analytics call returned 0 rows for 11/20–11/22 (Studio data lag 1–2 days, not zero views).

## 2026-11-23 (owner: 2 Shorts/day 6 h apart + sleep; schedule ahead; clips allowed)
- Scheduled Short A 09:30 "It May Rain Diamonds on Uranus and Neptune" (4fpv4LcdZJ4, 22.9 s) and Short B 15:30 "Will Andromeda Hit the Milky Way? Maybe Not" (qzlnjNx-9oU, 24.4 s): first **clip Shorts** (calm voice ×1.08) vs EP004's original 30 s what-if. Compare at 72 h.
- EP003 sleep **held back**: blind QA found "Fact N." heard as "Vact" in 7/12 samples (short-line emphasis smears the F). Fixed (colon labels, 3/3 clear), re-rendering; new slot 2026-11-24 21:00.
- Work block 02:23 CT: scheduled 11-24 09:30 clip (YdGlyoar9oo). QA fixes: US/UK spelling false-fails removed; headline cap ≤10 words; captions follow script spelling. EP003 re-render restarted (container reset).
- 2026-11-23 work blocks 06:23/08:23 CT: Voyager clip uploaded + drafted (postId 783bc9cc, slot 11-24 15:30) but vidiq_social_post_publish now needs per-call approval (permission mode changed); BLOCKED, owner notified. QA: years read as pairs (1977), comma-number fix, stray-hyphen captions fixed.
- 16:23 UTC block: EP003 v2 done (43.8 min; labels heard 11/12, was 5/12; loud −18.98 LUFS, motion pass); uploaded + drafted for 11-24 21:00. Both drafts listed in docs/pending_posts.md (publish blocked on approval).

## 2026-11-23 11 AM strategy
- Data: vidiq_channel_analytics (11-21→11-23, by video) = **0 rows** (Studio lag; 2nd day). Channel (vidiq_user_channels, free):
  **2 subscribers** (first subs), 3 public videos, channel viewCount still 0 (stale counter). Last per-video number: EP002 12 views at 8.5 h.
  24 h checkpoint for 82sf45vCeqM not recorded: no per-video data yet (will not estimate).
- Traction: first 2 subs within ~33 h of the first upload. Underperforming: insufficient data.
- Weakness: publishing pipeline depends on a per-call approval that went unanswered twice → 2 finished videos waiting (docs/pending_posts.md).
  Fix: owner asked to "Always allow" vidiq publish or re-enable Auto mode; meanwhile keep producing ahead.
- Plan for the next open slots (11-25 shortA/shortB): shortA = **original what-if Short** "What if all 8 billion people stood in one place?" (idea #5, top-ranked;
  evidence 453K/41× and 31K at 46 subs). shortB = best remaining clip. **Variable tested: original what-if vs clip format** (same slot times, compare 72 h views + APV).
- Analytics budget: skip tomorrow's paid call unless today's Studio data appears in the free channel counter first (save credits during lag).
- 18:23 UTC block (context-limited): made + QA'd clip_venus.mp4 for 11-25 15:30 (WER 3.2%, loud/motion pass); caught + fixed wrong-colour planet (blue → new pale-yellow Venus kind). Not uploaded until publishing is unblocked.
- 20:23 UTC block: Venus clip uploaded + drafted for 11-25 09:30; publish refused: **vidIQ free = 3 YouTube publishes/day** (reset 08:00 UTC). Rule added to DAILY_RUN. Original what-if now targets 11-25 15:30.
- 2026-11-24: owner feedback → retitled 3 Shorts for curiosity gaps (Andromeda now 13 views/1 like pre-change; compare after). Schedules verified intact. Title rule added to DAILY_RUN.
- 02:23 UTC block: rendered EP005 original Short (34.9 s; WER 2.6%, loud/motion pass); fixed caption overflow (auto-fit font). Upload after 08:00 UTC reset.
- Sound design v1 (owner brief): pipeline/sound.py, all-synth stems; EP005 remixed: −14.21 LUFS, WER unchanged 2.6%. Owner ear-check requested (new audio config = allowed SOP escalation).

## 2026-11-24 11 AM strategy
- First Studio rows (11-21→11-24 window, lagged ≈ day 1 only): EP002 Moon sleep **4 views, 3 engaged, 27 min watched, AVD 553 s (9:13), APV 32.5%**. Recorded as its 24 h checkpoint.
  Shorts have no Studio rows yet. Public counters earlier: Andromeda Short 13 views / 1 like. Channel: 2 subs.
- Traction: sleep format holds viewers ~9 min per view on day 1, encouraging for watch hours (N tiny, directional only).
- Weakness: publishing depends on a per-call approval that resets after worker restarts → Wed Shorts stuck. Fix requested: owner sets Auto mode.
- Plan: once unblocked, schedule Venus (Wed 09:30) + EP005v2 black hole (Wed 15:30). Next production: Exoplanets sleep script (2–3 h, recent JWST findings, ~110 wpm). Variable under test: original v2 Short vs clip Shorts.
- 2026-11-24 afternoon: Auto mode on → Venus clip (P7W93AWOSmQ, Wed 09:30) + first short_v2 original (0SmO4YZxau4, Wed 15:30) scheduled. A/B: clip vs original v2, same slot times; compare 72 h views + APV. Fix: short_v2 encode was 124 MB for 17 s (grain) → crf 22 + 12 Mbps cap.
- 2026-11-24 20:23/22:23 CT blocks: made clip_alcohol (Sgr B2, 23.4 s, WER 0, loud/motion pass), drafted for 11-26 09:30; publish call stalled on an approval prompt twice and the worker restarted each time. Kept in pending_posts.md.
- 2026-11-24 20:23 CT block: vidIQ cap reached; rendered clip_sun_mass (21.9 s, WER 3.6%, loud/motion pass) for 11-26 15:30, upload after reset. Metricool connector reports no network linked yet (owner checking).
- 2026-11-25: Metricool connected as backup publisher (20/month free). Best-time data supports 09:30/15:30 slots.
- 2026-11-25 02:23–06:23 CT blocks: Sun clip uploaded + drafted for 11-26 15:30; publish stalled on approval 3× in unattended runs even with .claude/settings.json allow rule (cloud auto mode still asks for outward actions). Publishes only succeed when the owner is present.

## 2026-11-25 11 AM strategy
- Studio (11-21→11-25, lagged ~1-2 days; one call, 5 credits): **EP004 Moon Leaving Short (30.4 s, original what-if, loop ending): 190 views, 71 engaged, 70 min, AVD 56 s, APV 182.6%, 3 likes.**
  EP002 Moon sleep: 40 views, 28 engaged, 202 min, AVD 7:07, APV 25.1%, 1 sub, 1 comment. Newer Shorts: no Studio rows yet (lag).
- Traction: the loop ending works: APV 183% means the average viewer watched the 30 s Short ~1.8 times. Original what-if + loop is our best format so far.
- Underperforming: sleep video discovery (40 views in ~3 days), though watch time per view is strong (7 min).
- Weakness: unattended publishes stall on approval prompts (Sun clip waiting). Fix: publish while the owner is present; keep 1-2 days of buffer.
- Plan: next original Short = "Will an Asteroid Hit Earth in 2032?" (idea #18, Real Question, 4.3M-view demand) built with short_v2, ~30 s, loop ending.
  Variable tested: Real Questions title (question) vs statement titles, same length/loop structure. Verify 2024 YR4 latest impact odds (NASA CNEOS / ESA) before scripting.
- 2026-11-26: vidIQ credits exhausted (0 left until 12-22 reset); paid vidIQ tools unavailable, use free tools + web search. Owner shared reference channel @cosmoinmotion_001.
- 2026-11-26 work blocks: scheduled Fri 11-27 09:30 EP006 "Will an Asteroid Hit Earth in 2032? ☄️" (5xWsCf1yKso, 25.3 s, question title) and 15:30 EP007 "You're Moving 1.3 Million km/h Right Now 🌍" (k4kiK-XLHQA, 27.5 s, statement title).
  **Variable tested: Real Question title vs statement title** (both original short_v2 Shorts with loop endings, similar length); compare 72 h views + APV, baseline EP004 190 views / APV 183%.
  Pipeline fixes: beat alignment by normalized word matching (old word-count method drifted ~1 s when Whisper wrote numbers as digits), split-number captions merged, qa.norm handles "%" and "seventeen hundred", NASA ~orig fallback, HF xet off, opencv+jiwer in setup. vidIQ publishes today: 3/3 used (Sun clip + these two).
  Open: no sleep render ready for tonight's or Friday's 21:00 slot (Exoplanets sleep script still not written).
- 2026-11-26 14:23 UTC block (context-limited): wrote docs/sleep_ep009_exoplanets_plan.md (13 chapters, verification list). Next blocks: fill Sat 11-28 15:30 Short; publish EP008 draft after 08:00 UTC 11-27; then Exoplanets script chapters 1–6 in a fresh-context session and start the render.

## 2026-11-26 11 AM strategy (context-limited; vidIQ credits 0 → no per-video analytics)
- Free channel counter (vidiq_user_channels, 2026-11-26 16:53 UTC): **8 subscribers, 5,664 channel views, 10 public videos** (was 2 subs / counter 0 on 11-23).
  Per-video 24h/72h checkpoints due for 8 videos (ideas.py due) **not recorded**: no per-video data without credits; not estimating.
- Traction: subs 2 → 8 in 3 days; channel views 5,664 total (cannot attribute per video). Best known per-video result still EP004 (190 views, APV 183%, 11-25 data).
- Underperforming / unknown: everything since 11-24 lacks per-video numbers until credits renew 12-22 (or the owner checks Studio).
- Weakness: no way to measure per-video results for ~4 weeks → A/B tests can't be read. Fix: ask owner for a weekly Studio screenshot/CSV (free), or
  Metricool analytics (getAnalyticsDataByMetrics, free plan) — try it next strategy session.
- Plan for the next open Short (Sat 11-28 15:30): "Voyager 1 Is Now One Light-Day From Earth 📡" (idea added today; news peg + 6.7M-view Real Question demand),
  short_v2, ~30 s, statement title, loop ending. Verify date/distance on NASA JPL first. Variable still under test: statement vs question titles
  (EP006 question, EP007/EP008/this statement). Sleep video (Exoplanets) remains top priority for a fresh-context session.

## 2026-11-27 11 AM strategy
- Data (vidiq_user_channels, free, fetched 2026-11-27 16:53 UTC): **10 subs, 6,511 views, 12 videos**. Change since 11-26: +2 subs, +847 views, +2 videos (EP006 asteroid went public at 09:30 CT; the second is most likely DheBD0PdbKA or a count lag; not verified). EP007 is still scheduled for 15:30 CT.
- 12 checkpoints are due (24h/72h for 4fpv4LcdZJ4, qzlnjNx-9oU, YdGlyoar9oo, ehqacZVfdMQ, -BlXAL_div4, P7W93AWOSmQ, 0SmO4YZxau4, DheBD0PdbKA, pSZKjWZYPZM). **None recorded**: vidIQ credits are 0 until 12-22, YouTube is blocked from the server, and Metricool analytics were not tried this session. No per-video numbers are invented.
- Traction: the channel is growing about 850 views a day with no per-video split. I can't say which video is driving it.
- Weakness: per-video measurement is blind, so the title test (question vs statement) can't be scored. **Fix:** in Part 3, try Metricool getAnalyticsDataByMetrics (free) for YouTube per-video views first, or ask the owner for a Studio screenshot of the last 7 days.
- Today's video: idea #24 "Voyager 1 Is Now One Light-Day From Earth 📡" (rank 4.55, top), EP010 storyboard written 11-27 for Sat 11-28 15:30.
  - Overlap risk: clip Short ehqacZVfdMQ "Voyager 1 Is 24 Billion km Away and Still Listening" went out 11-24 15:30. EP010 uses a different angle (the light-day milestone, the 2-day reply time, 18,000 days, Pale Blue Dot) and different visuals. It must not reuse EP003 fact 35 wording.
  - The old "Still Listening" title may now be shaky because of the Oct comms pause. Leave it; don't repeat that claim.
  - Variable under test: statement title (same arm as EP007 and EP008). No other change to the format.

## 2026-11-28 11 AM strategy
- Data (vidiq_user_channels, free, 2026-11-28 16:53 UTC): **12 subs, 9,375 views, 14 videos**. vs 11-27 16:53: +2 subs, **+2,864 views/24 h** (prev day +847, so about 3.4× faster), +2 videos (EP007 Fri 15:30, EP008 Sat 09:30).
- Traction: views are clearly speeding up. EP006, EP007 and EP008 went live during this window, but there is no per-video split, so I can't credit any single video, and the title test (question EP006 vs statement EP007/EP008) still can't be scored. No checkpoints recorded (credits 0 until 12-22; YouTube blocked).
- Underperforming / weakness: **publishing is stalled.** The EP010 vidIQ publish waited on an approval prompt 3× with no answer, so the Sat 15:30 slot is likely missed and no Sunday Shorts are queued. The sleep slot has been empty for 4 days.
- Fix: the owner should approve or allow `vidiq_social_post_publish` (asked in chat). Backup: Metricool createScheduledPost (blogId 8280441), which needs the same approval. Meanwhile, keep building EP009 (fact-check is at ch 2–7 + 10).
- Today's plan: no new render until publishing works, since rendered Shorts would just pile up. Next in rank: #5 "What if all 8 billion people stood in one place?". It stays the statement-title arm unless a question title is chosen to balance the test (EP006 is the only question so far): **next Short uses a question title** to get a second data point.

## 2026-11-29 (blocks 11-28 22:23 → 11-29 22:23 UTC arrived together after repeated worker restarts; handled as one)
- vidiq_user_channels 2026-11-29 22:23 UTC: **12 subs, 10,540 views, 15 videos**. Change vs 11-28 16:53 (~29.5 h): +0 subs, +1,165 views (slower than the previous +2,864/24 h), +1 video.
- The +1 video is NOT EP010: its vidIQ post 4c08f37f is still `draft` (0 attempts). I can't identify the 15th video from here (YouTube blocked, no credits); possibly an owner upload. Not guessed.
- EP010's Sat 11-28 15:30 slot was missed. Sun 11-29 Shorts and the sleep slots are also empty. Blocker unchanged: the publish approval prompt goes unanswered, and the session restarts while it is pending.

## 2026-11-30 Test: person-first story hook (owner request)
- Hypothesis: opening on a person's problem and holding back the reveal ("two scientists couldn't stop a hiss" → it's the Big Bang) beats our fact-first hook on swipe-away and APV.
- Change: hook style only. Titles stay statement-style; same length (~30 s), voice, mix and visual style. Runs for 2 days (Mon 11-30 15:30 to Tue 12-01). Comparison: the fact-first Shorts EP007, EP008, EP010.
- Videos: EP011 Penzias & Wilson (pigeons → CMB). Next: Jocelyn Bell Burnell "LGM-1" → pulsar; Sagan turns Voyager's camera → Pale Blue Dot.
- Result: pending. Per-video numbers are needed (credits 0 until 12-22), so ask the owner for a Studio screenshot or use Metricool.

## 2026-11-30 11 AM strategy
- vidiq_user_channels at 16:53 UTC: **13 subs, 10,815 views, 16 videos**. vs 11-29 22:23 (18.5 h): +1 sub, +275 views (~360/day, slowest yet), +1 video (EP010 Voyager went public at 09:30 CT).
- Underperforming: the view rate fell from ~2,900/day (11-27→28, 3 Shorts in ~24 h) to ~360/day after 2 days with no new uploads (11-28 PM → 11-30 AM). Consistent with "the Shorts feed rewards frequent fresh uploads", but N=3 days and channel-level only, so not proven.
- Weakness: publishing depends on someone answering an approval prompt, so slots go empty. **Fix:** the owner approves "publish EP011–EP013" (drafts ready), or allows vidiq_social_post_publish in permissions. No new Shorts get rendered until the 3 queued ones are out.
- Today's work: EP009 sleep script (now ~3,100 words, ch 1–7; target ~13K). Next: ch 8 Neighbours, ch 9 Rogue planets (needs sourcing), ch 10 Water worlds.
- Test running: story hook (EP011–013) vs fact-first (EP007/008/010). Score at 72 h with a Studio screenshot.
- 2026-12-01 02:23 UTC (20:23 CT) daily check: 13 subs, 10,815 views (no change since 16:53 UTC; probably count lag), 17 videos (EP011 went public at 15:30 CT). EP012/EP013 are scheduled for Tue; the EP014 draft is waiting for publish after the 08:00 UTC cap reset.

## 2026-12-01 11 AM strategy
- vidiq_user_channels 16:54 UTC: **13 subs, 10,964 views, 18 videos** (EP012 went public at 09:30 CT). vs 11-30 16:53: +149 views/24 h, +0 subs. That's the slowest day yet, despite 3 uploads in 24 h (EP010, EP011, EP012).
  - So the earlier "more uploads = more views" reading does not hold: 11-27→28 got +2,864 with 3 uploads, while this window got +149 with 3. Per-video data is needed to explain it (likely one earlier Short got a feed push and then decayed). Insufficient data to conclude.
- Underperforming: overall view velocity. Weakness: still blind per video (no Studio access, 0 credits until 12-22). **Fix:** owner screenshot of Studio → Content (last 7 days), or wait for credits on 12-22.
- Today's production:
  1. EP009 sleep v2 (render at 54.6 min: slower voice + reflections). Still short of the 60-min rule, so I'm adding ~600 more reflective words in 5 chapters and re-rendering only those.
  2. EP014 (Rhode Island, fact-first control) is still waiting for publish approval.
- Variable under test: hook style (story EP011–013 vs fact-first EP014 + EP007/008/010).
- 2026-12-01: EP016 added to the story-hook arm (Payne → Sun fuel), slot Thu 12-03 09:30. Arm now EP011, EP012, EP013, EP016 vs fact-first EP007, EP008, EP010, EP014, EP015. Score ~72 h after the last one goes live.
- 2026-12-02: PLANNED (from owner-shared 'copy or pivot' video): next original Short pivots on the top in-niche outlier question (same question wording, our own answer, math and visuals). One variable: topic source. Score vs channel median at 72 h.
- 2026-12-02 CANDIDATES (from the Paddy Galloway study, research/studies/paddy_trahan_penny.md), one at a time after the topic-source test:
  A) one foreshadowing line mid-Short vs none;
  B) a 1-second channel sound sting at a fixed point in every Short (familiarity) vs none.
- 2026-12-02 CANDIDATE C (Paddy/Beluga study): Short titles ≤35 characters vs our usual 40–45. CANDIDATE D (title-formula study): once per-video views exist, turn the top Short's title into a formula and make 2 new episodes on it with new science each.

## 2026-12-02: first per-video data (owner's Studio screenshot, research/screenshots/studio_2026-12-02.png, taken ~08:27 local on 12-02)
Top content, views over the last 28 days:
- EP005v2 "This Black Hole Has Been Humming for Millions of Years" (0SmO4YZxau4, 11-25): 1.5K
- EP006 "Will an Asteroid Hit Earth in 2032?" (5xWsCf1yKso, 11-27): 1.3K
- EP004 "The Moon Is Leaving Us" (pSZKjWZYPZM, 11-22): 1.1K
- Clip "Voyager 1 Is 24 Billion km Away…" (ehqacZVfdMQ, 11-24): 1.1K
- Clip "The Sun Loses 4 Million Tonnes Every Second" (Pv9H3-ND9qc, 11-26): 1.0K

Realtime: 1,545 views in 48 h. The top row is EP013 story-hook "He Begged NASA to Turn Voyager…" (HgB9plv1z8s, public 12-01 15:30) at ~1.1K, in under a day.

**Story-hook test, interim:** EP013 (story) reached ~1.1K within about 17 h. The fact-first winners took days to reach 1.0–1.5K. EP011 and EP012 are not visible: they aren't in the 28-day top 5, so each has under 1.0K, and the realtime list is cut off. Verdict for now: one story Short is strongly positive; the other two are unknown. Not conclusive (n=1 visible, topic confound: Voyager has already done well for us). Need a Content-tab screenshot with all Shorts for the 72 h score (~12-04).

**Winning title patterns (for test D):**
1. "This [object] Has Been [doing X] for [huge time]" (black hole humming).
2. A Real Question with a date ("Will an Asteroid Hit Earth in 2032?").
3. "[Familiar thing] Is [doing something alarming]" ("The Moon Is Leaving Us", "The Sun Loses 4 Million Tonnes").

All of the top 5 use one concrete, huge, specific number or claim. Space and Voyager topics recur, so they're proven in-niche topics for pivots. EP016 (Sun fuel) is already a pivot of the Sun clip.
- 2026-12-02 (owner screenshots, ~01:23 local on 12-02; research/screenshots/studio_2026-12-02_*.png):
  - EP013 story "He Begged NASA to Turn Voyager Around…": 1,253 views at 9 h, 32 likes. Studio: "463 more views than usual".
  - EP010 fact-first "Voyager 1 Is Now One Light-Day From Earth": 119 views at 1 day, 3 likes. Avg watched 28 s; Studio: "more than usual".
  - EP011 story "They Blamed the Pigeons…": 130 views at 1 day, 4 likes.
  **Same topic, different hook:** Voyager story 1,253 vs Voyager fact-first 119, about 10x. That is the cleanest comparison so far, since the topic is held constant. But story-hook EP011 (pigeons) only got 130, so the story format alone doesn't guarantee a hit; topic plus story together seem to matter. Still missing EP012 (Little Green Men) and the later fact-first EP014/EP015. Interim conclusion: keep story hooks for proven topics (Voyager, Sun, black holes, asteroids). Final score after EP016 (story, Sun topic) and EP014/15 have 72 h.
- 2026-12-02 OWNER HYPOTHESIS (adopted as the working rule): Shorts win when the title has a SUBJECT you can attach feeling or mystery to, doing an ACTIVE, emotional or strange verb.
  - Fits: "This Black Hole Has Been Humming…" (#1), "He Begged NASA…" (#2 within 9 h).
  - Misses: "Voyager 1 Is Now One Light-Day From Earth" (a state, no action or feeling; 119 views).
  - Pigeons (130) is an unclear case: "They blamed" is an action, but on a weak subject.
  - Rule for new titles: subject (a person, or a thing given agency) + active verb with emotion or mystery + a concrete detail.
  - Check queued titles: EP016 "She Was Told Her Discovery Was Impossible" fits (person + emotional conflict). EP017 "This Blue Planet May Rain Glass Sideways" is partial (a thing doing something strange).
- 2026-12-02 long-form data (Studio, last 28 d): 144 views, 2.7K thumbnail impressions.
  - "100 Quiet Facts About the Universe": 74 views. "Moon Facts to Fall Asleep To": 70.
  - Traffic: suggested 39.6%, browse 38.9%, channel pages 10.4%.
  - Sleep videos come mainly from suggested and browse, so thumbnails and titles matter most there.
- 2026-12-02 EP018 Betelgeuse "This Star Could Explode Any Night 💥" (draft for Fri 12-04 09:30). Variable: topic source = top in-niche outlier question ("Why is NASA Worried About Betelgeuse Explosion?", 1.3M). Title scores agency (explode) + stakes (our night sky) + mystery (when?), and the video answers honestly (≈100,000 yr, harmless). Score vs channel median at 72 h.
- 2026-12-03 EP019 superhabitable Short (draft for Fri 12-04 15:30). Variable: bold-but-true framing borrowed from the owner-shared outlier (143K). Score vs channel median at 72 h.

## 2026-12-03 11 AM strategy (short: session at its context limit)
- vidiq_user_channels (free) at 16:54 UTC: **14 subs, 14,703 views, 23 videos**. Change vs 12-01 16:54 (48 h): +1 sub, **+3,739 views (~1,870/day, about 12x the previous day's +149)**. Over this window the story-hook EP013 (Voyager, 1,253 views at 9 h) went public 12-01 PM, and EP014/EP015 went out 12-02.
- The video count may include the scheduled-but-private EP018/EP019. Not verified, so not assumed.
- Traction: views are clearly up again. Per-video split unknown (credits 0 until 12-22). The EP013 Voyager story Short is the likeliest driver, given its 9 h number, but that is unproven.
- Weakness: no Short is ready for **Sat 12-05 09:30** yet, and the sleep slots have been empty since 12-01. **Fix:** a fresh session produces the Hera/DART Short (research_log 12-03) and then the EP020 sleep script.
- No checkpoint recorded (no per-video data). Owner Studio screenshot welcome for the 72 h story-vs-fact-first score.

## 2026-12-07 11 AM strategy
- Data: vidiq_user_channels (free) at 16:55 UTC: **17 subs, 17,644 views, 27 videos** (count includes scheduled-private EP020s/21s/22s). vs 12-07 02:20 UTC (17 / 17,629): **+15 views in ~14.6 h (~25/day)**, compared with ~860/day over 12-03→12-07. Per-video data: none (credits 0 until 12-22; no owner screenshot). All due `ideas.py` checkpoints stay unrecorded: insufficient data, not zero.
- **Gaining traction:** nothing measurable today. The last public uploads were EP018/EP019 on 12-04, and the weekend slots (12-05, 12-06) went empty while the session was down.
- **Underperforming:** channel momentum. Views fell from ~860/day to ~25/day once there were no new public uploads for ~3 days. That fits the 11-28 finding that growth comes in bursts after uploads (channel totals only, so this is correlation, not proof).
- **Weakness:** the publish bottleneck. Every draft waits for an in-session owner approval, the vidIQ publish tool requires it, and sessions/workers restart. Today 3 finished, QA-passed videos (EP020 sleep, EP023s, EP024s) sit as drafts. **Fix:** ask the owner to approve in batches once a day, ~48 h ahead. Each work block keeps 2 days of drafts ready, so one approval covers two days of slots. Also keep the render resilient: the EP025 sleep render was killed by restarts twice today and resumed from cache each time.
- **Today's video (next unfilled slot after drafts: Wed 12-09 15:30 shortB):** idea #25 "If Light Moved at Walking Speed 🚶" (score 4.2; Poly Guy premise 182K/106x, studied in research/studies/poly_sound_walking.md).
  - **Variable tested: format = scenario-stack what-if** (escalating consequences of one changed constant). The 4 queued Shorts EP021s–EP024s are all Real-Question format, so this isolates the format at a similar topic level. Hypothesis: scenario stacks hold retention (APV) better than Real-Question answers. Measure APV and views at 72 h vs the EP021s–EP024s average once credits return (12-22) or from an owner Studio screenshot.
  - Plan: 6–7 beats. Seeing your hand takes ~0.2 m ÷ 1.4 m/s ≈ 0.14 s; you see the person across the room a few seconds in the past; a car at 30 m/s is going faster than light, so its own headlights could never get ahead of it; sunlight would take ~3,400 years to arrive (1.496e11 m ÷ 1.4 m/s ≈ 1.07e11 s). Real math in the fact-check, self-made plates, agency title (e.g. "If Light Were This Slow, You'd See Yourself Arrive Late").

## 2026-12-08 11 AM strategy (short: cloud context near limit)
- vidiq_user_channels at 16:55 UTC: **18 subs, 17,664 views, 29 videos**. vs 12-07 16:55 UTC (17 / 17,644): **+1 sub, +20 views in 24 h**, even though EP020s Hera (12-07 15:30 UTC) and EP021s black hole (12-07 21:30 UTC) went public in that window. Public view counts can lag by hours, so this is not yet a verdict on either Short. Per-video data: none (credits 0 until 12-22). No checkpoints recorded.
- **Underperforming:** the last two Shorts show no visible lift in the channel total so far. If the 12-09 check still shows < +100/day, the cause is more likely packaging or the first 2 s than the topic (black hole and asteroid are both proven topics). Fix to test next: a stronger frame-1 visual (real footage per the owner's 12-08 visual direction, docs/QUALITY.md) on the PC-made Shorts.
- **Production:** now split. The PC session renders (Quick Sync, no restarts); cloud keeps research and strategy. Today's video = Wed 15:30 #25 "light at walking speed" (handed to the PC, docs/pending_posts.md). Variable: scenario-stack format (see 12-07 entry).

## 2026-12-08 evening work block (PC, scheduled)
- EP027s "fall through the Earth" (idea #7) for Thu 12-10 09:30. **No new variable: replication of the scenario-stack what-if format** (n=2 after EP026s), so the format comparison against EP021s–EP024s Real-Question Shorts rests on two videos, not one. Same frame-1 rule: real NASA image (Blue Marble). Measure APV/views at 72 h with EP026s once credits return 12-22 or from an owner Studio screenshot.
- Gaia DR4 Short idea parked: ESA/Gaia imagery is CC BY-SA 3.0 IGO, which is not PD/CC0 under our rules, so it would need all-self-made visuals.

## 2026-12-08 night work block (PC, scheduled)
- EP028s "Spin Earth Backwards and the Sahara Turns Green" (idea #8) for Thu 12-10 15:30. **Variable: none new (scenario-stack what-if, n=3 with EP026s/EP027s).** New angle on a proven-demand premise (BioChok 1.3M): a real published climate model (Mikolajewicz et al. 2018) plus our own day-length math, so the video is not a rehash. Same frame-1 rule (real NASA image: Apollo 17 Blue Marble). Measure with EP026s/EP027s at 72 h.
- Clip-Short option checked: the only sleep video with fact timings on the PC is EP025 (far side), whose topic was just covered by EP024s, so an original Short won.

## 2026-12-08 late work block (PC, scheduled ~21:25 PT)
- Both Thu Shorts (EP027s, EP028s) already sit as drafts awaiting owner approval, so this block took the next open slot: **Thu 12-10 21:00 CT sleep**.
- EP029 sleep "The Spacecraft That Won't Stop Calling Home 📡 Voyager Facts to Fall Asleep To" (idea #11). **Variable: topic = our best-proven Short topic (Voyager: EP013 1,253 views at 9 h) carried into long-form**, with the same sleep format as EP020/EP025 (dark_sleep voice, procedural paintings, ~60 min). Hypothesis: a proven Short topic lifts sleep-video impressions/CTR vs EP020/EP025. Measure views and CTR at 7 d against EP020/EP025 (credits back 12-22 or owner Studio screenshot).

## 2026-12-08 ~23:40 PT work block (PC, scheduled)
- Thu slots are covered by owner-approved drafts (EP028s, EP029), but they were not published in this unattended run (in-session approval needed; draft_get shows scheduledFor null). See docs/pending_posts.md.
- EP030s Golden Record Short for **Fri 12-11 09:30**, built with short_v2 from EP029's sourced material plus NASA Golden Record pages. **Variable: none new (Real-Question/fact format on our proven Voyager topic, real NASA frame 1).** Side hypothesis, not isolated: a Voyager Short the morning after the Voyager sleep video may send viewers to EP029. Clip_short was rejected: one painting with a zoom fails the QUALITY animation bar, while the owner's direction favours real footage.

## 2026-12-09 11 AM strategy (PC)
**Data sources:** vidiq_user_channels 18:48 UTC: **18 subs, 19,254 views, 32 videos** (vs 12-08 16:55 UTC: +0 subs, **+1,590 views in ~26 h**). vidIQ credits 0 until 12-22. **New: yt-dlp reads YouTube from this PC** (the cloud server was blocked), so per-video public views and likes are free: `pipeline/public_counts.py`, snapshots in research/public_counts.csv. Not available this way: AVD, APV, subs, CTR.
- The public per-video counts (18:51 UTC) sum to 19,862, 608 more than the channel counter, so the counter lags. **Correction to 12-08:** the "+20 views, no visible lift" reading was at least partly lag; EP020s/EP021s do have 303 and 373 views.
- Checkpoints recorded (public views): 24 h: EP022s Nibiru 615. 7 d: EP014 Rhode Island 1,161; EP013 Voyager story 1,704; EP012 Little Green Men 1,047; EP009 exoplanet sleep 8. All other overdue checkpoints were missed and stay empty: a 300 h number is not a 24 h number. Window rule: 1.0–1.25x the checkpoint age.
- 14-day median (all 24 public uploads, any age): **582 views** vs the ~2,000 investment trigger. Shorts ≥24 h old: 640 (n=20).

**Gaining traction**
- EP024s "The Moon Has Been Hiding Its Other Face": **537 views at 3.3 h**, already above three of the four Shorts before it. One early reading; Shorts often plateau.
- Story hooks, 7 d scored: Voyager story 1,704 (channel #1), Little Green Men 1,047, vs pigeons 130 (9 d) and Payne 432 (6 d). Two hits, two misses: topic matters more than the story format.

**Underperforming**
- Real-Question/news run EP020s–EP023s: 303 / 373 / 615 / 324 at 51 / 45 / 27 / 21 h. The median, 348, is about half the 640 median above, though they are younger.
- Sleep videos: 8 (EP009, 7.7 d) and 16 (EP020, 16 h). The two older ones have 73–74. No evidence yet that 60-min sleep videos earn their production time; EP029 (Voyager) is the fair test.

**Weakness and fix**
- Weakness: Shorts have crept from 20–31 s to 35–50 s. At ≥24 h old, ≤31 s: median **954** (n=15); >31 s: **620** (n=11). Suggestive only: the long ones are newer, topics differ, the length/views correlation is just −0.20, and #1 is 35 s.
- Fix: test length directly (below).
- Process fix: work blocks run `public_counts.py --record`, because an 11 AM-only check always misses the 24 h window of 15:30 CT posts (added to DAILY_RUN.md).

**Next video: EP032s, idea #6 "What If the Moon Came Twice as Close to Us? 🌕 #shorts"**, for the next unclaimed slot, **Sat 12-12 09:30 CT shortA** (Fri 15:30 = EP031s Sun dying and Fri 21:00 = EP031 sleep, both already in progress).
- Why: score 4.2; Moon is proven (1,178 for "The Moon Is Leaving Us", 537 at 3.3 h for EP024s). #4 (sound at walking speed, 4.25) is held back: too close to EP026s, and the copies in a YouTube search today had 6–117 views apart from one 696 and one 792.
- **ONE variable: length, ≤28 s** (about 80 words). Control: EP026s/27s/28s, same scenario-stack format, 44–50 s.
  - Hypothesis: a ≤28 s scenario stack gets more 72 h views than the 44–50 s ones.
  - Change: 5 beats instead of 8; same voice, captions, real NASA frame 1, sound design.
  - Result: pending. Compare 72 h public views with the EP026s–28s median. Don't score on APV: it rises mechanically on shorter videos.
  - Conclusion: pending. Confounds: weekend slot, topic. One video can't settle it; if ≥1.5x, repeat on 2 more before adopting; if ≤1.0x, drop it.
- Script draft (check word count and loop after TTS):
  1. "If the Moon came twice as close, it would look twice as wide, and shine four times brighter." (real NASA full Moon, push-in to 2x; impact)
  2. "Its pull on our tides would be eight times stronger." (NASA ocean/Earth from orbit; counter to 8)
  3. "A full moon would come around every ten days." (phase strip; anchor "now: 29.5 days")
  4. "And when it crossed the Sun, darkness could last half an hour. Today's limit is about seven and a half minutes." (real NASA totality image; impact)
  5. "It would even brake Earth's spin sixty-four times harder. And that's only" → loops into line 1. (NASA rotating Earth)
- Math for docs/factcheck_ep032s.md (extends factcheck_ep001.md): d = 192,200 km; tide 2³ = 8; area and full-moon light 2² = 4; sidereal 27.32/2^1.5 = 9.66 d, synodic 9.92 d; braking 2⁶ = 64 (simplified tidal theory: caption it "in the simplest model"). Eclipse: umbra at Earth ≈ 3,475 − 185,800 × 0.00931 ≈ 1,745 km; shadow 1.41 km/s minus equatorial spin 0.465 km/s → **≈ 31 min max** (idealised, noon at the equator). Today's record 7 m 29 s (2186): eclipse.gsfc.nasa.gov/SEcatmax/SE2001-3000MaxT.html. Don't claim tide heights in metres.
- Reuse nothing from EP001's wording or scenes.

## 2026-12-09 ~10:50 PT work block (PC, scheduled)
- EP031s "The Sun Is Slowly Dying, and It Takes Our Oceans First" (idea #15) for Fri 12-11 15:30. **Variable: real moving NASA video (SDO) instead of zoomed stills**, on a topic that already did well for us (the Sun clip got 1.0K). Hypothesis: moving footage raises APV vs the stills-based EP026s-EP030s. Caveat: the topic differs too, so this is suggestive only. Result: pending; measure APV/views at 72 h (credits back 12-22 or an owner Studio screenshot).

## 2026-12-09 ~11:33 PT work block (PC, scheduled)
- EP031 sleep finished for Fri 12-11 21:00. Planned variable was the journey with a scene-first opening. **A second change was added on purpose:** real NASA photos on 21 of 28 chapters (owner's 12-08 visual direction: simple visuals only if real imagery is cut in; the paintings repeated Mars x3 and the ice giant x4). So a difference vs EP029 at 7 d can't be pinned on either change alone. Result: pending.

## 2026-12-09 ~13:30 PT work block (PC, scheduled)
- Open Fri slots already have approved drafts (EP031s, EP031 sleep), so this block built EP032s for Sat 12-12 09:30 from the 11 AM plan. **Variable: length; it came out at 20.3 s** (plan ≤28 s; control 44–50 s). Extra confound to note when scoring: animated shots built on real NASA media, not stills. Result: pending (72 h public views).
- Tooling: short_v2 storyboards accept `"bg": {"clip": "<repo-relative mp4>", "ss", "x", "fit"}` for self-made animated shots; example episodes/ep032s_clips.py.
- Caption trap: Whisper homophones ("brake"/"break") and words next to a hyphenated number ("spin sixty-four" → "spins 64") slip through the caption spelling fix. Reword the line, and read caps.ass before upload.
- Public counts recorded (13:33 PT): EP024s Moon 851 views at 6.1 h; EP023s CERN 326 at 24 h; EP015 rock rain 207 at 7 d.

## 2026-12-09 EP033s showpiece Short (owner request)
- **Hypothesis:** cinematic ray-traced visuals cut to a real music drop beat recent Shorts on 72 h public views. Several things change at once (music, 60 fps, 3D visuals, dark grade, 22.7 s), so a win only says the style works; then test music and visuals separately. Result: pending (not yet published).
- Tools: pipeline/blackhole.py (CPU black hole ray tracer), episodes/ep033s_fall_in.py + ep033s_audio.py (hand-cut to the music; not short_v2).

## 2026-12-09 ~15:33 PT work block (PC, scheduled)
- All slots through Sat 15:30 have a draft, so this block built EP034s for Sun 12-13 09:30 (idea #29, Voyager). The viral premise is "why has Voyager never hit anything"; our check found the opposite (dust, peak 443 hits/s at Neptune), so the twist is ours. **Variable: none isolated** (30.0 s, animated shots on NASA media like EP032s); it gives a second sub-31 s Short to read alongside EP032s's length test. Confounds: third Voyager upload in four days, weekend slot. Result: pending (72 h public views).

## 2026-12-09 ~17:33 PT work block (PC, scheduled)
- Nothing to fill inside 48 h (all slots have drafts), so: Shorts outlier research (docs/research_log.md), then EP035s Geminids for Sun 12-13 15:30. **Variable: dated sky-event topic** (new for us). Hypothesis: it beats the 582-view 14-day median at 72 h. Confounds: 20 s length, weekend, perishable demand, a late entry (the big ones were up by 12-03). Result: pending. If ≥2x the median, make "sky events in January 2027" in the last days of December.

## 2026-12-09 ~19:33 PT work block (PC, scheduled)
- Both open slots inside 48 h (Fri 15:30, Fri 21:00) have owner-approved drafts waiting on the vidIQ cap, so this block built EP036s for Mon 12-14 09:30 (idea #33). **Variable: ≤15 s single-fact format** (13.6 s; our past Shorts run 20-54 s). Hypothesis: it beats the 582-view 14-day median at 72 h (outlier evidence: research_log 12-09 evening). Don't score on APV. Confounds: Jupiter is a new topic for us, weekday slot. Result: pending. One video can't settle it; if ≥1.5x the median, make two more before adopting.
- Public count recorded: EP020 sleep 22 views at 24 h.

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
