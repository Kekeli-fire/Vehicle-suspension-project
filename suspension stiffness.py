import numpy as np
import matplotlib.pyplot as plt

# Material Properties
CHROME_SILICON_PROPERTIES = {
    'shear_modulus': 80000,  # MPa (80 GPa)
    'yield_strength': 1200,  # MPa
    'name': 'Chrome Silicon Steel'
}

HIGH_TENSILE_PROPERTIES = {
    'shear_modulus': 80000,  # MPa (80 GPa)  
    'yield_strength': 800,   # MPa
    'name': 'High Tensile Steel'
}

def calculate_spring_stiffness(wire_diameter, coil_diameter, active_coils, shear_modulus):
    """
    Calculate spring stiffness using the formula:
    k = (G * d^4) / (8 * D^3 * n)
    
    Returns stiffness in N/mm
    """
    k = (shear_modulus * (wire_diameter ** 4)) / (8 * (coil_diameter ** 3) * active_coils)
    return k

def calculate_antiroll_stiffness(rod_diameter, bar_length, l1, l2, shear_modulus):
    """
    Calculate anti-roll bar stiffness considering lever arms:
    
    For anti-roll bar with lever arms:
    K_torsional = (π * d^4 * G) / (32 * L_effective)
    K_roll = K_torsional * (lever_arm_ratio)^2
    
    Where L_effective includes main bar + lever arm effects
    Returns stiffness in N/mm
    """
    # Convert lengths to mm for consistency
    bar_length_mm = bar_length * 1000 if bar_length < 10 else bar_length  # Handle if given in meters
    l1_mm = l1
    l2_mm = l2
    
    # Torsional stiffness of main bar
    J = (np.pi * (rod_diameter ** 4)) / 32  # Polar moment of inertia
    k_torsional = (shear_modulus * J) / bar_length_mm
    
    # Effective lever arm (distance from bar center to load application point)
    effective_arm = (l1_mm + l2_mm) / 2  # Average of inner and outer lever arms
    
    # Roll stiffness considering lever arm effect
    # Force at wheel creates moment = Force × effective_arm
    # Roll stiffness = (k_torsional × effective_arm^2) / effective_arm^2 = k_torsional
    # But considering the geometry and load path:
    k_roll = k_torsional * (effective_arm / 1000) ** 2  # Convert to N/mm, account for moment arm
    
    return k_roll

