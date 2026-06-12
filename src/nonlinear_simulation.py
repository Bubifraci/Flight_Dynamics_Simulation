from utils import runge_kutta
from src import system_response
import numpy as np
import matplotlib.pyplot as plt
from models import parameter
from models import aircraft_model

def n_simulate(f, x: np.array, u: np.array, aircraft: aircraft_model.AircraftModel):
    runtime = 100
    dt = 0.01

    N = int(runtime/dt)
    k = 0
    time = 0

    timevector = np.array([0] * int(N))
    y = np.array([[0, 0] for _ in range(int(N))])

    xd = f(time, x, u, aircraft)

    for i in range(N):
        time = i * dt
        y[k][0] = x[0]
        y[k][1] = x[1]
        y[k][2] = x[2]
        y[k][3] = x[3]
        y[k][4] = x[4]
        y[k][5] = x[5]
        timevector[k] = time
        x = runge_kutta.runge_kutta(f, time, dt, x, u)
        k += 1
    
    fig, ax = plt.subplots(2, 1, figsize=(8, 6), sharex=True)
    ax[0].plot(timevector, y[:, 0], label='x1 (Position)', color='blue')
    ax[0].set(ylabel='Position')
    ax[0].grid(True)
    ax[0].legend()
    
    ax[1].plot(timevector, y[:, 1], label='x2 (Velocity)', color='orange')
    ax[1].set(xlabel='Time (s)', ylabel='Velocity', title='')
    ax[1].grid(True)
    ax[1].legend()
    
    fig.suptitle('Van der Pol Oscillator Simulation')
    plt.tight_layout()
    plt.show()

n_simulate(system_response.SystemResponse.calculateSystemResponse, np.array([
    parameter.Parameter('TAS', 150, parameter.Unit.MS),
    parameter.Parameter('AOA', 0.04, parameter.Unit.RAD),
    parameter.Parameter('Pitch angle', 0.5, parameter.Unit.RAD),
    parameter.Parameter('Pitch rate', 0, parameter.Unit.RAD_1),
    parameter.Parameter('Height', 14000, parameter.Unit.M),
]), np.array([
    0.8,
    0.02,
    0.25,
    0
]), aircraft_model.AircraftModel.getTwinAirplane())