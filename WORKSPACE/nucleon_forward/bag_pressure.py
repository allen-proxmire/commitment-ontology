# What pressure holds a fence of tension sigma open, and how it compares with the energy of the
# vacuum's own patterns (the background) and with bag-model fits.
# A tube of colour flux in a medium that presses in with B (Johnson and Thorn 1976):
#   energy per length = g^2 C_F/(2A) + B A, minimised: sigma = sqrt(8 pi alpha_s C_F B), C_F = 4/3
#   => B = 3 sigma^2 / (32 pi alpha_s),  A = sqrt(2 pi alpha_s C_F / B)
import math
hc = 0.19733; conv = 1/hc**3            # GeV^4 -> GeV/fm^3
for sig in (0.18, 0.19):                # GeV^2
    for als in (0.3, 0.5):
        B = 3*sig**2/(32*math.pi*als)
        A = math.sqrt(2*math.pi*als*(4/3)/B)*hc**2      # fm^2
        print(f"sigma={sig} GeV^2 alpha_s={als}: B={B*conv:.2f} GeV/fm^3 (B^1/4={B**0.25*1000:.0f} MeV), tube radius {math.sqrt(A/math.pi):.2f} fm")
G2 = 0.012                               # <alpha_s/pi G^2>, GeV^4 (SVZ)
print(f"vacuum (gluon background, SVZ): (9/32)*{G2} = {9/32*G2*conv:.2f} GeV/fm^3 (fourth root {(9/32*G2)**0.25*1000:.0f} MeV)")
print(f"quark-mass part (GMOR): f_pi^2 m_pi^2 = {0.0924**2*0.138**2*conv:.3f} GeV/fm^3")
for b in (145, 200, 235):
    print(f"bag fits: B^1/4={b} MeV -> {(b/1000)**4*conv:.3f} GeV/fm^3")
a = math.sqrt(hc/0.9); print(f"one quantum per grain cube: {(hc/a)/a**3:.1f} GeV/fm^3")
