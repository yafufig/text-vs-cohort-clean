"""nstar: the exchange rate between a synthetic respondent and real survey respondents.

N* is the number of surveyed people that a regression on the same inputs needs to reach the accuracy
of a language model (or any other predictor). Fit the rival on random subsamples of size N of a training
cohort, score every rival and the model on the same held-out people, and interpolate on log N.

    from nstar import cohort_curve, exchange_rate
    curve = cohort_curve(fit_predict, X_train, Y_train, X_test, Y_test, score, sizes=(20, 50, 100, 200, 400))
    exchange_rate(score(model_forecasts, Y_test), curve)   # -> (N*, censoring flag)

`fit_predict(X_sub, Y_sub, X_test)` returns forecasts for the test people; `score(F, Y)` returns per-person
losses (lower is better, e.g. Brier or squared error). No dependency beyond numpy.
"""
import numpy as np

__all__ = ["cohort_curve", "exchange_rate", "bootstrap_exchange_rate"]


def cohort_curve(fit_predict, X, Y, X_test, Y_test, score, sizes=(20, 50, 100, 200, 400, 800), reps=50, seed=0, full=True):
    """Mean per-person loss of the rival fitted on N cohort people, averaged over `reps` subsamples of each size.
    Returns {N: per-person loss vector averaged over subsamples}. If `full`, adds the whole cohort."""
    rng = np.random.default_rng(seed); n = len(X); out = {}
    for N in sizes:
        if N >= n: continue
        losses = [score(fit_predict(X[ix], Y[ix], X_test), Y_test) for ix in (rng.choice(n, N, replace=False) for _ in range(reps))]
        out[int(N)] = np.mean(losses, 0)
    if full: out[int(n)] = score(fit_predict(X, Y, X_test), Y_test)
    return out


def exchange_rate(model_loss, curve):
    """N* for a model with mean loss `model_loss` (scalar or per-person vector) against a cohort curve.
    Returns (N*, flag) with flag '' (interpolated), '<=' (model no better than the smallest N) or '>=' (better than every N)."""
    b = float(np.mean(model_loss)); Ns = sorted(curve); B = [float(np.mean(curve[k])) for k in Ns]
    if b >= B[0]: return float(Ns[0]), "<="
    if b <= min(B): return float(Ns[-1]), ">="
    for (n0, b0), (n1, b1) in zip(zip(Ns, B), zip(Ns[1:], B[1:])):
        if b1 <= b <= b0 and b0 > b1:
            return float(np.exp(np.log(n0) + (np.log(n1) - np.log(n0)) * (b0 - b) / (b0 - b1))), ""
    return float(Ns[-1]), ">="


def bootstrap_exchange_rate(model_loss, curve, reps=2000, seed=42):
    """Person-bootstrap 95 % interval of N* (model and curve resampled jointly over the same people)."""
    model_loss = np.asarray(model_loss); n = len(model_loss); rng = np.random.default_rng(seed); est = []
    for _ in range(reps):
        ix = rng.integers(n, size=n); est.append(exchange_rate(model_loss[ix], {k: np.asarray(v)[ix] for k, v in curve.items()})[0])
    return tuple(np.quantile(est, [.025, .975]))
