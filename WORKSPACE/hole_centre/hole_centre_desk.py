# The centre of a hole, desk: the count against the places (exclusion), and the ledger of the inflow.
# A place holds at most g of the net count (two free states per four-component kind, C6, P8b), so a count N needs N/g places:
#   r_N = (3N/(4 pi g))^(1/3) l.   Compared with r_c = 12^(1/6) (r_s l^2)^(1/3), where the curvature radius is one hop.
import numpy as np
G=6.674e-11; c=2.998e8; hbar=1.0546e-34; lP=1.616e-35; mN=1.6726e-27; Msun=1.989e30
def row(M, l, N, g):
    d=4*np.pi*lP**2/l**2; rs=2*G*M/c**2
    rc=12**(1/6)*(rs*l*l)**(1/3); places_c=4*np.pi/3*(rc/l)**3
    rN=(3*N/(4*np.pi*g))**(1/3)*l
    ticks=(2/3)*(rN/l)**1.5/np.sqrt(rs/l)             # faller's own time from r_N to r = 0 on the free-fall path, in ticks
    inflow=2*np.pi*rs/l                               # quanta per tick through every sphere: delta*M c^2 tau/hbar
    e_c=M*c*c/places_c/(hbar*c/l)                     # energy per place, the mass spread within r_c, in hbar c/l
    e_N=M*c*c/(N/g)/(hbar*c/l)                        # the same, spread over the count's places
    return d,rs,rc,rN,ticks,inflow,places_c,e_c,e_N
print("Sun's mass. N = 2e56 (B-L at the Sun's composition) with g = 24, and N = 1.2e57 (B) with g = 12")
print(f"{'l (m)':>9} {'delta':>8} {'r_c (m)':>9} {'r_N (m)':>19} {'r_N/r_c':>17} {'ticks r_N->0':>19} {'count r_c holds/N':>19} {'inflow/tick':>11} {'eps at r_c':>10} {'eps at r_N':>17}")
for l in (5.73e-35, lP*np.sqrt(4*np.pi/0.3), lP*np.sqrt(4*np.pi/0.13), 1.0e-32, 2.4e-31):
    a=row(Msun,l,2e56,24); b=row(Msun,l,1.2e57,12)
    print(f"{l:9.2e} {a[0]:8.1e} {a[2]:9.1e} {a[3]:9.1e}-{b[3]:8.1e} {a[3]/a[2]:8.1e}-{b[3]/b[2]:7.1e} {a[4]:9.1e}-{b[4]:8.1e} {24*a[6]/2e56:9.1e}-{12*b[6]/1.2e57:8.1e} {a[5]:11.1e} {a[7]:10.2f} {a[8]:8.1e}-{b[8]:7.1e}")
print("\nscaling: r_N/r_c = (3/(4 pi g))^(1/3) 12^(-1/6) (N l/r_s)^(1/3); for baryonic matter N/r_s = c^2/(2 G m_N):")
print(f"  r_s per nucleon = {2*G*mN/c**2:.2e} m; r_N/r_c = {(3/(4*np.pi*12))**(1/3)*12**(-1/6):.3f} (l/2.48e-54 m)^(1/3) at g = 12")
print("\nthe count ball against the horizon (baryonic matter, g = 12): r_N < r_s needs")
for l in (5.73e-35,1.0e-32,2.4e-31):
    N=((4*np.pi*12/3)**(1/3)*(2*G*mN/c**2)/l)**-1.5; print(f"  l = {l:.2e} m: N > {N:.1e} nucleons, M > {N*mN:.1e} kg")
print("\nother masses at l = 1.0e-32 m, B = M/m_N, g = 12:")
for M in (1e12, Msun, 4.3e6*Msun, 6.5e9*Msun):
    a=row(M,1.0e-32,M/mN,12); print(f"  M = {M:.1e} kg: r_s = {a[1]:.1e} m, r_c = {a[2]:.1e} m, r_N = {a[3]:.1e} m, r_N/r_s = {a[3]/a[1]:.1e}, ticks r_N->0 = {a[4]:.1e} ({a[4]*1.0e-32/c:.1e} s)")
