"""Lumped and duct model of the speaker's bass. Modelled, not measured.

Driver figures: Tectonic TEBM65C20F-4, loudspeakerdatabase.com (not the maker's sheet).
Level is for a speaker on a large wall (half space) at 1 m, with no room, cone break-up or baffle effects.
"""
import numpy as np
RHO, C = 1.204, 343.5
f = np.logspace(np.log10(20), np.log10(2000), 1200)
w = 2 * np.pi * f
s = 1j * w
DRIVER = dict(Re=3.8, Le=.03e-3, Bl=3.75, Mms=5.6e-3, Cms=470e-6, Rms=.51, Sd=37.2e-4)
VB = 4.67e-3                                  # air left in the new box, m3
BORE, LENGTH = .034, .165                     # printed port, m
PORT_S = np.pi * BORE**2 / 4
PORT_L = LENGTH - .006 + .0035                # allows for the flared ends

def fs(d): return 1 / (2 * np.pi * np.sqrt(d['Mms'] * d['Cms']))
def vas(d): return d['Cms'] * RHO * C * C * d['Sd']**2

def drive(d, Zab, V):
    """Zab is the acoustic load behind the cone. Gives volume velocity, movement and impedance."""
    Ze = d['Re'] + s * d['Le']
    Zm = s * d['Mms'] + d['Rms'] + 1 / (s * d['Cms']) + Zab * d['Sd']**2
    v = V * d['Bl'] / Ze / (Zm + d['Bl']**2 / Ze)
    return v * d['Sd'], v / s, Ze + d['Bl']**2 / Zm

def result(U, x, Z, **more):
    spl = 20 * np.log10(np.abs(s * RHO * U / (2 * np.pi)) / 20e-6)
    delay = -np.gradient(np.unwrap(np.angle(s * U)), w) * 1000
    return dict(spl=spl, x=abs(x) * np.sqrt(2) * 1e3, Z=abs(Z), delay=delay, **more)

def sealed(d=DRIVER, V=VB, volts=2.0, leak=50, absorb=10):
    wc = 2 * np.pi * fs(d) * np.sqrt(1 + vas(d) / V); Cb = V / (RHO * C * C)
    return result(*drive(d, 1 / (s * Cb + wc * Cb / leak) + 1 / (wc * Cb * absorb), volts))

def duct(k, L, S, loss):
    g = (1j + loss) * k; Z = RHO * C / S
    return np.cosh(g * L), Z * np.sinh(g * L), np.sinh(g * L) / Z, np.cosh(g * L)
def chain(A, B): return A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3]
def mouth(S):
    a = np.sqrt(S / np.pi); k = w / C
    return RHO * C / S * ((k*a)**2 / 2 / (1 + (k*a)**2 / 2) + 1j * .85 * k * a / (1 + (k*a)**2 * .3))

def ported(d=DRIVER, V=VB, S=PORT_S, L=PORT_L, volts=2.0, leak=10, absorb=40):
    a = np.sqrt(S / np.pi); T = duct(w / C, L + .5 * a, S, .01); Zr = mouth(S)
    num = T[0] * Zr + T[1]; Zp = num / (T[2] * Zr + T[3])
    Cb = V / (RHO * C * C); wb = 1 / np.sqrt(RHO * (L + 1.35 * a) / S * Cb)
    Zc = 1 / (s * Cb + wb * Cb / leak + 1 / Zp)
    U, x, Z = drive(d, Zc + 1 / (wb * Cb * absorb), volts); Up = U * Zc / num
    return result(U - Up, x, Z, air=abs(Up) / S * np.sqrt(2), fb=wb / 2 / np.pi)

def folded(stub, path, S, d=DRIVER, volts=2.0, loss=.02):
    """stub: dead-end ducts behind the driver. path: ducts from driver to slot. Each is (length, area)."""
    k = w / C; I = (1 + 0j, 0j, 0j, 1 + 0j); T = I
    for L, A in stub: T = chain(T, duct(k, L, A, loss))
    Zs = T[0] / T[2]; T = I
    for L, A in path: T = chain(T, duct(k, L, A, loss))
    Zr = mouth(S); num = T[0] * Zr + T[1]; Zc = 1 / (1 / Zs + (T[2] * Zr + T[3]) / num)
    U, x, Z = drive(d, Zc, volts); Up = U * Zc / num
    return result(U - Up, x, Z, air=abs(Up) / S * np.sqrt(2))

def old_build(**k):
    """The existing wooden pair. Sizes read from photos, good to about 10 mm."""
    W = .108
    return folded([(.04, .080*W), (.110, .070*W)], [(.04, .075*W), (.09, .050*W), (.050, .035*W), (.135, .026*W)], .026*W, **k)

def old_drawing(**k):
    """The drawing found online, in inches. Its width is not given, so 108 mm inside is assumed."""
    I, W = .0254, .108
    return folded([(.05, 3.375*I*W), (6.25*I, 3*I*W)], [(.05, 3.375*I*W), (5*I, 2*I*W), (2.25*I, 1.5*I*W), (6.75*I, 1*I*W)], 1*I*W, **k)

def level(r):
    """dB against the average from 600 to 1000 Hz."""
    return r['spl'] - r['spl'][(f > 600) & (f < 1000)].mean()

def loudest(fn, watts=18, move=4.0, air=17.0):
    """Loudest clean level: amp power, a guessed 4 mm of cone movement each way, and port air speed."""
    r = fn(volts=1.0); v = np.sqrt(watts * 4) * np.ones_like(f); v = np.minimum(v, move / r['x'])
    if 'air' in r: v = np.minimum(v, air / r['air'])
    return r['spl'] + 20 * np.log10(v)

if __name__ == '__main__':
    print(f"new port tuned to {ported()['fb']:.0f} Hz")
    for name, fn in dict(port=ported, plug=sealed, old=old_build, drawing=old_drawing).items():
        r = fn(); q = level(r); b = f < 500; i = np.argmax(np.where(b, q, -99))
        at = lambda y, *F: [round(float(np.interp(x, f, y)), 1) for x in F]
        print(f"{name:8} peak {q[i]:.1f} dB at {f[i]:.0f} Hz; -3 dB {f[b & (q < -3)].max():.0f}, -6 dB {f[b & (q < -6)].max():.0f} Hz; "
              f"delay {r['delay'][(f > 30) & b].max():.0f} ms; 40/50/60/80/120/200 Hz {at(q,40,50,60,80,120,200)}; loudest 50/60/80 {at(loudest(fn),50,60,80)}")
