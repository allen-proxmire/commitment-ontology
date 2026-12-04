# Desk check: the race read in ticks.
# Two neighbouring places in a field g differ in rate by g l/c^2; at one tick per l/c their counts slip by one tick every t_g = c/g, regularly.
# A relation carries the field while it holds a whole tick of difference (n >= 1). Resets come at random at rate r and set n = 0.
# (a) the slip runs on through a reset (only the registered count is reset): share carrying = (1 - exp(-r t_g))/(r t_g)
# (b) the slip itself is reset too: share carrying = exp(-r t_g)
# (c) the ticks of slip come at random at rate 1/t_g, the slip running on: share carrying = 1/(1 + r t_g), the simple law
import numpy as np
rng=np.random.default_rng(1)
def share(rtg, slip_reset, T=2.0e5):
    tg=1.0; r=rtg/tg; resets=np.cumsum(rng.exponential(1/r,int(T*r*1.2)+10)); resets=resets[resets<T]
    if slip_reset:                                  # carrying from (reset + tg) to the next reset
        gaps=np.diff(np.concatenate([[0.0],resets])); return np.clip(gaps-tg,0,None).sum()/resets[-1]
    nxt=np.ceil(resets/tg)*tg                       # first regular tick after each reset
    nxt_reset=np.concatenate([resets[1:],[T]])
    return np.clip(nxt_reset-nxt,0,None).sum()/T    # carrying from that tick to the next reset (a reset of n = 0 does nothing)
def share_random(rtg, T=2.0e5):
    tg=1.0; r=rtg/tg; state=0; t=0.0; carry=0.0
    while t<T:
        if state==0: t+=rng.exponential(tg); state=1          # wait for a tick of slip
        else: d=rng.exponential(1/r); carry+=d; t+=d; state=0  # carry until the next reset
    return carry/t
print(f"{'r t_g':>7} {'(a) run':>9} {'(1-e^-y)/y':>14} {'(b) run':>9} {'exp(-r t_g)':>12} {'(c) run':>9} {'1/(1+y)':>9}")
for rtg in (0.05,0.2,1.0,2.0,5.0,20.0):
    print(f"{rtg:7.2f} {share(rtg,False):9.4f} {(1-np.exp(-rtg))/rtg:14.4f} {share(rtg,True):9.4f} {np.exp(-rtg):12.4f} {share_random(rtg):9.4f} {1/(1+rtg):9.4f}")
c=2.998e8; H0=68.25*1e3/3.0857e22
print(f"\ndeep field: share -> g/(r c), so a0 = r c. H0 = 68.25: r = H: {H0*c:.3e}; r = 2kT/hbar = H/pi: {H0*c/np.pi:.3e}; r = kT/hbar = H/2pi: {H0*c/(2*np.pi):.3e} m/s^2")
print("strong field: share -> 1 - a0/(2g), so g -> g_N + a0/2 (the simple form gives g_N + a0)")
