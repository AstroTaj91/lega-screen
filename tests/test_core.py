import numpy as np
from lega_screen import best, geometry_from_state
def test_juice_geometry_upper_bound_brackets_flown_gain():
    # JUICE 19 Aug 2024 from the ESA reconstructed orbit: alpha 10.1 deg, psi 346.9 deg, v-inf 2.99, Moon 361,693 km, 1.089 km/s
    r = best(2.99, np.radians(10.1), np.radians(346.9), r_moon=361693., v_moon=1.089)
    assert r and r["feasible"]
    assert r["gain_max"] >= 300   # an upper bound must not sit below the flown gain (~300 ESA, 308 kernel)
    assert r["gain_max"] <= 340   # and not be wildly above it; NOT a claim of agreement
def test_distance_and_speed_effects_reported_separately():
    g = lambda **k: best(2.99, np.radians(10.1), np.radians(346.9), **k)["gain_max"]
    mean, dist_only, speed_only, both = g(), g(r_moon=361693.), g(v_moon=1.089), g(r_moon=361693., v_moon=1.089)
    assert speed_only - mean > dist_only - mean   # audit finding: most of the shift comes from Moon speed
    assert both > mean
def test_result_depends_on_grid_and_cap():
    base = best(2.99, np.radians(10.1), np.radians(346.9), r_moon=361693., v_moon=1.089)["gain_max"]
    tight = best(2.99, np.radians(10.1), np.radians(346.9), r_moon=361693., v_moon=1.089, q_post_max=13300.)["gain_max"]
    fine = best(2.99, np.radians(10.1), np.radians(346.9), r_moon=361693., v_moon=1.089, n_turn=100, n_az=360)["gain_max"]
    assert tight < base < fine   # documents the sensitivity (about 295 / 314 / 323 m/s)
def test_gain_falls_with_speed():
    g = [best(v, np.radians(8), 0.5)["gain_max"] for v in (2.5, 3.5, 4.5)]
    assert g[0] > g[1] > g[2]
def test_outside_cone_returns_none():
    assert best(3.0, np.radians(60), 0.0) is None
def test_geometry_roundtrip():
    al, ps, rn, vt = geometry_from_state([0, 0, -1], [384400, 0, 0], [0, 1.0, 0])
    assert abs(np.degrees(al) - 90) < 1e-6 and abs(rn - 384400) < 1e-6
