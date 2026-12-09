# Fact-check EP027s: Falling through the Earth (2026-12-08)

Premise (scenario): a straight, airless tunnel from pole to pole; you step in and fall with no friction. Earth's real interior (PREM) is used for the time.

| # | Claim | Derivation / source |
|---|---|---|
| 1 | The fall takes 38 minutes | A. R. Klotz, "The gravity tunnel in a non-uniform Earth", *Am. J. Phys.* 83, 231 (2015), doi:10.1119/1.4898780, arXiv:1308.1342: PREM 38 min 11 s; constant g 38 min 0 s; uniform density 42 min 12 s (found via web search 2026-12-08: arXiv abstract, phys.org and Live Science coverage). **Our own check:** integrating the PREM density polynomials (Dziewonski & Anderson 1981) gives M = 5.973e24 kg, g_surface 9.82 m/s², and surface→centre 19.09 min, so the **full fall is 38.18 min = 38 min 11 s**. (Script in this session; the numbers match Klotz.) "About one TV episode" is a loose anchor (~40 min). |
| 2 | The deepest hole ever, Kola, stopped about 12 km down | Kola Superdeep Borehole SG-3 reached 12,262 m in 1989 (Wikipedia; Scientific American "How deep is the deepest hole in the world?"; fetched 2026-12-08). Header "1989" = year of max depth. 12.262 ÷ 6,371 = **0.19%** of the way to the centre. (The Al Shaheen well is longer in measured length, but it is not deeper.) |
| 3 | Gravity speeds you up all the way to the centre; at the centre you'd outrun the space station | In PREM, g(r) > 0 and points inward at every r > 0 (it peaks at 10.69 m/s² at the core–mantle boundary, 3,480 km), so speed rises until the centre. v_centre = √(2∫g dr) = **9.9 km/s** (PREM); 7.9 km/s even in the uniform-density textbook model (√(gR)). ISS orbital speed ≈ 7.66–7.8 km/s (NASA: "about 17,500 mph" = 7.8 km/s). Both models beat it. The on-screen anchor says "7.9+ km/s", the lower bound. |
| 4 | The edge of the inner core is about as hot as the Sun's surface | Anzellini et al., *Science* 340, 464 (2013): melting of iron at the inner-core boundary (330 GPa) **6,230 ± 500 K**. Sun's nominal effective temperature **5,772 K** (IAU 2015 Resolution B3). Difference ~8%, inside the ±500 K error → "about as hot". |
| 5 | Earth's spin would shove you into the wall, so the tunnel must run pole to pole | In the rotating frame the Coriolis force is −2m Ω × v. For a fall along the rotation axis v ∥ Ω, so the force is zero. For any other tunnel, angular momentum conservation makes you drift sideways (eastward) relative to the walls. |
| 6 | With air you'd never fall faster than a skydiver, ~200 km/h | Belly-to-earth skydiver terminal velocity ≈ 55 m/s ≈ 200 km/h (Wikipedia "Terminal velocity"). Air gets denser deeper in a sealed tunnel, so the real cap would be even lower. 200 km/h = 124 mph. |
| 7 | In a vacuum you'd rise to the far pole, stop for an instant, fall back; every 76 minutes, forever | Energy is conserved without friction, so you reach exactly the far surface with v = 0 and fall back: simple oscillation. Round trip = 2 × 38.18 = **76.4 min** ("seventy-six minutes"). |
| 8 | Textbooks say 42 minutes; the dense iron core cuts it to 38 | Uniform density: T/2 = π√(R/g) = π√(6.371e6/9.81) = **42.2 min** (Klotz: 42 min 12 s). Real Earth is centrally concentrated, so gravity stays ~10 m/s² deep into the mantle instead of falling off linearly, and you go faster sooner. PREM centre density 13.09 g/cm³ (plate says 13); crust 2.6–2.9 (plate says ~3). |

## Visuals
- Beat 1: NASA Goddard Blue Marble 2012 (GSFC_20171208_Archive_e001386, Suomi NPP VIIRS, PD). Real image on frame 1.
- Beat 3: NASA STS-114 ISS flyaround photo s114e7235 (PD), caption strip cropped.
- Beat 5: NASA Goddard Arctic sea-ice visualization (GSFC_20171208_Archive_e000613, PD), burned-in date painted out with star background from the same image.
- Beats 2, 4, 6, 7, 8: self-made plates (episodes/plates/ep027s_plates.py). The Kola cross-section is drawn to scale with PREM radii (inner core 1,221.5 km, core 3,480 km), so the borehole is about 1 px; a red circle marks it.

## Honesty notes
- No one can build this tunnel; beat 2 says so and beat 4 says the walls would have to survive core heat. It is a thought experiment with real physics.
- "Outrun the space station" compares speeds only.
