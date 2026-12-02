import numpy as np
import matplotlib.pyplot as plt

# Spring rates (ks) in N/mm or similar units
ks_offroad = np.array([22.2, 23.2, 23.9, 25.1, 27.0, 28.5])
ks_urban = np.array([52.6, 52.8, 53.6, 54.2, 55.4, 55.8])

# Motion ratios
motion_ratio_offroad = 0.9
motion_ratio_urban = 0.8

# Calculate wheel rates
# Wheel rate = Spring rate × (Motion ratio)²
wheel_rate_offroad = ks_offroad * (motion_ratio_offroad ** 2)
wheel_rate_urban = ks_urban * (motion_ratio_urban ** 2)

# Create position arrays for plotting (assuming these represent different positions/configurations)
positions_offroad = np.arange(1, len(ks_offroad) + 1)
positions_urban = np.arange(1, len(ks_urban) + 1)

# Print results
print("2025 Jeep Wrangler Wheel Rate Analysis")
print("=" * 50)
print("\nOff-Road Application:")
print(f"Motion Ratio: {motion_ratio_offroad}")
print("Position | Spring Rate (N/mm) | Wheel Rate (N/mm)")
print("-" * 45)
for i, (ks, wr) in enumerate(zip(ks_offroad, wheel_rate_offroad), 1):
    print(f"{i:8} | {ks:15.1f} | {wr:14.2f}")

print(f"\nAverage Wheel Rate (Off-road): {np.mean(wheel_rate_offroad):.2f} N/mm")
print(f"Range: {np.min(wheel_rate_offroad):.2f} - {np.max(wheel_rate_offroad):.2f} N/mm")

print("\nUrban Application:")
print(f"Motion Ratio: {motion_ratio_urban}")
print("Position | Spring Rate (N/mm) | Wheel Rate (N/mm)")
print("-" * 45)
for i, (ks, wr) in enumerate(zip(ks_urban, wheel_rate_urban), 1):
    print(f"{i:8} | {ks:15.1f} | {wr:14.2f}")

print(f"\nAverage Wheel Rate (Urban): {np.mean(wheel_rate_urban):.2f} N/mm")
print(f"Range: {np.min(wheel_rate_urban):.2f} - {np.max(wheel_rate_urban):.2f} N/mm")

# Create plots
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))

# Plot 1: Spring rates comparison
ax1.plot(positions_offroad, ks_offroad, 'o-', color='orange', linewidth=2, 
         markersize=8, label='Off-road', markerfacecolor='darkorange')
ax1.plot(positions_urban, ks_urban, 's-', color='blue', linewidth=2, 
         markersize=8, label='Urban', markerfacecolor='darkblue')
ax1.set_xlabel('Position/Configuration')
ax1.set_ylabel('Spring Rate (N/mm)')
ax1.set_title('Spring Rates Comparison')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Plot 2: Wheel rates comparison
ax2.plot(positions_offroad, wheel_rate_offroad, 'o-', color='orange', linewidth=2, 
         markersize=8, label='Off-road', markerfacecolor='darkorange')
ax2.plot(positions_urban, wheel_rate_urban, 's-', color='blue', linewidth=2, 
         markersize=8, label='Urban', markerfacecolor='darkblue')
ax2.set_xlabel('Position/Configuration')
ax2.set_ylabel('Wheel Rate (N/mm)')
ax2.set_title('Wheel Rates Comparison')
ax2.legend()
ax2.grid(True, alpha=0.3)

# Plot 3: Bar chart comparison of average rates
categories = ['Off-road', 'Urban']
spring_avg = [np.mean(ks_offroad), np.mean(ks_urban)]
wheel_avg = [np.mean(wheel_rate_offroad), np.mean(wheel_rate_urban)]

x = np.arange(len(categories))
width = 0.35

bars1 = ax3.bar(x - width/2, spring_avg, width, label='Spring Rate', 
                color=['orange', 'blue'], alpha=0.7)
bars2 = ax3.bar(x + width/2, wheel_avg, width, label='Wheel Rate', 
                color=['darkorange', 'darkblue'], alpha=0.7)

ax3.set_xlabel('Application')
ax3.set_ylabel('Rate (N/mm)')
ax3.set_title('Average Spring vs Wheel Rates')
ax3.set_xticks(x)
ax3.set_xticklabels(categories)
ax3.legend()
ax3.grid(True, alpha=0.3, axis='y')

# Add value labels on bars
for bar in bars1:
    height = bar.get_height()
    ax3.text(bar.get_x() + bar.get_width()/2., height + 0.5,
             f'{height:.1f}', ha='center', va='bottom', fontsize=9)

for bar in bars2:
    height = bar.get_height()
    ax3.text(bar.get_x() + bar.get_width()/2., height + 0.5,
             f'{height:.1f}', ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.suptitle('2025 Jeep Wrangler Suspension Analysis', fontsize=16, y=1.02)
plt.show()

# Additional analysis
print("\n" + "=" * 50)
print("ANALYSIS SUMMARY")
print("=" * 50)

ratio_difference = np.mean(wheel_rate_urban) / np.mean(wheel_rate_offroad)
print(f"\nUrban wheel rates are {ratio_difference:.1f}x stiffer than off-road")
print(f"Motion ratio impact:")
print(f"  Off-road: {motion_ratio_offroad}² = {motion_ratio_offroad**2:.3f} factor")
print(f"  Urban: {motion_ratio_urban}² = {motion_ratio_urban**2:.3f} factor")

print(f"\nSuspension characteristics:")
print(f"  Off-road: Softer suspension for better comfort over rough terrain")
print(f"  Urban: Stiffer suspension for better handling and stability")