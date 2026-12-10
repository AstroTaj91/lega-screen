"""T1 (patched-conic-lite) screen for a lunar flyby ahead of an Earth flyby.

Earth-centred, two-body Earth, Moon flyby treated as an instantaneous rotation of the
Moon-relative velocity. Sun, Earth oblateness and navigation error are ignored.
"""
import numpy as np
from scipy.optimize import brentq

MU_E = 398600.4418   # km^3/s^2
MU_M = 4902.800066
R_E = 6378.137       # km
R_M = 1737.4
DEFAULTS = dict(r_moon=384400.0, v_moon=1.022, q_min=R_E + 200, q_pre_max=100000.0,
                q_post_max=20000.0, t_min=0.5 * 86400, t_max=3 * 86400, moon_alt_min=100.0)


def _alpha_of_q(q, vinf, r):
    e = 1 + q * vinf**2 / MU_E
    p = q * (1 + e)
    nu = np.arccos(np.clip((p / r - 1) / e, -1, 1))
    return np.arccos(-1 / e) - nu


def solve_periapsis(vinf, alpha, r_moon=None, q_min=None, q_pre_max=None):
    """Earth periapsis of the incoming hyperbola that passes through the Moon's position
    when the Moon sits `alpha` rad off the arrival line. None if no solution in range."""
    r = r_moon or DEFAULTS["r_moon"]; lo_q = q_min or DEFAULTS["q_min"]; hi_q = q_pre_max or DEFAULTS["q_pre_max"]
    lo, hi = _alpha_of_q(lo_q, vinf, r), _alpha_of_q(hi_q, vinf, r)
    if not (lo <= alpha <= hi):
        return None
    return brentq(lambda q: _alpha_of_q(q, vinf, r) - alpha, lo_q, hi_q)


def _post(vp, r):
    v2 = (vp**2).sum(-1); E = v2 / 2 - MU_E / r
    h = np.sqrt(vp[..., 1]**2 + vp[..., 2]**2) * r
    ok = (E > 0) & (vp[..., 0] < 0)
    e = np.sqrt(np.maximum(1 + 2 * E * h**2 / MU_E**2, 1)); q = (h**2 / MU_E) / (1 + e)
    a = MU_E / np.maximum(2 * E, 1e-9); H = np.arccosh(np.maximum((r / a + 1) / e, 1))
    t = np.sqrt(a**3 / MU_E) * (e * np.sinh(H) - H)
    return ok, np.sqrt(np.maximum(2 * E, 0)), q, t


def best(vinf, alpha, psi, n_turn=25, n_az=72, **kw):
    """Best/worst Earth-relative v-infinity change (m/s) from one Moon flyby, over a grid of turn angle and azimuth.
    gain_max is an UPPER BOUND set by the post-flyby aim cap (q_post_max) and the grid (n_turn, n_az); it is not a flown value.
    vinf km/s; alpha rad (arrival line to Moon); psi rad (Moon-velocity azimuth). Returns dict or None."""
    P = {**DEFAULTS, **kw}; r = P["r_moon"]
    q = solve_periapsis(vinf, alpha, r, P["q_min"], P["q_pre_max"])
    if q is None:
        return None
    e = 1 + q * vinf**2 / MU_E; p = q * (1 + e); h = np.sqrt(MU_E * p)
    vt = h / r; vr = -np.sqrt(max(vinf**2 + 2 * MU_E / r - vt**2, 0))
    v = np.array([vr, -vt, 0.0]); vm = P["v_moon"] * np.array([0, np.cos(psi), np.sin(psi)])
    w = v - vm; wn = np.linalg.norm(w); wh = w / wn
    dmax = 2 * np.arcsin(1 / (1 + (R_M + P["moon_alt_min"]) * wn**2 / MU_M))
    a0 = np.array([1.0, 0, 0]) if abs(wh[0]) < .9 else np.array([0, 1.0, 0])
    b1 = np.cross(wh, a0); b1 /= np.linalg.norm(b1); b2 = np.cross(wh, b1)
    d = np.linspace(0, dmax, n_turn)[:, None]; f = np.linspace(0, 2 * np.pi, n_az, endpoint=False)[None, :]
    wp = wn * (np.cos(d)[..., None] * wh + np.sin(d)[..., None] * (np.cos(f)[..., None] * b1 + np.sin(f)[..., None] * b2))
    ok, vi, qp, t = _post(vm + wp, r)
    m = ok & (qp >= P["q_min"]) & (qp <= P["q_post_max"]) & (t >= P["t_min"]) & (t <= P["t_max"])
    if not m.any():
        return dict(q_pre=q, feasible=False, turn_max_deg=float(np.degrees(dmax)))
    g = (vi - vinf)[m] * 1000
    return dict(q_pre=q, feasible=True, gain_max=float(g.max()), gain_min=float(g.min()),
                turn_max_deg=float(np.degrees(dmax)))


def geometry_from_state(u_arrival, moon_pos, moon_vel):
    """From Earth-arrival unit v-inf vector and Moon state (Earth-centred, same inertial frame)
    return (alpha, psi, r_moon, v_moon_tangential)."""
    u = np.asarray(u_arrival, float); u = u / np.linalg.norm(u)
    r = np.asarray(moon_pos, float); rn = np.linalg.norm(r); rh = r / rn
    al = float(np.arccos(np.clip(np.dot(-u, rh), -1, 1)))
    w = -u - np.dot(-u, rh) * rh
    if np.linalg.norm(w) < 1e-12:
        return al, 0.0, rn, float(np.linalg.norm(moon_vel))
    e2 = w / np.linalg.norm(w); e3 = np.cross(rh, e2)
    vt = np.asarray(moon_vel, float) - np.dot(moon_vel, rh) * rh
    psi = float(np.arctan2(np.dot(vt, e3), np.dot(vt, e2)) % (2 * np.pi))
    return al, psi, rn, float(np.linalg.norm(vt))
