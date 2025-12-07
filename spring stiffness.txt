import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Material Properties for Chrome Silicon Steel
# Chrome Silicon is excellent for springs due to high strength and fatigue resistance
MATERIAL_PROPERTIES = {
    'shear_modulus': 80000,  # MPa (80 GPa for Chrome Silicon Steel)
    'yield_strength': 1200,  # MPa (typical for high-grade chrome silicon)
    'density': 7850,  # kg/m³
    'name': 'Chrome Silicon Steel'
}

def calculate_spring_rate(wire_diameter, coil_diameter, active_coils, shear_modulus):
    """
    Calculate spring rate using the formula:
    k = (G * d^4) / (8 * D^3 * n)
    
    Where:
    k = spring rate (N/mm)
    G = shear modulus (MPa)
    d = wire diameter (mm)
    D = coil diameter (mm)
    n = number of active coils
    """
    return (shear_modulus * (wire_diameter ** 4)) / (8 * (coil_diameter ** 3) * active_coils)

def calculate_max_shear_stress(force, wire_diameter, coil_diameter):
    """
    Calculate maximum shear stress in the spring wire
    τ = (8 * F * D * K) / (π * d^3)
    where K is the Wahl correction factor
    """
    spring_index = coil_diameter / wire_diameter
    wahl_factor = (4 * spring_index - 1) / (4 * spring_index - 4) + 0.615 / spring_index
    
    return (8 * force * coil_diameter * wahl_factor) / (np.pi * (wire_diameter ** 3))

def calculate_spring_weight(wire_diameter, coil_diameter, active_coils, density):
    """Calculate approximate spring weight in kg"""
    wire_length = np.pi * coil_diameter * (active_coils + 2)  # +2 for end coils
    wire_volume = (np.pi * (wire_diameter/2)**2) * wire_length / 1000000  # m³
    return wire_volume * density

def evaluate_spring_performance(wire_d, coil_d, n_coils, application_type):
    """Evaluate spring performance for specific application"""
    k = calculate_spring_rate(wire_d, coil_d, n_coils, MATERIAL_PROPERTIES['shear_modulus'])
    
    # Define load requirements for different applications
    if application_type == 'off_road':
        target_load = 8000  # N (higher load for off-road vehicles)
        max_deflection = 80  # mm (more suspension travel needed)
        weight_factor = 0.7  # weight less critical
        durability_factor = 1.0  # durability very important
    else:  # urban
        target_load = 5000  # N (typical urban vehicle load)
        max_deflection = 60  # mm (comfort-oriented)
        weight_factor = 1.0  # weight more important for fuel economy
        durability_factor = 0.8  # still important but not critical
    
    # Calculate deflection under target load
    deflection = target_load / k
    
    # Calculate stress under target load
    max_stress = calculate_max_shear_stress(target_load, wire_d, coil_d)
    
    # Calculate spring weight
    weight = calculate_spring_weight(wire_d, coil_d, n_coils, MATERIAL_PROPERTIES['density'])
    
    # Safety factor (stress vs yield strength)
    safety_factor = MATERIAL_PROPERTIES['yield_strength'] / max_stress
    
    # Performance scoring (0-100)
    deflection_score = max(0, 100 - abs(deflection - max_deflection) * 2)
    stress_score = min(100, (safety_factor - 1) * 50)  # Better score for higher safety factor
    weight_score = max(0, 100 - weight * 20)  # Lighter is better
    
    # Combined score with application-specific weighting
    total_score = (deflection_score * 0.4 + 
                  stress_score * durability_factor * 0.4 + 
                  weight_score * weight_factor * 0.2)
    
    return {
        'spring_rate': k,
        'deflection': deflection,
        'max_stress': max_stress,
        'safety_factor': safety_factor,
        'weight': weight,
        'score': total_score,
        'deflection_score': deflection_score,
        'stress_score': stress_score,
        'weight_score': weight_score
    }

