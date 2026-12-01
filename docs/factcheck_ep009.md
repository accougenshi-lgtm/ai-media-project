# Fact-check EP009 sleep "Exoplanets" (plan: docs/sleep_ep009_exoplanets_plan.md), started 2026-11-28
Built in chunks; every fact used in the script must have a row here. Status: chapter 2 started.

## Ch 2 — How we find them
| Claim | Source | Note |
|---|---|---|
| More than 6,000 confirmed exoplanets | NASA passed 6,000 in Sept 2025 (Scientific American: 6,007); the Exoplanet Archive 2025 news page later lists 6,065 https://exoplanetarchive.ipac.caltech.edu/docs/2025news.html ; IPAC https://www.ipac.caltech.edu/news/the-nasa-exoplanet-archive-hits-6-000-planets | Script: "more than six thousand". Live count not fetched (check exoplanetarchive counts page before render). |
| A planet needs confirmation and peer-reviewed publication to be listed | Exoplanet Archive criteria (via search, 2026-11-28) | |
| First confirmed exoplanets: two planets around pulsar PSR B1257+12, Wolszczan & Frail, Nature, 9 Jan 1992, Arecibo, found from pulse-timing irregularities | NASA "Will the real first exoplanet please stand up" https://science.nasa.gov/universe/exoplanets/will-the-real-first-exoplanet-please-stand-up ; Space.com https://www.space.com/35253-exoplanet-discovery-anniversary-25-years.html | Third planet came ~1994 (sources differ on the exact year: don't date it) |
| 51 Pegasi b: first planet around a Sun-like star, Mayor & Queloz (Geneva), announced 6 Oct 1995, radial velocity; 2019 Nobel Prize | NASA (same page); Live Science https://www.livescience.com/how-nobel-winning-alien-planet-found.html | |
| ~6,350 confirmed by late Aug 2026 | EarthSky (2026) https://earthsky.org/space/how-do-astronomers-discover-exoplanets | Supersedes 6,065; script still says "more than six thousand" (safe floor) |
| About three quarters were found by the transit method (Kepler, TESS) | EarthSky 2026 (same); per-method tables in secondary sources (e.g. jcrass.space citing the Exoplanet Archive: transit ~4,650) | Say "about three in four". Check archive counts page before render |
| Radial velocity is 2nd (~1,100); microlensing ~200–280; direct imaging fewer than ~100 | arXiv:2404.09143 table; jcrass.space table | Numbers differ by date → script uses only "a few hundred" / "fewer than a hundred" |
| Microlensing planets are often seen only once; Roman telescope expected to find many more | EarthSky/secondary | Verify Roman numbers on NASA before use |

## Ch 3 — Hot Jupiters (in progress)
| Claim | Source | Note |
|---|---|---|
| WASP-76b, ~640 light-years away: iron vaporises on the dayside, winds carry it to the night side, where it condenses (iron "rain") | ESPRESSO/VLT, Ehrenreich et al., Nature 2020; Scientific American https://www.scientificamerican.com/article/molten-iron-rain-falls-on-scorching-hot-exoplanet/ ; Space.com https://space.com/alien-planet-iron-rain-WASP-76b.html | Say "likely rains iron" (it is inferred from spectra, not seen) |
| HD 189733b, ~63 light-years: Hubble measured its colour as deep blue (July 2013, the first measured exoplanet colour); the blue comes from a hazy sky with high silicate clouds, not oceans; it may rain glass sideways in ~4,500 mph (~7,000 km/h) winds; dayside ~2,000 °F (~1,100 °C) | NASA "Hubble finds a true blue planet" https://science.nasa.gov/missions/hubble/nasa-hubble-finds-a-true-blue-planet/ ; Scientific American blog 2013 | Wind is "about seven thousand km/h" (do NOT use 5,400 mph). Say "may rain glass" |
| WASP-12b is spiralling into its star: its year shortens by ~29 ms every year; about 3 million years left (decay timescale 3.25 ± 0.23 Myr) | Yee et al. 2020, ApJL 888 L5 https://iopscience.iop.org/article/10.3847/2041-8213/ab5c16/ ; Princeton release 2020-01-07 https://www.princeton.edu/news/2020/01/07/planet-wasp-12b-death-spiral-say-scientists ; TESS update −29.81 ± 0.94 ms/yr arXiv:2201.08370 | "about three million years" is a timescale, not a date; why it decays this fast is debated (arXiv:2609.11925) — say "astronomers aren't sure why it's so fast" |

