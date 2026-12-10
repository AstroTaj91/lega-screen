---
title: "lega-screen: an open T1 screen for lunar-Earth gravity assist opportunities"
author: Taj Sarin (Tempus Innovation Corp.)
status: DRAFT, not submitted
---
## Summary
lega-screen is a small Python package that screens whether a Moon flyby a day before an Earth flyby can raise or lower the Earth-relative arrival speed, and by how much, using the Moon's real position from public SPICE kernels.

## Statement of need
ESA flew the first lunar-Earth gravity assist with Juice in August 2024 (Dietz et al.). The paper describes one case; no open tool for screening other arrival geometries was found in a two-pass search (not proof of absence). ESA's search tool is in-house.

## Method
Earth-centred two-body model. The incoming hyperbola must pass through the Moon with Earth periapsis 6578-100000 km; the Moon flyby (altitude >= 100 km) rotates the Moon-relative velocity within the maximum turn angle; the outgoing hyperbola must reach Earth periapsis 6578-20000 km within 0.5-3 days.

## Validation
JUICE geometry from ESA's reconstructed orbit file (alpha 10.1 deg, psi 346.9 deg, v-inf 2.99 km/s): screen maximum +314 m/s with the day's Moon distance and speed, flown +308 m/s (kernel), 300 m/s (ESA). Using the mean Moon distance instead gives +285 m/s, so real Moon position changes the result by about 10%. Not yet reproduced in GMAT.

## Limits
Patched-conic-lite, one case validated, deterministic gain only. Results are T1.

## AI disclosure
Code and text were produced with Claude (Anthropic) under the author's direction.
