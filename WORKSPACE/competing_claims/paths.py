"""Import the earlier equal-energy controller and the whole-claim walk unchanged."""
import sys
from pathlib import Path
for name in ('shared_returns','anonymous_returns','before_engagement'):
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/name))
from setup_pair import run,feed,rho,np,TA,to_site
from carry import walk
