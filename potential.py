import numpy as np
from matplotlib import pyplot as pp
import creategrid as cg

def V(r,q):
    V = ((k*q)/r)
    return V

def E_x(q,x,y):
    #Electrical field value defined defined as the negative of the total differential of V
    E = (k*q*x)/((x**2+y**2)**(3/2))
    return E

def E_y(q,x,y):
    #Electrical field value defined defined as the negative of the total differential of V
    E = (k*q*y)/((x**2+y**2)**(3/2)) 
    return E



epsilon_0 = 8.854e-12
k = 1/(4*np.pi*epsilon_0)
N = 50

pointcharge = cg.qgrid(N)
charge = pointcharge['charges']
coords = pointcharge['coordinates']

coordsx = []
coordsy = []

for x_i, y_i in coords:
    coordsx.append(x_i)
    coordsy.append(y_i)

step = 101
x = np.linspace(-10, 10, step)
y = np.linspace(-20, 20, step)
X,Y = np.meshgrid(x,y)

rx = []
ry = []
r = []

for i in range(N):
    rx_i = (X-coordsx[i])
    ry_i = (Y-coordsy[i])
    r_i = np.sqrt((rx_i)**2+(ry_i)**2)
    
    rx.append(rx_i)
    ry.append(ry_i)
    r.append(r_i)

rForReal = np.array(r)

rmin = 0.001 #m
rForReal[rForReal <= rmin] = rmin

Vdist = np.zeros_like(X)

for i in range(len(charge)):
    Vdist += V(rForReal[i],charge[i])

Ex = np.zeros_like(X)
Ey = np.zeros_like(X)

for i in range(len(charge)):
    Ex += E_x(charge[i],rx[i],ry[i]) 
    Ey += E_y(charge[i],rx[i],ry[i]) 


mylevels = 100


pp.figure()
potential = pp.contourf(X,Y,Vdist,levels=mylevels,cmap='inferno')
pp.xlabel(r'$x$ position (m)')
pp.ylabel(r'$y$ position (m)')
colorbar = pp.colorbar(potential, label='Potential (V)')
# pp.show()
pp.savefig('potential.png')



pp.figure()
ExFig = pp.contourf(X,Y,Ex,levels=mylevels,cmap='twilight')
pp.xlabel(r'$x$ position (m)')
pp.ylabel(r'$y$ position (m)')
colorbar = pp.colorbar(ExFig, label=r'$E_x$ $(\frac{N}{C})$')
# pp.show()
pp.savefig('efieldX.png')


pp.figure()
EyFig = pp.contourf(X,Y,Ey,levels=mylevels,cmap='twilight')
pp.xlabel(r'$x$ position (m)')
pp.ylabel(r'$y$ position (m)')
colorbar = pp.colorbar(EyFig, label=r'$E_y$ $(\frac{N}{C})$')
# pp.show()
pp.savefig('efieldY.png')

