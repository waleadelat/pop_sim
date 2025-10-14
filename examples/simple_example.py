"""
Simple example of population synthesis workflow
"""

import sys
sys.path.append('..')

from main import PopulationSynthesizer
from scripts.visualization import PopulationVisualizer


def run_simple_example():
    """
    Run a simple population synthesis example
    """
    print("=" * 70)
    print("SIMPLE POPULATION SYNTHESIS EXAMPLE")
    print("=" * 70)
    print()
    
    # Initialize synthesizer
    print("Initializing population synthesizer...")
    synthesizer = PopulationSynthesizer()
    
    # Run the complete workflow
    print("\n1. Setting up census data...")
    synthesizer.setup_census_data()
    
    print("\n2. Creating seed population...")
    synthesizer.create_seed_population()
    
    print("\n3. Running population synthesis...")
    households, persons = synthesizer.run_population_synthesis()
    
    print("\n4. Generating trips...")
    trips = synthesizer.generate_trips(persons)
    
    print("\n5. Exporting for simulation...")
    synthesizer.export_for_simulation(trips, format='csv')
    
    print("\n6. Generating summary report...")
    synthesizer.generate_summary_report()
    
    print("\n7. Creating visualizations...")
    visualizer = PopulationVisualizer()
    visualizer.generate_all_plots()
    
    print("\n" + "=" * 70)
    print("EXAMPLE COMPLETE!")
    print("=" * 70)
    print("\nCheck the 'outputs/' directory for results:")
    print("  - synthetic_households.csv")
    print("  - synthetic_persons.csv")
    print("  - synthetic_trips.csv")
    print("  - summary_report.txt")
    print("  - figures/ (visualizations)")
    print()


if __name__ == "__main__":
    run_simple_example()

