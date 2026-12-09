# Fact-check EP026s: If light moved at walking speed (2026-12-08)

Premise (scenario): only the speed of light changes, to c' = 1.4 m/s. Distances, the Sun and Moon stay the same.

| # | Claim | Derivation / source |
|---|---|---|
| 0 | "Walking speed" = 1.4 m/s | Typical human preferred walking speed is 1.10–1.65 m/s (Wikipedia, "Preferred walking speed", fetched 2026-12-08). 1.4 m/s is mid-range. |
| 1 | Sunlight would have left the Sun in the Bronze Age (~3,400 yr) | 1 au = 149,597,870,700 m (IAU 2012 B2). t = 1.496e11 m ÷ 1.4 m/s = 1.069e11 s = **3,386 yr** (Julian yr 3.15576e7 s), so it left in ~1360 BC. The Late Bronze Age is ~1550–1200 BC. (Tutankhamun was born c. 1341 BC, after this, so he is not used.) |
| 2 | Moonlight ~8.7 years old ("almost nine years") | Mean Earth–Moon distance 384,400 km (NASA Moon fact sheet). 3.844e8 m ÷ 1.4 m/s = 2.746e8 s = **8.70 yr**. |
| 3 | A wave across a big room takes 5 s | 7 m ÷ 1.4 m/s = **5.0 s**. "One slow breath" ≈ 5 s (resting breathing ~12/min). |
| 4 | Mirror 1 m away: reflection ~1.4 s old ("almost a second and a half") | Light path you → mirror → you = 2 m. 2 ÷ 1.4 = **1.43 s**. |
| 5 | Light speed is the universal speed limit; you couldn't reach an average walking pace; each step closer costs more energy without end | Special relativity: KE = (γ − 1) m c², γ = 1/√(1 − v²/c²) → ∞ as v → c. With c = 1.4 m/s, reaching 1.4 m/s would need infinite energy. Plate ep026s_limit.png plots this exact formula for m = 70 kg next to ½mv². |
| 6 | A slow stroll (1.0 m/s) makes your watch tick almost a third slower than a friend at rest | γ = 1/√(1 − (1.0/1.4)²) = **1.429**. Moving clock rate = 1/γ = **0.70**, i.e. 30% slower ("almost a third"). Plate: 10 s at rest vs 7.0 s for the stroller. |
| 7 | In 1999, physicists slowed light to 17 m/s in an ultracold atom cloud | L. V. Hau, S. E. Harris, Z. Dutton, C. H. Behroozi, "Light speed reduction to 17 metres per second in an ultracold atomic gas", *Nature* 397, 594–598 (Feb 1999), doi:10.1038/17561 (Crossref, fetched 2026-12-08). Sodium Bose–Einstein condensate at nanokelvin temperatures. 17 m/s = 38.0 mph = 61 km/h ("city traffic"). This is the group velocity of a light pulse in the medium. |
| 8 | Real light: more than a billion km per hour; 7.5 laps of Earth per second | c = 299,792,458 m/s (exact, SI) = **1,079,252,849 km/h**. Earth's equatorial circumference 40,075 km: 299,792 ÷ 40,075 = **7.48** laps/s. |

## Visuals
- Beat 1: NASA SDO visible-light (white-light) Sun, PIA21218 (PD), shown in a warm palette as NASA does for its white-light SDO images, timestamp removed (assets/pd/ep026s_sun_visible.png). Chosen over the EUV image because the beat is about sunlight you see. Beat 2: NASA Goddard full Moon (GSFC_20171208_Archive_e001861, PD).
- Beat 7: NASA/JPL PIA18786 "Forming a Bose-Einstein Condensate" (Cold Atom Lab prototype; PD). Real BEC imagery of the same kind of atom cloud Hau used (not Hau's own apparatus; the header names the paper, the image is labelled by NASA).
- Beat 8: 2.5D parallax shot of NASA/JPL PIA13994 (artist's concept, PD) via assets/parallax/red_sun.json.
- Beats 3–6: self-made plates (episodes/plates/ep026s_plates.py), labelled "illustration" / "self-made chart".

## Honesty notes
- The scenario changes one constant only. A real change in c would also alter chemistry and light itself; the video doesn't claim otherwise, and beat 5 introduces the real relativistic consequence.
- No hedges in the hook; every number has an on-screen human-scale anchor.
