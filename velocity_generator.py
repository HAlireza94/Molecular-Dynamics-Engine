def initVel(N,T):
    import numpy as np
    import time as t
    seed = int(t.time() * np.random.rand())

    """ generate initial velocity """
    vel = np.random.randn(N, 3)                     # velocity [x,y,z] of all particles
    vs = np.zeros(shape=(N,1))                      # speed of each particle    
    sumv = 0.0
    sumv2 = 0.0

    sumv = np.sum(vel, axis=0) / N                  # center of mass velocity
    sumv2 = np.sum(vel**2) / N

    """ scaling factor for velocity to satisfy MB"""
    fs = np.sqrt(3*T/(sumv2))                       # scaling factor for velocity to satisfy MB

    for i in range(N):
        vel[i] = (vel[i] - sumv)*fs                 # zero center of mass velocity

    for i in range (N):
        vs[i] = np.sqrt(np.dot(vel[i],vel[i]))   
        
    np.savetxt('initSpeedDist.dat', vs, delimiter=',')  
        
    return vel, vs 