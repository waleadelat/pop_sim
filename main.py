"""
Main script for population synthesis using PopulationSim
"""

import os
import pandas as pd
import numpy as np
from pathlib import Path
import yaml
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class PopulationSynthesizer:
    """
    Population synthesis workflow using PopulationSim
    """
    
    def __init__(self, config_dir='configs', data_dir='data', output_dir='outputs'):
        self.config_dir = Path(config_dir)
        self.data_dir = Path(data_dir)
        self.output_dir = Path(output_dir)
        
        # Create directories if they don't exist
        self.config_dir.mkdir(exist_ok=True)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.output_dir.mkdir(exist_ok=True)
        
    def setup_census_data(self, census_file=None):
        """
        Load and prepare census data for population synthesis
        
        Args:
            census_file: Path to census data file (CSV, Excel, etc.)
        """
        logger.info("Setting up census data...")
        
        if census_file and os.path.exists(census_file):
            # Load existing census data
            if census_file.endswith('.csv'):
                census_data = pd.read_csv(census_file)
            elif census_file.endswith(('.xls', '.xlsx')):
                census_data = pd.read_excel(census_file)
            else:
                raise ValueError(f"Unsupported file format: {census_file}")
            
            logger.info(f"Loaded census data with {len(census_data)} records")
            return census_data
        else:
            logger.warning("No census data file provided. Creating example data.")
            return self.create_example_census_data()
    
    def create_example_census_data(self):
        """
        Create example census data for demonstration
        """
        logger.info("Creating example census data...")
        
        # Create example TAZ (Traffic Analysis Zones) data
        n_zones = 10
        
        taz_data = pd.DataFrame({
            'TAZ': range(1, n_zones + 1),
            'total_households': np.random.randint(100, 500, n_zones),
            'total_population': np.random.randint(250, 1500, n_zones),
            'hh_size_1': np.random.randint(20, 100, n_zones),
            'hh_size_2': np.random.randint(30, 150, n_zones),
            'hh_size_3': np.random.randint(20, 100, n_zones),
            'hh_size_4plus': np.random.randint(10, 80, n_zones),
            'income_low': np.random.randint(30, 150, n_zones),
            'income_med': np.random.randint(40, 200, n_zones),
            'income_high': np.random.randint(20, 100, n_zones),
            'workers_0': np.random.randint(20, 100, n_zones),
            'workers_1': np.random.randint(30, 150, n_zones),
            'workers_2': np.random.randint(20, 120, n_zones),
            'workers_3plus': np.random.randint(5, 40, n_zones),
            'age_0_17': np.random.randint(50, 300, n_zones),
            'age_18_34': np.random.randint(60, 350, n_zones),
            'age_35_64': np.random.randint(80, 450, n_zones),
            'age_65plus': np.random.randint(30, 200, n_zones),
        })
        
        # Save to data directory
        taz_file = self.data_dir / 'controls' / 'taz_controls.csv'
        taz_data.to_csv(taz_file, index=False)
        logger.info(f"Saved TAZ control data to {taz_file}")
        
        return taz_data
    
    def create_seed_population(self):
        """
        Create seed population (similar to PUMS data)
        This would typically come from Census PUMS (Public Use Microdata Sample)
        """
        logger.info("Creating seed population...")
        
        np.random.seed(42)
        n_households = 1000
        
        # Create household seed data
        households = pd.DataFrame({
            'hh_id': range(1, n_households + 1),
            'hh_size': np.random.choice([1, 2, 3, 4, 5, 6], n_households, p=[0.25, 0.35, 0.15, 0.15, 0.07, 0.03]),
            'hh_income': np.random.choice(['low', 'med', 'high'], n_households, p=[0.3, 0.5, 0.2]),
            'hh_workers': np.random.choice([0, 1, 2, 3], n_households, p=[0.2, 0.4, 0.3, 0.1]),
            'hh_vehicles': np.random.choice([0, 1, 2, 3], n_households, p=[0.1, 0.4, 0.4, 0.1]),
            'hh_type': np.random.choice(['single', 'family', 'other'], n_households, p=[0.3, 0.6, 0.1]),
        })
        
        # Create person seed data
        persons = []
        person_id = 1
        
        for _, hh in households.iterrows():
            for _ in range(hh['hh_size']):
                age = np.random.choice(['0-17', '18-34', '35-64', '65+'], p=[0.22, 0.25, 0.38, 0.15])
                is_worker = np.random.random() < 0.6 if age in ['18-34', '35-64'] else False
                
                persons.append({
                    'person_id': person_id,
                    'hh_id': hh['hh_id'],
                    'age_group': age,
                    'is_worker': is_worker,
                    'sex': np.random.choice(['M', 'F']),
                    'has_license': np.random.random() < 0.85 if age != '0-17' else False,
                })
                person_id += 1
        
        persons_df = pd.DataFrame(persons)
        
        # Save seed data
        hh_file = self.data_dir / 'seed' / 'seed_households.csv'
        persons_file = self.data_dir / 'seed' / 'seed_persons.csv'
        
        households.to_csv(hh_file, index=False)
        persons_df.to_csv(persons_file, index=False)
        
        logger.info(f"Created {len(households)} seed households and {len(persons_df)} seed persons")
        logger.info(f"Saved to {hh_file} and {persons_file}")
        
        return households, persons_df
    
    def run_population_synthesis(self):
        """
        Run population synthesis using IPF (Iterative Proportional Fitting)
        This is a simplified version - PopulationSim does this more robustly
        """
        logger.info("Running population synthesis...")
        
        # Load control data and seed population
        controls = pd.read_csv(self.data_dir / 'controls' / 'taz_controls.csv')
        seed_hh = pd.read_csv(self.data_dir / 'seed' / 'seed_households.csv')
        seed_persons = pd.read_csv(self.data_dir / 'seed' / 'seed_persons.csv')
        
        # Simple reweighting approach for each TAZ
        synthetic_hh_list = []
        synthetic_persons_list = []
        
        new_hh_id = 1
        new_person_id = 1
        
        for _, taz in controls.iterrows():
            taz_id = taz['TAZ']
            target_hh = taz['total_households']
            
            # Randomly sample households with replacement based on target
            n_sample = int(target_hh)
            sampled_indices = np.random.choice(len(seed_hh), size=n_sample, replace=True)
            
            for idx in sampled_indices:
                # Add household
                hh = seed_hh.iloc[idx].copy()
                old_hh_id = hh['hh_id']
                hh['hh_id'] = new_hh_id
                hh['TAZ'] = taz_id
                synthetic_hh_list.append(hh)
                
                # Add corresponding persons
                persons = seed_persons[seed_persons['hh_id'] == old_hh_id].copy()
                persons['hh_id'] = new_hh_id
                persons['person_id'] = range(new_person_id, new_person_id + len(persons))
                persons['TAZ'] = taz_id
                
                synthetic_persons_list.append(persons)
                
                new_hh_id += 1
                new_person_id += len(persons)
        
        # Combine all synthetic population
        synthetic_households = pd.concat(synthetic_hh_list, ignore_index=True)
        synthetic_persons = pd.concat(synthetic_persons_list, ignore_index=True)
        
        # Save synthetic population
        synth_hh_file = self.output_dir / 'synthetic_households.csv'
        synth_persons_file = self.output_dir / 'synthetic_persons.csv'
        
        synthetic_households.to_csv(synth_hh_file, index=False)
        synthetic_persons.to_csv(synth_persons_file, index=False)
        
        logger.info(f"Generated {len(synthetic_households)} synthetic households")
        logger.info(f"Generated {len(synthetic_persons)} synthetic persons")
        logger.info(f"Saved to {synth_hh_file} and {synth_persons_file}")
        
        return synthetic_households, synthetic_persons
    
    def generate_trips(self, synthetic_persons):
        """
        Generate trips for synthetic persons based on activity patterns
        """
        logger.info("Generating trips...")
        
        trips = []
        trip_id = 1
        
        for _, person in synthetic_persons.iterrows():
            # Determine number of trips based on person characteristics
            if person['is_worker']:
                n_trips = np.random.choice([2, 4, 6], p=[0.1, 0.7, 0.2])  # Most workers make 4 trips (HW-WH)
            else:
                n_trips = np.random.choice([0, 2, 4], p=[0.3, 0.5, 0.2])
            
            # Generate trips for this person
            for trip_num in range(n_trips):
                # Determine trip purpose
                if person['is_worker'] and trip_num < 2:
                    purpose = 'work' if trip_num == 0 else 'home'
                else:
                    purpose = np.random.choice(['shopping', 'recreation', 'other', 'home'], p=[0.3, 0.2, 0.3, 0.2])
                
                # Determine trip time (simplified)
                if purpose == 'work':
                    depart_time = np.random.normal(8.0, 1.0)  # Morning peak
                elif purpose == 'home':
                    depart_time = np.random.normal(17.0, 1.5)  # Evening peak
                else:
                    depart_time = np.random.uniform(9.0, 20.0)
                
                # Determine destination (simplified - would use gravity model in practice)
                origin_taz = person['TAZ']
                dest_taz = np.random.randint(1, 11)  # Random TAZ
                
                trips.append({
                    'trip_id': trip_id,
                    'person_id': person['person_id'],
                    'hh_id': person['hh_id'],
                    'origin_taz': origin_taz,
                    'dest_taz': dest_taz,
                    'purpose': purpose,
                    'depart_time': max(0, min(24, depart_time)),
                    'mode': np.random.choice(['auto', 'transit', 'walk', 'bike'], p=[0.7, 0.15, 0.1, 0.05])
                })
                trip_id += 1
        
        trips_df = pd.DataFrame(trips)
        
        # Save trips
        trips_file = self.output_dir / 'synthetic_trips.csv'
        trips_df.to_csv(trips_file, index=False)
        
        logger.info(f"Generated {len(trips_df)} trips")
        logger.info(f"Saved to {trips_file}")
        
        return trips_df
    
    def export_for_simulation(self, trips_df, format='csv'):
        """
        Export synthetic population and trips for traffic simulation
        
        Args:
            trips_df: DataFrame with trip data
            format: Export format ('csv', 'sumo', 'matsim')
        """
        logger.info(f"Exporting data for simulation (format: {format})...")
        
        if format == 'csv':
            # Already saved as CSV
            logger.info("Data already exported as CSV")
            
        elif format == 'sumo':
            # Export for SUMO traffic simulator
            self._export_sumo(trips_df)
            
        elif format == 'matsim':
            # Export for MATSim
            self._export_matsim(trips_df)
        
        else:
            logger.warning(f"Unknown format: {format}")
    
    def _export_sumo(self, trips_df):
        """Export to SUMO format"""
        # Create SUMO trip definition XML
        sumo_file = self.output_dir / 'sumo_trips.xml'
        
        with open(sumo_file, 'w') as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
            f.write('<routes>\n')
            
            # Define vehicle types
            f.write('    <vType id="car" accel="2.6" decel="4.5" sigma="0.5" length="5" maxSpeed="33.3"/>\n')
            
            # Write trips
            for _, trip in trips_df.iterrows():
                if trip['mode'] == 'auto':
                    depart = int(trip['depart_time'] * 3600)  # Convert to seconds
                    f.write(f'    <trip id="{trip["trip_id"]}" depart="{depart}" ')
                    f.write(f'from="taz_{trip["origin_taz"]}" to="taz_{trip["dest_taz"]}" ')
                    f.write('type="car"/>\n')
            
            f.write('</routes>\n')
        
        logger.info(f"Exported SUMO trips to {sumo_file}")
    
    def _export_matsim(self, trips_df):
        """Export to MATSim format"""
        matsim_file = self.output_dir / 'matsim_plans.xml'
        
        with open(matsim_file, 'w') as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
            f.write('<!DOCTYPE population SYSTEM "http://www.matsim.org/files/dtd/population_v6.dtd">\n')
            f.write('<population>\n')
            
            # Group trips by person
            for person_id in trips_df['person_id'].unique():
                person_trips = trips_df[trips_df['person_id'] == person_id].sort_values('depart_time')
                
                f.write(f'    <person id="{person_id}">\n')
                f.write('        <plan selected="yes">\n')
                
                for idx, trip in person_trips.iterrows():
                    # Activity before trip
                    depart_time = f"{int(trip['depart_time']):02d}:00:00"
                    f.write(f'            <activity type="{trip["purpose"]}" ')
                    f.write(f'x="{trip["origin_taz"]}" y="0" end_time="{depart_time}"/>\n')
                    
                    # Leg (trip)
                    f.write(f'            <leg mode="{trip["mode"]}"/>\n')
                
                # Final activity
                f.write('            <activity type="home"/>\n')
                f.write('        </plan>\n')
                f.write('    </person>\n')
            
            f.write('</population>\n')
        
        logger.info(f"Exported MATSim plans to {matsim_file}")
    
    def generate_summary_report(self):
        """Generate summary statistics and report"""
        logger.info("Generating summary report...")
        
        # Load synthetic population
        households = pd.read_csv(self.output_dir / 'synthetic_households.csv')
        persons = pd.read_csv(self.output_dir / 'synthetic_persons.csv')
        trips = pd.read_csv(self.output_dir / 'synthetic_trips.csv')
        
        report = []
        report.append("=" * 60)
        report.append("POPULATION SYNTHESIS SUMMARY REPORT")
        report.append("=" * 60)
        report.append("")
        
        # Household statistics
        report.append("HOUSEHOLD STATISTICS:")
        report.append(f"  Total Households: {len(households):,}")
        report.append(f"  Average Household Size: {persons.groupby('hh_id').size().mean():.2f}")
        report.append(f"  Households by Income:")
        for income, count in households['hh_income'].value_counts().items():
            report.append(f"    {income}: {count:,} ({count/len(households)*100:.1f}%)")
        report.append("")
        
        # Person statistics
        report.append("PERSON STATISTICS:")
        report.append(f"  Total Persons: {len(persons):,}")
        report.append(f"  Workers: {persons['is_worker'].sum():,} ({persons['is_worker'].sum()/len(persons)*100:.1f}%)")
        report.append(f"  Persons by Age Group:")
        for age, count in persons['age_group'].value_counts().items():
            report.append(f"    {age}: {count:,} ({count/len(persons)*100:.1f}%)")
        report.append("")
        
        # Trip statistics
        report.append("TRIP STATISTICS:")
        report.append(f"  Total Trips: {len(trips):,}")
        report.append(f"  Average Trips per Person: {len(trips)/len(persons):.2f}")
        report.append(f"  Trips by Purpose:")
        for purpose, count in trips['purpose'].value_counts().items():
            report.append(f"    {purpose}: {count:,} ({count/len(trips)*100:.1f}%)")
        report.append(f"  Trips by Mode:")
        for mode, count in trips['mode'].value_counts().items():
            report.append(f"    {mode}: {count:,} ({count/len(trips)*100:.1f}%)")
        report.append("")
        
        # Spatial distribution
        report.append("SPATIAL DISTRIBUTION (by TAZ):")
        taz_summary = persons.groupby('TAZ').size().describe()
        report.append(f"  Min persons per TAZ: {taz_summary['min']:.0f}")
        report.append(f"  Max persons per TAZ: {taz_summary['max']:.0f}")
        report.append(f"  Mean persons per TAZ: {taz_summary['mean']:.0f}")
        report.append("")
        
        report.append("=" * 60)
        
        # Save and print report
        report_text = "\n".join(report)
        report_file = self.output_dir / 'summary_report.txt'
        with open(report_file, 'w') as f:
            f.write(report_text)
        
        print(report_text)
        logger.info(f"Report saved to {report_file}")
        
        return report_text


