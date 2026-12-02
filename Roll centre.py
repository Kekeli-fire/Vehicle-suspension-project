import math
import numpy as np

class SuspensionRollCalculator:
    def __init__(self):
        """
        Initialize the suspension roll angle calculator
        """
    def calculate_roll_angle_basic(self, lateral_acceleration, track_width, 
                                 spring_rate, roll_center_height, sprung_mass):
        """
        Calculate roll angle using basic suspension geometry
        
        Parameters:
        - lateral_acceleration: Lateral acceleration in g's
        - track_width: Distance between wheel centers (m)
        - spring_rate: Combined spring rate at wheels (N/m)
        - roll_center_height: Height of roll center above ground (m)
        - sprung_mass: Mass supported by springs (kg)
        
        Returns:
        - roll_angle: Roll angle in degrees
        """
        g = 9.81  # gravitational acceleration
        
        # Calculate lateral force
        lateral_force = sprung_mass * lateral_acceleration * g
        
        # Calculate roll moment about roll center
        roll_moment = lateral_force * roll_center_height
        
        # Calculate roll stiffness (simplified)
        roll_stiffness = spring_rate * (track_width ** 2) / 4
        
        # Calculate roll angle in radians
        roll_angle_rad = roll_moment / roll_stiffness
        
        # Convert to degrees
        roll_angle_deg = math.degrees(roll_angle_rad)
        
        return roll_angle_deg
    
    def calculate_roll_angle_advanced(self, lateral_acceleration, front_track, rear_track,
                                    front_spring_rate, rear_spring_rate, front_arb_rate, rear_arb_rate,
                                    front_roll_center_height, rear_roll_center_height,
                                    wheelbase, cg_height, sprung_mass, front_weight_dist):
        """
        Advanced roll angle calculation considering front/rear suspension differences
        
        Parameters:
        - lateral_acceleration: Lateral acceleration in g's
        - front_track: Front track width (m)
        - rear_track: Rear track width (m)
        - front_spring_rate: Front spring rate per wheel (N/m)
        - rear_spring_rate: Rear spring rate per wheel (N/m)
        - front_arb_rate: Front anti-roll bar rate (N·m/rad)
        - rear_arb_rate: Rear anti-roll bar rate (N·m/rad)
        - front_roll_center_height: Front roll center height (m)
        - rear_roll_center_height: Rear roll center height (m)
        - wheelbase: Distance between front and rear axles (m)
        - cg_height: Center of gravity height (m)
        - sprung_mass: Total sprung mass (kg)
        - front_weight_dist: Front weight distribution (0.0 to 1.0)
        
        Returns:
        - roll_angle: Roll angle in degrees
        - front_roll_moment: Roll moment at front axle (N·m)
        - rear_roll_moment: Roll moment at rear axle (N·m)
        """
        g = 9.81
        
        # Calculate roll center height (weighted average)
        roll_center_height = (front_roll_center_height * front_weight_dist + 
                            rear_roll_center_height * (1 - front_weight_dist))
        
        # Calculate lateral force
        lateral_force = sprung_mass * lateral_acceleration * g
        
        # Calculate roll stiffness for front and rear
        front_roll_stiffness = (2 * front_spring_rate * (front_track ** 2) / 4) + front_arb_rate
        rear_roll_stiffness = (2 * rear_spring_rate * (rear_track ** 2) / 4) + rear_arb_rate
        
        # Total roll stiffness
        total_roll_stiffness = front_roll_stiffness + rear_roll_stiffness
        
        # Calculate total roll moment
        total_roll_moment = lateral_force * (cg_height - roll_center_height)
        
        # Calculate roll angle
        roll_angle_rad = total_roll_moment / total_roll_stiffness
        roll_angle_deg = math.degrees(roll_angle_rad)
        
        # Calculate roll moment distribution
        front_roll_moment = total_roll_moment * (front_roll_stiffness / total_roll_stiffness)
        rear_roll_moment = total_roll_moment * (rear_roll_stiffness / total_roll_stiffness)
        
        return roll_angle_deg, front_roll_moment, rear_roll_moment
    
    def calculate_roll_gradient(self, track_width, spring_rate, roll_center_height, 
                              cg_height, sprung_mass, arb_rate=0):
        """
        Calculate roll gradient (roll angle per g of lateral acceleration)
        
        Parameters:
        - track_width: Track width (m)
        - spring_rate: Combined spring rate (N/m)
        - roll_center_height: Roll center height (m)
        - cg_height: Center of gravity height (m)
        - sprung_mass: Sprung mass (kg)
        - arb_rate: Anti-roll bar rate (N·m/rad), default 0
        
        Returns:
        - roll_gradient: Roll gradient in degrees per g
        """
        g = 9.81
        
        # Calculate roll stiffness
        roll_stiffness = spring_rate * (track_width ** 2) / 4 + arb_rate
        
        # Calculate roll gradient
        roll_gradient_rad_per_g = (sprung_mass * g * (cg_height - roll_center_height)) / roll_stiffness
        roll_gradient_deg_per_g = math.degrees(roll_gradient_rad_per_g)
        
        return roll_gradient_deg_per_g
    
    def analyze_cornering_scenario(self, corner_radius, speed, vehicle_params):
        """
        Analyze roll angle for a specific cornering scenario
        
        Parameters:
        - corner_radius: Radius of turn (m)
        - speed: Vehicle speed (m/s)
        - vehicle_params: Dictionary containing vehicle parameters
        
        Returns:
        - Dictionary with analysis results
        """
        # Calculate lateral acceleration
        lateral_accel_ms2 = (speed ** 2) / corner_radius
        lateral_accel_g = lateral_accel_ms2 / 9.81
        
        # Calculate roll angle using advanced method
        roll_angle, front_moment, rear_moment = self.calculate_roll_angle_advanced(
            lateral_accel_g, **vehicle_params
        )
        
        return {
            'lateral_acceleration_g': lateral_accel_g,
            'lateral_acceleration_ms2': lateral_accel_ms2,
            'roll_angle_deg': roll_angle,
            'front_roll_moment': front_moment,
            'rear_roll_moment': rear_moment,
            'corner_radius': corner_radius,
            'speed_ms': speed,
            'speed_kmh': speed * 3.6
        }

