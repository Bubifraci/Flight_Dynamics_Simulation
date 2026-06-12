import numpy

def runge_kutta(f, time: float, dt: float, xx: numpy.array, u: numpy.array):
    t = time + 0.5 * dt
    xd = f(time, xx, u)
    k1 = xd * dt

    x = xx + 0.5 * k1
    xd = f(t, x, u)
    k2 = xd * dt

    x = xx + 0.5 * k2
    xd = f(t, x, u)
    k3 = xd * dt

    x = xx + k3
    xd = f(time + dt, x, u)
    k4 = xd * dt
    
    xnew = xx + (k1 + k4) / 6.0 + (k2 + k3) / 3.0
    return xnew