def analyze_suspension_system():
    """Complete analysis of both suspension systems"""
    
    print("="*80)
    print("VEHICLE SUSPENSION SYSTEM STIFFNESS ANALYSIS")
    print("="*80)
    
    # ===== OFF-ROAD APPLICATION =====
    print(f"\nOFF-ROAD APPLICATION ANALYSIS")
    print("-" * 50)
    
    # Spring parameters
    spring_wire_dia_or = 14.4  # mm
    spring_coil_dia_or = 120.0  # mm
    spring_coils_or = 8
    
    # Anti-roll bar parameters  
    arb_rod_dia_or = 28.6  # mm
    arb_bar_length_or = 1.20  # m (assuming this should be meters, not mm as stated)
    arb_l1_or = 600  # mm
    arb_l2_or = 400  # mm
    
    # Calculate spring stiffness
    k_spring_or = calculate_spring_stiffness(
        spring_wire_dia_or, spring_coil_dia_or, spring_coils_or, 
        CHROME_SILICON_PROPERTIES['shear_modulus']
    )
    
    # Calculate anti-roll bar stiffness
    k_arb_or = calculate_antiroll_stiffness(
        arb_rod_dia_or, arb_bar_length_or, arb_l1_or, arb_l2_or,
        HIGH_TENSILE_PROPERTIES['shear_modulus']
    )
    
    # Total stiffness (springs + anti-roll bar contribution)
    # Assuming 2 springs per axle and anti-roll bar acts across the axle
    k_total_or = (2 * k_spring_or) + k_arb_or
    
    print(f"Spring Configuration:")
    print(f"  • Wire Diameter: {spring_wire_dia_or} mm")
    print(f"  • Coil Diameter: {spring_coil_dia_or} mm") 
    print(f"  • Active Coils: {spring_coils_or}")
    print(f"  • Material: {CHROME_SILICON_PROPERTIES['name']}")
    print(f"  • Individual Spring Stiffness: {k_spring_or:.2f} N/mm")
    print(f"  • Two Springs Combined: {2 * k_spring_or:.2f} N/mm")
    
    print(f"\nAnti-Roll Bar Configuration:")
    print(f"  • Rod Diameter: {arb_rod_dia_or} mm")
    print(f"  • Bar Length: {arb_bar_length_or} m")
    print(f"  • Inner Lever Arm (l2): {arb_l2_or} mm")
    print(f"  • Outer Lever Arm (l1): {arb_l1_or} mm")
    print(f"  • Material: {HIGH_TENSILE_PROPERTIES['name']}")
    print(f"  • Anti-Roll Bar Stiffness: {k_arb_or:.2f} N/mm")
    
    print(f"\nTotal System Stiffness: {k_total_or:.2f} N/mm")
    
    # ===== URBAN APPLICATION =====
    print(f"\n\nURBAN APPLICATION ANALYSIS")
    print("-" * 50)
    
    # Spring parameters (same as off-road)
    spring_wire_dia_ur = 14.4  # mm
    spring_coil_dia_ur = 120.0  # mm
    spring_coils_ur = 8
    
    # Anti-roll bar parameters
    arb_rod_dia_ur = 21.0  # mm
    arb_bar_length_ur = 1.20  # m
    arb_l1_ur = 600  # mm
    arb_l2_ur = 400  # mm
    
    # Calculate spring stiffness (same as off-road)
    k_spring_ur = calculate_spring_stiffness(
        spring_wire_dia_ur, spring_coil_dia_ur, spring_coils_ur,
        CHROME_SILICON_PROPERTIES['shear_modulus']
    )
    
    # Calculate anti-roll bar stiffness
    k_arb_ur = calculate_antiroll_stiffness(
        arb_rod_dia_ur, arb_bar_length_ur, arb_l1_ur, arb_l2_ur,
        HIGH_TENSILE_PROPERTIES['shear_modulus']
    )
    
    # Total stiffness
    k_total_ur = (2 * k_spring_ur) + k_arb_ur
    
    print(f"Spring Configuration:")
    print(f"  • Wire Diameter: {spring_wire_dia_ur} mm")
    print(f"  • Coil Diameter: {spring_coil_dia_ur} mm")
    print(f"  • Active Coils: {spring_coils_ur}")
    print(f"  • Material: {CHROME_SILICON_PROPERTIES['name']}")
    print(f"  • Individual Spring Stiffness: {k_spring_ur:.2f} N/mm")
    print(f"  • Two Springs Combined: {2 * k_spring_ur:.2f} N/mm")
    
    print(f"\nAnti-Roll Bar Configuration:")
    print(f"  • Rod Diameter: {arb_rod_dia_ur} mm")
    print(f"  • Bar Length: {arb_bar_length_ur} m")
    print(f"  • Inner Lever Arm (l2): {arb_l2_ur} mm")
    print(f"  • Outer Lever Arm (l1): {arb_l1_ur} mm")
    print(f"  • Material: {HIGH_TENSILE_PROPERTIES['name']}")
    print(f"  • Anti-Roll Bar Stiffness: {k_arb_ur:.2f} N/mm")
    
    print(f"\nTotal System Stiffness: {k_total_ur:.2f} N/mm")
    
    # ===== COMPARISON ANALYSIS =====
    print(f"\n\nCOMPARATIVE ANALYSIS")
    print("=" * 50)
    
    # Stiffness ratios
    spring_ratio = k_spring_or / k_spring_ur if k_spring_ur != 0 else float('inf')
    arb_ratio = k_arb_or / k_arb_ur if k_arb_ur != 0 else float('inf')
    total_ratio = k_total_or / k_total_ur if k_total_ur != 0 else float('inf')
    
    print(f"Component Comparison:")
    print(f"  • Spring Stiffness Ratio (Off-road/Urban): {spring_ratio:.3f}")
    print(f"  • Anti-Roll Bar Ratio (Off-road/Urban): {arb_ratio:.3f}")
    print(f"  • Total System Ratio (Off-road/Urban): {total_ratio:.3f}")
    
    print(f"\nStiffness Breakdown:")
    print(f"Off-Road Application:")
    print(f"  • Springs: {2 * k_spring_or:.2f} N/mm ({(2 * k_spring_or / k_total_or) * 100:.1f}%)")
    print(f"  • Anti-Roll Bar: {k_arb_or:.2f} N/mm ({(k_arb_or / k_total_or) * 100:.1f}%)")
    print(f"  • Total: {k_total_or:.2f} N/mm")
    
    print(f"\nUrban Application:")
    print(f"  • Springs: {2 * k_spring_ur:.2f} N/mm ({(2 * k_spring_ur / k_total_ur) * 100:.1f}%)")
    print(f"  • Anti-Roll Bar: {k_arb_ur:.2f} N/mm ({(k_arb_ur / k_total_ur) * 100:.1f}%)")
    print(f"  • Total: {k_total_ur:.2f} N/mm")
    
    # Performance implications
    print(f"\nPERFORMANCE IMPLICATIONS:")
    if k_total_or > k_total_ur:
        print(f"• Off-road system is {((k_total_or/k_total_ur - 1) * 100):.1f}% stiffer than urban")
        print(f"• Off-road: Better for heavy loads and rough terrain")
        print(f"• Urban: Softer for comfort and ride quality")
    else:
        print(f"• Urban system is {((k_total_ur/k_total_or - 1) * 100):.1f}% stiffer than off-road")
        print(f"• Urban: Better handling and body control")
        print(f"• Off-road: More compliant for terrain following")
    
    # Anti-roll bar diameter effect
    arb_diameter_effect = (arb_rod_dia_or / arb_rod_dia_ur) ** 4
    print(f"\nAnti-Roll Bar Diameter Effect:")
    print(f"• Diameter ratio (Off-road/Urban): {arb_rod_dia_or/arb_rod_dia_ur:.2f}")
    print(f"• Stiffness scales with d^4, so theoretical ratio: {arb_diameter_effect:.2f}")
    print(f"• Actual ratio: {arb_ratio:.2f}")
    
    # Return data for plotting
    return {
        'off_road': {
            'spring': 2 * k_spring_or,
            'arb': k_arb_or,
            'total': k_total_or
        },
        'urban': {
            'spring': 2 * k_spring_ur,
            'arb': k_arb_ur,
            'total': k_total_ur
        }
    }

