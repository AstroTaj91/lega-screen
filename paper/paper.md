---
title: "lega-screen: an open T1 screen for lunar-Earth gravity assist opportunities"
author: Taj Sarin (Tempus Innovation Corp.)
status: DRAFT, not submitted
---
## Summary
lega-screen is a small Python package that screens whether a Moon flyby a day before an Earth flyby can raise or lower the Earth-relative arrival speed, and by how much, using the Moon's real position from public SPICE kernels.

## Statement of need
The lunar-Earth gravity assist (LEGA) concept was introduced for Juice by Schoenmaekers et al. (IAC-14), and ESA flew the first one in August 2024 (Dietz et al., EGUsphere-2026-1015). Basso et al. (IAC-24) describe an automatic search that adds LEGAs inside ESA's in-house tools (Godot, WORHP, MIDAS); we found no code release. The concept, the gain figures and full-fidelity search are theirs. Our only claim is a small, open, date-resolved screen using real Moon positions. This rests on a web-only prior-art pass (10 Dec 2026); code repositories (pykep, hapsira, tudatpy, GMAT) and JOSS were not searched, and Schoenmaekers was read as abstract only. Also related: a paper on V-infinity leveraging with the lunar-Earth assist (ResearchGate listing, details not verified here) and a master's thesis using NASA's GMAT for Earth-Mars trajectories with lunar gravity assists (Univ. da Beira Interior), which concerns departure legs, not Earth arrivals. A rough T1 screen of Juice's planned January 2029 Earth flyby (ESA planned kernel juice_crema_5_2, arrival speed about 10.9 km/s, outside the range this tool was checked on) found no opening within 30 days; this is not a design result.

## Method
Earth-centred two-body model. The incoming hyperbola must pass through the Moon with Earth periapsis 6578-100000 km; the Moon flyby (altitude >= 100 km) rotates the Moon-relative velocity within the maximum turn angle; the outgoing hyperbola must reach Earth periapsis 6578-20000 km within 0.5-3 days.

## Validation
JUICE geometry from ESA's reconstructed orbit file (alpha 10.1 deg, psi 346.9 deg, v-inf 2.99 km/s): screen maximum +314 m/s with the day's Moon distance and speed; flown +308 m/s (kernel), 300 m/s (ESA). The maximum is an upper bound sensitive to the aim cap and grid (295 to 323 m/s over the variations tried), so this is a bracketing check, not agreement. Using the mean Moon distance and speed gives +285 m/s; the audit showed most of that difference comes from Moon speed, not distance. Not reproduced in GMAT.

## Limits
Patched-conic-lite, one case validated, deterministic gain only. Results are T1.

## AI disclosure
Code and text were produced with Claude (Anthropic) under the author's direction.
