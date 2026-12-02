import numpy as np
import matplotlib.pyplot as plt

# Spring rates (ks) in N/mm 
ks_offroad = np.array([22.2, 23.2, 23.9, 25.1, 27.0, 28.5])
ks_urban = np.array([52.6, 52.8, 52.8, 54.2, 55.4, 55.8])

# Motion ratios
motion_ratio_offroad = 0.9
motion_ratio_urban = 0.8

# Combined stiffness from anti-roll bar
k_combined_offroad = 12  # N/mm
k_combined_urban = 8     # N/mm

# Calculate wheel rates from springs only
# Wheel rate = Spring rate × (Motion ratio)²
wheel_rate_springs_offroad = ks_offroad * (motion_ratio_offroad ** 2)
wheel_rate_springs_urban = ks_urban * (motion_ratio_urban ** 2)

# Calculate total wheel stiffness including combined components
# Total wheel stiffness = Spring contribution + Combined components contribution
wheel_stiffness_total_offroad = wheel_rate_springs_offroad + k_combined_offroad
wheel_stiffness_total_urban = wheel_rate_springs_urban + k_combined_urban

# Create position arrays for plotting
positions_offroad = np.arange(1, len(ks_offroad) + 1)
positions_urban = np.arange(1, len(ks_urban) + 1)

# Print results
print("2025 Jeep Wrangler Wheel Stiffness Analysis (Including Combined Components)")
print("=" * 80)
print("\nOff-Road Application:")
print(f"Motion Ratio: {motion_ratio_offroad}")
print(f"Combined Components Stiffness: {k_combined_offroad} N/mm")
print("Pos | Spring Rate | Wheel Rate | Combined | Total Wheel")
print("    |   (N/mm)    |  (N/mm)    |  (N/mm)  | Stiffness (N/mm)")
print("-" * 65)
for i, (ks, wr_spring, wr_total) in enumerate(zip(ks_offroad, wheel_rate_springs_offroad, wheel_stiffness_total_offroad), 1):
    print(f"{i:3} | {ks:11.1f} | {wr_spring:10.2f} | {k_combined_offroad:8.0f} | {wr_total:13.2f}")

print(f"\nAverage Total Wheel Stiffness (Off-road): {np.mean(wheel_stiffness_total_offroad):.2f} N/mm")
print(f"Range: {np.min(wheel_stiffness_total_offroad):.2f} - {np.max(wheel_stiffness_total_offroad):.2f} N/mm")

print("\nUrban Application:")
print(f"Motion Ratio: {motion_ratio_urban}")
print(f"Combined Components Stiffness: {k_combined_urban} N/mm")
print("Pos | Spring Rate | Wheel Rate | Combined | Total Wheel")
print("    |   (N/mm)    |  (N/mm)    |  (N/mm)  | Stiffness (N/mm)")
print("-" * 65)
for i, (ks, wr_spring, wr_total) in enumerate(zip(ks_urban, wheel_rate_springs_urban, wheel_stiffness_total_urban), 1):
    print(f"{i:3} | {ks:11.1f} | {wr_spring:10.2f} | {k_combined_urban:8.0f} | {wr_total:13.2f}")

print(f"\nAverage Total Wheel Stiffness (Urban): {np.mean(wheel_stiffness_total_urban):.2f} N/mm")
print(f"Range: {np.min(wheel_stiffness_total_urban):.2f} - {np.max(wheel_stiffness_total_urban):.2f} N/mm")

# Create plots
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))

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

# Plot 2: Wheel rates from springs only
ax2.plot(positions_offroad, wheel_rate_springs_offroad, 'o-', color='orange', linewidth=2, 
         markersize=8, label='Off-road', markerfacecolor='darkorange')
ax2.plot(positions_urban, wheel_rate_springs_urban, 's-', color='blue', linewidth=2, 
         markersize=8, label='Urban', markerfacecolor='darkblue')
ax2.set_xlabel('Position/Configuration')
ax2.set_ylabel('Wheel Rate from Springs (N/mm)')
ax2.set_title('Wheel Rates (Springs Only)')
ax2.legend()
ax2.grid(True, alpha=0.3)

# Plot 3: Total wheel stiffness comparison
ax3.plot(positions_offroad, wheel_stiffness_total_offroad, 'o-', color='orange', linewidth=2, 
         markersize=8, label='Off-road', markerfacecolor='darkorange')
