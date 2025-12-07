import numpy as np
import matplotlib.pyplot as plt

# Constants and geometry parameters (typical for a light-duty vehicle double wishbone)
# Units in mm and degrees
upper_arm_length = 485  # mm
lower_arm_length = 610  # mm
upper_pivot_height = 130.0  # vertical spacing between arm pivots in mm
initial_camber_deg = -1.0  # initial static camber angle in degrees

# Number of simulation steps over wheel vertical travel range
num_steps = 100
wheel_travel_range = np.linspace(-80, 80, num_steps)  # wheel jounce (+) and rebound (-)

def camber_change(z):
    camber_gain_rate = -1.2 / 80  # degrees per mm of compression (max camber gain at +80mm)
    camber = initial_camber_deg + camber_gain_rate * z
    return camber

def vertical_displacement(z):
    """
    Calculates vertical displacement of the wheel center relative to chassis.
    In simple kinematic model, assume wheel moves same as input bump (z).
    """
    return z

def simulate_double_wishbone(wheel_travel):
    camber_angles = []
    vertical_positions = []

    for z in wheel_travel:
        vertical_pos = vertical_displacement(z)
        camber = camber_change(z)
        vertical_positions.append(vertical_pos)
        camber_angles.append(camber)

    return np.array(vertical_positions), np.array(camber_angles)

# Run simulation
vertical_pos, camber_ang = simulate_double_wishbone(wheel_travel_range)

# Plot results
plt.figure(figsize=(10, 5))

#plt.subplot(1, 2, 1)
#plt.plot(wheel_travel_range, vertical_pos, label='Vertical Wheel Displacement')
#plt.xlabel('Wheel Travel (mm)')
#plt.ylabel('Vertical Displacement (mm)')
#plt.title('Wheel Vertical Displacement vs Travel')
#plt.grid(True)
#plt.legend()

plt.subplot(1, 2, 2)
plt.plot(wheel_travel_range, camber_ang, label='Camber Angle', color='orange')
plt.xlabel('Wheel Travel (mm)')
plt.ylabel('Camber Angle (degrees)')
plt.title('Camber Angle vs Wheel Travel')
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()
