"""
Visualization tools for population synthesis results
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)


class PopulationVisualizer:
    """
    Visualization tools for synthetic population and trips
    """
    
    def __init__(self, output_dir='outputs'):
        self.output_dir = Path(output_dir)
        self.figures_dir = self.output_dir / 'figures'
        self.figures_dir.mkdir(exist_ok=True, parents=True)
    
    def load_data(self):
        """Load synthetic population data"""
        logger.info("Loading synthetic population data...")
        
        self.households = pd.read_csv(self.output_dir / 'synthetic_households.csv')
        self.persons = pd.read_csv(self.output_dir / 'synthetic_persons.csv')
        self.trips = pd.read_csv(self.output_dir / 'synthetic_trips.csv')
        
        logger.info(f"Loaded {len(self.households)} households, {len(self.persons)} persons, {len(self.trips)} trips")
    
    def plot_household_distributions(self):
        """Plot household characteristic distributions"""
        logger.info("Creating household distribution plots...")
        
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Household Distributions', fontsize=16, fontweight='bold')
        
        # Household size distribution
        self.households['hh_size'].value_counts().sort_index().plot(
            kind='bar', ax=axes[0, 0], color='steelblue'
        )
        axes[0, 0].set_title('Household Size Distribution')
        axes[0, 0].set_xlabel('Household Size')
        axes[0, 0].set_ylabel('Number of Households')
        
        # Income distribution
        self.households['hh_income'].value_counts().plot(
            kind='bar', ax=axes[0, 1], color='coral'
        )
        axes[0, 1].set_title('Household Income Distribution')
        axes[0, 1].set_xlabel('Income Category')
        axes[0, 1].set_ylabel('Number of Households')
        
        # Workers distribution
        self.households['hh_workers'].value_counts().sort_index().plot(
            kind='bar', ax=axes[1, 0], color='mediumseagreen'
        )
        axes[1, 0].set_title('Household Workers Distribution')
        axes[1, 0].set_xlabel('Number of Workers')
        axes[1, 0].set_ylabel('Number of Households')
        
        # Vehicles distribution
        self.households['hh_vehicles'].value_counts().sort_index().plot(
            kind='bar', ax=axes[1, 1], color='mediumpurple'
        )
        axes[1, 1].set_title('Household Vehicles Distribution')
        axes[1, 1].set_xlabel('Number of Vehicles')
        axes[1, 1].set_ylabel('Number of Households')
        
        plt.tight_layout()
        
        output_file = self.figures_dir / 'household_distributions.png'
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        logger.info(f"Saved to {output_file}")
        plt.close()
    
    def plot_person_distributions(self):
        """Plot person characteristic distributions"""
        logger.info("Creating person distribution plots...")
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        fig.suptitle('Person Distributions', fontsize=16, fontweight='bold')
        
        # Age distribution
        age_order = ['0-17', '18-34', '35-64', '65+']
        age_counts = self.persons['age_group'].value_counts()
        age_counts = age_counts.reindex(age_order)
        
        age_counts.plot(kind='bar', ax=axes[0], color='steelblue')
        axes[0].set_title('Age Distribution')
        axes[0].set_xlabel('Age Group')
        axes[0].set_ylabel('Number of Persons')
        axes[0].set_xticklabels(age_order, rotation=0)
        
        # Worker status
        worker_data = self.persons['is_worker'].value_counts()
        worker_labels = ['Worker', 'Non-Worker']
        axes[1].pie(worker_data, labels=worker_labels, autopct='%1.1f%%', 
                   colors=['coral', 'lightblue'], startangle=90)
        axes[1].set_title('Worker Status')
        
        plt.tight_layout()
        
        output_file = self.figures_dir / 'person_distributions.png'
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        logger.info(f"Saved to {output_file}")
        plt.close()
    
    def plot_trip_distributions(self):
        """Plot trip distributions"""
        logger.info("Creating trip distribution plots...")
        
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Trip Distributions', fontsize=16, fontweight='bold')
        
        # Trip purpose
        self.trips['purpose'].value_counts().plot(
            kind='bar', ax=axes[0, 0], color='steelblue'
        )
        axes[0, 0].set_title('Trip Purpose Distribution')
        axes[0, 0].set_xlabel('Purpose')
        axes[0, 0].set_ylabel('Number of Trips')
        
        # Travel mode
        self.trips['mode'].value_counts().plot(
            kind='bar', ax=axes[0, 1], color='coral'
        )
        axes[0, 1].set_title('Travel Mode Distribution')
        axes[0, 1].set_xlabel('Mode')
        axes[0, 1].set_ylabel('Number of Trips')
        
        # Departure time distribution
        axes[1, 0].hist(self.trips['depart_time'], bins=24, color='mediumseagreen', edgecolor='black')
        axes[1, 0].set_title('Departure Time Distribution')
        axes[1, 0].set_xlabel('Hour of Day')
        axes[1, 0].set_ylabel('Number of Trips')
        axes[1, 0].set_xticks(range(0, 25, 2))
        
        # Trips per person
        trips_per_person = self.trips.groupby('person_id').size()
        axes[1, 1].hist(trips_per_person, bins=range(0, trips_per_person.max()+2), 
                       color='mediumpurple', edgecolor='black')
        axes[1, 1].set_title('Trips per Person Distribution')
        axes[1, 1].set_xlabel('Number of Trips')
        axes[1, 1].set_ylabel('Number of Persons')
        
        plt.tight_layout()
        
        output_file = self.figures_dir / 'trip_distributions.png'
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        logger.info(f"Saved to {output_file}")
        plt.close()
    
    def plot_spatial_distribution(self):
        """Plot spatial distribution by TAZ"""
        logger.info("Creating spatial distribution plots...")
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        fig.suptitle('Spatial Distribution by TAZ', fontsize=16, fontweight='bold')
        
        # Population by TAZ
        pop_by_taz = self.persons.groupby('TAZ').size().sort_index()
        pop_by_taz.plot(kind='bar', ax=axes[0], color='steelblue')
        axes[0].set_title('Population by TAZ')
        axes[0].set_xlabel('TAZ')
        axes[0].set_ylabel('Number of Persons')
        
        # Households by TAZ
        hh_by_taz = self.households.groupby('TAZ').size().sort_index()
        hh_by_taz.plot(kind='bar', ax=axes[1], color='coral')
        axes[1].set_title('Households by TAZ')
        axes[1].set_xlabel('TAZ')
        axes[1].set_ylabel('Number of Households')
        
        plt.tight_layout()
        
        output_file = self.figures_dir / 'spatial_distribution.png'
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        logger.info(f"Saved to {output_file}")
        plt.close()
    
    def plot_od_matrix(self):
        """Plot Origin-Destination matrix"""
        logger.info("Creating O-D matrix heatmap...")
        
        # Create O-D matrix
        od_matrix = pd.crosstab(self.trips['origin_taz'], self.trips['dest_taz'])
        
        plt.figure(figsize=(10, 8))
        sns.heatmap(od_matrix, annot=True, fmt='d', cmap='YlOrRd', 
                   cbar_kws={'label': 'Number of Trips'})
        plt.title('Origin-Destination Matrix', fontsize=16, fontweight='bold')
        plt.xlabel('Destination TAZ')
        plt.ylabel('Origin TAZ')
        plt.tight_layout()
        
        output_file = self.figures_dir / 'od_matrix.png'
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        logger.info(f"Saved to {output_file}")
        plt.close()
    
    def plot_temporal_patterns(self):
        """Plot temporal patterns of travel"""
        logger.info("Creating temporal pattern plots...")
        
        fig, axes = plt.subplots(2, 1, figsize=(14, 8))
        fig.suptitle('Temporal Travel Patterns', fontsize=16, fontweight='bold')
        
        # Departures by hour
        hourly_trips = self.trips.copy()
        hourly_trips['hour'] = hourly_trips['depart_time'].astype(int)
        
        # By purpose
        purpose_hourly = hourly_trips.groupby(['hour', 'purpose']).size().unstack(fill_value=0)
        purpose_hourly.plot(kind='line', ax=axes[0], marker='o', linewidth=2)
        axes[0].set_title('Trip Departures by Hour and Purpose')
        axes[0].set_xlabel('Hour of Day')
        axes[0].set_ylabel('Number of Trips')
        axes[0].legend(title='Purpose')
        axes[0].grid(True, alpha=0.3)
        
        # By mode
        mode_hourly = hourly_trips.groupby(['hour', 'mode']).size().unstack(fill_value=0)
        mode_hourly.plot(kind='line', ax=axes[1], marker='s', linewidth=2)
        axes[1].set_title('Trip Departures by Hour and Mode')
        axes[1].set_xlabel('Hour of Day')
        axes[1].set_ylabel('Number of Trips')
        axes[1].legend(title='Mode')
        axes[1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        output_file = self.figures_dir / 'temporal_patterns.png'
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        logger.info(f"Saved to {output_file}")
        plt.close()
    
    def generate_all_plots(self):
        """Generate all visualization plots"""
        logger.info("Generating all visualization plots...")
        
        self.load_data()
        self.plot_household_distributions()
        self.plot_person_distributions()
        self.plot_trip_distributions()
        self.plot_spatial_distribution()
        self.plot_od_matrix()
        self.plot_temporal_patterns()
        
        logger.info(f"All plots saved to {self.figures_dir}")
        print(f"\nVisualization complete! Plots saved to: {self.figures_dir}")


if __name__ == "__main__":
    visualizer = PopulationVisualizer()
    visualizer.generate_all_plots()

