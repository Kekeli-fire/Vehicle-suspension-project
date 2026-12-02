import numpy as np
import matplotlib.pyplot as plt

# Original code parameters
spring_rates = np.arange(15900, 54740, 2500)  # N/m
m_u = 100 #kg(unsprung mass)
m = 2443.6434  # kg (sprung mass)
w_t = 0.3#m (wheel travel)
comfort_zone = (1, 1.5)  # Hz

# Ride frequency formula: f = (1/(2*pi)) * sqrt(k/m)
def ride_frequency(k, m):
    return (1 / (2 * np.pi)) * (k / m)**(1/2)

frequencies = ride_frequency(spring_rates, m)
ride_frequencies = np.array(frequencies)

print("="*80)
print("VEHICLE RIDE FREQUENCY ANALYSIS - CODE INTERPRETATION")
print("="*80)

print(f"\nVEHICLE PARAMETERS:")
print(f"• Sprung Mass (m): {m:.1f} kg")
print(f"• Unsprung Mass (m_u): {m_u} kg") 
print(f"• Wheel Travel (w_t): {w_t} m")
print(f"• Comfort Zone: {comfort_zone[0]}-{comfort_zone[1]} Hz")

print(f"\nSPRING RATE ANALYSIS:")
print(f"• Spring Rate Range: {spring_rates[0]:,} - {spring_rates[-1]:,} N/m")
print(f"• Number of Test Points: {len(spring_rates)}")
print(f"• Step Size: {spring_rates[1] - spring_rates[0]:,} N/m")

print(f"\nRIDE FREQUENCY RESULTS:")
print(f"• Frequency Range: {frequencies[0]:.2f} - {frequencies[-1]:.2f} Hz")
print(f"• Minimum Frequency: {min(frequencies):.2f} Hz (softest spring)")
print(f"• Maximum Frequency: {max(frequencies):.2f} Hz (stiffest spring)")

# Enhanced analysis with comfort zone evaluation
print(f"\nCOMFORT ZONE ANALYSIS:")
comfort_springs = []
comfort_freqs = []

for i, freq in enumerate(frequencies):
    if comfort_zone[0] <= freq <= comfort_zone[1]:
        comfort_springs.append(spring_rates[i])
        comfort_freqs.append(freq)

if comfort_springs:
    print(f"• Springs in Comfort Zone: {len(comfort_springs)}")
    print(f"• Comfortable Spring Rate Range: {min(comfort_springs):,} - {max(comfort_springs):,} N/m")
    print(f"• Corresponding Frequencies: {min(comfort_freqs):.2f} - {max(comfort_freqs):.2f} Hz")
else:
    print("• No springs fall within the comfort zone!")

# Vehicle type classification based on frequencies
def classify_vehicle_type(freq):
    if freq < 0.8:
        return "Luxury/Comfort"
    elif 0.8 <= freq < 1.2:
        return "Standard Passenger"
    elif 1.2 <= freq < 1.8:
        return "Sport/Performance"
    else:
        return "Race/Track"

print(f"\nVEHICLE TYPE CLASSIFICATION:")
for i in range(0, len(spring_rates), 3):  # Sample every 3rd point
    vehicle_type = classify_vehicle_type(frequencies[i])
    print(f"• {spring_rates[i]:5,} N/m → {frequencies[i]:.2f} Hz → {vehicle_type}")

# Physical interpretation
print(f"\nPHYSICAL INTERPRETATION:")
print(f"• The formula f = (1/2π)√(k/m) represents the natural frequency of a mass-spring system")
print(f"• This is the frequency at which the vehicle body oscillates after a disturbance")
print(f"• Lower frequencies = softer ride, more body movement")
print(f"• Higher frequencies = firmer ride, less body movement, better handling")

print(f"\nRIDE QUALITY IMPLICATIONS:")
softest_freq = frequencies[0]
stiffest_freq = frequencies[-1]
print(f"• Softest setting ({spring_rates[0]:,} N/m, {softest_freq:.2f} Hz):")
print(f"  - Very comfortable ride quality")
print(f"  - Excellent bump absorption")
print(f"  - May have body roll and pitch issues")
print(f"  - Suitable for luxury vehicles")

print(f"• Stiffest setting ({spring_rates[-1]:,} N/m, {stiffest_freq:.2f} Hz):")
print(f"  - Firm, controlled ride")
print(f"  - Minimal body movement")
print(f"  - May transmit road harshness")
print(f"  - Suitable for performance vehicles")

# Enhanced plotting with annotations
plt.figure(figsize=(14, 10))



# Vehicle classification
plt.subplot(2, 2, 3)
freq_ranges = [0.8, 1.2, 1.8, 3.0]
colors_class = ['blue', 'green', 'orange', 'red']
labels_class = ['Luxury', 'Standard', 'Sport', 'Race']

for i, freq in enumerate(frequencies):
    if freq < freq_ranges[0]:
        color = colors_class[0]
    elif freq < freq_ranges[1]:
        color = colors_class[1]
    elif freq < freq_ranges[2]:
        color = colors_class[2]
    else:
        color = colors_class[3]
    plt.scatter(spring_rates[i], freq, c=color, s=30, alpha=0.7)

for i, (threshold, color, label) in enumerate(zip(freq_ranges, colors_class, labels_class)):
    plt.axhline(y=threshold, color=color, linestyle=':', alpha=0.5, label=f'{label} Limit')

plt.title('Vehicle Type Classification', fontsize=14, fontweight='bold')
plt.xlabel('Spring Rate (N/m)')
plt.ylabel('Ride Frequency (Hz)')
plt.legend()
plt.grid(True, alpha=0.3)


