import numpy as np
from matplotlib import pyplot as pp

# dv/dt = F/m (cyclist without drag)
# dE/dt = mv(dv/dt) (all energy is kinetic)
# P = power output 
# dv/dt = P/mv

v0 = 4 #m/s
m = 70 #kg
P = 400 #W
dt = 0.1 #s
t0 = 0 #s
tmax = 200 #s

N = int(tmax/dt)+1
t = np.linspace(t0,tmax,N)
v = np.zeros(N)
v[0] = v0

def dvdt(P,m,v_i):
    a = P/(m*v[i])
    return a

for i in range(N-1):
    v[i+1] = v[i]+dvdt(P,m,v[i])*dt

pp.plot(t,v,)
pp.title('Velocity, v, as a function of time, t')
pp.xlabel(r'time, $t (s)$')
pp.ylabel(r'velocity, $v (\frac{m}{s})$')
pp.savefig('bikeNoDrag.png')