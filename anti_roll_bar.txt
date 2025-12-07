import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Material Properties for High Tensile Steel
# High tensile steel provides excellent strength-to-weight ratio for anti-roll bars
MATERIAL_PROPERTIES = {
    'elastic_modulus': 210000,  # MPa (210 GPa for high tensile steel)
    'shear_modulus': 80000,     # MPa (80 GPa)
    'yield_strength': 800,      # MPa (typical for high tensile steel)
    'ultimate_strength': 950,   # MPa
    'density': 7850,            # kg/m³
    'name': 'High Tensile Steel'
}

def calculate_antiroll_stiffness(rod_diameter, bar_length, elastic_modulus, arm_length=0.25):
    """
    Calculate anti-roll bar stiffness using torsion formula:
    K = (π * d^4 * G) / (32 * L)
    
    Where:
    K = torsional stiffness (N⋅m/rad)
    d = rod diameter (mm)
    G = shear modulus (MPa) 
    L = effective length of torsion bar (mm)
    
    For anti-roll bar system stiffness:
    K_roll = K * (arm_length^2)
    """
    # Convert to consistent units (mm, MPa)
    d_mm = rod_diameter
    L_mm = bar_length * 1000  # convert m to mm
    
    # Torsional stiffness of the bar
    torsional_stiffness = (np.pi * (d_mm ** 4) * MATERIAL_PROPERTIES['shear_modulus']) / (32 * L_mm)
    
    # Anti-roll moment per unit roll angle (considering lever arm)
    arm_length_mm = arm_length * 1000  # convert to mm
    roll_stiffness = torsional_stiffness * (arm_length_mm ** 2) / 1000000  # N⋅m/rad
    
    return roll_stiffness, torsional_stiffness

def calculate_max_shear_stress(torque, rod_diameter):
    """
    Calculate maximum shear stress in the rod:
    τ = (16 * T) / (π * d^3)
    
    Where:
    τ = shear stress (MPa)
    T = applied torque (N⋅mm)
    d = rod diameter (mm)
    """
    return (16 * torque) / (np.pi * (rod_diameter ** 3))

def calculate_bar_weight(rod_diameter, bar_length, density):
    """Calculate anti-roll bar weight in kg"""
    # Approximate total length including arms and connections (add 40% to main length)
    total_length = bar_length * 1.4  # meters
    cross_section_area = np.pi * (rod_diameter / 2000) ** 2  # m²
    volume = cross_section_area * total_length  # m³
    return volume * density

def calculate_deflection_angle(torque, rod_diameter, bar_length, shear_modulus):
    """Calculate twist angle under applied torque"""
    # Convert length to mm
    L_mm = bar_length * 1000
    
    # Polar moment of inertia
    J = (np.pi * (rod_diameter ** 4)) / 32
    
    # Twist angle in radians
    theta = (torque * L_mm) / (shear_modulus * J)
    
    return np.degrees(theta)  # Convert to degrees

