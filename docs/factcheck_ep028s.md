# Fact-check EP028s: Earth spinning backwards (2026-12-08)

Premise (scenario): Earth keeps its spin rate and orbit but rotates the other way (retrograde). Climate claims come from one published model experiment: U. Mikolajewicz et al., "The climate of a retrograde rotating Earth", *Earth System Dynamics* 9, 1191–1215 (2018), doi:10.5194/esd-9-1191-2018 (MPI-ESM, pre-industrial runs CNTRL vs RETRO). Read 2026-12-08: paper abstract and body (esd.copernicus.org/articles/9/1191/2018/), MPI-M press release "Project Retrograde" (mpimet.mpg.de, 15 Mar 2018), Eos "Reversing Earth's spin moves deserts, reshapes ocean currents" (10 Apr 2018).

| # | Claim | Derivation / source |
|---|---|---|
| 1 | Spin Earth backwards and the Sahara turns green (header: Max Planck climate model, 2018) | Abstract: "the Sahara greens, while large parts of the Americas become deserts". MPI-M: "the Sahara and the Arabian Desert greens". Model by the Max Planck Institute for Meteorology. Beat 5 says "In the model". |
| 2 | The Sun rises in the west | The Sun rises on the side of the sky the ground turns toward. Reverse the spin and the horizon dips on the west side first. (Venus, which spins retrograde, has a western sunrise.) |
| 3 | A day gets eight minutes shorter: 23 h 52 min | Our calculation. Sidereal day T_s = 86,164.09 s; sidereal year T_y = 365.256363 d. Today, spin and orbit point the same way: solar day = 1/(1/T_s − 1/T_y) = 86,400 s (sanity check). Reversed: 1/(1/T_s + 1/T_y) = **85,929.5 s = 23 h 52 min 9.5 s**, which is **7.84 min shorter** ("eight minutes"). Plate shows 23 h 52 min 9 s (truncated). |
| 4 | Every year gets two extra sunrises: 367, not 365 | Spins per orbit T_y/T_s = 366.26. Prograde: one spin per orbit is "used up" by going around the Sun, giving 365.26 solar days. Retrograde: one is added, giving **367.26**. The difference is 2. |
| 5 | Winds flip: trade winds blow from the west; hurricanes spin the other way | ESD body: "the trades blow from the west in RETRO and the midlatitudes have surface easterlies". MPI-M: "the winds reverse their direction". Hurricanes: the Coriolis parameter f = 2Ω sin φ changes sign when Ω reverses, so cyclones turn clockwise in the Northern Hemisphere (physics derivation; the paper's reversed wind fields agree). The image is a real ISS photo of Hurricane Helene (2024), labelled as such. |
| 6 | The new winds carry ocean moisture into the Sahara and Arabia; both turn green | MPI-M: North Africa and SW Asia "become cooler and wetter", "the Sahara and the Arabian Desert greens". Mechanism: Jalihal & Mikolajewicz, EGU24-16987 (2024): the reversed winds bring moisture from the Arabian Sea and equatorial Atlantic into the Sahara in boreal summer. |
| 7 | The deserts move: the southeastern US, Brazil and Argentina dry out; S. Brazil + Argentina the biggest | MPI-M: "Southern Brazil and Argentina become the Earth's biggest deserts". Eos: "the southeastern United States and large parts of Brazil and Argentina had become deserts". |
| 8 | The Gulf Stream jumps to the far side of the ocean; the Atlantic overturning shuts down; it restarts in the Pacific | MPI-M: "the western boundary currents like the Gulf Stream shift to the eastern sides of the ocean basins"; "collapse of the Atlantic meridional overturning circulation"; "a strong overturning cell emerges in the Pacific". Abstract: "collapse of the Atlantic MOC". |
| 9 | Northwest Europe gets brutal winters; eastern Russia warms | MPI-M: "massive wintertime cooling over North West Europe" and heat advected "into the eastern parts of Russia". Eos: "severe winters to western Europe". Abstract: "the temperature gradient between Europe and eastern Siberia is reversed". |
| 10 | The world loses about a quarter of its desert: 42 → 31 million km² | MPI-M: "desert area shrinks from about 42 Mio km2 to about 31 Mio km2". (42 − 31)/42 = **26%** ("about a quarter"). Eos: "11 million square kilometers less desert". The 42 is the model's own control-run value, so the plate says "Today's Earth (model)". |

## Visuals (all NASA, public domain, or self-made)
- Beat 1: Apollo 17 "Blue Marble" AS17-148-22727 (NASA JSC, 1972): Africa and Arabia on frame 1.
- Beat 4: ISS photo iss072e001650, Hurricane Helene (NASA JSC, 2024).
- Beat 5: Apollo 17 AS17-148-22718, Saudi Arabia and NE Africa (NASA JSC, 1972).
- Beat 6: NASA Goddard Blue Marble 2012 (GSFC_20171208_Archive_e001386, Western Hemisphere).
- Beat 7: NASA Goddard Perpetual Ocean, Gulf Stream (GSFC_20171208_Archive_e001761). Shows today's current, under a header about what changes.
- Beat 8: NASA Goddard "Snow in southwestern Europe" (GSFC_20171208_Archive_e000772). Real snow today, used as a mood image for European winter.
- Beats 2, 3, 9: self-made plates (episodes/plates/ep028s_plates.py).

## Honesty notes
- The climate results are from one model study (one model, pre-industrial conditions, idealised reversal), not an observation. The narration says "In the model" and the first header names the model; the description says so too.
- Nothing can actually reverse Earth's spin; it is a thought experiment that climate scientists ran to test how rotation shapes climate.
- The cyanobacteria result (northern Indian Ocean) was left out: no honest PD image for it, and the Short is already dense.
