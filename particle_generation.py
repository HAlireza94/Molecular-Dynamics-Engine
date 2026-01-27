import numpy as np



def XYZgenerator(N,Lx,Ly,Lz,seed):
    DTYPE = np.float32
    L = np.array([Lx, Ly, Lz], dtype=DTYPE)
    ran = np.random.default_rng(seed)
    positions = ran.random((N, 3), dtype=DTYPE) * L

    ## The following is the way it is made sure all particles are between 0 to L
    def PBC(r, L, lo=None):
        r  = np.asarray(r, dtype=DTYPE)
        L  = np.asarray(L, dtype=DTYPE)
        lo = np.zeros(3, dtype=DTYPE) if lo is None else np.asarray(lo, dtype=DTYPE)
        return lo + np.mod(r - lo, L)

    positions = PBC(positions, L)

    return positions


    


    


