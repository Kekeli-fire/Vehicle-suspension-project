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
    """Evaluate spring performance for specific application with stiffness targeting"""
    k = calculate_spring_rate(wire_d, coil_d, n_coils, MATERIAL_PROPERTIES['shear_modulus'])
    
    # Define application-specific requirements
    if application_type == 'off_road':
        target_load = 8000  # N (higher load for off-road vehicles)
        max_deflection = 100  # mm (more suspension travel needed)
        target_spring_rate = 20  # N/mm (LOW STIFFNESS for comfort on rough terrain)
        spring_rate_tolerance = 15  # N/mm (acceptable range around target)
        weight_factor = 0.6  # weight less critical
        durability_factor = 1.2  # durability very important
        comfort_factor = 1.0  # comfort important for off-road
    else:  # urban
        target_load = 5000  # N (typical urban vehicle load)
        max_deflection = 70  # mm (comfort-oriented but controlled)
        target_spring_rate = 30  # N/mm (MODERATE STIFFNESS for handling and comfort balance)
        spring_rate_tolerance = 25  # N/mm (tighter tolerance for urban driving)
        weight_factor = 1.0  # weight more important for fuel economy
        durability_factor = 0.9  # important but not as critical as off-road
        comfort_factor = 0.8  # balanced with handling
    
    # Calculate deflection under target load
    deflection = target_load / k
    
    # Calculate stress under target load
    max_stress = calculate_max_shear_stress(target_load, wire_d, coil_d)
    
    # Calculate spring weight
    weight = calculate_spring_weight(wire_d, coil_d, n_coils, MATERIAL_PROPERTIES['density'])
    
    # Safety factor (stress vs yield strength)
    safety_factor = MATERIAL_PROPERTIES['yield_strength'] / max_stress
    
    # IMPROVED SCORING SYSTEM
    # 1. Spring Rate Score (most important - targets specific stiffness)
    spring_rate_deviation = abs(k - target_spring_rate)
    if spring_rate_deviation <= spring_rate_tolerance:
        spring_rate_score = 100 - (spring_rate_deviation / spring_rate_tolerance) * 30
    else:
        # Heavier penalty for being outside tolerance
        spring_rate_score = max(0, 70 - (spring_rate_deviation - spring_rate_tolerance) * 2)
    
    # 2. Deflection Score (should be within reasonable range)
    deflection_score = max(0, 100 - abs(deflection - max_deflection) * 1.5)
    
    # 3. Stress/Safety Score (higher safety factor is better)
    if safety_factor >= 2.0:
        stress_score = 100
    elif safety_factor >= 1.5:
        stress_score = 70 + (safety_factor - 1.5) * 60
    else:
        stress_score = max(0, safety_factor * 35)  # Penalty for low safety factor
    
    # 4. Weight Score (lighter is better, but not at expense of performance)
    weight_score = max(0, 100 - weight * 15)
    
    # 5. Manufacturability Score (based on spring index)
    spring_index = coil_d / wire_d
    if 6 <= spring_index <= 10:
        manufacturability_score = 100
    elif 4 <= spring_index < 6 or 10 < spring_index <= 12:
        manufacturability_score = 80
    else:
        manufacturability_score = 40
    
    # WEIGHTED TOTAL SCORE with application-specific emphasis
    total_score = (spring_rate_score * 0.35 +           # Primary factor - target stiffness
                  deflection_score * comfort_factor * 0.25 +  # Comfort/travel
                  stress_score * durability_factor * 0.25 +   # Durability
                  weight_score * weight_factor * 0.10 +       # Weight efficiency
                  manufacturability_score * 0.05)            # Manufacturing ease
    
    return {
        'spring_rate': k,
        'target_spring_rate': target_spring_rate,
        'deflection': deflection,
        'max_stress': max_stress,
        'safety_factor': safety_factor,
        'weight': weight,
        'spring_index': spring_index,
        'score': total_score,
        'spring_rate_score': spring_rate_score,
        'deflection_score': deflection_score,
        'stress_score': stress_score,
        'weight_score': weight_score,
        'manufacturability_score': manufacturability_score
    }

