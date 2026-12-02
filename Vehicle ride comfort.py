import numpy as np
import matplotlib.pyplot as plt

# FULLY DEBUGGED CODE - Critical Issues Fixed:
# 1. CRITICAL: Fixed undefined variable 'spring_rates' - now using both ksw_offroad and ksw_urban
# 2. Separated urban and off-road analysis as requested
# 3. Added comparative analysis between the two applications
# 4. Fixed all variable references and plotting issues
# 5. Enhanced analysis with application-specific interpretations

# Vehicle parameters
ksw_offroad = np.array([40.18, 41.99, 43.26, 45.43, 48.87, 51.59])  # kN/m
ksw_urban = np.array([86.26, 86.59, 87.9, 88.89, 90.86, 91.51])     # kN/m

# Convert to N/m for calculations
spring_rates_offroad = ksw_offroad * 1000  # N/m
spring_rates_urban = ksw_urban * 1000      # N/m

# Vehicle parameters
m_u = 150         # kg (unsprung mass)
m = 2293.6434     # kg (sprung mass)
w_t = 0.9         # m (wheel travel)
comfort_zone = (1, 1.5)      # Hz
offroad_zone = (0.8, 1.2)    # Hz (typically softer for off-road)
urban_zone = (1.2, 1.8)      # Hz (typically firmer for urban)

def ride_frequency(k, m):
    """
    Calculate ride frequency using the formula: f = (1/2π) * √(k/m)
    
    Parameters:
    k: spring rate (N/m) - can be array or scalar
    m: mass (kg) - scalar
    
    Returns:
    frequency in Hz
    """
    return (1 / (2 * np.pi)) * np.sqrt(k / m)

# Calculate frequencies for both applications
frequencies_offroad = ride_frequency(spring_rates_offroad, m)
frequencies_urban = ride_frequency(spring_rates_urban, m)

def classify_vehicle_type(freq):
    """Classify vehicle type based on ride frequency"""
    if freq < 0.5:
        return "Luxury/Comfort"
    elif 0.5 <= freq < 1.5:
        return "Standard Passenger"
    elif 1.5 <= freq < 2.5:
        return "Sport/Performance"
    else:
        return "Race/Track"

def analyze_comfort_zone(frequencies, spring_rates, zone_name, target_zone):
    """Analyze comfort zone for given frequency range"""
    comfort_springs = []
    comfort_freqs = []
    
    for i, freq in enumerate(frequencies):
        if target_zone[0] <= freq <= target_zone[1]:
            comfort_springs.append(spring_rates[i])
            comfort_freqs.append(freq)
    
    print(f"\n{zone_name.upper()} ZONE ANALYSIS:")
    if comfort_springs:
        print(f"• Springs in {zone_name} Zone: {len(comfort_springs)}")
        print(f"• {zone_name} Spring Rate Range: {min(comfort_springs):,.0f} - {max(comfort_springs):,.0f} N/m")
        print(f"• Corresponding Frequencies: {min(comfort_freqs):.3f} - {max(comfort_freqs):.3f} Hz")
    else:
        print(f"• No springs fall within the {zone_name} zone!")
        # Find closest springs to target zone
        lower_diff = np.abs(frequencies - target_zone[0])
        upper_diff = np.abs(frequencies - target_zone[1])
        closest_lower = np.argmin(lower_diff)
        closest_upper = np.argmin(upper_diff)
        
        print(f"• Closest to lower bound ({target_zone[0]} Hz): {spring_rates[closest_lower]:,.0f} N/m → {frequencies[closest_lower]:.3f} Hz")
        print(f"• Closest to upper bound ({target_zone[1]} Hz): {spring_rates[closest_upper]:,.0f} N/m → {frequencies[closest_upper]:.3f} Hz")
    
    return comfort_springs, comfort_freqs

