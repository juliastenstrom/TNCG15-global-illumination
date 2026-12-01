import numpy as np


#mirror material use for shpere
def mirror(direction, normal):
    R = direction - 2 * np.dot(direction, normal) * normal
    return R


#lamnertian material
def lambertian(normal):
    x = np.random.random()
    y = np.random.random()  

    phi = 2 * np.pi * x
    omega = np.arccos(np.sqrt(y))

    local_direction = np.array([
        np.cos(phi) * np.sqrt(1 - y),
        np.sin(phi) * np.sqrt(1 - y),
        np.sqrt(y)
        ])

    N = normal / np.linalg.norm(normal)
    nx, ny, nz = N

    if nz < -0.999:
        T = np.array([0.0, -1.0, 0.0])
        B = np.array([-1.0, 0.0, 0.0])

    else:
        a = 1 / (1 + nz)
        b = -nx * ny * a

        T = np.array([1 - nx**2 * a, b, -nx])
        B = np.array([b, 1 - ny**2 * a, -ny])

    theta_in = (local_direction[0] * T+ local_direction[1] * B+ local_direction[2] * N)

    return theta_in