def optimize_spring_design():
    """Iterate through parameter ranges to find optimal designs"""
    
    # EXPANDED parameter ranges for better stiffness control
    wire_diameters = np.arange(10, 16, 0.3)       # Wider range: 10-15.7mm
    coil_diameters = np.arange(110, 170, 5)       # Wider range: 110-165mm
    active_coils = np.arange(6, 15, 1)            # More coils for lower stiffness: 6-14
    
    results = []
    
    print("Analyzing spring designs with stiffness targeting...")
    print("=" * 80)
    
    for application in ['off_road', 'urban']:
        print(f"\n{application.upper().replace('_', ' ')} APPLICATION ANALYSIS")
        if application == 'off_road':
            print("Target: LOW STIFFNESS (~50 N/mm) for comfort on rough terrain")
        else:
            print("Target: MODERATE STIFFNESS (~80 N/mm) for balanced handling and comfort")
        print("-" * 60)
        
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
            print(f"Spring Rate: {best_design['spring_rate']:.1f} N/mm (Target: {best_design['target_spring_rate']:.1f} N/mm)")
            print(f"Max Deflection: {best_design['deflection']:.1f} mm")
            print(f"Max Stress: {best_design['max_stress']:.0f} MPa")
            print(f"Safety Factor: {best_design['safety_factor']:.2f}")
            print(f"Weight: {best_design['weight']:.2f} kg")
            print(f"Performance Score: {best_design['score']:.1f}/100")
            
            # Show stiffness classification
            stiffness_rating = "LOW" if best_design['spring_rate'] < 40  else "MODERATE" if best_design['spring_rate'] < 50 else "HIGH"
            print(f"Stiffness Rating: {stiffness_rating}")
    
    return pd.DataFrame(results)
def plot_analysis(df):
    #Create visualization plots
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
    
    # Plot 2: Performance Score vs Performance Score
    for app in ['off_road', 'urban']:
        app_data = df[df['application'] == app]
        axes[0,1].scatter(app_data['score'], app_data['safety_factor'], 
                         alpha=0.6, label=app.replace('_', ' ').title())
    axes[0,1].set_xlabel('Performance Score')
    axes[0,1].set_ylabel('Safety Factor')
    axes[0,1].set_title('Performance Score vs Safety Factor')
    axes[0,1].legend()
    axes[0,1].grid(True, alpha=0.3)
    
    # Plot 3: Spring Rate vs Coil Diameter
    for app in ['off_road', 'urban']:
        app_data = df[df['application'] == app]
        axes[1,0].scatter(app_data['coil_diameter'], app_data['spring_rate'], 
                         alpha=0.6, label=app.replace('_', ' ').title())
    axes[1,0].set_xlabel('Coil Diameter (mm)')
    axes[1,0].set_ylabel('Spring Rate (N/mm)')
    axes[1,0].set_title('Spring Rate vs Coil Diameter')
    axes[1,0].legend()
    axes[1,0].grid(True, alpha=0.3)
    
    # Plot 4: Spring Rate vs Number of Active coils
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
    """Generate summary of top designs with stiffness analysis"""
    print("\n" + "="*80)
    print("TOP 5 DESIGNS FOR EACH APPLICATION (STIFFNESS-OPTIMIZED)")
    print("="*80)
    
    for app in ['off_road', 'urban']:
        target_rate = 50 if app == 'off_road' else 80
        stiffness_type = "LOW STIFFNESS" if app == 'off_road' else "MODERATE STIFFNESS"
        
        print(f"\n{app.upper().replace('_', ' ')} APPLICATION - {stiffness_type} (Target: {target_rate} N/mm):")
        print("-" * 70)
        
        app_data = df[df['application'] == app].nlargest(3, 'score')
        
        for i, (_, design) in enumerate(app_data.iterrows(), 1):
            deviation = abs(design['spring_rate'] - target_rate)
            stiffness_rating = "LOW" if design['spring_rate'] < 70 else "MODERATE" if design['spring_rate'] < 100 else "HIGH"
            
            print(f"\nRank {i}:STIFFNESS")
            print(f"  Dimensions: Wire Ø{design['wire_diameter']:.1f}mm | "
                  f"Coil Ø{design['coil_diameter']:.1f}mm | "
                  f"{design['active_coils']:.0f} coils")
            print(f"  Spring Rate: {design['spring_rate']:.1f} N/mm "
                  f"(deviation: {deviation:.1f} N/mm from target)")
            print(f"  Performance: Deflection {design['deflection']:.1f}mm | "
                  f"Weight {design['weight']:.2f}kg | "
                  f"Safety Factor {design['safety_factor']:.2f}")
            print(f"  Score: {design['score']:.1f}/100")


        


# Main execution
if __name__ == "__main__":
    print("VEHICLE SPRING DESIGN OPTIMIZATION")
    print("Material: Chrome Silicon Steel")
    print("Stiffness-Targeted Design Approach")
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
    
    # Summary statistics
    off_road_data = results_df[results_df['application'] == 'off_road']
    urban_data = results_df[results_df['application'] == 'urban']
    
