"""Direct checks against the prior implementation for unchanged settings."""
from pathlib import Path
import sys
s=Path('../local_timing/route.hpp').read_text().replace('Path','OriginalPath').replace('Trip','OriginalTrip')
Path(sys.argv[1],'original.hpp').write_text(s)
