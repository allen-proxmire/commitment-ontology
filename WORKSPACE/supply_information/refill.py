"""Use the first interval of the same trip instead of the second for policy selection."""
from pathlib import Path
import sys
p=Path(sys.argv[1])
s=(p/'path.hpp').read_text()
assert s.count('lag/2')==2
s=s.replace('lag/2','(lastRefill-sentTick)/2')
(p/'refill.hpp').write_text(s)
(p/'travelfirst.hpp').write_text(Path('travel.hpp').read_text().replace('"path.hpp"','"refill.hpp"'))
(p/'first.cpp').write_text(Path('gaps.cpp').read_text().replace('"travel.hpp"','"travelfirst.hpp"')
    .replace('50500000','64000000').replace('52331000','65000000').replace('54331000','66000000'))