## Ch 4 — Lava & diamond worlds
| Claim | Source | Note |
|---|---|---|
| 55 Cancri e: JWST (NIRCam + MIRI) found evidence of an atmosphere, likely CO₂ or CO, maybe fed by a magma ocean; dayside ~1,500 °C vs ~2,200 °C expected with no atmosphere | Hu et al., Nature, May 2024, arXiv:2405.04744 https://arxiv.org/abs/2405.04744v1 ; EurekAlert https://www.eurekalert.org/news-releases/1044236 ; Scientific American https://www.scientificamerican.com/article/in-a-first-jwst-confirms-an-atmosphere-on-a-rocky-exoplanet/ | Composition "not conclusively determined" (Space.com) → say "probably" |
| The diamond idea: in 2012, Madhusudhan et al. proposed that ≥⅓ of its mass (~3 Earth masses) could be diamond, based on the star appearing carbon-rich | ApJL 2012 "A Possible Carbon-rich Interior in Super-Earth 55 Cancri e"; Yale https://news.yale.edu/2012/10/11/nearby-super-earth-likely-diamond-planet | Later work questioned the star's carbon-to-oxygen ratio (Teske et al. 2013, arXiv:1309.6032). Script: "an idea, not a finding: later measurements of its star made it less likely". TODO confirm Teske's conclusion before using "less likely" |
| K2-141b: about two-thirds of it is always day; rock evaporates there, winds over 5,000 km/h carry it to the night side, where it falls back as "rocky rain" into a magma ocean | Nguyen, Cowan et al., MNRAS 2020; McGill https://reporter.mcgill.ca/supersonic-winds-rocky-rains-forecasted-on-lava-planet/ ; Physics World https://physicsworld.com/a/hell-like-exoplanet-experiences-rocky-rain-and-supersonic-wind/ | It's a model prediction → "scientists predict". The magma ocean depth (100 km, EarthSky only) is not used |
| CoRoT-7b | TODO | |

## Ch 5 — Puffy & strange
| Claim | Source | Note |
|---|---|---|
| WASP-107b is a "super-puff": density ~0.13 g/cm³ (Jupiter 1.33, Earth 5.51). JWST (2 Nature papers, 20 May 2024) found much less methane than expected, which means a hot interior (~460 K intrinsic) and a small core (<5 Earth masses); tidal heating from its oval orbit is the leading explanation | Sing et al. 2024 arXiv:2405.11018 ; Welbanks et al. 2024 arXiv:2405.11027 ; Physics World https://physicsworld.com/a/jwst-data-reveal-interior-structure-of-puffy-exoplanet/ ; Sky at Night https://skyatnightmagazine.com/news/wasp-107-b | Comparison: "about a tenth of Jupiter's density" (0.13/1.33 = 0.098) ✓ |
| TrES-2b reflects less than 1% of the light that hits it, darker than coal or black acrylic paint; found from a 6 ppm brightness change in Kepler data (Kipping & Spiegel 2011); why it is so dark is unknown | Harvard CfA https://www.cfa.harvard.edu/news/alien-world-blacker-coal ; ScienceDaily 2011-08-11 | Use "less than one percent", not the 99.9% figure (it's from a later analysis I haven't checked) |
| Kepler-51 super-puffs | TODO (search returned nothing) | |

