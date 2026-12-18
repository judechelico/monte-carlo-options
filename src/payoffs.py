import numpy as np

def call_payoff(S_term: np.array, strike: float):
    return np.mean(np.maximum(S_term - strike, 0))

def put_payoff(S_term: np.array, strike: float):
    return np.mean(np.maximum(strike - S_term, 0))