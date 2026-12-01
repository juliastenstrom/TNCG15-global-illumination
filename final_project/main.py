from objects import Sphere, Triangle
from ray import Ray
import numpy as np


from objects import Sphere, Triangle
from renderer import renderer, shadow_ray, blocked_ray







def rectangle(A, B, C, D, color, material="lambertian"):
    return [
        Triangle(A, B, C, color, material),
        Triangle(A, C, D, color, material)
    ]

# Room
floor = rectangle(
    [1, 1, 1], [5, 1, 1], [5, 1, 3], [1, 1, 3],
    [0.7, 0.7, 0.0]   # yellow
)

ceiling = rectangle(
    [1, 3, 1], [1, 3, 3], [5, 3, 3], [5, 3, 1],
    [0.7, 0.7, 0.7]   # gray
)

back_wall = rectangle(
    [5, 1, 1], [5, 3, 1], [5, 3, 3], [5, 1, 3],
    [0.0, 0.7, 0.7]   # cyan
)

left_wall = rectangle(
    [1, 1, 1], [1, 3, 1], [5, 3, 1], [5, 1, 1],
    [0.7, 0.0, 0.0]   # red
)

right_wall = rectangle(
    [1, 1, 3], [5, 1, 3], [5, 3, 3], [1, 3, 3],
    [0.0, 0.7, 0.0]   # green
)

sphere = Sphere(
    center=[2.5, 1.5, 2.55],
    radius=0.40,
    color=[1.0, 0.0, 1.0],
    material="mirror"
)

A = [2.4, 2.3, 1.65]
B = [2.4, 1.15, 1.30]
C = [2.4, 1.15, 2.00]
D = [3.1, 1.5, 1.65]

tetrahedron = [
    Triangle(A, B, C, [0.7, 0.35, 0.0], "lambertian"),
    Triangle(A, C, D, [0.0, 0.0, 0.7], "lambertian"),
    Triangle(A, D, B, [0.4, 0.0, 0.7], "lambertian"),
    Triangle(B, D, C, [0.0, 0.7, 0.35], "lambertian")
]

# Four corners of the rectangular light
L1 = np.array([2.5, 2.99, 1.7])
L2 = np.array([3.5, 2.99, 1.7])
L3 = np.array([3.5, 2.99, 2.3])
L4 = np.array([2.5, 2.99, 2.3])

# Two triangles form one rectangular light
light = [
    Triangle(
        L1, L2, L3,
        color=[1.0, 1.0, 1.0],
        material="lambertian",
        emission=[1.0, 1.0, 1.0]
    ),
    Triangle(
        L1, L3, L4,
        color=[1.0, 1.0, 1.0],
        material="lambertian",
        emission=[1.0, 1.0, 1.0]
    )
]
objects = floor + ceiling + back_wall + left_wall + right_wall + tetrahedron + [sphere] + light




renderer(400, 400, objects, L1, L2, L4)