"""
Example with custom control totals
Demonstrates how to use your own census/survey data
"""

import sys
sys.path.append('..')

import pandas as pd
import numpy as np
from pathlib import Path


def create_custom_controls():
    """
    Create custom control totals from your own data source
    """
    print("=" * 70)
    print("CREATING CUSTOM CONTROL TOTALS")
    print("=" * 70)
    print()
    
    # Example: Create control totals for a custom region
    # This could come from local surveys, planning documents, etc.
    
    zones = pd.DataFrame({
        'zone_id': [1, 2, 3, 4, 5],
        'zone_name': ['Downtown', 'Suburb North', 'Suburb South', 'Industrial', 'University'],
        
        # Household controls
        'total_households': [850, 1200, 1450, 320, 680],
        'hh_size_1': [400, 300, 350, 150, 320],
        'hh_size_2': [250, 450, 550, 100, 200],
        'hh_size_3': [120, 280, 350, 40, 100],
        'hh_size_4plus': [80, 170, 200, 30, 60],
        
        # Income controls
        'income_low': [300, 200, 250, 180, 250],
        'income_medium': [350, 600, 750, 100, 300],
        'income_high': [200, 400, 450, 40, 130],
        
        # Workers
        'workers_0': [200, 150, 180, 80, 150],
        'workers_1': [350, 500, 650, 120, 280],
        'workers_2': [250, 450, 520, 100, 200],
        'workers_3plus': [50, 100, 100, 20, 50],
        
        # Vehicles
        'vehicles_0': [250, 100, 120, 60, 180],
        'vehicles_1': [350, 450, 550, 150, 320],
        'vehicles_2': [200, 550, 650, 90, 150],
        'vehicles_3plus': [50, 100, 130, 20, 30],
    })
    
    # Calculate population from household size
    zones['total_population'] = (
        zones['hh_size_1'] * 1 +
        zones['hh_size_2'] * 2 +
        zones['hh_size_3'] * 3 +
        zones['hh_size_4plus'] * 4.5  # Assuming average of 4.5 for 4+
    )
    
    # Save controls
    output_dir = Path('../data/controls')
    output_dir.mkdir(parents=True, exist_ok=True)
    
    output_file = output_dir / 'custom_controls.csv'
    zones.to_csv(output_file, index=False)
    
    print(f"Created control totals for {len(zones)} zones")
    print(f"Saved to: {output_file}")
    print()
    print("Zone Summary:")
    print(zones[['zone_name', 'total_households', 'total_population']])
    print()
    
    # Create zone attributes (optional - for analysis)
    zone_attributes = pd.DataFrame({
        'zone_id': zones['zone_id'],
        'zone_name': zones['zone_name'],
        'area_type': ['urban', 'suburban', 'suburban', 'industrial', 'mixed'],
        'employment': [5000, 800, 600, 2500, 3500],
        'retail_sqft': [500000, 150000, 200000, 50000, 180000],
        'transit_access': ['high', 'low', 'low', 'medium', 'high'],
    })
    
    zone_attr_file = output_dir / 'zone_attributes.csv'
    zone_attributes.to_csv(zone_attr_file, index=False)
    print(f"Zone attributes saved to: {zone_attr_file}")
    
    print("\n" + "=" * 70)
    print("CUSTOM CONTROLS CREATED!")
    print("=" * 70)
    print("\nYou can now use these controls in your population synthesis")
    print("by modifying main.py to read from 'custom_controls.csv'")
    print()


if __name__ == "__main__":
    create_custom_controls()

