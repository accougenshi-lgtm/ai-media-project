"""Cube Earth numbers for EP039s: exact gravity of a uniform cube with Earth's mass and volume.
Sea level and "altitude" follow the real equipotentials, not a point-mass shortcut. Non-rotating."""
import numpy as np
def brentq(f, lo, hi, xtol=1e-4):        # bisection, so scipy isn't needed
    up = f(hi) > 0
    while hi - lo > xtol:
        m = (lo + hi) / 2
        if (f(m) > 0) == up: hi = m
        else: lo = m
    return (lo + hi) / 2
GM, OCEAN = 398600.4, 1.335e9            # km^3/s^2; km^3 (NOAA ocean volume)
A = 6371 * (np.pi / 6) ** (1 / 3)        # half edge, equal volume
K = GM / (2 * A) ** 3                    # G*rho
def U(x, y, z):
    """Potential (positive, km^2/s^2) of the uniform prism, outside it."""
    t = 0.0
    for i in (-1, 1):
        for j in (-1, 1):
            for k in (-1, 1):
                a, b, c = i * A - x, j * A - y, k * A - z
                r = np.sqrt(a*a + b*b + c*c); e = 1e-12
                t = t + i*j*k * (a*b*np.log(c+r+e) + b*c*np.log(a+r+e) + c*a*np.log(b+r+e)
                    - a*a/2*np.arctan(b*c/(a*r)) - b*b/2*np.arctan(c*a/(b*r)) - c*c/2*np.arctan(a*b/(c*r)))
    return K * t
def at(x, h=0.0, y=0.0): return U(x + 1e-3, y + 2e-3, A + h + 1e-3)
def level(x, target, y=0.0):
    """Height above the face where potential = target (0 if the ground is already above it)."""
    return 0.0 if at(x, 0, y) <= target else brentq(lambda h: at(x, h, y) - target, 0, 3000)
def vol(h0):
    u = at(0, h0); g = np.arange(25, 2600, 50.0)
    return 4 * sum(level(x, u, y) for x in g for y in g) * 2500
def shore(u): return brentq(lambda x: at(x) - u, 0, A * .999)
if __name__ == "__main__":
    far = U(6e4+.1, .2, .3) * 6e4 / GM
    g = (at(0, 0) - at(0, 1)); print(f"check far-field {far:.4f} (want 1) | edge {2*A:.0f} km | g face centre {g*1000:.2f} m/s2")
    h0 = brentq(lambda h: vol(h) - OCEAN / 6, 20, 400, xtol=.5); u = at(0, h0); s = shore(u)
    print(f"ocean depth {h0:.0f} km, shore {s:.0f} km from face centre")
    for alt in (8.849, 100):
        x = shore(u - g * alt); print(f"as high as {alt} km above the sea: {x:.0f} km from centre = {x - s:.0f} km inland")
    for x in (s, s + 400, 3000, A * .99):
        gx = at(x) - at(x + 1); gz = at(x) - at(x, 1)
        print(f"x={x:.0f}: feels like a {np.degrees(np.arctan2(gx, gz)):.0f} deg slope, g={np.hypot(gx, gz)*1000:.2f}")
