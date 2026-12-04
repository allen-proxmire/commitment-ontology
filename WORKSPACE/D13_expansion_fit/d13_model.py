"""D13: the expansion history against DESI DR2 distances, a compressed CMB prior and Pantheon+ supernovae.

Background only, flat.  In births per place per tick, b = 3 H tau:
  M0  b^2 = b_m^2 + lambda_b^2             a constant birth chance (CO as it stands; the background of flat LambdaCDM)
  M1  b^2 = b_m^2 + lambdabar b            the chance follows the birth rate at all times (rho_DE proportional to H, no switch)
  M2  b^2 = b_m^2 + lambdabar beta(z) b    the same with the switch of arXiv:2606.20036, beta = A/(1 + exp((z - zq)/dzq)), beta(-1) = 1
  M3  w0 wa (CPL), the usual two-parameter reference
Parameters: h, omega_bc, omega_b, then the model's own.  One massive neutrino of 0.06 eV, N_eff = 3.044.
"""
import numpy as np
C = 299792.458; OG = 2.4729e-5; NEFF = 3.044; NUF = 0.22711
LNA = np.concatenate([np.linspace(np.log(1e-9), np.log(1/4.0), 3000)[:-1], np.linspace(np.log(1/4.0), 0.0, 3001)])   # ln a grid, a = 1e-9 .. 1
A = np.exp(LNA)

def nu_massive(a, m=0.06):
    y = 357.9*(m/0.06)*a
    return OG*NUF*(NEFF/3)*(1 + (0.3173*y)**1.83)**(1/1.83)/a**4          # omega of the massive neutrino at a
def dens(a, obc):
    """omega_bc a^-3 + photons + massless and massive neutrinos (everything but dark energy), in units of (100 km/s/Mpc)^2"""
    return obc/a**3 + OG*(1 + NUF*NEFF*2/3)/a**4 + nu_massive(a)

def E2h2(a, p, model):
    """H(a)^2 in units of (100 km/s/Mpc)^2.  p = (h, obc, ob, extras...)"""
    h, obc = p[0], p[1]; F = dens(a, obc); F0 = dens(1.0, obc); ox = h*h - F0
    if model == 'M0': return F + ox
    if model == 'M1':
        k = ox/h                                   # H^2 = F + k H, k fixed by flatness today
        Hh = 0.5*(k + np.sqrt(k*k + 4*F)); return Hh*Hh
    if model == 'M2':
        zq, dzq = p[3], p[4]; z = 1/a - 1
        Aq = 1 + np.exp((-1 - zq)/dzq); beta = Aq/(1 + np.exp(np.clip((z - zq)/dzq, -700, 700))); b0 = Aq/(1 + np.exp(-zq/dzq))
        k = ox/(h*b0); kb = k*beta
        Hh = 0.5*(kb + np.sqrt(kb*kb + 4*F)); return Hh*Hh
    if model == 'M3':
        w0, wa = p[3], p[4]
        return F + ox*a**(-3*(1 + w0 + wa))*np.exp(-3*wa*(1 - a))
    raise ValueError(model)

def zstar(ob, om):
    g1 = 0.0783*ob**-0.238/(1 + 39.5*ob**0.763); g2 = 0.560/(1 + 21.1*ob**1.81)
    return 1048*(1 + 0.00124*ob**-0.738)*(1 + g1*om**g2)
def zdrag(ob, om):
    b1 = 0.313*om**-0.419*(1 + 0.607*om**0.674); b2 = 0.238*om**0.223
    return 1291*om**0.251/(1 + 0.659*om**0.828)*(1 + b1*ob**b2)

def background(p, model):
    """cumulative comoving distance D_M(a) [Mpc] and sound horizon r_s(a) [Mpc] on the grid"""
    H = 100*np.sqrt(E2h2(A, p, model))                                    # km/s/Mpc
    f = C/(A*H)                                                           # dD_M / d ln a  (D_M = int c da /(a^2 H))
    dm = np.concatenate([[0], np.cumsum(0.5*(f[1:] + f[:-1])*np.diff(LNA))]); DM = dm[-1] - dm     # from a to 1
    R = 0.75*p[2]/OG*A; g = f/np.sqrt(3*(1 + R))
    rs = np.concatenate([[0], np.cumsum(0.5*(g[1:] + g[:-1])*np.diff(LNA))]) + g[0]                # from 0 to a (first cell: radiation era, r_s ~ g)
    return H, DM, rs