# Example usage and demonstration
def main():
    calculator = SuspensionRollCalculator()
    
    print("=== Suspension Roll Angle Calculator ===\n")
    
    # Example 1: Basic calculation
    print("1. Basic Roll Angle Calculation:")
    roll_angle_basic = calculator.calculate_roll_angle_basic(
        lateral_acceleration=0.8,  # 0.8g cornering
        track_width=1.5,          # 1.5m track width
        spring_rate=25000,        # 25 kN/m combined spring rate
        roll_center_height=0.1,   # 10cm roll center height
        sprung_mass=1200          # 1200kg sprung mass
    )
    print(f"Roll angle: {roll_angle_basic:.2f}°")
    print()
    
    # Example 2: Advanced calculation
    print("2. Advanced Roll Angle Calculation:")
    vehicle_params = {
        'front_track': 1.52,
        'rear_track': 1.48,
        'front_spring_rate': 30000,    # N/m per wheel
        'rear_spring_rate': 25000,     # N/m per wheel
        'front_arb_rate': 2000,        # N·m/rad
        'rear_arb_rate': 1500,         # N·m/rad
        'front_roll_center_height': 0.05,  # 5cm
        'rear_roll_center_height': 0.15,   # 15cm
        'wheelbase': 2.7,
        'cg_height': 0.55,             # 55cm CG height
        'sprung_mass': 1300,
        'front_weight_dist': 0.6       # 60% front weight
    }
    
    roll_angle_adv, front_moment, rear_moment = calculator.calculate_roll_angle_advanced(
        lateral_acceleration=1.0,  # 1g cornering
        **vehicle_params
    )
    
    print(f"Roll angle: {roll_angle_adv:.2f}°")
    print(f"Front roll moment: {front_moment:.0f} N·m")
    print(f"Rear roll moment: {rear_moment:.0f} N·m")
    print()
    
    # Example 3: Roll gradient
    print("3. Roll Gradient Analysis:")
    roll_gradient = calculator.calculate_roll_gradient(
        track_width=1.5,
        spring_rate=50000,        # Combined spring rate
        roll_center_height=0.1,
        cg_height=0.55,
        sprung_mass=1300,
        arb_rate=3500            # Combined ARB rate
    )
    print(f"Roll gradient: {roll_gradient:.2f}°/g")
    print()
    
    # Example 4: Cornering scenario analysis
    print("4. Cornering Scenario Analysis:")
    scenario = calculator.analyze_cornering_scenario(
        corner_radius=50,        # 50m radius turn
        speed=20,               # 20 m/s (72 km/h)
        vehicle_params=vehicle_params
    )
    
    print(f"Corner radius: {scenario['corner_radius']} m")
    print(f"Speed: {scenario['speed_kmh']:.1f} km/h")
    print(f"Lateral acceleration: {scenario['lateral_acceleration_g']:.2f}g")
    print(f"Roll angle: {scenario['roll_angle_deg']:.2f}°")
    print()
    
    # Example 5: Roll angle vs lateral acceleration
    print("5. Roll Angle vs Lateral Acceleration:")
    print("Lat Accel (g) | Roll Angle (°)")
    print("-" * 25)
    for lat_accel in np.arange(0.2, 1.4, 0.2):
        roll_angle, _, _ = calculator.calculate_roll_angle_advanced(
            lateral_acceleration=lat_accel,
            **vehicle_params
        )
        print(f"{lat_accel:8.1f}   | {roll_angle:10.2f}")

if __name__ == "__main__":
    main()