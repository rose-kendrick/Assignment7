import numpy as np
from matplotlib import pyplot as pp

h=0.01 #step size
m = 2
k = 3
t0 = 0 #s
tmax = 20 #s 
N = int(tmax/h)+1
C = [0,np.sqrt(4*k/m),np.sqrt(k/m),np.sqrt(10*k/m)]

# dy/dt = V
# dV/dt = -CV - (k/m)y

def dy_dt(V_n):
    return V_n

def dV_dt(C,V_n,y_n):
    dV = -C*V_n-(k/m)*y_n
    return dV

t = np.linspace(t0,tmax,N)
pp.figure(figsize=(8,6))


for i in range(len(C)):
    Ci = C[i]
    y = np.zeros(N)
    V = np.zeros(N)
    y[0] = 2
    V[0] = 0  

    for n in range(N - 1):
        y[n+1] = y[n] + h * dy_dt(V[n])
        V[n+1] = V[n] + h * dV_dt(Ci, V[n], y[n])

    pp.subplot(2,2,i+1)
    pp.plot(t,y)
    pp.title(f"C = {Ci}")
    pp.xlabel("t (s)")
    pp.ylabel("y (t)")
pp.tight_layout()
# pp.show()
pp.savefig('harmonic.png')



