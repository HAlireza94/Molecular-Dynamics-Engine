def getForce(ljTail,pos_arr,N,L,cutoff):
    import numpy as np

    rc2 = cutoff**2
    
    en = 0.0   
    f_arr = np.zeros(shape=(N,3))
    r_vec = np.zeros(shape=(1,3))
    
    for i in range(N-1):
        for j in range(i+1, N):
            
            r_vec = pos_arr[i] - pos_arr[j]         # r_vec=[rx,ry,rz]
            r_vec = r_vec - L*np.rint(r_vec/L)      # PBC condition            
            r2 = np.sum(r_vec**2)               

            if (r2 <= rc2):
                r = np.sqrt(r2)
                ri = 1/r
                r2i = 1/r2
                r6i = r2i**3
                
                if (ljTail == "trunc"):             # trunc at cutoff
                    f_vec = 48*r2i*r6i*(r6i-0.5)*r_vec   
                    ee = 4*r6i*(r6i-1)    

                elif (ljTail == "ps"):              # potential shift
                    f_vec = 48*r2i*r6i*(r6i-0.5)*r_vec
                    ee = 4*r6i*(r6i-1) - ec                      
                    
                elif (ljTail == "fs"):              # force shift      
                    f_vec = 48*ri*(ri*r6i*(r6i-0.5) - rci*rc6i*(rc6i-0.5))*r_vec
                    ee = 4*r6i*(r6i-1) - ec + 48*rci*rc6i*(rc6i-0.5)*(r-rc)               
                
                elif (ljTail == "psw"):            # potential switch                                                                  
                    if (r < rs):
                        s = 1
                        f_vec = 48*r2i*r6i*(r6i-0.5)*r_vec
                        ee = s*4*r6i*(r6i-1)
                        
                    elif (r >= rs):              
                        R = (r2 - rs2)/(rc2 - rs2) # use in switch function 
                        s = 1 + R**2 * (2*R - 3)
                        f_vec = 48*r6i*(r2i*s*(r6i-0.5) - R*(R-1)/(rc2-rs2)*(r6i-1)) * r_vec                           
                        ee = s*4*r6i*(r6i-1)      
                                                                              
                f_arr[i] = f_arr[i] + f_vec
                f_arr[j] = f_arr[j] - f_vec                     
                en = en + ee 
        
    return f_arr, en