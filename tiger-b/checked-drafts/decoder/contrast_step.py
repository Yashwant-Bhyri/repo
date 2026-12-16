"""Pure contrastive next-token choice. No runner, weights, I/O, or inference."""
from dataclasses import dataclass
import math
import numpy as np


@dataclass(frozen=True)
class Choice:
    token: int
    eligible_count: int
    plus_argmax: int


def choose(plus, foil, *, alpha=0.25, plausibility=0.05):
    """Use aligned raw full-logit vectors; stay within positive-view support."""
    if not (math.isfinite(alpha) and alpha >= 0):
        raise ValueError("alpha must be finite and nonnegative")
    if not (math.isfinite(plausibility) and 0 < plausibility <= 1):
        raise ValueError("plausibility must be in (0,1]")
    p, f = np.asarray(plus, dtype=np.float64), np.asarray(foil, dtype=np.float64)
    if p.ndim != 1 or p.shape != f.shape or p.size < 2:
        raise ValueError("unaligned or incomplete logit vectors")
    if not (np.isfinite(p).all() and np.isfinite(f).all()):
        raise ValueError("nonfinite logit vectors")
    best_plus = int(np.argmax(p))
    eligible = np.flatnonzero(p >= p[best_plus]+math.log(plausibility))
    # Centering subtracts constants from the score independent of token ID.
    pc, fc = p[eligible]-p[best_plus], f[eligible]-np.max(f)
    score = pc+alpha*(pc-fc)
    if not np.isfinite(score).all():
        raise ValueError("nonfinite contrast score")
    idx = int(eligible[np.argmax(score)])
    return Choice(idx, int(eligible.size), best_plus)
