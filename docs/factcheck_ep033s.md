# Fact-check EP033s: falling into a black hole (showpiece Short)
Files: episodes/ep033s_fall_in.py (visuals), episodes/ep033s_audio.py (script, sound), pipeline/blackhole.py (ray tracer).
The black hole is an M87*-class giant: 6.5 billion Suns (EHT 2019, 6.5 ± 0.2 ± 0.7 × 10⁹, ApJL 875 L6; summary https://research.chalmers.se/en/publication/?id=510026).
GM/c³ = 4.925 × 10⁻⁶ s × 6.5 × 10⁹ = 32,016 s.

| Line | Support |
|---|---|
| "Fall into this black hole, and you won't feel a thing." | At the horizon r = 2GM/c², the stretch over a 2 m body is 2GMh/r³ = h/(4 (GM/c³)²) = 2 / (4 × 32,016²) = **4.9 × 10⁻¹⁰ m/s²**, about 50 trillionths of 1 g. Crossing is unnoticeable. Limits: true for a giant hole only, about *crossing*, and it ignores hot gas/radiation (stated in the description). Tides do kill at the very end. |
| "Your friends would see you slow down, turn red, and freeze." | Standard GR: gravitational redshift √(1 − 2GM/rc²) → 0 at the horizon, so outside observers see slowing, reddening and exponential fading. |
| "They'd never see you go in." | Light emitted at the horizon never reaches them. |
| "Every way out leads deeper in." | Inside r < 2GM/c² every future-directed path, light included, has falling r. |
| "The center isn't a place. It's your future." | Inside, r is timelike; the Schwarzschild singularity is a moment in the future (spacelike), not a location. Standard textbook statement for a non-spinning hole. |
| On-screen clock 11:51 → 0 | Own time from horizon to singularity for a fall from rest far away: (4/3) GM/c³ = 42,688 s = **11 h 51 m 28 s**. Runs sped up; the camera's r(t) follows the same law (r^1.5 falls linearly). |

Idealisation: non-spinning (Schwarzschild). Real M87* probably spins, where the inner centre is ring-shaped and the interior less certain. Say "a simple, non-spinning black hole" in the description.

Visuals: light bending, redshift and Doppler colour are computed from the Schwarzschild equations (outside: hovering observer; dive and inside: free-falling observer). Disk colours/brightness are stylised and camera exposure is adjusted. The astronaut (real photo, NASA S84-27017) is composited in, size not to scale; inside views of them are illustrative.
