import numpy as np
import matplotlib.pyplot as plt

# Constant force applied (N)
F = 3840

# Wheel travel values from 10 mm to 300 mm, converted to meters
wheel_travel_mm = np.arange(10, 301, 10)
wheel_travel_m = wheel_travel_mm / 1000

# Spring stiffness calculation: k = F / x
spring_stiffness = F / wheel_travel_m

# Plotting
plt.figure(figsize=(10,5))
plt.plot(wheel_travel_mm, spring_stiffness, 'b-', linewidth=2)
plt.xlabel('Wheel Travel (mm)')
plt.ylabel('Suspension Stiffness (N/m)')
plt.title('Suspension Stiffness vs Wheel Travel')
plt.grid(True)
plt.show()