def optimize_spring_design():
    """Iterate through parameter ranges to find optimal designs"""
    
    # Parameter ranges
    wire_diameters = np.arange(12, 14.5, 0.2)  # 12-14mm in 0.2mm steps
    coil_diameters = np.arange(120, 155, 5)    # 120-150mm in 5mm steps
    active_coils = np.arange(8, 13, 1)         # 8-12 coils
    
    results = []
    
    print("Analyzing spring designs...")
    print("=" * 80)
    
    for application in ['off_road', 'urban']:
        print(f"\n{application.upper().replace('_', ' ')} APPLICATION ANALYSIS")
        print("-" * 50)
        
        best_score = 0
        best_design = None
        
        for wd in wire_diameters:
            for cd in coil_diameters:
                for nc in active_coils:
                    # Calculate spring index (should be between 4-12 for good design)
                    spring_index = cd / wd
                    if spring_index < 4 or spring_index > 12:
                        continue
                    
                    performance = evaluate_spring_performance(wd, cd, nc, application)
                    
                    result = {
                        'application': application,
                        'wire_diameter': wd,
                        'coil_diameter': cd,
                        'active_coils': nc,
                        'spring_index': spring_index,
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
            print(f"Wire Diameter: {best_design['wire_diameter']:.1f} mm")
            print(f"Coil Diameter: {best_design['coil_diameter']:.1f} mm")
            print(f"Active Coils: {best_design['active_coils']:.0f}")
            print(f"Spring Index: {best_design['spring_index']:.1f}")
            print(f"Spring Rate: {best_design['spring_rate']:.1f} N/mm")
            print(f"Max Deflection: {best_design['deflection']:.1f} mm")
            print(f"Max Stress: {best_design['max_stress']:.0f} MPa")
            print(f"Safety Factor: {best_design['safety_factor']:.2f}")
            print(f"Weight: {best_design['weight']:.2f} kg")
            print(f"Performance Score: {best_design['score']:.1f}/100")
    
    return pd.DataFrame(results)

def plot_analysis(df):
    """Create visualization plots"""
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('Spring Design Analysis - Chrome Silicon Steel', fontsize=16, fontweight='bold')
    
    # Plot 1: Spring Rate vs Wire Diameter
    for app in ['off_road', 'urban']:
        app_data = df[df['application'] == app]
        axes[0,0].scatter(app_data['wire_diameter'], app_data['spring_rate'], 
                         alpha=0.6, label=app.replace('_', ' ').title())
    axes[0,0].set_xlabel('Wire Diameter (mm)')
    axes[0,0].set_ylabel('Spring Rate (N/mm)')
    axes[0,0].set_title('Spring Rate vs Wire Diameter')
    axes[0,0].legend()
    axes[0,0].grid(True, alpha=0.3)
    
    # Plot 2: Safety Factor vs Performance Score
    for app in ['off_road', 'urban']:
        app_data = df[df['application'] == app]
        axes[0,1].scatter(app_data['safety_factor'], app_data['score'], 
                         alpha=0.6, label=app.replace('_', ' ').title())
    axes[0,1].set_xlabel('Safety Factor')
    axes[0,1].set_ylabel('Performance Score')
    axes[0,1].set_title('Safety Factor vs Performance Score')
    axes[0,1].legend()
    axes[0,1].grid(True, alpha=0.3)
    
    # Plot 3: Weight vs Coil Diameter
    for app in ['off_road', 'urban']:
        app_data = df[df['application'] == app]
        axes[1,0].scatter(app_data['coil_diameter'], app_data['spring_rate'], 
                         alpha=0.6, label=app.replace('_', ' ').title())
    axes[1,0].set_xlabel('Coil Diameter (mm)')
    axes[1,0].set_ylabel('Spring Rate (N/mm)')
    axes[1,0].set_title('Spring Rate vs Coil Diameter')
    axes[1,0].legend()
    axes[1,0].grid(True, alpha=0.3)
    
    # Plot 4: Spring Index vs Max Stress
    for app in ['off_road', 'urban']:
        app_data = df[df['application'] == app]
        axes[1,1].scatter(app_data['active_coils'], app_data['spring_rate'], 
                         alpha=0.6, label=app.replace('_', ' ').title())
    axes[1,1].set_xlabel('Number of Active Coils')
    axes[1,1].set_ylabel('Spring Rate')
    axes[1,1].set_title('Spring Rate vs Number of Active coils')
    axes[1,1].legend()
    axes[1,1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

def generate_design_summary(df):
    """Generate summary of top designs"""
    print("\n" + "="*80)
    print("TOP 3 DESIGNS FOR EACH APPLICATION")
    print("="*80)
    
    for app in ['off_road', 'urban']:
        print(f"\n{app.upper().replace('_', ' ')} APPLICATION - TOP 3 DESIGNS:")
        print("-" * 60)
        
        app_data = df[df['application'] == app].nlargest(3, 'score')
        
        for i, (_, design) in enumerate(app_data.iterrows(), 1):
            print(f"\nRank {i}:")
            print(f"  Wire Ø: {design['wire_diameter']:.1f}mm | "
                  f"Coil Ø: {design['coil_diameter']:.1f}mm | "
                  f"Coils: {design['active_coils']:.0f}")
            print(f"  Rate: {design['spring_rate']:.1f} N/mm | "
                  f"Deflection: {design['deflection']:.1f}mm | "
                  f"Weight: {design['weight']:.2f}kg")
            print(f"  Safety Factor: {design['safety_factor']:.2f} | "
                  f"Score: {design['score']:.1f}/100")

# Main execution
if __name__ == "__main__":
    print("VEHICLE SPRING DESIGN OPTIMIZATION")
    print("Material: Chrome Silicon Steel")
    print("="*80)
    
    # Run optimization
    results_df = optimize_spring_design()
    
    # Generate summary
    generate_design_summary(results_df)
    
    # Create plots
    plot_analysis(results_df)
    
    # Additional analysis
    print(f"\nTOTAL DESIGNS ANALYZED: {len(results_df)}")
    print(f"Material: {MATERIAL_PROPERTIES['name']}")
    print(f"Shear Modulus: {MATERIAL_PROPERTIES['shear_modulus']:,} MPa")
    print(f"Yield Strength: {MATERIAL_PROPERTIES['yield_strength']:,} MPa")