ax3.plot(positions_urban, wheel_stiffness_total_urban, 's-', color='blue', linewidth=2, 
         markersize=8, label='Urban', markerfacecolor='darkblue')
ax3.set_xlabel('Position/Configuration')
ax3.set_ylabel('Total Wheel Stiffness (N/mm)')
ax3.set_title('Total Wheel Stiffness (Including Combined Components)')
ax3.legend()
ax3.grid(True, alpha=0.3)

# Plot 4: Stacked bar chart showing contribution breakdown
categories = ['Off-road', 'Urban']
spring_contrib = [np.mean(wheel_rate_springs_offroad), np.mean(wheel_rate_springs_urban)]
combined_contrib = [k_combined_offroad, k_combined_urban]

x = np.arange(len(categories))
width = 0.5

bars1 = ax4.bar(x, spring_contrib, width, label='Spring Contribution', 
                color=['orange', 'blue'], alpha=0.7)
bars2 = ax4.bar(x, combined_contrib, width, bottom=spring_contrib, 
                label='Combined Components', color=['darkorange', 'darkblue'], alpha=0.7)

ax4.set_xlabel('Application')
ax4.set_ylabel('Stiffness (N/mm)')
ax4.set_title('Wheel Stiffness Component Breakdown')
ax4.set_xticks(x)
ax4.set_xticklabels(categories)
ax4.legend()
ax4.grid(True, alpha=0.3, axis='y')

# Add value labels on bars
for i, (bar1, bar2) in enumerate(zip(bars1, bars2)):
    # Spring contribution label
    height1 = bar1.get_height()
    ax4.text(bar1.get_x() + bar1.get_width()/2., height1/2,
             f'{height1:.1f}', ha='center', va='center', fontsize=9, fontweight='bold')
    
    # Combined components label
    height2 = bar2.get_height()
    ax4.text(bar2.get_x() + bar2.get_width()/2., spring_contrib[i] + height2/2,
             f'{height2:.0f}', ha='center', va='center', fontsize=9, fontweight='bold')
    
    # Total label on top
    total = spring_contrib[i] + combined_contrib[i]
    ax4.text(bar2.get_x() + bar2.get_width()/2., total + 1,
             f'{total:.1f}', ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.suptitle('2025 Jeep Wrangler Wheel Stiffness Analysis', fontsize=16, y=0.98)
plt.show()

# Additional analysis
print("\n" + "=" * 80)
print("ANALYSIS SUMMARY")
print("=" * 80)

ratio_difference = np.mean(wheel_stiffness_total_urban) / np.mean(wheel_stiffness_total_offroad)
print(f"\nUrban total wheel stiffness is {ratio_difference:.1f}x stiffer than off-road")

print(f"\nComponent contributions:")
spring_pct_offroad = (np.mean(wheel_rate_springs_offroad) / np.mean(wheel_stiffness_total_offroad)) * 100
combined_pct_offroad = (k_combined_offroad / np.mean(wheel_stiffness_total_offroad)) * 100
spring_pct_urban = (np.mean(wheel_rate_springs_urban) / np.mean(wheel_stiffness_total_urban)) * 100
combined_pct_urban = (k_combined_urban / np.mean(wheel_stiffness_total_urban)) * 100

print(f"  Off-road: Springs {spring_pct_offroad:.1f}%, Combined components {combined_pct_offroad:.1f}%")
print(f"  Urban: Springs {spring_pct_urban:.1f}%, Combined components {combined_pct_urban:.1f}%")

print(f"\nMotion ratio impact on springs:")
print(f"  Off-road: {motion_ratio_offroad}² = {motion_ratio_offroad**2:.3f} factor")
print(f"  Urban: {motion_ratio_urban}² = {motion_ratio_urban**2:.3f} factor")

print(f"\nSuspension characteristics:")
print(f"  Off-road: Softer springs + higher combined stiffness for controlled compliance")
print(f"  Urban: Stiffer springs + lower combined stiffness for handling balance")

print(f"\nTotal wheel stiffness breakdown:")
print(f"  Off-road average: {np.mean(wheel_rate_springs_offroad):.1f} (springs) + {k_combined_offroad} (combined) = {np.mean(wheel_stiffness_total_offroad):.1f} N/mm")
print(f"  Urban average: {np.mean(wheel_rate_springs_urban):.1f} (springs) + {k_combined_urban} (combined) = {np.mean(wheel_stiffness_total_urban):.1f} N/mm")