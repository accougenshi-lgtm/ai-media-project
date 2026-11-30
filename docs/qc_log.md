# QC log (scores per QUALITY.md)

| Date | Video | Vis | Anim | Cons | Story | Ret | Audio | Edit | Orig | Tech | Policy | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-22 | EP002 | 6 | 4 | 8 | 7 | 7 | 7 | 6 | 8 | 8 | 9 | retro-scored |
| 2026-11-22 | EP004 | 5 | 5 | 8 | 7 | 7 | 6 | 6 | 7 | 8 | 9 | retro-scored |
| 2026-11-26 | EP006 asteroid 2032 (Short, 25.3 s) | 7 | 6 | 8 | 8 | 7 | 7 | 7 | 7 | 8 | 9 | WER 0.0%, −14 LUFS, motion pass. Fixed in QA: PIA24101 was an orbit diagram mislabelled "Bennu" → NASA Eros photo (low-res 372 px); split-number captions ("23" ",000"). Captions use Whisper US spelling. Anim = zoompan on stills. |
| 2026-11-26 | EP007 you are moving (Short, 27.5 s) | 6 | 6 | 7 | 8 | 7 | 7 | 7 | 8 | 8 | 9 | WER 1.1% (after qa.norm fixes for % and "seventeen hundred"), loud/motion pass. Fixed: beat/header drift ~1 s from word-count alignment → difflib alignment. Weakest: procedural deep-field hook shot. |
| 2026-11-26 | EP008 backwards star (Short, 29.7 s) | 7 | 6 | 7 | 8 | 7 | 7 | 7 | 8 | 8 | 9 | WER 0.0%, loud/motion pass. Fixed: counter fell back to last word when STT wrote "290" as digits. Red-dwarf image labelled illustration; ω Cen origin framed as debated. |
| 2026-11-27 | EP010 Voyager one light-day (Short, 32.4 s) | 7 | 6 | 7 | 8 | 7 | 7 | 7 | 8 | 8 | 9 | WER 0.0%, loud/motion pass. Fixed: validator (missing anchors, "hear" sound rule, invalid key "V"→D); frame check caught PIA22924 = Voyager 2 2018 data plot → replaced with deepfield painting; PIA17046 labelled diagram. |
| 2026-11-30 | EP011 pigeons → Big Bang (Short, 30.8 s) | 7 | 7 | 7 | 8 | 7 | 7 | 8 | 8 | 8 | 9 | WER 4%, loud/motion pass. Frame check: GSFC e000125 was a galaxy cluster, not the CMB; all real CMB maps are ESA (not PD), so replaced with a self-made illustration (labelled). Header over the Australian dish relabelled "pictured: a NASA dish". Added {"file":…} bg support to short_v2. |
| 2026-11-30 | EP012 Bell Burnell LGM-1 (Short, 38.2 s) | 7 | 7 | 7 | 8 | 7 | 7 | 8 | 8 | 8 | 9 | WER 1.5%, loud/motion pass. Removed a pointless "1" counter; PIA23863 infographic replaced with a painting; "$3" caption split fixed by rewording. Longest story Short so far (38 s). |
| 2026-11-30 | EP013 Sagan → Pale Blue Dot (Short, 35.0 s) | 7 | 7 | 7 | 8 | 7 | 7 | 8 | 8 | 8 | 9 | WER 1.75%, loud/motion pass. Frame check: PIA17046 diagram shows Voyager at ~2012 position → replaced with Saturn painting; trivial "6" counter removed. Verified 0.12-pixel figure in NASA PIA00452 caption (also backs EP010). |
