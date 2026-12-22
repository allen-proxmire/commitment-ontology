"""Larger direct checks with the unchanged four-component cubic solver."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'shared_grid'))
from static import pair
if __name__=='__main__':
    for R in (48,56,64):
        pair(R,.28,0.)
