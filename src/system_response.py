from models import parameter
from models import aircraft_model
from air_data_computer import AirDataComputer
import constants
import math

class SystemResponse:
    def __init__(self):
        pass

    def calculateSystemResponse(time: float, x0: list[parameter.Parameter], u: list[parameter.Parameter], aircraft: aircraft_model.AircraftModel) -> list[parameter.Parameter]:
        ## Initial state variables
        v = x0[0].getCopySI()       #Velocity
        alpha = x0[1].getCopySI()   #Angle of attack
        theta = x0[2].getCopySI()   #Pitch angle
        q = x0[3].getCopySI()       #Pitch rate
        h = x0[4].getCopySI()       #Altitude
        x = x0[5].getCopySI()       #Distance x
        gamma = theta - alpha       #Flight path angle

        ## Inputs
        d_T = u[0]  #Throttle lever position
        d_e = u[1]  #Elevator deflection
        x_CG = u[2] #Longitudinal position of center of gravity
        land = u[3] #Landing gear position (0 - up | 1 - down)

        ## Initialize air data computer and fetch relevant information
        ADC = AirDataComputer(h, v)

        air_density = ADC.air_density
        dynamic_pressure = 0.5 * air_density * v**2

        ## Get configuration dependent values
        C_L0 = aircraft.C_L0[land].value
        C_D0 = aircraft.CD0[land].value
        C_m0 = aircraft.C_m0[land].value
        C_DG = aircraft.C_DG[land].value
        C_mG = aircraft.C_mG[land].value

        ## Calculate coefficients
        T = (aircraft.T_S.value + v * aircraft.dT_dV.value) * d_T                           #Thrust
        C_L = C_L0 + aircraft.C_La.value * alpha                             #Lift coefficient
        C_D = C_DG + C_D0 + aircraft.C_D_C2L.value * C_L**2   #Drag coefficient

        ## Calculate system response
        dV = (T * math.cos(alpha) - dynamic_pressure * aircraft.S.value * C_D)/aircraft.m.value - constants.g_0 * math.sin(gamma)
        dAlpha = (-T * math.sin(alpha) - dynamic_pressure * aircraft.S.value * C_L + aircraft.m.value * (v * q + constants.g_0 * math.cos(gamma)))/(aircraft.m.value * v)
        dTheta = q
        C_m = C_mG + C_m0 + aircraft.C_Ma.value * alpha + aircraft.C_Md.value * d_e + C_L * (0.25 - x_CG) + (aircraft.cc.value * (aircraft.C_Mq.value * q + aircraft.C_Maa.value * dAlpha)/(2 * v))
        dQ = (dynamic_pressure * aircraft.S * aircraft.cc * C_m + T * aircraft.z_E)/aircraft.I_yy
        dH = v * math.sin(gamma)
        dX = v * math.cos(gamma)

        return [
            parameter.Parameter('Change of velocity', dV, parameter.Unit.MISC),
            parameter.Parameter('Change of angle of attack', dAlpha, parameter.Unit.MISC),
            parameter.Parameter('Pitch rate', dTheta, parameter.Unit.MISC),
            parameter.Parameter('Change of pitch rate', dQ, parameter.Unit.MISC),
            parameter.Parameter('Change of altitude', dH, parameter.Unit.MISC),
            parameter.Parameter('Change of distance', dX, parameter.Unit.MISC)
        ]