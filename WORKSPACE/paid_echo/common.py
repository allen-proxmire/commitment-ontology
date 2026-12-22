"""Reuse the two-place wave and supply solver at the previous revision."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "phase_memory"))
from echo import replay, evolve, TA, base, times
from dataclasses import replace
from math import pi, sin, cos
import numpy as np


def summary(p, setup=base):
    y = replay(p, setup)
    return tuple(round(t/TA) for t in times(y)), y


def trace(theta, start, n, visibility, size=11):
    # State prepared just before time zero. Pulse after free step, before sample.
    return [.5*(1 + (visibility*cos(2*theta-t*TA) if start <= t < start+n
                     else cos(2*theta+t*TA))) for t in range(1, size+1)]
