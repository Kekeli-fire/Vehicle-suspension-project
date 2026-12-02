import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
import matplotlib.patches as mpatches

class WheelParametersVisualizer:
    def __init__(self):
        self.urban_params = {
            'application': 'urban',
            'camber_deg': 0.0,
            'caster_deg': 3.5,
            'kingpin_inclination_deg': 10.0,
            'kingpin_offset_mm': 15.0,
            'caster_angle_tail_deg': 3.5,
            'caster_offset_hub_mm': 12.0,
            'toe_deg': 0.1,
            'scrub_radius_mm': -42.30389863008701,
            'caster_trail_mm': 1868.032232819848
        }
        
        self.offroad_params = {
            'application': 'off_road',
            'camber_deg': -0.5,
            'caster_deg': 5.0,
            'kingpin_inclination_deg': 11.0,
            'kingpin_offset_mm': 18.0,
            'caster_angle_tail_deg': 5.0,
            'caster_offset_hub_mm': 15.0,
            'toe_deg': 0.2,
            'scrub_radius_mm': -44.96696847425979,
            'caster_trail_mm': 1691.2425534695526
        }
    
    def create_comprehensive_visualization(self):
        """Create a comprehensive visualization of all wheel parameters"""
        fig = plt.figure(figsize=(20, 16))
        
        # Create a grid layout
        gs = fig.add_gridspec(4, 4, height_ratios=[1, 1, 1, 1], width_ratios=[1, 1, 1, 1],
                             hspace=0.3, wspace=0.3)
        
        # 1. Parameter comparison bar chart
        ax1 = fig.add_subplot(gs[0, :2])
        self.plot_parameter_comparison(ax1)
        
        # 2. Polar plot for angular parameters
        ax2 = fig.add_subplot(gs[0, 2:], projection='polar')
        self.plot_angular_parameters_polar(ax2)
        
        # 3. Wheel geometry diagram - Front view
        ax3 = fig.add_subplot(gs[1, :2])
        self.plot_wheel_geometry_front(ax3)
        
        # 4. Wheel geometry diagram - Side view
        ax4 = fig.add_subplot(gs[1, 2:])
        self.plot_wheel_geometry_side(ax4)
        
        # 5. Parameter differences radar chart
        ax5 = fig.add_subplot(gs[2, :2], projection='polar')
        self.plot_radar_comparison(ax5)
        
        # 6. Offset parameters visualization
        ax6 = fig.add_subplot(gs[2, 2:])
        self.plot_offset_parameters(ax6)
        
        # 7. Parameter table
        ax7 = fig.add_subplot(gs[3, :])
        self.create_parameter_table(ax7)
        
        plt.suptitle('Wheel Position Parameters: Urban vs Off-Road Applications', 
                     fontsize=20, fontweight='bold', y=0.98)
        
        plt.tight_layout()
        return fig
    
    def plot_parameter_comparison(self, ax):
        """Create bar chart comparing all parameters"""
        parameters = ['camber_deg', 'caster_deg', 'kingpin_inclination_deg', 
                     'toe_deg', 'kingpin_offset_mm', 'caster_offset_hub_mm']
        
        urban_vals = [self.urban_params[param] for param in parameters]
        offroad_vals = [self.offroad_params[param] for param in parameters]
        
        x = np.arange(len(parameters))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, urban_vals, width, label='Urban', 
                      color='#2E86AB', alpha=0.8)
        bars2 = ax.bar(x + width/2, offroad_vals, width, label='Off-Road', 
                      color='#A23B72', alpha=0.8)
        
        ax.set_xlabel('Parameters', fontweight='bold')
        ax.set_ylabel('Values', fontweight='bold')
        ax.set_title('Parameter Comparison: Urban vs Off-Road', fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels([p.replace('_', '\n') for p in parameters], rotation=0)
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        # Add value labels on bars
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.annotate(f'{height:.1f}',
                           xy=(bar.get_x() + bar.get_width() / 2, height),
                           xytext=(0, 3),
                           textcoords="offset points",
                           ha='center', va='bottom', fontsize=8)
    
    def plot_angular_parameters_polar(self, ax):
        """Create polar plot for angular parameters"""
        angles = ['Camber', 'Caster', 'Kingpin\nInclination', 'Toe', 'Caster\nAngle Tail']
        
        urban_angles = [
            self.urban_params['camber_deg'],
            self.urban_params['caster_deg'],
            self.urban_params['kingpin_inclination_deg'],
            self.urban_params['toe_deg'],
            self.urban_params['caster_angle_tail_deg']
        ]
        
        offroad_angles = [
            self.offroad_params['camber_deg'],
            self.offroad_params['caster_deg'],
            self.offroad_params['kingpin_inclination_deg'],
            self.offroad_params['toe_deg'],
            self.offroad_params['caster_angle_tail_deg']
        ]
        
        # Convert to radians for polar plot
        theta = np.linspace(0, 2*np.pi, len(angles), endpoint=False)
        
        # Normalize values for better visualization
        max_val = max(max(urban_angles), max(offroad_angles))
        min_val = min(min(urban_angles), min(offroad_angles))
        range_val = max_val - min_val if max_val != min_val else 1
        
        urban_norm = [(val - min_val) / range_val * 10 for val in urban_angles]
        offroad_norm = [(val - min_val) / range_val * 10 for val in offroad_angles]
        
        ax.plot(theta, urban_norm, 'o-', linewidth=2, label='Urban', color='#2E86AB')
        ax.fill(theta, urban_norm, alpha=0.25, color='#2E86AB')
        ax.plot(theta, offroad_norm, 's-', linewidth=2, label='Off-Road', color='#A23B72')
        ax.fill(theta, offroad_norm, alpha=0.25, color='#A23B72')
        
        ax.set_xticks(theta)
        ax.set_xticklabels(angles)
        ax.set_title('Angular Parameters Distribution', fontweight='bold', pad=20)
        ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
    
    def plot_wheel_geometry_front(self, ax):
        """Plot wheel geometry from front view (camber, kingpin inclination)"""
        ax.set_xlim(-100, 100)
        ax.set_ylim(-50, 150)
        
        # Draw wheel outline
        wheel_width = 20
        wheel_height = 80
        
        # Urban wheel (left side)
        urban_wheel = Rectangle((-80, 35), wheel_width, wheel_height, 
                               angle=self.urban_params['camber_deg'], 
                               facecolor='#2E86AB', alpha=0.6)
        ax.add_patch(urban_wheel)
        
        # Kingpin line for urban
        kingpin_angle = self.urban_params['kingpin_inclination_deg']
        kingpin_length = 60
        kingpin_x = -70 + kingpin_length * np.sin(np.radians(kingpin_angle))
        ax.plot([-70, kingpin_x], [35, 95], 'b--', linewidth=2, label='Urban Kingpin')
        
        # Off-road wheel (right side)
        offroad_wheel = Rectangle((60, 35), wheel_width, wheel_height, 
                                 angle=self.offroad_params['camber_deg'], 
                                 facecolor='#A23B72', alpha=0.6)
        ax.add_patch(offroad_wheel)
        
        # Kingpin line for off-road
        kingpin_angle = self.offroad_params['kingpin_inclination_deg']
        kingpin_x = 70 + kingpin_length * np.sin(np.radians(kingpin_angle))
        ax.plot([70, kingpin_x], [35, 95], 'r--', linewidth=2, label='Off-road Kingpin')
        
        # Add ground line
        ax.axhline(y=35, color='black', linewidth=3, alpha=0.7)
        ax.text(0, 25, 'Ground Level', ha='center', fontweight='bold')
        
        # Labels
        ax.text(-70, 10, f'Urban\nCamber: {self.urban_params["camber_deg"]}°\nKPI: {self.urban_params["kingpin_inclination_deg"]}°', 
                ha='center', bbox=dict(boxstyle="round,pad=0.3", facecolor='#2E86AB', alpha=0.3))
        ax.text(70, 10, f'Off-Road\nCamber: {self.offroad_params["camber_deg"]}°\nKPI: {self.offroad_params["kingpin_inclination_deg"]}°', 
                ha='center', bbox=dict(boxstyle="round,pad=0.3", facecolor='#A23B72', alpha=0.3))
        
        ax.set_title('Front View: Camber & Kingpin Inclination', fontweight='bold')
        ax.set_xlabel('Lateral Distance (mm)')
        ax.set_ylabel('Height (mm)')
        ax.grid(True, alpha=0.3)
        ax.legend()
        ax.set_aspect('equal')
    
    def plot_wheel_geometry_side(self, ax):
        """Plot wheel geometry from side view (caster, trail)"""
        ax.set_xlim(-100, 100)
        ax.set_ylim(-20, 120)
        
        wheel_radius = 30
        
        # Urban wheel (left)
        urban_circle = Circle((-50, 30), wheel_radius, facecolor='#2E86AB', alpha=0.6)
        ax.add_patch(urban_circle)
        
        # Caster line for urban
        caster_angle = self.urban_params['caster_deg']
        caster_length = 70
        caster_x_end = -50 - caster_length * np.sin(np.radians(caster_angle))
        ax.plot([-50, caster_x_end], [30, 100], 'b--', linewidth=2, label='Urban Caster')
        
        # Trail for urban
        trail_urban = self.urban_params['caster_trail_mm'] / 50  # Scale for visualization
        ax.plot([-50, -50 - trail_urban], [0, 0], 'b-', linewidth=3, alpha=0.7)
        ax.text(-50 - trail_urban/2, -10, f'Trail: {self.urban_params["caster_trail_mm"]:.0f}mm', 
                ha='center', color='blue')
        
        # Off-road wheel (right)
        offroad_circle = Circle((50, 30), wheel_radius, facecolor='#A23B72', alpha=0.6)
        ax.add_patch(offroad_circle)
        
        # Caster line for off-road
        caster_angle = self.offroad_params['caster_deg']
        caster_x_end = 50 - caster_length * np.sin(np.radians(caster_angle))
        ax.plot([50, caster_x_end], [30, 100], 'r--', linewidth=2, label='Off-road Caster')
        
        # Trail for off-road
        trail_offroad = self.offroad_params['caster_trail_mm'] / 50  # Scale for visualization
        ax.plot([50, 50 - trail_offroad], [0, 0], 'r-', linewidth=3, alpha=0.7)
        ax.text(50 - trail_offroad/2, -10, f'Trail: {self.offroad_params["caster_trail_mm"]:.0f}mm', 
                ha='center', color='red')
        
        # Ground line
        ax.axhline(y=0, color='black', linewidth=3, alpha=0.7)
        
        # Labels
        ax.text(-50, 80, f'Urban\nCaster: {self.urban_params["caster_deg"]}°', 
                ha='center', bbox=dict(boxstyle="round,pad=0.3", facecolor='#2E86AB', alpha=0.3))
        ax.text(50, 80, f'Off-Road\nCaster: {self.offroad_params["caster_deg"]}°', 
                ha='center', bbox=dict(boxstyle="round,pad=0.3", facecolor='#A23B72', alpha=0.3))
        
        ax.set_title('Side View: Caster & Trail', fontweight='bold')
        ax.set_xlabel('Longitudinal Distance (mm)')
        ax.set_ylabel('Height (mm)')
        ax.grid(True, alpha=0.3)
        ax.legend()
        ax.set_aspect('equal')
    
    def plot_radar_comparison(self, ax):
        """Create radar chart comparing normalized parameters"""
        categories = ['Camber', 'Caster', 'Kingpin Inc.', 'Toe', 'Kingpin Offset', 'Caster Offset']
        
        # Normalize all parameters to 0-10 scale for radar chart
        urban_vals = [
            abs(self.urban_params['camber_deg']) * 2,
            self.urban_params['caster_deg'],
            self.urban_params['kingpin_inclination_deg'] / 2,
            self.urban_params['toe_deg'] * 10,
            self.urban_params['kingpin_offset_mm'] / 3,
            self.urban_params['caster_offset_hub_mm'] / 2
        ]
        
        offroad_vals = [
            abs(self.offroad_params['camber_deg']) * 2,
            self.offroad_params['caster_deg'],
            self.offroad_params['kingpin_inclination_deg'] / 2,
            self.offroad_params['toe_deg'] * 10,
            self.offroad_params['kingpin_offset_mm'] / 3,
            self.offroad_params['caster_offset_hub_mm'] / 2
        ]
        
        theta = np.linspace(0, 2*np.pi, len(categories), endpoint=False)
        
        ax.plot(theta, urban_vals, 'o-', linewidth=2, label='Urban', color='#2E86AB')
        ax.fill(theta, urban_vals, alpha=0.25, color='#2E86AB')
        ax.plot(theta, offroad_vals, 's-', linewidth=2, label='Off-Road', color='#A23B72')
        ax.fill(theta, offroad_vals, alpha=0.25, color='#A23B72')
        
        ax.set_xticks(theta)
        ax.set_xticklabels(categories)
        ax.set_title('Normalized Parameter Comparison', fontweight='bold', pad=20)
        ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
        ax.set_ylim(0, 10)
    
    def plot_offset_parameters(self, ax):
        """Visualize offset parameters"""
        offsets = ['Kingpin Offset', 'Caster Offset', 'Scrub Radius']
        
        urban_offsets = [
            self.urban_params['kingpin_offset_mm'],
            self.urban_params['caster_offset_hub_mm'],
            self.urban_params['scrub_radius_mm']
        ]
        
        offroad_offsets = [
            self.offroad_params['kingpin_offset_mm'],
            self.offroad_params['caster_offset_hub_mm'],
            self.offroad_params['scrub_radius_mm']
        ]
        
        x = np.arange(len(offsets))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, urban_offsets, width, label='Urban', 
                      color='#2E86AB', alpha=0.8)
        bars2 = ax.bar(x + width/2, offroad_offsets, width, label='Off-Road', 
                      color='#A23B72', alpha=0.8)
        
        ax.set_xlabel('Offset Parameters', fontweight='bold')
        ax.set_ylabel('Distance (mm)', fontweight='bold')
        ax.set_title('Offset Parameters Comparison', fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(offsets)
        ax.legend()
        ax.grid(True, alpha=0.3)
        ax.axhline(y=0, color='black', linewidth=0.8)
        
        # Add value labels
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.annotate(f'{height:.0f}',
                           xy=(bar.get_x() + bar.get_width() / 2, height),
                           xytext=(0, 3 if height >= 0 else -15),
                           textcoords="offset points",
                           ha='center', va='bottom' if height >= 0 else 'top',
                           fontsize=9)
    
    def create_parameter_table(self, ax):
        """Create a detailed parameter table"""
        ax.axis('tight')
        ax.axis('off')
        
        # Prepare data for table
        params_data = []
        for key in self.urban_params.keys():
            if key != 'application':
                unit = '°' if 'deg' in key else 'mm'
                params_data.append([
                    key.replace('_', ' ').title(),
                    f"{self.urban_params[key]:.2f}{unit}",
                    f"{self.offroad_params[key]:.2f}{unit}",
                    f"{self.offroad_params[key] - self.urban_params[key]:.2f}{unit}"
                ])
        
        # Create table
        table = ax.table(cellText=params_data,
                        colLabels=['Parameter', 'Urban', 'Off-Road', 'Difference'],
                        cellLoc='center',
                        loc='center')
        
        table.auto_set_font_size(False)
        table.set_fontsize(10)
        table.scale(1.2, 1.5)
        
        # Style the table
        for i in range(len(params_data) + 1):
            for j in range(4):
                cell = table[(i, j)]
                if i == 0:  # Header row
                    cell.set_facecolor('#4472C4')
                    cell.set_text_props(weight='bold', color='white')
                else:
                    if j == 1:  # Urban column
                        cell.set_facecolor('#E6F2FF')
                    elif j == 2:  # Off-road column
                        cell.set_facecolor('#FFE6F2')
                    else:
                        cell.set_facecolor('#F0F0F0')
        
        ax.set_title('Detailed Parameter Comparison Table', fontweight='bold', pad=20)

def main():
    """Main function to create and display the visualization"""
    visualizer = WheelParametersVisualizer()
    fig = visualizer.create_comprehensive_visualization()
    plt.show()
    
    # Optional: Save the figure
    # fig.savefig('wheel_parameters_comparison.png', dpi=300, bbox_inches='tight')
    
    return fig

if __name__ == "__main__":
    main()