def evaluate_antiroll_performance(rod_diameter, bar_length, application_type):
    """Evaluate anti-roll bar performance for specific application"""
    
    roll_stiffness, torsional_stiffness = calculate_antiroll_stiffness(
        rod_diameter, bar_length, MATERIAL_PROPERTIES['elastic_modulus']
    )
    
    # Define requirements for different applications
    if application_type == 'off_road':
        target_roll_moment = 1500  # N⋅m (lower for articulation)
        max_roll_angle = 15        # degrees (more body roll acceptable)
        weight_factor = 0.6        # weight less critical
        durability_factor = 1.0    # durability very important
        flexibility_factor = 1.0   # need flexibility for terrain
    else:  # urban
        target_roll_moment = 2500  # N⋅m (higher for stability)
        max_roll_angle = 8         # degrees (less body roll desired)
        weight_factor = 1.0        # weight important for efficiency
        durability_factor = 0.8    # important but not critical
        flexibility_factor = 0.7   # less flexibility needed
    
    # Calculate roll angle under target moment
    roll_angle = np.degrees(target_roll_moment / roll_stiffness)
    
    # Calculate maximum shear stress
    max_stress = calculate_max_shear_stress(target_roll_moment * 1000, rod_diameter)  # Convert to N⋅mm
    
    # Calculate weight
    weight = calculate_bar_weight(rod_diameter, bar_length, MATERIAL_PROPERTIES['density'])
    
    # Safety factor
    safety_factor = MATERIAL_PROPERTIES['yield_strength'] / max_stress
    
    # Calculate twist angle for reference
    twist_angle = calculate_deflection_angle(
        target_roll_moment * 1000, rod_diameter, bar_length, MATERIAL_PROPERTIES['shear_modulus']
    )
    
    # Performance scoring (0-100)
    roll_angle_score = max(0, 100 - abs(roll_angle - max_roll_angle) * 8)
    stress_score = min(100, (safety_factor - 1.5) * 40)  # Minimum safety factor of 1.5
    weight_score = max(0, 100 - weight * 15)  # Lighter is better
    stiffness_score = min(100, (roll_stiffness / target_roll_moment) * 50)
    
    # Combined score with application-specific weighting
    total_score = (roll_angle_score * 0.3 + 
                  stress_score * durability_factor * 0.25 + 
                  weight_score * weight_factor * 0.2 +
                  stiffness_score * flexibility_factor * 0.25)
    
    return {
        'roll_stiffness': roll_stiffness,
        'torsional_stiffness': torsional_stiffness,
        'roll_angle': roll_angle,
        'max_stress': max_stress,
        'safety_factor': safety_factor,
        'weight': weight,
        'twist_angle': twist_angle,
        'score': total_score,
        'roll_angle_score': roll_angle_score,
        'stress_score': stress_score,
        'weight_score': weight_score,
        'stiffness_score': stiffness_score
    }

def optimize_antiroll_design():
    """Iterate through parameter ranges to find optimal designs"""
    
    # Parameter ranges
    rod_diameters = np.arange(21, 28.8, 0.2)    # 21-28.6mm in 0.2mm steps
    bar_lengths = np.arange(1.2, 1.65, 0.05)   # 1.2-1.6m in 0.05m steps
    
    results = []
    
    print("Analyzing anti-roll bar designs...")
    print("=" * 80)
    
    for application in ['off_road', 'urban']:
        print(f"\n{application.upper().replace('_', ' ')} APPLICATION ANALYSIS")
        print("-" * 50)
        
        best_score = 0
        best_design = None
        
        for rd in rod_diameters:
            for bl in bar_lengths:
                performance = evaluate_antiroll_performance(rd, bl, application)
                
                # Calculate slenderness ratio for structural check
                slenderness_ratio = (bl * 1000) / rd  # L/d ratio
                
                # Skip designs that are too slender (buckling risk)
                if slenderness_ratio > 80:
                    continue
                
                result = {
                    'application': application,
                    'rod_diameter': rd,
                    'bar_length': bl,
                    'slenderness_ratio': slenderness_ratio,
                    **performance
                }
                
                results.append(result)
                
                # Track best design for this application
                if performance['score'] > best_score:
                    best_score = performance['score']
                    best_design = result
        
        # Display best design for this application
        if best_design:
            print(f"OPTIMAL DESIGN:")
            print(f"Rod Diameter: {best_design['rod_diameter']:.1f} mm")
            print(f"Bar Length: {best_design['bar_length']:.2f} m")
            print(f"Slenderness Ratio (L/d): {best_design['slenderness_ratio']:.1f}")
            print(f"Roll Stiffness: {best_design['roll_stiffness']:.0f} N⋅m/rad")
            print(f"Roll Angle: {best_design['roll_angle']:.1f}°")
            print(f"Max Stress: {best_design['max_stress']:.0f} MPa")
            print(f"Safety Factor: {best_design['safety_factor']:.2f}")
            print(f"Weight: {best_design['weight']:.2f} kg")
            print(f"Twist Angle: {best_design['twist_angle']:.2f}°")
            print(f"Performance Score: {best_design['score']:.1f}/100")
    
    return pd.DataFrame(results)

