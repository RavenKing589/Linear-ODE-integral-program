import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint


def SDOF(state, t):
    M = 500
    K = 100
    C = 100

    F0 = 100
    W = 30
    ti = 0
    tf = 60
    x, xd = state

    xdd = F0 * np.sin(W * t) / M - (C / M) * xd - (K / M) * x

    return [xd, xdd]


initial_condition = [1, 1]
ti = 0
tf = 60
time_step = 0.01

time = np.arange(ti, tf, time_step)

state1 = odeint(SDOF, initial_condition, time)

disp = state1[:, 0]
vel = state1[:, 1]


plt.figure(figsize=(10, 7.5))
plt.subplot(2, 1, 1)
plt.plot(
    time,
    disp,
)
plt.tight_layout(pad=3)

plt.subplot(2, 1, 2)
plt.plot(time, vel)

plt.show()

A = np.array([[1, 3], [4, 5], [6, 7]])

A[0, 0]

Z = np.array([[1, 3], [4, 5], [6, 7]])

Z[:, 1]
