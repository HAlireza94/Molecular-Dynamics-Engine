def integration(N,L,T,ljTail,r_c,v_c,en,dt,f_c,rc):

    import force_energy as fe
    import numpy as np
    
    sumv2 = 0.0    
    ek = 0.0
    etot = 0.0
    en_new = 0.0
    
          
    
    r_new = r_c + v_c*dt + 0.5*f_c*dt**2          # r(t+dt)       
    v_new = v_c + 0.5*f_c*dt                      # first update from f(t), [v(t+dt)=v(t)+(f(t+dt)+f(t))/2m *dt]
    f_new, en_new = fe.getForce(ljTail,r_new,N,L,rc) # new force f(t+dt)
    
    v_new = v_new + 0.5*f_new*dt                  # second update of from f(t+dt)
     
    sumv2 = np.sum(v_c**2)
    temp = sumv2/(3*N)  
    ek = 0.5*sumv2
    etot = en + ek  
    r_c = np.copy(r_new)
    v_c = np.copy(v_new)
    f_c = np.copy(f_new) 

            
    return r_c, v_c, f_c, en_new, temp, ek, etot
    