## Ch 6 — Many suns
| Claim | Source | Note |
|---|---|---|
| Kepler-16b (2011): Kepler's first unambiguous planet orbiting two stars, ~200 light-years; ~⅓ Jupiter's mass, ~¾ its radius; one lap of both stars every 229 days; cold and gaseous; nicknamed after Tatooine for its double sunset | NASA/JPL https://www.jpl.nasa.gov/news/nasas-kepler-discovery-confirms-first-planet-orbiting-two-stars/ ; Harvard CfA https://www.cfa.harvard.edu/news/star-wars-science-fact-tatooine-planet-discovered | Say "the first clear case of a planet seen orbiting two stars". It is not the first circumbinary planet: PSR B1620-26b (below) came earlier. Don't use the name "Star Wars" on screen (trademark) |
| PSR B1620-26b: confirmed with Hubble in 2003; orbits a pulsar AND a white dwarf in globular cluster M4; ~2.5 Jupiter masses; ~12.7 billion years old, the oldest known planet | NASA "Hubble helps confirm oldest known planet" https://science.nasa.gov/missions/hubble/hubble-helps-confirm-oldest-known-planet/ ; Space.com | Say "almost three times as old as Earth" (12.7/4.54 = 2.8 ✓) |
| Triple-star planets | TODO | |

## Ch 10 — Water worlds & habitability (K2-18b first)
| Claim | Source | Note |
|---|---|---|
| In April 2025, a Cambridge team (Madhusudhan) reported JWST/MIRI hints of DMS or DMDS, which on Earth are made by life, at ~3σ | Cambridge https://www.cam.ac.uk/stories/strongest-hints-of-biological-activity ; ApJL https://iopscience.iop.org/article/10.3847/2041-8213/adc1c8 (arXiv:2504.12267) | 3σ is below the 5σ discovery standard → say "a hint, not a discovery" |
| Several reanalyses found the evidence insufficient: Welbanks et al.; a NIRISS+NIRSpec+MIRI joint analysis; Taylor (Oxford) found no clear features | Science https://www.science.org/content/article/claim-alien-life-distant-world-meets-swift-scientific-pushback ; arXiv:2501.18477 ; arXiv:2505.10539 ; Universe Today https://www.universetoday.com/articles/how-the-evidence-for-alien-life-on-k2-18-b-evaporated ; Astronomy https://www.astronomy.com/science/new-study-revisits-signs-of-life-on-k2-18-b/ | |
| NASA: confirming a biosignature needs follow-up and multiple lines of evidence | NASA statement 18 Apr 2025 (via search) | |
| The debate is still open: a 2026 preprint (arXiv:2605.17803) argues photochemistry supports the ocean ("hycean") idea | arXiv:2605.17803 | Script: "unresolved; most astronomers are not convinced yet" |

## Ch 7 — The TRAPPIST-1 family
| Claim | Source | Note |
|---|---|---|
| Seven Earth-sized planets around TRAPPIST-1, a small cool star about 8% of the Sun's mass, ~40 light-years away (12 pc ≈ 39 ly); announced 2017 | Gillon et al., Nature 2017, arXiv:1703.01424 | |
| Their years run from 1.5 to about 19 days (1.51 … 12.35 days; h = 18.77 d) | Gillon 2017; Luger et al., Nature Astronomy 2017, arXiv:1703.04166 | |
| All seven are linked in a resonant chain (each set of three neighbours has a simple rhythm); possibly the longest known | Luger 2017 https://ui.adsabs.harvard.edu/abs/2017NatAs...1E.129L/abstract ; arXiv:2110.03340 | Gentle image: "like dancers keeping time" (metaphor, flagged as such) |
| JWST: TRAPPIST-1 b is most likely bare rock with no thick atmosphere | NASA Webb TRAPPIST-1 e page https://science.nasa.gov/missions/webb/nasa-webb-looks-at-earth-sized-habitable-zone-exoplanet-trappist-1-e | TRAPPIST-1 c is not sourced here yet: TODO |
| TRAPPIST-1 e (habitable zone), 2025: four JWST transits suggest it has lost its original atmosphere; a nitrogen-rich secondary atmosphere is possible but unconfirmed; stellar flares muddy the data; ~20 transits planned | NASA (same); EarthSky https://earthsky.org/space/exoplanet-trappist-1e-exoplanets-james-webb-space-telescope-astrobiology/ ; Universe Today; ApJL Sep–Nov 2025 (3 papers) | Script: "still a mystery; more looks are coming" |

