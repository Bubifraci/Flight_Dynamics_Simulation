from models import parameter
from enum import Enum
import constants
import math

class AtmosphereLayer(Enum):
    TROPOSPHERE = {'temperature': 288.15, 'air_density': 1.225, 'static_pressure': 101325, 'altitude': 0, 'lapse_rate': -0.0065}
    LOWER_STRATOSPHERE = {'temperature': 216.65, 'air_density': 0.364, 'static_pressure': 22632, 'altitude': 11000, 'lapse_rate': 0}
    UPPER_STRATOSPHERE = {'temperature': 216.65, 'air_density': 0.088, 'static_pressure': 5474.88, 'altitude': 20000, 'lapse_rate': 0.001}

    def __init__(self, details):
        self.temperature = details['temperature']
        self.air_density = details['air_density']
        self.static_pressure = details['static_pressure']
        self.altitude = details['altitude']
        self.lapse_rate = details['lapse_rate']


class AirDataComputer:
    #Velocity passed must be true airspeed (TAS)!
    def __init__(self, altitude: parameter.Parameter, velocity: parameter.Parameter):
        self.altitude = altitude.getCopySI()
        self.velocity = velocity.getCopySI()

    @property
    def altitude_geopotential(self) -> parameter.Parameter:
        return parameter.Parameter('Altitude Geopotential', constants.R_E*self.altitude.value/(self.altitude.value+constants.R_E), parameter.Unit.M)

    @property
    def atmosphere_layer(self) -> AtmosphereLayer:
        H = self.altitude_geopotential.value
        if(-2000.0 <= H and H < 11000.0):
            return AtmosphereLayer.TROPOSPHERE
        elif(11000.0 <= H and H < 20000.0):
            return AtmosphereLayer.LOWER_STRATOSPHERE
        else:
            return AtmosphereLayer.UPPER_STRATOSPHERE
        
    @property
    def temperature(self) -> parameter.Parameter:
        T_R = self.atmosphere_layer.temperature
        H_R = self.atmosphere_layer.altitude
        lapse_rate = self.atmosphere_layer.lapse_rate
        H = self.altitude_geopotential.value

        return parameter.Parameter('Temperature', T_R + lapse_rate*(H-H_R), parameter.Unit.K)

    @property
    def static_pressure(self) -> parameter.Parameter:
        T_R = self.atmosphere_layer.temperature
        H_R = self.atmosphere_layer.altitude
        lapse_rate = self.atmosphere_layer.lapse_rate
        H = self.altitude_geopotential.value
        P_R = self.atmosphere_layer.static_pressure
        g_0 = constants.g_0
        R = constants.R

        if(lapse_rate != 0):
            #Polytropic layer
            value = P_R*math.pow((1+(lapse_rate/T_R)*(H-H_R)), -g_0/(R*lapse_rate))
        else:
            #Isothermal layer
            value = P_R*math.exp((-g_0*(H-H_R))/(R*T_R))
        return parameter.Parameter('Static pressure', value, parameter.Unit.PA)

    @property
    def air_density(self) -> parameter.Parameter:
        return parameter.Parameter('Air density', self.static_pressure.value/(constants.R*self.temperature.value), parameter.Unit.KG_M3)
    
    @property
    def speed_of_sound(self) -> parameter.Parameter:
        return parameter.Parameter('Speed of Sound', math.sqrt(constants.gamma_a*constants.R*self.temperature.value), parameter.Unit.MS)
    
    @property
    def mach_number(self) -> parameter.Parameter:
        return parameter.Parameter('Mach number', self.velocity.value/self.speed_of_sound.value, parameter.Unit.NONE)
    
    @property
    def impact_pressure(self) -> parameter.Parameter:
        gamma = constants.gamma_a
        value = self.static_pressure.value*(math.pow(1+self.mach_number.value**2*(gamma-1)/2, gamma/(gamma-1))-1)
        return parameter.Parameter('Impact pressure', value, parameter.Unit.PA)