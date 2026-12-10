import argparse, json, numpy as np
from .core import best, geometry_from_state

def main(argv=None):
    ap = argparse.ArgumentParser(prog="lega-screen", description="T1 lunar-Earth gravity assist screen")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="gain at a given geometry")
    c.add_argument("--vinf", type=float, required=True, help="Earth-arrival v-infinity, km/s")
    c.add_argument("--alpha-deg", type=float, required=True); c.add_argument("--psi-deg", type=float, required=True)
    c.add_argument("--moon-distance", type=float, default=384400.0); c.add_argument("--moon-speed", type=float, default=1.022)
    d = sub.add_parser("date", help="gain for an arrival direction on a date, using SPICE kernels")
    d.add_argument("--kernels", nargs="+", required=True, help="LSK and planetary SPK (e.g. naif0012.tls de432s.bsp)")
    d.add_argument("--arrival-utc", required=True, help="Earth periapsis time; Moon taken 1 day earlier")
    d.add_argument("--vinf", type=float, required=True); d.add_argument("--moon-lead-days", type=float, default=1.0, help="Moon flyby this many days before Earth periapsis (flight time window +/-0.5 d)")
    d.add_argument("--direction", type=float, nargs=3, required=True, help="unit-ish v-inf vector, J2000")
    a = ap.parse_args(argv)
    if a.cmd == "check":
        r = best(a.vinf, np.radians(a.alpha_deg), np.radians(a.psi_deg), r_moon=a.moon_distance, v_moon=a.moon_speed)
    else:
        import spiceypy as sp
        for k in a.kernels: sp.furnsh(k)
        t = sp.str2et(a.arrival_utc) - a.moon_lead_days * 86400
        s = sp.spkezr("301", t, "J2000", "NONE", "399")[0]
        al, ps, rm, vm = geometry_from_state(a.direction, s[:3], s[3:])
        r = best(a.vinf, al, ps, r_moon=rm, v_moon=vm, t_min=(a.moon_lead_days - 0.5) * 86400, t_max=(a.moon_lead_days + 0.5) * 86400)
        if r is not None: r.update(alpha_deg=float(np.degrees(al)), psi_deg=float(np.degrees(ps)))
    print(json.dumps(r, indent=2) if r else "no Earth-aimable approach at this geometry (Moon outside the usable cone)")
