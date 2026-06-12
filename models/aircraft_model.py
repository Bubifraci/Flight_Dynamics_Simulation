from parameter import Parameter
from parameter import Unit

class AircraftModel:
    def __init__(
            self,
            ##Aircraft Parameters
            S: Parameter,       #Wing area
            cc: Parameter,      #Mean aerodynamic chord
            m: Parameter,       #Aircraft mass
            I_yy: Parameter,    #Moment of inertia
            T_S: Parameter,     #Static thrust
            dT_dV: Parameter,   #Thrust due to airspeed
            z_E: Parameter,     #Vertical offset of thrust vector

            ##Aerodynamic Parameters
            C_D_C2L: Parameter, #Drag over lift squared
            C_La: Parameter,    #Lift curve slope
            C_Ma: Parameter,    #Pitch moment curve slope
            C_Md: Parameter,    #Pitch moment due elevator deflection
            C_Mq: Parameter,    #Pitch moment due pitch rate
            C_Maa: Parameter,   #Pitch moment due angle of attack

            ##Constants for configuration ([0] - clean | [1] - land)
            C_L0: list[Parameter],
            C_D0: list[Parameter],
            C_m0: list[Parameter],
            C_DG: list[Parameter],
            C_mG: list[Parameter]
    ):
        #Aircraft Parameters
        self.S = S
        self.cc = cc
        self.m = m
        self.I_yy = I_yy
        self.T_S = T_S
        self.dT_dV = dT_dV
        self.z_E = z_E

        #Aerodynamic Parameters
        self.C_D_C2L = C_D_C2L
        self.C_La = C_La
        self.C_Ma = C_Ma
        self.C_Md = C_Md
        self.C_Mq = C_Mq
        self.C_Maa = C_Maa

        #Configuration Lists
        self.C_L0 = C_L0
        self.C_D0 = C_D0
        self.C_m0 = C_m0
        self.C_DG = C_DG
        self.C_mG = C_mG

    @classmethod
    def from_dialogue(cls):
        print("\n" + "="*40)
        print("  AIRCRAFT CONFIGURATION INTERACTIVE DIALOGUE  ")
        print("="*40)
        print("Please enter the values for each parameter.\n")

        # Helper function to get a single Parameter
        def ask_param(prompt_text: str, unit: Unit, tag: str) -> 'Parameter':
            unit_display = f" [{unit.value}]" if unit != Unit.NONE else ""
            while True:
                user_input = input(f" -> {prompt_text}{unit_display}: ").strip()
                try:
                    val = float(user_input)
                    return Parameter(tag, val, unit)
                except ValueError:
                    print("    Invalid input. Please enter a valid numerical value.")

        # Helper function to get the [clean, land] configuration pairs
        def ask_config_pair(param_name: str, unit: Unit) -> list['Parameter']:
            print(f"\nConfiguration constants for {param_name}:")
            clean_val = ask_param(f"[{param_name}] Clean configuration [0]", unit, f"{param_name}_clean")
            land_val = ask_param(f"[{param_name}] Landing configuration [1]", unit, f"{param_name}_land")
            return [clean_val, land_val]

        # 1. Gather Aircraft Parameters
        print("--- 1. Aircraft Physical Parameters ---")
        S = ask_param("Wing area (S)", Unit.M2, "S")
        cc = ask_param("Mean aerodynamic chord (cc)", Unit.M, "cc")
        m = ask_param("Aircraft mass (m)", Unit.KG, "m")              # Or Unit.LBS depending on your preference
        I_yy = ask_param("Moment of inertia (I_yy)", Unit.KG_M2, "I_yy")
        T_S = ask_param("Static thrust (T_S)", Unit.N, "T_S")
        dT_dV = ask_param("Thrust due to airspeed (dT_dV)", Unit.N_MS1, "dT_dV")
        z_E = ask_param("Vertical offset of thrust vector (z_E)", Unit.M, "z_E")

        # 2. Gather Aerodynamic Parameters
        print("\n--- 2. Aerodynamic Parameters ---")
        C_D_C2L = ask_param("Drag over lift squared (C_D_C2L)", Unit.NONE, "C_D_C2L")
        C_La = ask_param("Lift curve slope (C_La)", Unit.RAD_1, "C_La")
        C_Ma = ask_param("Pitch moment curve slope (C_Ma)", Unit.RAD_1, "C_Ma")
        C_Md = ask_param("Pitch moment due elevator deflection (C_Md)", Unit.RAD_1, "C_Md")
        C_Mq = ask_param("Pitch moment due pitch rate (C_Mq)", Unit.RAD_1, "C_Mq")
        C_Maa = ask_param("Pitch moment due angle of attack (C_Maa)", Unit.RAD_1, "C_Maa")

        # 3. Gather Configuration Constants
        print("\n--- 3. Configuration Parameters ---")
        C_L0 = ask_config_pair("C_L0", Unit.NONE)
        C_D0 = ask_config_pair("C_D0", Unit.NONE)
        C_m0 = ask_config_pair("C_m0", Unit.NONE)
        C_DG = ask_config_pair("C_DG", Unit.NONE)
        C_mG = ask_config_pair("C_mG", Unit.NONE)

        print("\n========================================")
        print("  All data collected. Building aircraft...  ")
        print("========================================\n")

        return cls(
            S=S, cc=cc, m=m, I_yy=I_yy, T_S=T_S, dT_dV=dT_dV, z_E=z_E,
            C_D_C2L=C_D_C2L, C_La=C_La, C_Ma=C_Ma, C_Md=C_Md, C_Mq=C_Mq, C_Maa=C_Maa,
            C_L0=C_L0, C_D0=C_D0, C_m0=C_m0, C_DG=C_DG, C_mG=C_mG
        )
    
    @classmethod
    def getTwinAirplane(cls):
        return cls(
            # Aircraft Physical Parameters 
            S=Parameter("S", 201.6, Unit.M2),
            cc=Parameter("cc", 5.33, Unit.M),
            m=Parameter("m", 73478.0, Unit.KG),
            I_yy=Parameter("I_yy", 5.559 * 10**6, Unit.KG_M2),
            T_S=Parameter("T_S", 266.9 * 10**3, Unit.N),
            dT_dV=Parameter("dT_dV", -554.5, Unit.N_MS1),
            z_E=Parameter("z_E", 0.6096, Unit.M),

            # Aerodynamic Parameters 
            C_D_C2L=Parameter("C_D_C2L", 0.042, Unit.NONE),
            C_La=Parameter("C_La", 4.87, Unit.RAD_1),
            C_Ma=Parameter("C_Ma", -1.261, Unit.RAD_1),
            C_Md=Parameter("C_Md", -0.917, Unit.RAD_1),
            C_Mq=Parameter("C_Mq", -16.0, Unit.RAD_1),
            C_Maa=Parameter("C_Maa", -6.0, Unit.RAD_1),

            # Configuration Lists [Clean, Land]
            C_L0=[Parameter("C_L0_clean", 0.20, Unit.NONE), Parameter("C_L0_land", 1.0, Unit.NONE)],
            C_D0=[Parameter("C_D0_clean", 0.016, Unit.NONE), Parameter("C_D0_land", 0.08, Unit.NONE)],
            C_m0=[Parameter("C_m0_clean", 0.05, Unit.NONE), Parameter("C_m0_land", -0.2, Unit.NONE)],
            C_DG=[Parameter("C_DG_clean", 0.0, Unit.NONE), Parameter("C_DG_land", 0.02, Unit.NONE)],
            C_mG=[Parameter("C_mG_clean", 0.0, Unit.NONE), Parameter("C_mG_land", -0.05, Unit.NONE)]
        )