def plot_stiffness_comparison(data):
    """Create visualization of stiffness comparison"""
    
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 6))
    
    applications = ['Off-Road', 'Urban']
    spring_stiffness = [data['off_road']['spring'], data['urban']['spring']]
    arb_stiffness = [data['off_road']['arb'], data['urban']['arb']]
    total_stiffness = [data['off_road']['total'], data['urban']['total']]
    
    colors = ['#FF6B35', '#004E89']  # Orange for off-road, Blue for urban
    
    # Plot 1: Component Stiffness Comparison
    x = np.arange(len(applications))
    width = 0.35
    
    bars1 = ax1.bar(x - width/2, spring_stiffness, width, label='Springs', color=colors[0], alpha=0.8)
    bars2 = ax1.bar(x + width/2, arb_stiffness, width, label='Anti-Roll Bar', color=colors[1], alpha=0.8)
    
    ax1.set_xlabel('Application')
    ax1.set_ylabel('Stiffness (N/mm)')
    ax1.set_title('Component Stiffness Comparison', fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(applications)
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Add value labels on bars
    for bar in bars1:
        height = bar.get_height()
        ax1.annotate(f'{height:.1f}',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3), textcoords="offset points",
                    ha='center', va='bottom', fontsize=10)
    
    for bar in bars2:
        height = bar.get_height()
        ax1.annotate(f'{height:.1f}',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3), textcoords="offset points",
                    ha='center', va='bottom', fontsize=10)
    
    # Plot 2: Total Stiffness Comparison
    bars3 = ax2.bar(applications, total_stiffness, color=colors, alpha=0.8)
    ax2.set_xlabel('Application')
    ax2.set_ylabel('Total Stiffness (N/mm)')
    ax2.set_title('Total System Stiffness', fontweight='bold')
    ax2.grid(True, alpha=0.3)
    
    for i, bar in enumerate(bars3):
        height = bar.get_height()
        ax2.annotate(f'{height:.1f}',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3), textcoords="offset points",
                    ha='center', va='bottom', fontsize=12, fontweight='bold')
    
    # Plot 3: Stacked Stiffness Breakdown
    ax3.bar(applications, spring_stiffness, label='Springs', color=colors[0], alpha=0.8)
    ax3.bar(applications, arb_stiffness, bottom=spring_stiffness, label='Anti-Roll Bar', color=colors[1], alpha=0.8)
    
    ax3.set_xlabel('Application')
    ax3.set_ylabel('Stiffness (N/mm)')
    ax3.set_title('Stiffness Breakdown (Stacked)', fontweight='bold')
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    
    # Add percentage labels
    for i, app in enumerate(applications):
        total = total_stiffness[i]
        spring_pct = (spring_stiffness[i] / total) * 100
        arb_pct = (arb_stiffness[i] / total) * 100
        
        # Spring percentage
        ax3.annotate(f'{spring_pct:.1f}%',
                    xy=(i, spring_stiffness[i]/2),
                    ha='center', va='center', fontweight='bold', color='white')
        
        # ARB percentage  
        ax3.annotate(f'{arb_pct:.1f}%',
                    xy=(i, spring_stiffness[i] + arb_stiffness[i]/2),
                    ha='center', va='center', fontweight='bold', color='white')
    
    plt.tight_layout()
    plt.show()

# Main execution
if __name__ == "__main__":
    # Run the complete analysis
    stiffness_data = analyze_suspension_system()
    
    # Create visualizations
    plot_stiffness_comparison(stiffness_data)
    
    # # Additional engineering insights
    # print(f"\n\nENGINEERING INSIGHTS:")
    # print("=" * 50)
    
    # off_road_total = stiffness_data['off_road']['total']
    # urban_total = stiffness_data['urban']['total']
    
    # print(f"• Spring configurations are identical, so difference comes from anti-roll bars")
    # print(f"• Anti-roll bar rod diameter has d^4 effect on stiffness")
    # print(f"• Off-road uses 28.6mm rod vs Urban 21.0mm rod")
    # print(f"• Diameter ratio: {28.6/21.0:.2f}, Stiffness ratio: {(28.6/21.0)**4:.2f}")
    
    # if off_road_total > urban_total:
    #     print(f"• Off-road system provides {((off_road_total/urban_total - 1) * 100):.1f}% more stiffness")
    #     print(f"• This supports heavier loads and prevents excessive body roll on rough terrain")
    
    # print(f"• Both systems use 1200mm bar length with same lever arm geometry")
    # print(f"• Material properties are optimized for each application's demands")