def print_application_analysis(app_name, spring_rates, frequencies, target_zone):
    """Print detailed analysis for specific application"""
    print(f"\n{'='*80}")
    print(f"{app_name.upper()} APPLICATION ANALYSIS")
    print(f"{'='*80}")
    
    print(f"\nSPRING RATE SPECIFICATIONS:")
    print(f"• Spring Rate Range: {spring_rates[0]:,.0f} - {spring_rates[-1]:,.0f} N/m")
    print(f"• Original Values (kN/m): {spring_rates[0]/1000:.2f} - {spring_rates[-1]/1000:.2f}")
    print(f"• Number of Settings: {len(spring_rates)}")
    print(f"• Average Step Size: {np.mean(np.diff(spring_rates)):,.0f} N/m")
    
    print(f"\nRIDE FREQUENCY RESULTS:")
    print(f"• Frequency Range: {frequencies[0]:.3f} - {frequencies[-1]:.3f} Hz")
    print(f"• Minimum Frequency: {min(frequencies):.3f} Hz (softest spring)")
    print(f"• Maximum Frequency: {max(frequencies):.3f} Hz (stiffest spring)")
    print(f"• Frequency Spread: {max(frequencies) - min(frequencies):.3f} Hz")
    
    # Analyze target zone
    analyze_comfort_zone(frequencies, spring_rates, app_name, target_zone)
    
    print(f"\nVEHICLE TYPE CLASSIFICATION:")
    for i, (spring_rate, freq) in enumerate(zip(spring_rates, frequencies)):
        vehicle_type = classify_vehicle_type(freq)
        print(f"• Setting {i+1}: {spring_rate:6,.0f} N/m → {freq:.3f} Hz → {vehicle_type}")
    
    print(f"\nAPPLICATION-SPECIFIC IMPLICATIONS:")
    if app_name.lower() == "off-road":
        print(f"• Softer suspension for:")
        print(f"  - Better traction on uneven terrain")
        print(f"  - Improved wheel contact over rocks/bumps")
        print(f"  - Enhanced ride comfort on rough surfaces")
        print(f"  - Reduced stress on vehicle components")
        print(f"• Trade-offs:")
        print(f"  - More body roll in corners")
        print(f"  - Less precise handling on pavement")
        print(f"  - Potential for bottoming out on large impacts")
    else:  # Urban
        print(f"• Firmer suspension for:")
        print(f"  - Better handling and cornering stability")
        print(f"  - Reduced body roll and pitch")
        print(f"  - Improved high-speed stability")
        print(f"  - Better braking performance")
        print(f"• Trade-offs:")
        print(f"  - Harsher ride over small bumps")
        print(f"  - More road noise transmission")
        print(f"  - Reduced comfort on poor road surfaces")

# Main Analysis Output
print("VEHICLE SUSPENSION ANALYSIS - URBAN vs OFF-ROAD APPLICATIONS")
print("=" * 80)

print(f"\nGENERAL VEHICLE PARAMETERS:")
print(f"• Sprung Mass (m): {m:.1f} kg")
print(f"• Unsprung Mass (m_u): {m_u} kg") 
print(f"• Wheel Travel (w_t): {w_t} m")
print(f"• General Comfort Zone: {comfort_zone[0]}-{comfort_zone[1]} Hz")

# Analyze Off-Road Application
print_application_analysis("Off-Road", spring_rates_offroad, frequencies_offroad, offroad_zone)

# Analyze Urban Application
print_application_analysis("Urban", spring_rates_urban, frequencies_urban, urban_zone)

# Comparative Analysis
print(f"\n{'='*80}")
print("COMPARATIVE ANALYSIS: OFF-ROAD vs URBAN")
print(f"{'='*80}")

print(f"\nSPRING RATE COMPARISON:")
print(f"• Off-Road Average: {np.mean(spring_rates_offroad):,.0f} N/m")
print(f"• Urban Average: {np.mean(spring_rates_urban):,.0f} N/m")
print(f"• Urban vs Off-Road Ratio: {np.mean(spring_rates_urban)/np.mean(spring_rates_offroad):.2f}x stiffer")
print(f"• Stiffness Increase: {(np.mean(spring_rates_urban) - np.mean(spring_rates_offroad))/np.mean(spring_rates_offroad)*100:.1f}%")

print(f"\nFREQUENCY COMPARISON:")
print(f"• Off-Road Average: {np.mean(frequencies_offroad):.3f} Hz")
print(f"• Urban Average: {np.mean(frequencies_urban):.3f} Hz")
print(f"• Frequency Increase: {(np.mean(frequencies_urban) - np.mean(frequencies_offroad))/np.mean(frequencies_offroad)*100:.1f}%")

print(f"\nAPPLICATION SUITABILITY:")
offroad_in_comfort = np.sum((frequencies_offroad >= comfort_zone[0]) & (frequencies_offroad <= comfort_zone[1]))
urban_in_comfort = np.sum((frequencies_urban >= comfort_zone[0]) & (frequencies_urban <= comfort_zone[1]))

print(f"• Off-Road settings in general comfort zone: {offroad_in_comfort}/{len(frequencies_offroad)}")
print(f"• Urban settings in general comfort zone: {urban_in_comfort}/{len(frequencies_urban)}")

