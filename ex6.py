import math
import matplotlib.pyplot as plt

def escape_velocity() -> float:

    G = 6.674e-11
    M = 5.972e24
    R = 6.371e6

    return math.sqrt((2 * G * M) / R)


ve = escape_velocity()# equals: 11185.72649237147

while True:
    velocity = float(input("Enter the rocket's initial velocity (m/s): "))

    if velocity < ve:
        print("The rocket has not reached escape velocity.")
    else:
        print("The rocket has successfully escaped Earth's gravitational field.")
        break


#exercise 2

import math
import matplotlib.pyplot as plt

v0 = 30
launch_ang = 45
g = 9.81

angle = math.radians(launch_ang)

T = (2 * v0 * math.sin(angle)) / g

dt = T / 10

x = []
y = []

for i in range(11):
    t = i * dt

    x.append(v0 * math.cos(angle) * t)
    y.append(v0 * math.sin(angle) * t - 0.5 * g * t**2)

plt.plot(x, y)
plt.xlabel("Horizontal position (m)")
plt.ylabel("Vertical position (m)")
plt.title("Projectile trajectory")
plt.show()
