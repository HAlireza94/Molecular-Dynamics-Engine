def ens(ensemble,dt,tau,T,temp,v_c,thermostat=None,barostat=None):
    import numpy as np
    
    if (ensemble == "NVT"):
        if (thermostat == "berendsen"):
            v_c = v_c*np.sqrt(1+dt/tau*(T/temp-1))
        elif (thermostat == "noose-hoover"): # this needs work
            v_c = 0
    elif (ensemble == "NPT"):
        if (thermostat == "berendsen") and (barostat == "parinelo-rahman"):
            p = 0 
            v_c = 0

    elif (ensemble == "NVE"):
        print("still working on")

    return v_c


 