## Ch 8 — Nearby neighbours
| Claim | Source | Note |
|---|---|---|
| Proxima Centauri, the nearest star (~4.2 ly): Proxima b, announced Aug 2016, about Earth's mass, a year of ~11.2 days, in the habitable zone of a small red dwarf; frequent flares make habitability uncertain | Astronomy https://www.astronomy.com/observing/third-exoplanet-found-around-closest-star-to-earth/ ; Scientific American https://www.scientificamerican.com/article/possible-third-planet-spotted-around-proxima-centauri-our-suns-nearest-neighbor-star/ | Use a minimum mass ("at least about Earth's mass"). Check the 4.2 ly figure on a NASA page before render |
| Proxima d (Faria et al., A&A, 10 Feb 2022): minimum mass ~¼ Earth's (0.26 ± 0.05), 5.12-day orbit, found with ESPRESSO on the VLT | IAC https://iac.es/es/ciencia-y-tecnologia/publicaciones/short-period-sub-earth-orbiting-proxima-centauri ; INAF https://www.oato.inaf.it/the-gang-of-proxima/?lang=en | Orbits inside (closer than) the habitable zone, per INAF. Do not say it is in the habitable zone |
| Barnard's Star (~6 ly, the nearest single star): four small rocky planets, min masses 19–34% of Earth's; b confirmed 2024, the other three in 2025 (Basant et al., ApJL 982 L1, Mar 2025, MAROON-X + ESPRESSO); all too hot to be habitable | AAS Nova https://aasnova.org/2025/03/11/confirmed-at-last-barnards-star-hosts-four-tiny-planets/ ; NASA https://science.nasa.gov/universe/exoplanets/discovery-alert-four-little-planets-one-big-step/ ; ADS https://ui.adsabs.harvard.edu/abs/2025ApJ...982L...1B/abstract | Gentle irony: astronomers searched it for a century (verify a source for "century" first, otherwise say "for decades") |
| Tau Ceti, Epsilon Eridani b | TODO | |

## Script progress
- 2026-11-30: `episodes/ep009_exoplanets_sleep/script.md` has "Settling In" plus ch 2 "How We Find Them" (facts 1–10, ~1,050 words).
- Ch 2 facts 4, 6, 7 and 9 (Doppler shift, density from size + mass, how microlensing works, detection biases) are standard textbook physics. Fact 10, "most stars have at least one planet": Cassan et al., Nature 2012 (microlensing: "on average, every star has at least one planet"). NASA uses the same line ("there are more planets than stars"). **TODO:** confirm the NASA page before render.
- 2026-11-30: ch 3 "Hot Jupiters" written (facts 11–18).
  - Additional sourcing needed before render:
    - 51 Peg b: ~0.5 Jupiter mass and a ~4.2-day orbit (NASA exoplanet catalogue).
    - Tidal locking is typical, not proven for every hot Jupiter: the script says "usually".
    - Hot Jupiters are rare, roughly 1% of Sun-like stars (verify, e.g. Wright et al. 2012); the script says "a small fraction".
    - "~1,000 °C" is converted from NASA's "nearly 2,000 °F" (≈1,093 °C) ✓.
- 2026-11-30: ch 4 "Lava and Diamond Worlds" written (facts 19–24).
  - 55 Cnc e "less than a day" (period ≈ 0.74 d, standard; confirm on the NASA catalogue).
  - "Well over 1,000 °C" (consistent with the ~1,500 °C measured).
  - CoRoT-7b dropped (not sourced).
- 2026-11-30: ch 5 "Puffy and Strange" written (facts 25–30). Still to verify before render:
  - WASP-107b "roughly Jupiter-wide" and its "oval orbit". The source says tidal heating from a non-circular orbit, so eccentric is ✓; check the radius ≈0.94 R_J on NASA.
  - Saturn floats (density 0.687 g/cm³ < 1, NASA).
  - TrES-2b "glows faintly red": CfA release: "it glows a faint red" (verify the wording).
  - Kepler-51 dropped.
