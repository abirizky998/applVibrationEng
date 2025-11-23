import numpy as np
from scipy.linalg import eigh

Lx = 0.25  
Ly = 0.20  
t = 0.002  
rho = 8000.0
E = 2e11 

m_plate = (Lx * Ly * t) * rho
m_lump = 2.0
m_total = m_plate + m_lump

k = 1000.0

# mass matrix
Ixx = (1/12) * m_plate * (Ly**2)
Iyy = (1/12) * m_plate * (Lx**2)
Izz = Ixx + Iyy

M = np.diag([m_total, m_total, m_total, Ixx, Iyy, Izz])

# stiffnexx
K = np.zeros((6, 6))

# coord for springs
corners = {
    'TR': [ 0.125,  0.1], # top right
    'TL': [-0.125,  0.1], # top left
    'BL': [-0.125, -0.1], # bottom left
    'BR': [ 0.125, -0.1] # bottom right
}

spring_defs = [
    ('TR', 'z'),
    ('TL', 'z'),
    ('BL', 'z'),
    ('BR', 'z'),
    ('TL', 'x'),
    ('BL', 'x')
]

for loc_name, direction in spring_defs:
    xi, yi = corners[loc_name]
    v = np.zeros(6)
    
    if direction == 'x':
        v[0] = 1.0
        v[5] = -yi
    elif direction == 'z':
        v[2] = 1.0
        v[3] = yi
        v[4] = -xi
    K += k * np.outer(v, v)

# [K] {phi} = \omega**2 [M] {phi}
# eigenfreqs
evals, evecs = eigh(K, M) 
freqs_hz = np.sqrt(np.abs(evals)) / (2 * np.pi)

for i, f in enumerate(freqs_hz):
    print(f"{f:<10.4f}")