def plot_analysis(df):
    """Create visualization plots"""
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('Anti-Roll Bar Design Analysis - High Tensile Steel', fontsize=16, fontweight='bold')
    
    # Plot 1: Roll Stiffness vs Rod Diameter
    for app in ['off_road', 'urban']:
        app_data = df[df['application'] == app]
        axes[0,0].scatter(app_data['rod_diameter'], app_data['roll_stiffness'], 
                         alpha=0.6, label=app.replace('_', ' ').title(), s=30)
    axes[0,0].set_xlabel('Rod Diameter (mm)')
    axes[0,0].set_ylabel('Roll Stiffness (N⋅m/rad)')
    axes[0,0].set_title('Roll Stiffness vs Rod Diameter')
    axes[0,0].legend()
    axes[0,0].grid(True, alpha=0.3)
    
    # Plot 2: Safety Factor vs Performance Score
    for app in ['off_road', 'urban']:
        app_data = df[df['application'] == app]
        axes[0,1].scatter(app_data['safety_factor'], app_data['score'], 
                         alpha=0.6, label=app.replace('_', ' ').title(), s=30)
    axes[0,1].set_xlabel('Safety Factor')
    axes[0,1].set_ylabel('Performance Score')
    axes[0,1].set_title('Safety Factor vs Performance Score')
    axes[0,1].legend()
    axes[0,1].grid(True, alpha=0.3)
    
    # Plot 3: Weight vs Bar Length
    for app in ['off_road', 'urban']:
        app_data = df[df['application'] == app]
        axes[0,2].scatter(app_data['bar_length'], app_data['weight'], 
                         alpha=0.6, label=app.replace('_', ' ').title(), s=30)
    axes[0,2].set_xlabel('Bar Length (m)')
    axes[0,2].set_ylabel('Weight (kg)')
    axes[0,2].set_title('Weight vs Bar Length')
    axes[0,2].legend()
    axes[0,2].grid(True, alpha=0.3)
    
    # Plot 4: Roll Angle vs Roll Stiffness
    for app in ['off_road', 'urban']:
        app_data = df[df['application'] == app]
        axes[1,0].scatter(app_data['roll_stiffness'], app_data['roll_angle'], 
                         alpha=0.6, label=app.replace('_', ' ').title(), s=30)
    axes[1,0].set_xlabel('Roll Stiffness (N⋅m/rad)')
    axes[1,0].set_ylabel('Roll Angle (degrees)')
    axes[1,0].set_title('Roll Angle vs Roll Stiffness')
    axes[1,0].legend()
    axes[1,0].grid(True, alpha=0.3)
    
    # Plot 5: Slenderness Ratio vs Max Stress
    for app in ['off_road', 'urban']:
        app_data = df[df['application'] == app]
        axes[1,1].scatter(app_data['slenderness_ratio'], app_data['max_stress'], 
                         alpha=0.6, label=app.replace('_', ' ').title(), s=30)
    axes[1,1].set_xlabel('Slenderness Ratio (L/d)')
    axes[1,1].set_ylabel('Max Stress (MPa)')
    axes[1,1].set_title('Slenderness Ratio vs Max Stress')
    axes[1,1].legend()
    axes[1,1].grid(True, alpha=0.3)
    
    # Plot 6: 3D Performance Map
    ax = axes[1,2]
    for app in ['off_road', 'urban']:
        app_data = df[df['application'] == app]
        scatter = ax.scatter(app_data['rod_diameter'], app_data['bar_length'], 
                           c=app_data['score'], alpha=0.7, 
                           label=app.replace('_', ' ').title(), s=50)
    ax.set_xlabel('Rod Diameter (mm)')
    ax.set_ylabel('Bar Length (m)')
    ax.set_title('Performance Score Heat Map')
    plt.colorbar(scatter, ax=ax, label='Performance Score')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

def generate_design_summary(df):
    """Generate summary of top designs"""
    print("\n" + "="*80)
    print("TOP 3 ANTI-ROLL BAR DESIGNS FOR EACH APPLICATION")
    print("="*80)
    
    for app in ['off_road', 'urban']:
        print(f"\n{app.upper().replace('_', ' ')} APPLICATION - TOP 3 DESIGNS:")
        print("-" * 70)
        
        app_data = df[df['application'] == app].nlargest(3, 'score')
        
        for i, (_, design) in enumerate(app_data.iterrows(), 1):
            print(f"\nRank {i}:")
            print(f"  Rod Ø: {design['rod_diameter']:.1f}mm | "
                  f"Length: {design['bar_length']:.2f}m | "
                  f"L/d Ratio: {design['slenderness_ratio']:.1f}")
            print(f"  Stiffness: {design['roll_stiffness']:.0f} N⋅m/rad | "
                  f"Roll Angle: {design['roll_angle']:.1f}° | "
                  f"Weight: {design['weight']:.2f}kg")
            print(f"  Max Stress: {design['max_stress']:.0f} MPa | "
                  f"Safety Factor: {design['safety_factor']:.2f} | "
                  f"Score: {design['score']:.1f}/100")