- 2026-11-30: ch 6 "Many Suns" written (facts 31–36).
  - Kepler-16b: "a little smaller than Saturn" (~0.75 R_J ≈ Saturn's 0.84 R_J ✓). The Tatooine/Star Wars name is avoided.
  - "Many stars live in pairs" is the standard multiplicity finding (≈ half of Sun-like stars). Verify a NASA source before render.
  - The triple-star item is dropped.
- 2026-11-30 research: closed TODOs
  - Fact 11, 51 Peg b: ~0.44–0.47 M_J ("about half"), period 4.23 d ✓. Sources: INAF top-20 catalogue https://edu.inaf.it/wp-content/uploads/2015/05/top20.pdf ; Princeton data page.
  - Fact 18, hot Jupiters "a small fraction": Doppler surveys give 1.2% ± 0.38% of Sun-like stars (Wright et al. 2012, via arXiv:1205.2273 context; arXiv:1912.01699). Kepler gives 2–3× lower (Moe & Kratter 2019) ✓.
  - Fact 31, "many stars in pairs": almost half of Sun-like stars are in multiple systems (Raghavan et al. 2010, cited in arXiv:1606.07102 and arXiv:1912.01699) ✓.
  - Fact 20, 55 Cnc e: period 0.7365 d ≈ 18 h ("less than a day") ✓ (Dawson & Fabrycky 2010; arXiv:1807.11925).
- 2026-11-30: ch 7 "TRAPPIST-1 Family" written (facts 37–43), all from the ch 7 table.
  - "All seven fit inside Mercury's orbit": the outermost planet, h, is at ≈0.062 AU vs Mercury's 0.387 AU ✓ (Gillon 2017 semi-major axes).
  - TRAPPIST-1 c is not mentioned.
- 2026-11-30: ch 8 "Nearby Neighbours" written (facts 44–48).
  - Fact 45 flare comparison: "far stronger, for a star their size" is a hedged, qualitative claim. TODO: source it (e.g. NASA "red dwarf flares").
  - Fact 46: "a wobble of a few tens of cm/s" (Faria et al. 2022: K ≈ 39 cm/s). TODO: verify before render, or cut the sentence.
  - Tau Ceti and Epsilon Eridani dropped.

## Ch 9: Rogue Planets (facts 49–55, written 2026-11-30)
| Claim | Source | Note |
|---|---|---|
| Rogue planets can be ejected by close encounters | Standard picture; ejection simulations (Space.com JuMBOs article https://www.space.com/jumbos-rogue-orion-nebula-star-systems) | "may have" |
| Found by microlensing; brightening lasts hours to a day | NASA Roman rogue planets page https://science.nasa.gov/mission/roman-space-telescope/rogue-planets/ | Verify the duration wording on that page before render |
| 2023 study: ~20× more rogue planets than stars; trillions | NASA release "New Study Reveals NASA's Roman Could Find 400 Earth-Mass Rogue Planets" https://www.nasa.gov/missions/roman-space-telescope/new-study-reveals-nasas-roman-could-find-400-earth-mass-rogue-planets (Sumi et al. 2023 / Koshimoto, arXiv:2303.08280; Bennett quote) | |
| 2023 JWST Orion "JuMBOs", ~40 pairs of Jupiter-mass objects | Live Science; Physics World https://physicsworld.com/a/pairs-of-rogue-planets-found-wandering-in-the-orion-nebula/ | "dozens" |
| Doubts: Luhman 2024, background objects; simulations; nature still debated | Live Science https://www.livescience.com/space/astronomy/mysterious-rogue-objects-discovered-by-james-webb-telescope-may-not-actually-exist-new-simulations-hint ; arXiv:2504.15519 | |
| Roman launch by May 2027; hundreds of rogues, ~400 Earth-mass | NASA (same); Johnson et al. 2020 (OSU https://news.osu.edu/rogue-planets-could-outnumber-the-stars) | |
- 2026-12-01: ch 10 "Water Worlds" written (facts 56–61).
  - LHS 1140 b: Damiano et al. 2024 (ApJL 968 L22, https://ui.adsabs.harvard.edu/abs/2024ApJ...968L..22D/abstract) ruled out H₂-rich atmospheres, so a water world is favoured. Cadieux et al. 2024 (arXiv:2406.15136) found tentative N₂ (2.3σ) and, from a GCM, liquid water at the substellar point. The "eyeball" image is the standard description of that GCM scenario; the script keeps "climate models suggest" and "could".
  - Still to verify: "a little bigger than Earth" (≈1.7 R⊕); "larger than Earth" for K2-18b (≈2.6 R⊕) ✓. K2-18b facts are from the earlier ch 10 table.
  - TOI-270 d dropped.

## Ch 12: Still Unexplained (facts 62–67, written 2026-12-01)
| Claim | Source | Note |
|---|---|---|
| ~Half of Sun-like stars host a planet between Earth and Neptune in size; none in our solar system | Scientific American "Exoplanet census identifies missing planets gap" https://www.scientificamerican.com/article/exoplanet-census-identifies-missing-planets-gap | "may be the most common" is hedged |
| Radius valley at ~1.5–2 R⊕ (Fulton gap) | arXiv:1905.12048; arXiv:2011.09894; Scientific American (same) | |
| Leading explanation: atmospheric loss (photoevaporation; core-powered mass loss = "heat from the planet itself") | arXiv:2011.09894 review ("widely believed ... atmospheric loss") | |
| Hot Neptune desert: Neptune-size planets scarce at periods < ~3 days | Scientific American (same) | |
| Batygin & Brown 2016: clustered orbits of distant Kuiper belt objects; planet ≳10 M⊕ proposed | arXiv:1601.05438 ; NASA astrobiology https://astrobiology.nasa.gov/news/caltech-researchers-find-evidence-of-a-real-ninth-planet/ | "perhaps around ten times" |
| Not observed; some argue chance/observation bias | NASA Planet X page https://science.nasa.gov/solar-system/planet-x ; Physics Today https://physicstoday.aip.org/quick-study/the-planet-nine-hypothesis | |

## Ch 11: Recent Discoveries (facts 62–66, written 2026-12-01; ch 12 renumbered to 67–72)
| Candidate | Source | Status |
|---|---|---|
| TWA 7 b (2025): JWST's first planet discovered by direct imaging; ~0.3 M_J (about 100 Earth masses, Saturn-like), the lightest planet ever directly imaged, in the debris disk of the young star TWA 7, ~111 ly | CNRS https://www.cnrs.fr/en/press/james-webb-space-telescope-discovers-its-first-exoplanet ; Smithsonian https://www.smithsonianmag.com/smart-news/james-webb-space-telescope-reveals-its-first-direct-image-discovery-of-an-exoplanet-180986886/ ; Space.com | usable (confirm the 111 ly figure on CNRS) |
| Beta Pictoris d (2026): found by chance in JWST NIRSpec IFU data aimed at β Pic b; CH₄, CO, H₂O absorption; ~2–4 M_J ("at least about twice Jupiter"); semi-major axis >30 AU; system ~63 ly; second system with ≥3 imaged planets | Discovery paper ApJL https://iopscience.iop.org/article/10.3847/2041-8213/ae801b (arXiv:2606.23789); ScienceDaily 2026-07 https://www.sciencedaily.com/releases/2026/07/260722032111.htm ; phys.org 2026-07 | ✓ (science.nasa.gov is not fetchable from this server) |
| Epsilon Indi Ab (2026): cold super-Jupiter imaged by JWST MIRI; less ammonia than models predict, possibly thick clouds | ScienceDaily 2026-04 https://www.sciencedaily.com/releases/2026/04/260422044618.htm ; TechTimes 2026-05 | needs a primary source (MPIA / ApJL) |

- Fact 63: TWA 7's disk is seen nearly face-on (pole-on) per CNRS/Smithsonian coverage. **TODO:** confirm the wording, otherwise cut "face on". "Lightest planet ever directly imaged" ✓ (Space.com, Smithsonian).
