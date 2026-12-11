# nstar — how many surveyed people is a synthetic respondent worth?

`nstar.py` (numpy only) computes the **exchange rate N\***: the number of real respondents that a regression on the
same inputs needs to match a language model's (or any predictor's) accuracy on held-out people.

1. `cohort_curve(...)` fits the rival on random subsamples of size N of a training cohort and scores it on test people.
2. `exchange_rate(model_loss, curve)` interpolates on log N and flags censoring (`<=` smallest N, `>=` better than the full cohort).
3. `bootstrap_exchange_rate(...)` gives a person-bootstrap interval.

Report N\* next to any claim that a language model can stand in for survey respondents. In the accompanying paper
("Beat the Regression First"), prompted open-weight models were worth 10–20 people on personality items, about 20 on
GSS opinions and up to 143 on ANES 2024 vote and opinions; GPT-6.2 exceeded the full 969-person ANES cohort.

Run the self-test: `python test_nstar.py`.
