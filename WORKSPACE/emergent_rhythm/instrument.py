"""Generate a temporary, read-only departure hook against the shared pair engine."""
from pathlib import Path
import sys
source = Path('../equal_feeds/units.hpp').read_text()
line = 'p[from].last=now;air[m++]={eta,1-from};'
assert source.count(line)==1
Path(sys.argv[1], 'tapped.hpp').write_text(source.replace(line, line+' on_launch(from,now,eta);'))
# Remove the acceleration during a visit, keeping arrival and payment logic.
rate = 'return (7./3)*s*f/(U+f);'
assert source.count(rate)==1
Path(sys.argv[1], 'control.hpp').write_text(source.replace(rate,
    'int stock=f%U;return (7./3)*s*stock/(U+stock);'))
# Approximate the cycle rate with half a visiting unit always in the speed calculation.
# This affects speed only. All incoming and outgoing stock stays whole.
Path(sys.argv[1], 'average.hpp').write_text(source.replace(rate,
    'int stock=f%U+U/2;return (7./3)*s*stock/(U+stock);'))
