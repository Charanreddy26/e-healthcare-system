"""Educational ML pipeline. No patient/clinical data is involved."""
from functools import lru_cache
import math
import numpy as np
from sklearn.linear_model import LogisticRegression

@lru_cache(maxsize=1)
def model():
    rng = np.random.default_rng(42)
    x = rng.uniform(0, 1, (600, 3))
    # Arbitrary artificial decision boundary, not medical knowledge.
    y = (x[:, 0] + x[:, 1] - x[:, 2] > .55).astype(int)
    return LogisticRegression(random_state=42).fit(x, y)

def classify(signals):
    values = [float(s) for s in signals]
    if len(values) != 3 or any(not math.isfinite(s) or not 0 <= s <= 1 for s in values):
        raise ValueError('Provide three finite synthetic signals between 0 and 1.')
    score = float(model().predict_proba([values])[0, 1])
    return score, 'Pattern B' if score >= .5 else 'Pattern A'
