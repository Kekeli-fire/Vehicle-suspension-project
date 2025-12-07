import numpy as np
import matplotlib.pyplot as plt
from dataclasses import dataclass
from typing import Tuple

@dataclass
class VehicleParameters:
    """Vehicle parameters for Jeep Wrangler"""
    wheelbase: float  # mm
    front_track: float  # mm
    rear_track: float  # mm
    cg_height: float  # mm
    cg_distance_from_front: float  # mm
    front_suspension_geometry: dict
    rear_suspension_geometry: dict
    mass: float  # kg

class AntiSquatAntiDiveCalculator:
    """Calculate anti-squat and anti-dive for Jeep Wrangler suspension"""
    
    def __init__(self, vehicle_params: VehicleParameters):
        self.vehicle = vehicle_params
        self.g = 9.81  # acceleration due to gravity
        
    def calculate_brake_ratio(self, front_brake_force: float, rear_brake_force: float) -> float:
        """Calculate brake ratio k = Bf / (Bf + Br)"""
        total_brake_force = front_brake_force + rear_brake_force
        if total_brake_force == 0:
            return 0
        return front_brake_force / total_brake_force
    
    def calculate_load_transfer_braking(self, deceleration: float) -> Tuple[float, float]:
        """
        Calculate load transfer during braking
        Returns: (front_load_transfer, rear_load_transfer)
        """
        # Load transfer = (mass * deceleration * cg_height) / wheelbase
        load_transfer = (self.vehicle.mass * deceleration * self.vehicle.cg_height) / self.vehicle.wheelbase
        
        # Front axle gets positive load transfer, rear gets negative
        front_load_transfer = load_transfer
        rear_load_transfer = -load_transfer
        
        return front_load_transfer, rear_load_transfer
    
    def calculate_load_transfer_acceleration(self, acceleration: float) -> Tuple[float, float]:
        """
        Calculate load transfer during acceleration
        Returns: (front_load_transfer, rear_load_transfer)
        """
        # During acceleration, rear axle gets positive load transfer
        load_transfer = (self.vehicle.mass * acceleration * self.vehicle.cg_height) / self.vehicle.wheelbase
        
        front_load_transfer = -load_transfer
        rear_load_transfer = load_transfer
        
        return front_load_transfer, rear_load_transfer
    
    def calculate_anti_dive(self, deceleration: float, brake_ratio: float) -> float:
        """
        Calculate anti-dive percentage based on suspension geometry
        Using equation from the text: tan(α) = h/lk
        """
        # Front suspension geometry parameters
        front_geom = self.vehicle.front_suspension_geometry
        
        # Calculate instantaneous center position
        # This is a simplified calculation - in reality this depends on detailed suspension geometry
        ic_height = front_geom.get('instantaneous_center_height', 100)  # mm above ground
        ic_distance = front_geom.get('instantaneous_center_distance', 1000)  # mm from contact patch
        
        # Calculate anti-dive angle
        if ic_distance == 0:
            return 0
        
        tan_alpha = ic_height / ic_distance
        
        # Calculate required angle for 100% anti-dive
        # tan(α_required) = h/(l*k) where h is CG height, l is wheelbase, k is brake ratio
        if brake_ratio == 0:
            return 0
            
        tan_alpha_required = self.vehicle.cg_height / (self.vehicle.wheelbase * brake_ratio)
        
        # Anti-dive percentage
        if tan_alpha_required == 0:
            return 0
        
        anti_dive_percent = (tan_alpha / tan_alpha_required) * 100
        
        return min(anti_dive_percent, 200)  # Limit to reasonable values
    
    def calculate_anti_squat(self, acceleration: float) -> float:
        """
        Calculate anti-squat percentage based on rear suspension geometry
        """
        # Rear suspension geometry parameters
        rear_geom = self.vehicle.rear_suspension_geometry
        
        # For solid axle rear suspension (typical Jeep Wrangler)
        # Anti-squat depends on the angle of the control arms or leaf springs
        ic_height = rear_geom.get('instantaneous_center_height', -50)  # mm (negative = below ground)
        ic_distance = rear_geom.get('instantaneous_center_distance', 800)  # mm from contact patch
        
        # Calculate anti-squat angle
        if ic_distance == 0:
            return 0
            
        tan_beta = abs(ic_height) / ic_distance
        
        # Calculate required angle for 100% anti-squat
        # For rear-wheel drive: tan(β_required) = h/((1-K)*l) where K = a/l
        cg_distance_from_rear = self.vehicle.wheelbase - self.vehicle.cg_distance_from_front
        K = self.vehicle.cg_distance_from_front / self.vehicle.wheelbase
        
        denominator = (1 - K) * self.vehicle.wheelbase
        if denominator == 0:
            return 0
            
        tan_beta_required = self.vehicle.cg_height / denominator
        
        # Anti-squat percentage
        if tan_beta_required == 0:
            return 0
        
        # Account for whether IC is above or below ground
        sign = 1 if ic_height > 0 else -1
        anti_squat_percent = sign * (tan_beta / tan_beta_required) * 100
        
        return anti_squat_percent
    
    def plot_analysis(self, max_accel: float = 0.8, max_decel: float = 1.0):
        """Plot anti-squat and anti-dive characteristics"""
        
        # Generate acceleration/deceleration ranges
        accelerations = np.linspace(0, max_accel, 50)
        decelerations = np.linspace(0, max_decel, 50)
        
        # Calculate anti-squat for different accelerations
        anti_squat_values = [self.calculate_anti_squat(acc) for acc in accelerations]
        
        # Calculate anti-dive for different decelerations (assuming 70% front braking)
        brake_ratio = 0.7
        anti_dive_values = [self.calculate_anti_dive(dec, brake_ratio) for dec in decelerations]
        
        # Create plots
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        # Anti-squat plot
        ax1.plot(accelerations, anti_squat_values, 'b-', linewidth=2)
        ax1.axhline(y=100, color='r', linestyle='--', alpha=0.7, label='100% Anti-squat')
        ax1.axhline(y=0, color='k', linestyle='-', alpha=0.3)
        ax1.set_xlabel('Acceleration (g)')
        ax1.set_ylabel('Anti-squat (%)')
        ax1.set_title('Anti-squat vs Acceleration')
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        ax1.set_ylim(-50, 150)
        
        # Anti-dive plot
        ax2.plot(decelerations, anti_dive_values, 'r-', linewidth=2)
        ax2.axhline(y=100, color='r', linestyle='--', alpha=0.7, label='100% Anti-dive')
        ax2.axhline(y=0, color='k', linestyle='-', alpha=0.3)
        ax2.set_xlabel('Deceleration (g)')
        ax2.set_ylabel('Anti-dive (%)')
        ax2.set_title('Anti-dive vs Deceleration')
        ax2.grid(True, alpha=0.3)
        ax2.legend()
        ax2.set_ylim(-50, 200)
        
        plt.tight_layout()
        plt.show()
        
        return fig

