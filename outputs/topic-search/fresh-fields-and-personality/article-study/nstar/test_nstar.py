import numpy as np
from nstar import cohort_curve, exchange_rate, bootstrap_exchange_rate

def test_recovers_known_rate():
    rng = np.random.default_rng(1); n, p = 3000, 5; X = rng.normal(size=(n, p)); beta = rng.normal(size=p); Y = X @ beta + rng.normal(size=n)
    Xt, Yt = X[2000:], Y[2000:]; X, Y = X[:2000], Y[:2000]
    def fit(Xs, Ys, Xq):
        A = np.c_[np.ones(len(Xs)), Xs]; w = np.linalg.solve(A.T @ A + 1e-3 * np.eye(p + 1), A.T @ Ys); return np.c_[np.ones(len(Xq)), Xq] @ w
    sq = lambda F, Yv: (F - Yv) ** 2
    curve = cohort_curve(fit, X, Y, Xt, Yt, sq, sizes=(10, 20, 50, 100, 200), reps=30)
    ref = sq(fit(X[:50], Y[:50], Xt), Yt)          # a 'model' as good as a regression on 50 people
    nstar, flag = exchange_rate(ref, curve); assert flag == "" and 20 <= nstar <= 120, nstar
    lo, hi = bootstrap_exchange_rate(ref, curve, reps=200); assert lo <= nstar <= hi
    assert exchange_rate(curve[10] + 1, curve)[1] == "<=" and exchange_rate(np.zeros(len(Yt)), curve)[1] == ">="

if __name__ == "__main__":
    test_recovers_known_rate(); print("ok")