# added: figures quoted in black_holes.md
print("\nrecord laid down per place per tick, the static flow spread over the count's places (baryons, g = 12): 2 pi g (2.48e-54 m)/l")
for l in (5.73e-35,1.0e-32,2.4e-31): print(f"  l = {l:.2e} m: {2*np.pi*12*(2*G*mN/c**2)/l:.1e}")
print("filling energy N hbar c/l over M c^2 = hbar/(m_N c l) (baryons):")
for l in (5.73e-35,1.0e-32,2.4e-31): print(f"  l = {l:.2e} m: {hbar/(mN*c*l):.1e}")
# crowding energy by exclusion (continuum Fermi gas, 18 quark kinds x 2 states filled alike, massless):
# b of baryon number a place -> 3b quarks over 36 states, k_F l = (6 pi^2 b/12)^(1/3), energy a place = 3b (3/4) k_F = 3.83 b^(4/3) hbar c/l
b=(0.66/(2.25*(6*np.pi**2/12)**(1/3)))**0.75
print(f"crowding energy reaches eps_max = 0.66 hbar c/l at b = {b:.2f} of baryon number a place, at r = {(12/b)**(1/3):.2f} r_N (g = 12); a full place (b = 12): {2.25*12*(6*np.pi**2)**(1/3):.0f} hbar c/l by the same estimate")
print(f"mass at which the horizon has shrunk to r_N (Sun's count, l = 5.73e-35 to 2.4e-31 m): {7.2e-17*c*c/(2*G):.0e} to {6.9e-13*c*c/(2*G):.0e} kg")
# added: the energy. In the static field's falling description one particle keeps H = c sqrt(p_r^2 + L^2/r^2 + m^2 c^2) - v(r) p_r,
# v = c sqrt(r_s/r), p_r relative to the river (outward positive), and its angular momentum L. From rest far away H = m c^2. Deep inside (v >> c): p_r = (L/r)(c/v), local energy = c L/r = v p_r.
# Matter that starts at exclusion holds L up to hbar (9 pi N/(2 g))^(1/3); kept, the sideways momenta L/r reach the shortest wave pi hbar/l at
print(f"\nsideways waves reach the shortest wave at r = {(9*np.pi/2)**(1/3)/np.pi/(3/(4*np.pi))**(1/3):.2f} r_N; Fermi wavenumber at r_N: {(6*np.pi**2)**(1/3):.2f}/l")
for l in (5.73e-35,1.0e-32,2.4e-31):
    rs=2*G*Msun/c**2; rN=(3*1.2e57/(4*np.pi*12))**(1/3)*l; v=np.sqrt(rs/rN)
    print(f"  l = {l:.2e} m, Sun's mass: river at r_N = {v:.1e} c; lag behind the river p_r/p_side = c/v = {1/v:.1e}; local energy a particle at r_N of order hbar c/l = {hbar*c/l/1.602e-10:.1e} GeV, H unchanged")
# added: what is left when a hole radiates down. With H kept near zero a particle has p_side = p_r sqrt(v^2/c^2 - 1), p_r no shorter than the
# shortest wave (pi hbar/l); a count N within R needs p_side up to hbar (9 pi N/(2g))^(1/3)/R, so sqrt(R (r_s - R)) >= 1.24 r_N, greatest at R = r_s/2:
# r_s >= 2.48 r_N. Below that the kept energy cannot stay at M c^2 with the count crowded inside.
k=2*(9*np.pi/2)**(1/3)/np.pi/(3/(4*np.pi))**(1/3)
print(f"\nleast horizon holding a crowded count with the energy kept: r_s = {k:.2f} r_N (the ball at R = r_s/2)")
for l in (5.73e-35, lP*np.sqrt(4*np.pi/0.3), 1.0e-32, 2.4e-31):
    for N,g in ((2e56,24),(1.2e57,12)):
        rN=(3*N/(4*np.pi*g))**(1/3)*l; M=k*rN*c*c/(2*G); kT=hbar*c/(4*np.pi*k*rN)/(hbar*c/l)
        print(f"  l = {l:.2e} m, N = {N:.1e}, g = {g}: M_min = {M:.1e} kg = {M/2.176e-8:.1e} M_P, r_s = {k*rN:.1e} m, kT = {kT:.1e} hbar c/l, standard time left {8.41e-17*M**3/3.156e7:.1e} yr")
print(f"  in Planck units: M_min = {k/2*(3/(4*np.pi*12))**(1/3):.3f} N^(1/3) (l/l_P) M_P at g = 12")