# Example usage with Jeep Wrangler JL parameters (approximate values)
def create_jeep_wrangler_jl():
    """Create a Jeep Wrangler JL model with typical parameters"""
    
    front_suspension = {
        'instantaneous_center_height': 150,  # mm above ground
        'instantaneous_center_distance': 1200,  # mm from contact patch
        'type': 'independent_front_suspension'
    }
    
    rear_suspension = {
        'instantaneous_center_height': -100,  # mm below ground (typical for solid axle)
        'instantaneous_center_distance': 900,  # mm from contact patch
        'type': 'solid_axle'
    }
    
    return VehicleParameters(
        wheelbase=3008,  # mm (118.4 inches)
        front_track=1651,  # mm
        rear_track=1651,  # mm
        cg_height=650,  # mm (estimated)
        cg_distance_from_front=1450,  # mm (estimated)
        front_suspension_geometry=front_suspension,
        rear_suspension_geometry=rear_suspension,
        mass=1900  # kg (estimated curb weight)
    )

# Main execution
if __name__ == "__main__":
    # Create Jeep Wrangler model
    jeep = create_jeep_wrangler_jl()
    calculator = AntiSquatAntiDiveCalculator(jeep)
    
    print("Jeep Wrangler Anti-Squat and Anti-Dive Analysis")
    print("=" * 50)
    
    # Example calculations
    test_acceleration = 0.5  # g
    test_deceleration = 0.8  # g
    brake_ratio = 0.7  # 70% front braking
    
    # Calculate anti-squat
    anti_squat = calculator.calculate_anti_squat(test_acceleration)
    print(f"\nAnti-squat at {test_acceleration}g acceleration: {anti_squat:.1f}%")
    
    # Calculate anti-dive
    anti_dive = calculator.calculate_anti_dive(test_deceleration, brake_ratio)
    print(f"Anti-dive at {test_deceleration}g deceleration (70% front braking): {anti_dive:.1f}%")
    
    # Calculate load transfers
    front_lt, rear_lt = calculator.calculate_load_transfer_acceleration(test_acceleration)
    print(f"\nLoad transfer during acceleration:")
    print(f"  Front axle: {front_lt:.0f} N")
    print(f"  Rear axle: {rear_lt:.0f} N")
    
    front_lt, rear_lt = calculator.calculate_load_transfer_braking(test_deceleration)
    print(f"\nLoad transfer during braking:")
    print(f"  Front axle: {front_lt:.0f} N")
    print(f"  Rear axle: {rear_lt:.0f} N")
    
    print("\nGenerating analysis plots...")
    
    # Generate plots
    fig = calculator.plot_analysis()
    
    print("\nNotes:")
    print("- Anti-squat/dive values depend heavily on suspension geometry")
    print("- Values above 100% indicate over-compensation")
    print("- Typical targets: 50-80% anti-squat, 30-60% anti-dive")
    print("- Jeep Wrangler solid rear axle typically provides good anti-squat")