# lega-screen

Open, T1-level screen for a **lunar-Earth gravity assist (LEGA)**: a Moon flyby about a day before an Earth flyby. Given an Earth arrival speed and direction, it says whether the Moon is in the usable cone and how many m/s of Earth-relative speed a Moon flyby could add or remove.

Status: draft v0.1.0. T1 only (patched-conic-lite). Not a mission-design tool. No claim of novelty beyond being open and reproducible; LEGA was first flown by ESA's Juice (19-20 Aug 2024).

```
pip install -e .
lega-screen check --vinf 2.99 --alpha-deg 10.1 --psi-deg 346.9 --moon-distance 361693 --moon-speed 1.089
lega-screen date --kernels naif0012.tls de432s.bsp --arrival-utc 2029-06-21T00:00 --vinf 3.6 --direction 0.3 -0.9 0.2
pytest
```

Check against the flown case: ESA reconstructed orbit (juice_orbm_000059_240817_240827_v01.bsp) gives +308 m/s; this screen's maximum at the same geometry is about +314 m/s (T1).

Limits: ignores the Sun, Earth oblateness and navigation error (ESA reports a large stochastic cost from the roughly 24 h gap); counts one Moon flyby; Earth aim window 6578-20000 km periapsis, Moon altitude at least 100 km, 0.5-3 days between flybys.

Credit: Dietz, Boutonnet and Budnik (ESA/ESOC, EGUsphere-2026-1015) for the JUICE LEGA; Schoenmaekers et al.; Graham et al.; Casalino and Lantoine (2020); Landau et al. (2013). Built with Claude (Anthropic) under the direction of Taj Sarin, Tempus Innovation Corp. MIT licence.