def generate_engineering_report(df):
    """Generate detailed engineering analysis"""
    print("\n" + "="*80)
    print("ENGINEERING ANALYSIS SUMMARY")
    print("="*80)
    
    for app in ['off_road', 'urban']:
        app_data = df[df['application'] == app]
        best_design = app_data.loc[app_data['score'].idxmax()]
        
        print(f"\n{app.upper().replace('_', ' ')} APPLICATION - DETAILED ANALYSIS:")
        print("-" * 60)
        
        print(f"Optimal Configuration:")
        print(f"  • Rod Diameter: {best_design['rod_diameter']:.1f} mm")
        print(f"  • Bar Length: {best_design['bar_length']:.2f} m")
        print(f"  • Material: {MATERIAL_PROPERTIES['name']}")
        
        print(f"\nPerformance Characteristics:")
        print(f"  • Roll Stiffness: {best_design['roll_stiffness']:.0f} N⋅m/rad")
        print(f"  • Torsional Stiffness: {best_design['torsional_stiffness']:.0f} N⋅m/rad")
        print(f"  • Roll Angle under Load: {best_design['roll_angle']:.1f}°")
        print(f"  • Twist Angle: {best_design['twist_angle']:.2f}°")
        
        print(f"\nStructural Analysis:")
        print(f"  • Maximum Stress: {best_design['max_stress']:.0f} MPa")
        print(f"  • Safety Factor: {best_design['safety_factor']:.2f}")
        print(f"  • Slenderness Ratio: {best_design['slenderness_ratio']:.1f}")
        
        print(f"\nPhysical Properties:")
        print(f"  • Weight: {best_design['weight']:.2f} kg")
        print(f"  • Cross-sectional Area: {np.pi * (best_design['rod_diameter']/2)**2:.1f} mm²")
        
        # Application-specific comments
        if app == 'off_road':
            print(f"\nOff-Road Suitability:")
            print(f"  • Moderate stiffness allows wheel articulation")
            print(f"  • High safety factor for durability")
            print(f"  • Adequate flexibility for rough terrain")
        else:
            print(f"\nUrban Suitability:")
            print(f"  • High stiffness reduces body roll")
            print(f"  • Optimized weight for fuel efficiency")
            print(f"  • Precise handling characteristics")

# Main execution
if __name__ == "__main__":
    print("VEHICLE ANTI-ROLL BAR DESIGN OPTIMIZATION")
    print("Material: High Tensile Steel")
    print("Rod Diameter Range: 21-28.6 mm")
    print("Bar Length Range: 1.2-1.6 m")
    print("="*80)
    
    # Run optimization
    results_df = optimize_antiroll_design()
    
    # Generate summaries
    generate_design_summary(results_df)
    generate_engineering_report(results_df)
    
    # Create plots
    plot_analysis(results_df)
    
    # Statistical summary
    print(f"\nSTATISTICAL SUMMARY:")
    print(f"Total Designs Analyzed: {len(results_df)}")
    print(f"Material: {MATERIAL_PROPERTIES['name']}")
    print(f"Elastic Modulus: {MATERIAL_PROPERTIES['elastic_modulus']:,} MPa")
    print(f"Shear Modulus: {MATERIAL_PROPERTIES['shear_modulus']:,} MPa")
    print(f"Yield Strength: {MATERIAL_PROPERTIES['yield_strength']:,} MPa")
    
    # Performance statistics by application
    for app in ['off_road', 'urban']:
        app_data = results_df[results_df['application'] == app]
        print(f"\n{app.replace('_', ' ').title()} Application Statistics:")
        print(f"  Average Performance Score: {app_data['score'].mean():.1f}")
        print(f"  Best Performance Score: {app_data['score'].max():.1f}")
        print(f"  Average Roll Stiffness: {app_data['roll_stiffness'].mean():.0f} N⋅m/rad")
        print(f"  Average Weight: {app_data['weight'].mean():.2f} kg")