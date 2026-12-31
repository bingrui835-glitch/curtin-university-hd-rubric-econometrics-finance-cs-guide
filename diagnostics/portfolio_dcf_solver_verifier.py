import numpy as np
from scipy.optimize import minimize

def verify_max_sharpe_weights(mean_daily_returns: np.ndarray, cov_daily: np.ndarray, rf_annual: float = 0.04):
    mu_ann = mean_daily_returns * 252.0
    cov_ann = cov_daily * 252.0
    n = len(mu_ann)
    def neg_sharpe(w):
        ret = float(np.dot(w, mu_ann))
        vol = float(np.sqrt(np.dot(w.T, np.dot(cov_ann, w))))
        return -(ret - rf_annual) / max(vol, 1e-12)
    cons = ({"type": "eq", "fun": lambda w: np.sum(w) - 1.0},)
    bounds = tuple((0.0, 1.0) for _ in range(n))
    res = minimize(neg_sharpe, np.full(n, 1.0 / n), method="SLSQP", bounds=bounds, constraints=cons)
    return res.x, -res.fun