def main():
    """Main execution function"""
    print("=" * 60)
    print("POPULATION SYNTHESIS FOR TRAFFIC FORECASTING")
    print("=" * 60)
    print()
    
    # Initialize synthesizer
    synthesizer = PopulationSynthesizer()
    
    # Step 1: Setup census data
    print("\n[1/6] Setting up census data...")
    synthesizer.setup_census_data()
    
    # Step 2: Create seed population
    print("\n[2/6] Creating seed population...")
    synthesizer.create_seed_population()
    
    # Step 3: Run population synthesis
    print("\n[3/6] Running population synthesis...")
    synthetic_households, synthetic_persons = synthesizer.run_population_synthesis()
    
    # Step 4: Generate trips
    print("\n[4/6] Generating trips...")
    trips_df = synthesizer.generate_trips(synthetic_persons)
    
    # Step 5: Export for simulation
    print("\n[5/6] Exporting for simulation...")
    synthesizer.export_for_simulation(trips_df, format='csv')
    synthesizer.export_for_simulation(trips_df, format='sumo')
    synthesizer.export_for_simulation(trips_df, format='matsim')
    
    # Step 6: Generate summary report
    print("\n[6/6] Generating summary report...")
    synthesizer.generate_summary_report()
    
    print("\n" + "=" * 60)
    print("POPULATION SYNTHESIS COMPLETE!")
    print("=" * 60)
    print(f"\nOutput files saved to: outputs/")
    print("  - synthetic_households.csv")
    print("  - synthetic_persons.csv")
    print("  - synthetic_trips.csv")
    print("  - sumo_trips.xml")
    print("  - matsim_plans.xml")
    print("  - summary_report.txt")


if __name__ == "__main__":
    main()

