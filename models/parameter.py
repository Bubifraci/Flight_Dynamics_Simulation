from enum import Enum

class Unit(Enum):
    FT = 'FT'       #FT
    C = '°C'        #°C
    K = 'K'         #Kelvin
    F = 'F'         #Fahrenheit
    M = 'M'         #Meters
    M2 = 'M2'       #Meters^2
    KTS = 'KTS'     #Knots
    MS = 'M/S'      #Meters/Second
    KG = 'KG'       #Kilograms
    LBS = 'LBS'     #Pounds
    PA = 'PA'       #Pascal
    KG_M3 = 'KG_M3' #KG/M^3
    NONE = 'NONE'   #Dimensionless
    KG_M2 = 'KG_M2' #KG/M^2
    N = 'N'         #Newton
    N_MS1 = 'N_MS1' #N/ms^-1
    RAD = 'RAD'     #rad
    RAD_1 = 'RAD_1' #rad^-1
    MISC = 'MISC'   #Miscellaneous

class Parameter:
    def __init__(self, tag, val, unit):
        self.tag = tag
        self.value = val
        self.unit = unit

    def toSI(self):
        v = self.value
        match self.unit:
            case Unit.FT:
                return v * 0.3048
            case Unit.C:
                return v + 273.15
            case Unit.K:
                return v
            case Unit.F:
                return (v - 32) * 5/9 + 273.15
            case Unit.M:
                return v
            case Unit.KTS:
                return v * (1852 / 3600)
            case Unit.MS:
                return v
            case Unit.KG:
                return v
            case Unit.LBS:
                return v * 0.453592
            case Unit.PA:
                return v
            case Unit.KG_M3:
                return v
            case Unit.NONE:
                return v
            case Unit.M2:
                return v
            case Unit.KG_M2:
                return v
            case Unit.N:
                return v
            case Unit.N_MS1:
                return v
            case Unit.RAD:
                return v
            case Unit.RAD_1:
                return v
            case Unit.MISC:
                return v

    def getUnitTagSI(self):
        match self.unit:
            case Unit.FT:
                return Unit.M
            case Unit.C:
                return Unit.K
            case Unit.K:
                return Unit.K
            case Unit.F:
                return Unit.K
            case Unit.M:
                return Unit.M
            case Unit.KTS:
                return Unit.MS
            case Unit.MS:
                return Unit.MS
            case Unit.KG:
                return Unit.KG
            case Unit.LBS:
                return Unit.KG
            case Unit.PA:
                return Unit.PA
            case Unit.KG_M3:
                return Unit.KG_M3
            case Unit.NONE:
                return Unit.NONE
            case Unit.M2:
                return Unit.M2
            case Unit.KG_M2:
                return Unit.KG_M2
            case Unit.N:
                return Unit.N
            case Unit.N_MS1:
                return Unit.N_MS1
            case Unit.RAD:
                return Unit.RAD
            case Unit.RAD_1:
                return Unit.RAD_1
            case Unit.MISC:
                return Unit.MISC
            
    def getCopySI(self):
        v = self.toSI()
        unitTag = self.getUnitTagSI()
        return Parameter(self.tag, v, unitTag)