KSTAR = KDRAG = 1.0
def observables(p, model):
    H, DM, rs = background(p, model); om = p[1] + nu_massive(1.0)
    zs, zd = zstar(p[2], om), zdrag(p[2], om)
    it = lambda arr, z: np.interp(-np.log(1 + z), LNA, arr)
    theta = KSTAR*it(rs, zs)/it(DM, zs); rd = KDRAG*it(rs, zd)
    return dict(H=H, DM=DM, theta=theta, rd=rd, it=it)

def _calibrate():
    """one factor each for r_s(z*) and r_d, fixed at the Planck 2018 LambdaCDM best fit (100 theta* = 1.04110, r_d = 147.09 Mpc)"""
    global KSTAR, KDRAG
    o = observables((0.6736, 0.02237 + 0.1200, 0.02237), 'M0'); KSTAR = 0.0104110/o['theta']; KDRAG = 147.09/o['rd']
_calibrate()

# ---------- data ----------
import os
HERE = os.path.dirname(os.path.abspath(__file__))
_bz, _bv, _bt = [], [], []
for line in open(os.path.join(HERE, 'data/desi_gaussian_bao_ALL_GCcomb_mean.txt')):
    if line.startswith('#'): continue
    z, v, t = line.split(); _bz.append(float(z)); _bv.append(float(v)); _bt.append(t)
BZ, BV = np.array(_bz), np.array(_bv); BINV = np.linalg.inv(np.loadtxt(os.path.join(HERE, 'data/desi_gaussian_bao_ALL_GCcomb_cov.txt')))
CMB_MU = np.array([0.01041, 0.02223, 0.14208])
CMB_INV = np.linalg.inv(1e-9*np.array([[0.006621, 0.12444, -1.1929], [0.12444, 21.344, -94.001], [-1.1929, -94.001, 1488.4]]))
SN = None
def load_sn(path):
    """Pantheon+ at z_HD > 0.01 (the standard cut, 1590 light curves), the absolute magnitude marginalised analytically"""
    global SN
    names = open(os.path.join(path, 'Pantheon+SH0ES.dat')).readline().split()
    d = np.genfromtxt(os.path.join(path, 'Pantheon+SH0ES.dat'), skip_header=1, dtype=None, encoding=None, names=names)
    cov = np.loadtxt(os.path.join(path, 'Pantheon+SH0ES_STAT+SYS.cov'), skiprows=1).reshape(len(d), len(d))
    keep = d['zHD'] > 0.01
    ci = np.linalg.inv(cov[np.ix_(keep, keep)]); one = np.ones(keep.sum())
    SN = dict(zhd=d['zHD'][keep], zhel=d['zHEL'][keep], m=d['m_b_corr'][keep], ci=ci, c1=ci @ one, s=one @ ci @ one, n=int(keep.sum()))

def chi2_parts(p, model, use=('bao', 'cmb')):
    h, obc, ob = p[0], p[1], p[2]
    if not (0.4 < h < 1.0 and 0.05 < obc < 0.3 and 0.01 < ob < 0.04 and h*h > dens(1.0, obc)): return None
    o = observables(p, model); it = o['it']; out = {}
    if 'bao' in use:
        DM = it(o['DM'], BZ); DH = C/it(o['H'], BZ); DV = (BZ*DM*DM*DH)**(1/3)
        th = np.array([{'DM_over_rs': DM[i], 'DH_over_rs': DH[i], 'DV_over_rs': DV[i]}[t] for i, t in enumerate(_bt)])/o['rd']
        r = th - BV; out['bao'] = float(r @ BINV @ r)
    if 'cmb' in use:
        r = np.array([o['theta'], ob, obc]) - CMB_MU; out['cmb'] = float(r @ CMB_INV @ r)
    if 'sn' in use:
        mu = 5*np.log10((1 + SN['zhel'])*it(o['DM'], SN['zhd'])) + 25; r = SN['m'] - mu
        out['sn'] = float(r @ SN['ci'] @ r - (SN['c1'] @ r)**2/SN['s'])
    out['rd'] = float(o['rd']); out['theta'] = float(o['theta'])
    return out

BOUNDS = {'M2': ((0.0, 3.0), (0.05, 3.0)), 'M3': ((-3.0, 1.0), (-3.0, 2.0))}
def chi2(p, model, use=('bao', 'cmb')):
    if model in BOUNDS:
        for v, (lo, hi) in zip(p[3:], BOUNDS[model]):
            if not lo <= v <= hi: return 1e30
        if model == 'M3' and p[3] + p[4] >= 0: return 1e30
    c = chi2_parts(p, model, use)
    return 1e30 if c is None else sum(c[k] for k in use)