# Enhanced Plotting with Separate Applications
plt.figure(figsize=(20, 16))

# 1. Frequency Comparison Plot
plt.subplot(3, 3, 2)
x_offroad = np.arange(len(spring_rates_offroad))
x_urban = np.arange(len(spring_rates_urban))

plt.plot(x_offroad, frequencies_offroad, 'go-', linewidth=2, markersize=8, label='Off-Road', alpha=0.8)
plt.plot(x_urban, frequencies_urban, 'bo-', linewidth=2, markersize=8, label='Urban', alpha=0.8)
plt.axhspan(comfort_zone[0], comfort_zone[1], alpha=0.2, color='gray', label='General Comfort Zone')
plt.axhspan(offroad_zone[0], offroad_zone[1], alpha=0.2, color='green', label='Off-Road Target')
plt.axhspan(urban_zone[0], urban_zone[1], alpha=0.2, color='blue', label='Urban Target')

plt.xlabel('Setting Index')
plt.ylabel('Ride Frequency (Hz)')
plt.title('Ride Frequency Comparison', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)

# 2. Spring Rate Comparison
plt.subplot(3, 3, 3)
plt.bar(x_offroad - 0.2, spring_rates_offroad/1000, width=0.4, color='green', alpha=0.7, 
        label='Off-Road', edgecolor='darkgreen')
plt.bar(x_urban + 0.2, spring_rates_urban/1000, width=0.4, color='blue', alpha=0.7, 
        label='Urban', edgecolor='darkblue')

plt.xlabel('Setting Index')
plt.ylabel('Spring Rate (kN/m)')
plt.title('Spring Rate Comparison', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3, axis='y')


# 5. Vehicle Classification - Off-Road
plt.subplot(3, 3, 5)
freq_ranges = [0.8, 1.2, 1.8, 3.0]
colors_class = ['purple', 'green', 'orange', 'red']
labels_class = ['Luxury', 'Standard', 'Sport', 'Race']

for i, freq in enumerate(frequencies_offroad):
    if freq < freq_ranges[0]:
        color = colors_class[0]
    elif freq < freq_ranges[1]:
        color = colors_class[1]
    elif freq < freq_ranges[2]:
        color = colors_class[2]
    else:
        color = colors_class[3]
    plt.scatter(spring_rates_offroad[i]/1000, freq, c=color, s=80, alpha=0.8, 
               edgecolors='black', linewidth=1)

for threshold, color, label in zip(freq_ranges, colors_class, labels_class):
    plt.axhline(y=threshold, color=color, linestyle=':', alpha=0.7, linewidth=1)

plt.xlabel('Spring Rate (kN/m)')
plt.ylabel('Ride Frequency (Hz)')
plt.title('Off-Road Vehicle Classification', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)

# 6. Vehicle Classification - Urban
plt.subplot(3, 3, 6)
for i, freq in enumerate(frequencies_urban):
    if freq < freq_ranges[0]:
        color = colors_class[0]
    elif freq < freq_ranges[1]:
        color = colors_class[1]
    elif freq < freq_ranges[2]:
        color = colors_class[2]
    else:
        color = colors_class[3]
    plt.scatter(spring_rates_urban[i]/1000, freq, c=color, s=80, alpha=0.8, 
               edgecolors='black', linewidth=1)

for threshold, color, label in zip(freq_ranges, colors_class, labels_class):
    plt.axhline(y=threshold, color=color, linestyle=':', alpha=0.7, linewidth=1, 
                label=f'{label} Threshold')

plt.xlabel('Spring Rate (kN/m)')
plt.ylabel('Ride Frequency (Hz)')
plt.title('Urban Vehicle Classification', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')




plt.tight_layout()
plt.show()

# Final Summary
print(f"\n{'='*80}")
print("FINAL RECOMMENDATIONS")
print(f"{'='*80}")

print(f"\nOFF-ROAD APPLICATION SUMMARY:")
print(f"• Average ride frequency: {np.mean(frequencies_offroad):.3f} Hz")
print(f"• Best suited for: Terrain following, traction, comfort over rough surfaces")
print(f"• Recommended for: Trail driving, rock crawling, uneven terrain")

print(f"\nURBAN APPLICATION SUMMARY:")
print(f"• Average ride frequency: {np.mean(frequencies_urban):.3f} Hz")
print(f"• Best suited for: Handling, stability, performance driving")
print(f"• Recommended for: Highway driving, city streets, performance applications")
